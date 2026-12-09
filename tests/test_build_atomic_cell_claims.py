from __future__ import annotations

import csv
import ast
import hashlib
import inspect
import io
import json
import tempfile
import unittest
from contextlib import ExitStack
from pathlib import Path
from unittest.mock import patch

from scripts import build_atomic_cell_claims as module
from scripts import remediate_trace_residuals as remediation


class AtomicCellClaimTests(unittest.TestCase):
    def test_generated_claim_only_changes_four_nominal_branches_from_frozen_f0(self):
        frozen = (module.ROOT / "docs/auditorias/snapshot_build_atomic_cell_claims_f0aca797_2026-09-27.txt").read_text()
        node = next(n for n in ast.parse(frozen).body
                    if isinstance(n, ast.FunctionDef) and n.name == "_generated_claim")
        original = ast.get_source_segment(frozen, node) + "\n"
        self.assertEqual(hashlib.sha256(original.encode()).hexdigest(),
                         "7c275e80eb8594c6e8b052a7320288ab4707883825562710f555217f4036c19c")
        old = '''    elif target["claim_id"] == "C-2472":
        direct_source = [
            "S435 §Introduction; párrafo que comienza ‘Although close to 1000 genomes’"
        ]
        attribution = "expresa"
'''
        new = '''    elif target["claim_id"] == "C-2472":
        return _primary_hedgehog_claim(target, row)
    elif target["claim_id"] in {"C-2705", "C-2706", "C-2707"}:
        return _perkinsela_documentary_claim(target, row)
'''
        self.assertEqual(original.count(old), 1)
        self.assertEqual(inspect.getsource(module._generated_claim), original.replace(old, new))

    def test_c2472_nominal_primary_support_without_historical_candidate(self):
        p = json.loads((module.ROOT / "docs/auditorias/PROPUESTA_AUTOR_APOYO_PRIMARIO_C2472_2026-09-27.json").read_text())
        target = p["target_historico"]
        row = {"familia o sistema": "Hedgehog", "Metazoa": "presente"}
        for force in (None, "alta", "media", "baja", "desconocida"):
            catalog = {} if force is None else {"C-1581": {"Fuerza": force}}
            self.assertEqual(module._generated_claim(target, row, catalog), p["despues"])
        for key in target:
            changed = dict(target, **{key: target[key] + " alterado"})
            with self.subTest(field=key), self.assertRaises((RuntimeError, ValueError)):
                module._primary_hedgehog_claim(changed, row)
        for altered_row in ({"familia o sistema": "Runx", "Metazoa": "presente"},
                            {"familia o sistema": "Hedgehog", "magnitud": "añadida"}):
            with self.assertRaises(RuntimeError):
                module._primary_hedgehog_claim(target, altered_row)

    def test_c2472_correction_keeps_own_claim_priority_and_checks(self):
        p = json.loads((module.ROOT / "docs/auditorias/PROPUESTA_AUTOR_APOYO_PRIMARIO_C2472_2026-09-27.json").read_text())
        target = dict(p["target_historico"], _contenido_previo="presente",
                      contenido="contenido corregido [C-099]")
        row = {"familia o sistema": "Hedgehog", "Metazoa": target["contenido"]}
        with self.assertRaisesRegex(RuntimeError, "dependencia inexistente"):
            module._generated_claim(target, row, {})
        result = module._generated_claim(target, row, {"C-099": {"Fuerza": "baja"}})
        self.assertEqual(result["Atribución"], "sintesis(C-099)")
        self.assertEqual(result["Fuerza"], "baja")
        self.assertNotIn("S435", result["Fuente"])
        target["contenido"] = "otro valor sin C propia"
        with self.assertRaisesRegex(RuntimeError, "identidad nominal"):
            module._generated_claim(target, row, {})

    def perkinsela_glosas(self):
        raw = (module.ROOT / "docs/auditorias/PROPUESTA_AUTOR_TRES_GLOSAS_PERKINSELA_2026-09-27.json").read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(),
                         "7315db1c3e597af0052bb7c83872825ae54af6a73df0c3bfa66cee4afbc8f28f")
        return json.loads(raw)["C_deltas"]

    def test_perkinsela_glosas_match_reviewed_rows_without_rollup(self):
        for delta in self.perkinsela_glosas():
            target = delta["target_exact"]
            for metadata in ("", "C-999999; BN-999999; S999999"):
                row = dict(delta["fila_tabla_prospectiva"], filas=metadata)
                for catalog in ({}, {"C-999999": {"Fuerza": "alta"}}):
                    with self.subTest(claim=target["claim_id"], metadata=metadata):
                        self.assertEqual(module._generated_claim(target, row, catalog),
                                         delta["despues_propuesto"])

    def test_perkinsela_glosas_reject_any_target_mutation(self):
        for delta in self.perkinsela_glosas():
            target, row = delta["target_exact"], delta["fila_tabla_prospectiva"]
            for key in target:
                with self.subTest(claim=target["claim_id"], field=key):
                    changed = dict(target, **{key: target[key] + " alterado"})
                    with self.assertRaises((RuntimeError, ValueError)):
                        module._perkinsela_documentary_claim(changed, row)

    def test_perkinsela_glosas_reject_identity_or_real_cell_mutation(self):
        for delta in self.perkinsela_glosas():
            target, row = delta["target_exact"], delta["fila_tabla_prospectiva"]
            for changed in (dict(row, **{target["columna"]: "otro valor"}),
                            dict(row, **{next(iter(row)): "otra asociación"}),
                            dict(row, magnitud="otra magnitud"),
                            {k: v for k, v in row.items() if k != target["columna"]}):
                with self.subTest(claim=target["claim_id"]), self.assertRaises(RuntimeError):
                    module._perkinsela_documentary_claim(target, changed)

    def test_perkinsela_correction_keeps_own_claim_priority_and_checks(self):
        for delta in self.perkinsela_glosas():
            target = dict(delta["target_exact"], _contenido_previo="valor histórico",
                          contenido="contenido corregido [C-099]")
            row = dict(delta["fila_tabla_prospectiva"], **{target["columna"]: target["contenido"]})
            with self.assertRaisesRegex(RuntimeError, "dependencia inexistente"):
                module._generated_claim(target, row, {})
            result = module._generated_claim(target, row, {"C-099": {"Fuerza": "baja"}})
            self.assertEqual(result["Atribución"], "sintesis(C-099)")
            self.assertEqual(result["Fuerza"], "baja")
            target["contenido"] = "otro valor sin C propia"
            with self.assertRaisesRegex(RuntimeError, "identidad nominal"):
                module._generated_claim(target, row, {})

    def test_live_targets_are_one_to_one_and_literal(self) -> None:
        claims_payload, manifest_payload, ids = module.build()
        claims = list(csv.DictReader(io.StringIO(claims_payload.decode("utf-8"))))
        manifest = list(csv.DictReader(io.StringIO(manifest_payload.decode("utf-8"))))
        original_targets = [
            row for path in module.TARGET_FILES for row in module._read(path)[1]
        ]
        targets = module._apply_corrections(original_targets)
        by_id = {row["#"]: row for row in claims}
        canonical = {row["#"]: row for row in module._read(module.CLAIMS)[1]}
        original_manifest = module._read(module.MANIFEST)[1]
        successions = {row["fila_retirada"]: row["filas_sustitutas"].split("; ")
                       for row in module._read(module.SUCCESSIONS)[1]}
        retired = {
            "C-2598", "C-2601", "C-2612", "C-2708", "C-2709",
            "C-2468", "C-2469", "C-2474", "C-2475",
        }
        self.assertEqual(set(ids) & successions.keys(), retired)
        self.assertEqual(claims_payload, module.CLAIMS.read_bytes())
        self.assertEqual(manifest_payload, module.MANIFEST.read_bytes())
        mapped = {
            (row["csv_path"], row["fila"], row["columna"], row["contenido_sha256"]): row
            for row in manifest
        }

        self.assertEqual(len(ids), 816)
        self.assertEqual(len(ids), len(set(ids)))
        for target in targets:
            claim = by_id[target["claim_id"]]
            self.assertNotEqual(claim["Fuente"], "")
            key = (
                target["csv_path"], target["fila"], target["columna"],
                target["contenido_sha256"],
            )
            entry = mapped[key]
            if target["claim_id"] in retired:
                self.assertEqual(claim, canonical[target["claim_id"]])
                self.assertEqual((claim["Atribución"], claim["Predicado"], claim["Vigencia"]),
                                 ("glosa", "tiene_estado*", "superada"))
                supports = set(module._claim_refs(entry["afirmaciones"]))
                self.assertNotIn(target["claim_id"], supports)
                self.assertTrue(set(successions[target["claim_id"]]) <= supports)
                self.assertFalse(supports & successions.keys())
                self.assertIn(entry, original_manifest)
                for successor in successions[target["claim_id"]]:
                    self.assertIn(successor, claim["Afirmación"] + claim["Objeto"])
            else:
                self.assertIn(f"«{target['contenido']}»", claim["Afirmación"])
                self.assertIn(target["contenido"], claim["Objeto"])
                self.assertIn(target["claim_id"], entry["afirmaciones"])
            self.assertEqual(entry["estado_revision"], "REVISADA")

    def test_semantic_corrections_preserve_original_review_evidence(self) -> None:
        original = [
            row for path in module.TARGET_FILES for row in module._read(path)[1]
        ]
        effective = module._apply_corrections(original)
        old_by_id = {row["claim_id"]: row for row in original}
        new_by_id = {row["claim_id"]: row for row in effective}
        changed = [
            claim_id for claim_id in old_by_id
            if old_by_id[claim_id]["contenido_sha256"]
            != new_by_id[claim_id]["contenido_sha256"]
        ]
        added_corrections = (
            {f"C-{n}" for n in range(2595, 2613)}
            | {"C-2708", "C-2709", "C-2468", "C-2469", "C-2474", "C-2475", "C-2473"}
        )
        self.assertEqual(len(changed), 40)
        self.assertTrue(added_corrections <= set(changed))
        self.assertIn("C-2783", changed)
        previous_corrections = [key for key in changed
                                if key != "C-2783" and key not in added_corrections]
        self.assertEqual(len(previous_corrections), 14)
        self.assertEqual(set(previous_corrections), {
            "C-2009", "C-2020", "C-2031", "C-2042", "C-2053", "C-2075",
            "C-2141", "C-2152", "C-2163", "C-2174", "C-2185", "C-2196",
            "C-2207", "C-2218",
        })
        for claim_id in previous_corrections:
            self.assertEqual(
                old_by_id[claim_id]["contenido"],
                "criterio discriminatorio, no parentesco filogenético",
            )
            self.assertEqual(
                new_by_id[claim_id]["contenido"],
                "criterio discriminatorio de cercanía a protomitocondrias",
            )
        for claim_id in added_corrections:
            old, new = old_by_id[claim_id], new_by_id[claim_id]
            self.assertEqual(new["_contenido_previo"], old["contenido"])
            self.assertEqual(new["_contenido_previo_sha256"], old["contenido_sha256"])
            for key in old:
                if key not in {"contenido", "contenido_sha256"}:
                    self.assertEqual(new[key], old[key])
            self.assertEqual(module._digest(new["contenido"]), new["contenido_sha256"])
        old_method = old_by_id["C-2783"]
        new_method = new_by_id["C-2783"]
        self.assertEqual(old_method["contenido_sha256"], "c45abf5233e7693dc57c32122466526f24b989defe1fce4dacda02312fbffbd2")
        self.assertEqual(
            old_method["contenido"],
            "ensamblaje de referencia y reconstrucción comparativa; los dos huecos cuantitativos se conservan sin inferir valores ni mezclar versiones",
        )
        self.assertEqual(new_method["_contenido_previo"], old_method["contenido"])
        self.assertEqual(new_method["_contenido_previo_sha256"], old_method["contenido_sha256"])
        self.assertEqual(
            new_method["contenido"],
            "tamaño: ensamblaje de referencia de S446; intrones: reconstrucción comparativa de S434; las métricas se atribuyen por separado a sus fuentes",
        )
        self.assertEqual(new_method["contenido_sha256"], "49f9189e50893de2092acf3b00eee251c912efad6481e0c2205cffaff2a3068d")

    def test_sphaeroforma_method_does_not_inherit_later_cell_claims(self) -> None:
        claims_payload, _, _ = module.build()
        by_id = {
            row["#"]: row
            for row in csv.DictReader(io.StringIO(claims_payload.decode("utf-8")))
        }
        method = by_id["C-2783"]
        self.assertEqual(method["Atribución"], "sintesis(C-1565, C-1566)")
        self.assertEqual(method["Fuente"], "n/a; dependencias canónicas C-1565; C-1566")
        self.assertNotIn("C-2821", str(method))
        self.assertNotIn("C-2822", str(method))
        self.assertEqual(by_id["C-2821"]["Atribución"], "expresa")
        self.assertEqual(by_id["C-2822"]["Atribución"], "expresa")

    def test_source_fragments_do_not_promote_claim_references(self) -> None:
        self.assertEqual(
            module._source_fragments("C-001; S49 tabla 2; BN-114; texto"),
            ["S49 tabla 2", "BN-114"],
        )

    def test_new_custom_predicate_requires_complete_definition(self) -> None:
        valid = (
            "`tiene_valor_literal_de_campo*` relaciona un estudio, matriz, taxón o sistema "
            "con el nombre y el contenido literales de una sola celda tabular. "
            "Ejemplo: C-1996"
        )
        module._validate_predicate_definition(valid)
        with self.assertRaisesRegex(RuntimeError, "Definición prospectiva incompleta"):
            module._validate_predicate_definition(
                "`tiene_valor_literal_de_campo*` sin relación ni ejemplo"
            )

    def synthetic_target(self, content="PP = 1 para el nodo X [C-032]"):
        # Ficción de test; no registra dictámenes para objetos reales.
        return {
            "csv_path": "data/tablas/ficticia.csv", "fila": "2",
            "columna": "soporte", "claim_id": "C-2606",
            "contenido": content, "afirmaciones_previas": "C-029; C-1983",
            "_contenido_previo": "soporte previo rechazado",
        }

    def synthetic_row(self):
        return {
            "estudio": "Ficción de test", "soporte": "dato",
            "filas y fuentes": "C-028; C-033; S01 p. 1; BN-115",
        }

    def synthetic_catalog(self):
        return {key: {"Fuerza": "alta"} for key in (
            "C-028", "C-029", "C-030", "C-031", "C-032", "C-033", "C-1983",
        )}

    def test_corrected_own_refs_do_not_inherit_previous_or_row_references(self):
        target = self.synthetic_target()
        before = dict(target)
        claim = module._generated_claim(target, self.synthetic_row(), self.synthetic_catalog())
        self.assertEqual(claim["Atribución"], "sintesis(C-032)")
        self.assertEqual(claim["Fuente"], "n/a; dependencias canónicas C-032")
        self.assertNotIn("BN-115", str(claim))
        self.assertNotIn("C-1983", str(claim))
        self.assertEqual(target, before)

    def test_corrected_ranges_keep_every_own_dependency_and_strength(self):
        target = self.synthetic_target("Valores publicados [C-029–C-032]")
        catalog = self.synthetic_catalog()
        catalog["C-031"]["Fuerza"] = "baja"
        claim = module._generated_claim(target, self.synthetic_row(), catalog)
        self.assertEqual(claim["Atribución"], "sintesis(C-029, C-030, C-031, C-032)")
        self.assertEqual(claim["Fuerza"], "baja")

    def test_corrected_local_gap_is_kept_but_row_gap_is_not_inherited(self):
        claim = module._generated_claim(
            self.synthetic_target("Dato [C-032]; límite de búsqueda [BN-010]"),
            self.synthetic_row(), self.synthetic_catalog(),
        )
        self.assertIn("BN-010 términos exactos y resultado", claim["Fuente"])
        self.assertNotIn("BN-115", claim["Fuente"])

    def test_correction_without_own_refs_does_not_invent_new_dependencies(self):
        claim = module._generated_claim(
            self.synthetic_target("Valor sin C escrita"),
            self.synthetic_row(), self.synthetic_catalog(),
        )
        self.assertEqual(claim["Atribución"], "sintesis(C-029, C-1983, C-028, C-033)")
        self.assertIn("BN-115", claim["Fuente"])

    def test_unmodified_target_retains_historical_candidate_scope(self):
        target = self.synthetic_target()
        del target["_contenido_previo"]
        claim = module._generated_claim(target, self.synthetic_row(), self.synthetic_catalog())
        self.assertEqual(claim["Atribución"], "sintesis(C-032, C-029, C-1983, C-028, C-033)")
        self.assertIn("BN-115", claim["Fuente"])

    def test_residual_exact_support_path_is_unchanged(self):
        target = self.synthetic_target()
        del target["_contenido_previo"]
        target["_disposicion_semantica"] = True
        claim = module._generated_claim(target, self.synthetic_row(), self.synthetic_catalog())
        self.assertEqual(claim["Atribución"], "sintesis(C-032)")
        self.assertEqual(claim["Fuente"], "n/a; dependencias canónicas C-032")

    def test_corrected_missing_dependency_still_blocks(self):
        with self.assertRaisesRegex(RuntimeError, "dependencia inexistente C-999"):
            module._generated_claim(
                self.synthetic_target("Dato [C-999]"),
                self.synthetic_row(), self.synthetic_catalog(),
            )

    def test_corrected_self_citation_is_not_removed_silently(self):
        for text in ("Dato [C-2606]", "Dato [C-032; C-2606]"):
            with self.subTest(text=text), self.assertRaisesRegex(RuntimeError, "autocita"):
                module._generated_claim(
                    self.synthetic_target(text), self.synthetic_row(), self.synthetic_catalog(),
                )

    def test_corrected_reversed_range_cannot_fall_back_to_row_references(self):
        with self.assertRaisesRegex(RuntimeError, "rango C invertido"):
            module._generated_claim(
                self.synthetic_target("Dato [C-032–C-029]"),
                self.synthetic_row(), self.synthetic_catalog(),
            )

    def test_explicit_support_precedes_every_fixed_source_branch(self):
        for claim_id, path, number in (
            ("C-2472", "data/tablas/ficticia.csv", "2"),
            ("C-2489", "data/tablas/ficticia.csv", "2"),
            ("C-2009", "data/tablas/table-06-ficticia.csv", "5"),
            ("C-2029", "data/tablas/table-06-ficticia.csv", "25"),
        ):
            with self.subTest(claim_id=claim_id):
                target = self.synthetic_target()
                target.update(claim_id=claim_id, csv_path=path, fila=number)
                catalog = self.synthetic_catalog()
                catalog["C-032"]["Fuerza"] = "baja"
                claim = module._generated_claim(target, self.synthetic_row(), catalog)
                self.assertEqual(claim["Atribución"], "sintesis(C-032)")
                self.assertEqual(claim["Fuente"], "n/a; dependencias canónicas C-032")
                self.assertEqual(claim["Fuerza"], "baja")
                target["contenido"] = "Ficción sin apoyo existente [C-999]"
                with self.assertRaisesRegex(RuntimeError, "dependencia inexistente"):
                    module._generated_claim(target, self.synthetic_row(), catalog)


class AtomicSnapshotTests(unittest.TestCase):
    """Pipeline real sobre ficción explícita; ningún dictamen científico."""

    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="atomic-input-regression-")
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.paths = {
            "ROOT": self.root,
            "TARGET_FILES": (self.root / "targets1.csv", self.root / "targets2.csv"),
            "CORRECTIONS": self.root / "corrections.csv",
            "CLAIMS": self.root / "data/afirmaciones/15.csv",
            "MANIFEST": self.root / "manifest.csv",
            "SUCCESSIONS": self.root / "data/auditoria/sucesiones_afirmaciones.csv",
            "PREDICATE_DEFINITION": self.root / "predicate.md",
        }
        self.support = self.root / "data/afirmaciones/00.csv"
        self.spare = self.root / "data/afirmaciones/01.csv"
        self.write_csv(self.support, module.CLAIM_HEADER, [
            self.claim("C-029"), self.claim("C-032", "baja"),
        ])
        self.write_csv(self.spare, module.CLAIM_HEADER, [self.claim("C-033")])
        self.write_csv(self.paths["CLAIMS"], module.CLAIM_HEADER, [])
        ids = [f"C-{n}" for n in range(1996, 2570)] + [f"C-{n}" for n in range(2572, 2814)]
        table = "data/tablas/fixture.csv"
        value = "Ficción técnica [C-029]"
        targets = [dict(zip(module.TARGET_HEADER, [
            table, str(index + 2), "dato", module._digest(value), value,
            "C-029", key, "revisor ficticio", "rechazo ficticio, no canon",
        ])) for index, key in enumerate(ids)]
        self.write_csv(self.paths["TARGET_FILES"][0], module.TARGET_HEADER, targets[:574])
        self.write_csv(self.paths["TARGET_FILES"][1], module.TARGET_HEADER, targets[574:])
        manifest = [dict(zip(module.MANIFEST_HEADER, [
            table, target["fila"], "dato", module._digest(value), value,
            "C-029", "fixture", "NO_CONFORME", "rechazo ficticio",
        ])) for target in targets]
        self.write_csv(self.paths["MANIFEST"], module.MANIFEST_HEADER, manifest)
        corrected = "Ficción técnica corregida [C-032]"
        target = next(row for row in targets if row["claim_id"] == "C-2606")
        correction = dict(zip(module.CORRECTION_HEADER, [
            table, target["fila"], "dato", "C-2606", module._digest(value), value,
            module._digest(corrected), corrected, "autor ficticio", "propuesta ficticia",
        ]))
        # La ficción no tiene las identidades reales de las cuatro excepciones. Usa una
        # corrección con C propia explícita (rama general), nunca falsifica la
        # guardia nominal ni obtiene la fuerza de Hedgehog para una ficción.
        nominal_corrections = []
        for claim_id in ("C-2472", "C-2705", "C-2706", "C-2707"):
            primary_target = next(row for row in targets if row["claim_id"] == claim_id)
            nominal_corrections.append(dict(zip(module.CORRECTION_HEADER, [
                table, primary_target["fila"], "dato", claim_id, module._digest(value), value,
                module._digest(value), value, "autor ficticio", "corrección explícita ficticia",
            ])))
        self.write_csv(self.paths["CORRECTIONS"], module.CORRECTION_HEADER,
                       [correction, *nominal_corrections])
        table_rows = [{"identidad": "fixture", "dato": corrected if key == "C-2606" else value}
                      for key in ids]
        self.write_csv(self.root / table, ["identidad", "dato"], table_rows)
        self.paths["PREDICATE_DEFINITION"].write_text(
            "`tiene_valor_literal_de_campo*` relaciona un estudio, matriz, taxón o sistema "
            "con el nombre y el contenido literales de una sola celda tabular. Ejemplo: C-1996",
            encoding="utf-8",
        )
        residuals = self.root / "residuals.csv"
        self.write_csv(residuals, remediation.RESIDUAL_HEADER, [])
        registry = self.root / "data/auditoria/disposiciones_residuales_semanticas_v1.json"
        registry.parent.mkdir(parents=True)
        registry.write_text('{"version":1,"disposiciones":[]}\n', encoding="utf-8")
        self.write_csv(self.paths["SUCCESSIONS"], module.successions.HEADER, [])
        stack = self.enterContext(ExitStack())
        for name, path in self.paths.items():
            stack.enter_context(patch.object(module, name, path))
        for name, path in {
            "ROOT": self.root, "TARGETS": self.paths["TARGET_FILES"],
            "CORRECTIONS": self.paths["CORRECTIONS"], "RESIDUALS": residuals,
        }.items():
            stack.enter_context(patch.object(remediation, name, path))

    @staticmethod
    def claim(key, strength="alta"):
        return dict(zip(module.CLAIM_HEADER, [
            key, "Ficción de test", "fixture", "posee_rasgo", "dato ficticio", "expresa",
            "S01 apartado ficticio", "no evaluado", strength, "No es evidencia científica",
            "resuelta", "vigente",
        ]))

    @staticmethod
    def write_csv(path, header, rows):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(module._csv_bytes(header, rows))

    def mutate_during_generation(self, mutate):
        original = module._generated_claim
        called = False

        def wrapped(*args, **kwargs):
            nonlocal called
            result = original(*args, **kwargs)
            if not called:
                called = True
                mutate()
            return result

        with patch.object(module, "_generated_claim", side_effect=wrapped):
            return module.build()

    def test_identical_builds_are_deterministic_and_do_not_write_inputs(self):
        before = {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        self.assertEqual(module.build(), module.build())
        after = {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        self.assertEqual(before, after)

    def test_support_changes_outside_claims_15_are_rejected(self):
        def mutate():
            header, rows = module._read(self.support)
            rows[1]["Fuerza"] = "desconocida"
            self.write_csv(self.support, header, rows)

        with self.assertRaisesRegex(RuntimeError, "Entradas cambiaron"):
            self.mutate_during_generation(mutate)

    def test_unused_claim_file_addition_is_rejected(self):
        def mutate():
            self.write_csv(self.root / "data/afirmaciones/99.csv", module.CLAIM_HEADER, [self.claim("C-999")])

        with self.assertRaisesRegex(RuntimeError, "Membresía"):
            self.mutate_during_generation(mutate)

    def test_unused_claim_file_deletion_is_rejected(self):
        with self.assertRaisesRegex(RuntimeError, "Membresía"):
            self.mutate_during_generation(self.spare.unlink)

    def test_used_claim_file_deletion_is_rejected(self):
        with self.assertRaisesRegex(RuntimeError, "Membresía"):
            self.mutate_during_generation(self.support.unlink)

    def test_claim_file_rename_same_size_and_count_is_rejected(self):
        with self.assertRaisesRegex(RuntimeError, "Membresía"):
            self.mutate_during_generation(lambda: self.spare.rename(self.spare.with_name("02.csv")))

    def test_file_replacement_with_identical_bytes_is_rejected(self):
        def mutate():
            other = self.root / "replacement.csv"
            other.write_bytes(self.support.read_bytes())
            other.replace(self.support)

        with self.assertRaisesRegex(RuntimeError, "Entradas cambiaron"):
            self.mutate_during_generation(mutate)

    def test_symlink_replacing_support_with_identical_bytes_is_rejected(self):
        def mutate():
            other = self.root / "support.csv"
            self.support.rename(other)
            self.support.symlink_to(other)

        with self.assertRaisesRegex(RuntimeError, "symlink"):
            self.mutate_during_generation(mutate)

    def test_catalog_consumes_frozen_bytes_not_a_restored_intermediate_state(self):
        original = module._claim_catalog
        captured = []

        def changed(inputs):
            before = self.support.read_bytes()
            header, rows = module._read(self.support)
            rows[1]["Fuerza"] = "desconocida"
            self.write_csv(self.support, header, rows)
            try:
                result = original(inputs)
                captured.append(result[0]["C-032"]["Fuerza"])
                return result
            finally:
                self.support.write_bytes(before)

        with patch.object(module, "_claim_catalog", side_effect=changed):
            with self.assertRaisesRegex(RuntimeError, "Entradas cambiaron"):
                module.build()
        self.assertEqual(captured, ["baja"])

    def test_new_claim_between_snapshot_and_catalog_is_rejected(self):
        original = module._claim_catalog

        def changed(inputs):
            self.write_csv(self.root / "data/afirmaciones/99.csv", module.CLAIM_HEADER, [self.claim("C-999")])
            return original(inputs)

        with patch.object(module, "_claim_catalog", side_effect=changed):
            with self.assertRaisesRegex(RuntimeError, "Membresía"):
                module.build()

    @staticmethod
    def retired_row(key, refs, marker=False):
        row = AtomicSnapshotTests.claim(key)
        row.update({"Afirmación": "Registro retirado; sustitutas " + ", ".join(refs),
                    "Sujeto": "registro " + key, "Predicado": "tiene_estado*",
                    "Objeto": "sucesión documental", "Atribución": "glosa", "Fuente": "n/a",
                    "Vigencia": "superada", "Motivo": "Ficción de retirada; no revisión científica"})
        if marker:
            row["Motivo"] += "; " + module.GENERATED_MARKER
        return row

    @staticmethod
    def succession(key, refs):
        return {"fila_retirada": key, "filas_sustitutas": "; ".join(refs),
                "motivo": "Ficción de sucesión, no evidencia histórica", "fecha": "2026-09-27T16:00:00Z"}

    def prepare_retirement(self, key="C-1996", refs=("C-032", "C-033"), marker=False):
        # Ejecutar primero el pipeline real y sólo después simular una retirada
        # ya materializada por un flujo externo; no se finge dictamen científico.
        claims_raw, _, _ = module.build()
        claims = list(csv.DictReader(io.StringIO(claims_raw.decode())))
        retired = self.retired_row(key, refs, marker)
        self.write_csv(self.paths["CLAIMS"], module.CLAIM_HEADER,
                       [retired if row["#"] == key else row for row in claims])
        self.write_csv(self.paths["SUCCESSIONS"], module.successions.HEADER, [self.succession(key, refs)])
        target = next(r for p in self.paths["TARGET_FILES"] for r in module._read(p)[1] if r["claim_id"] == key)
        value = "Corrección ficticia explícita [" + "; ".join(refs) + "]"
        correction = dict(zip(module.CORRECTION_HEADER, [
            target["csv_path"], target["fila"], target["columna"], key,
            target["contenido_sha256"], target["contenido"], module._digest(value), value,
            "autor ficticio", "expediente ficticio; no aprobación",
        ]))
        prior = [r for r in module._read(self.paths["CORRECTIONS"])[1] if r["claim_id"] != key]
        self.write_csv(self.paths["CORRECTIONS"], module.CORRECTION_HEADER, prior + [correction])
        self.update_retired_cell(target, value, refs)
        return target, retired

    def update_retired_cell(self, target, value, refs):
        table = self.root / target["csv_path"]
        header, rows = module._read(table)
        rows[int(target["fila"]) - 2][target["columna"]] = value
        self.write_csv(table, header, rows)
        header, mapping = module._read(self.paths["MANIFEST"])
        for row in mapping:
            if (row["csv_path"], row["fila"], row["columna"]) == (
                target["csv_path"], target["fila"], target["columna"],
            ):
                row.update({"contenido": value, "contenido_sha256": module._digest(value),
                            "afirmaciones": "; ".join(refs), "estado_revision": "SIN_TRAZABILIDAD",
                            "base_semantica": "fixture de revisión aún no aprobada",
                            "nota_adjudicacion": "Conservar íntegra; no promover a REVISADA"})
        self.write_csv(self.paths["MANIFEST"], header, mapping)

    def test_retired_target_is_preserved_complete_without_resurrection_or_promotion(self):
        target, retired = self.prepare_retirement()
        manifest_before = next(r for r in module._read(self.paths["MANIFEST"])[1] if r["fila"] == target["fila"])
        original = module._generated_claim
        seen = []
        def record(current, row, catalog):
            seen.append(current["claim_id"])
            self.assertNotIn(retired["#"], catalog)
            return original(current, row, catalog)
        with patch.object(module, "_generated_claim", side_effect=record):
            claims_raw, manifest_raw, ids = module.build()
        self.assertEqual(len(ids), 816)
        self.assertNotIn(retired["#"], seen)
        claims = list(csv.DictReader(io.StringIO(claims_raw.decode())))
        self.assertEqual(next(r for r in claims if r["#"] == retired["#"]), retired)
        manifest = list(csv.DictReader(io.StringIO(manifest_raw.decode())))
        self.assertEqual(next(r for r in manifest if r["fila"] == target["fila"]), manifest_before)
        self.assertEqual(len([r for r in claims if r["#"] == retired["#"]]), 1)
        self.paths["CLAIMS"].write_bytes(claims_raw)
        self.paths["MANIFEST"].write_bytes(manifest_raw)
        self.assertEqual(module.build(), (claims_raw, manifest_raw, ids))

    def test_retired_target_with_old_marker_is_still_preserved(self):
        _, retired = self.prepare_retirement(marker=True)
        claims_raw, _, _ = module.build()
        found = [r for r in csv.DictReader(io.StringIO(claims_raw.decode())) if r["#"] == retired["#"]]
        self.assertEqual(found, [retired])

    def test_retirement_without_row_or_valid_state_fails(self):
        self.prepare_retirement()
        header, rows = module._read(self.paths["CLAIMS"])
        for variant in ([], [self.claim("C-1996")]):
            self.write_csv(self.paths["CLAIMS"], header, [r for r in rows if r["#"] != "C-1996"] + variant)
            with self.assertRaisesRegex(RuntimeError, "Retirada ausente|reutilizado"):
                module.build()

    def test_retired_target_without_registered_succession_fails(self):
        self.prepare_retirement()
        self.write_csv(self.paths["SUCCESSIONS"], module.successions.HEADER, [])
        with self.assertRaisesRegex(RuntimeError, "sin inscripción"):
            module.build()

    def test_retired_target_missing_successor_fails(self):
        self.prepare_retirement()
        self.write_csv(self.spare, module.CLAIM_HEADER, [])
        with self.assertRaisesRegex(RuntimeError, "Sustitutas ausentes"):
            module.build()

    def test_retired_target_requires_exact_corrected_manifest_not_historical_fallback(self):
        target, _ = self.prepare_retirement()
        header, rows = module._read(self.paths["MANIFEST"])
        row = next(r for r in rows if r["fila"] == target["fila"])
        row.update(contenido=target["contenido"], contenido_sha256=target["contenido_sha256"])
        self.write_csv(self.paths["MANIFEST"], header, rows)
        with self.assertRaisesRegex(RuntimeError, "sin manifiesto exacto"):
            module.build()

    def test_retired_manifest_must_name_all_terminal_refs_and_no_retired(self):
        target, _ = self.prepare_retirement()
        header, rows = module._read(self.paths["MANIFEST"])
        row = next(r for r in rows if r["fila"] == target["fila"])
        for refs in ("C-032", "C-032; C-033; C-1996", "C-032;C-033", "C-032; C-033; C-033"):
            with self.subTest(refs=refs):
                row["afirmaciones"] = refs
                self.write_csv(self.paths["MANIFEST"], header, rows)
                with self.assertRaises(RuntimeError):
                    module.build()

    def test_retired_cell_must_name_all_terminal_refs_itself(self):
        target, _ = self.prepare_retirement()
        header, corrections = module._read(self.paths["CORRECTIONS"])
        correction = next(r for r in corrections if r["claim_id"] == "C-1996")
        value = "Sólo una referencia [C-032]"
        correction.update(contenido_corregido=value, contenido_corregido_sha256=module._digest(value))
        self.write_csv(self.paths["CORRECTIONS"], header, corrections)
        self.update_retired_cell(target, value, ("C-032", "C-033"))
        with self.assertRaisesRegex(RuntimeError, "faltan sustitutas terminales"):
            module.build()

    def test_retired_target_still_checks_original_correction_and_current_value(self):
        target, _ = self.prepare_retirement()
        header, corrections = module._read(self.paths["CORRECTIONS"])
        correction = next(r for r in corrections if r["claim_id"] == "C-1996")
        correction["contenido_previo"] = "Original inventado"
        self.write_csv(self.paths["CORRECTIONS"], header, corrections)
        with self.assertRaisesRegex(RuntimeError, "no enlaza el dictamen original"):
            module.build()
        correction["contenido_previo"] = target["contenido"]
        self.write_csv(self.paths["CORRECTIONS"], header, corrections)
        table = self.root / target["csv_path"]
        header, rows = module._read(table)
        rows[int(target["fila"]) - 2][target["columna"]] += " mutación"
        self.write_csv(table, header, rows)
        with self.assertRaisesRegex(RuntimeError, "cambió desde la revisión"):
            module.build()

    def test_retired_target_without_correction_is_not_exempted(self):
        self.prepare_retirement()
        header, corrections = module._read(self.paths["CORRECTIONS"])
        self.write_csv(self.paths["CORRECTIONS"], header, [r for r in corrections if r["claim_id"] != "C-1996"])
        target = next(r for r in module._read(self.paths["TARGET_FILES"][0])[1] if r["claim_id"] == "C-1996")
        self.update_retired_cell(target, target["contenido"], ("C-032", "C-033"))
        with self.assertRaisesRegex(RuntimeError, "sin corrección ligada"):
            module.build()

    def test_unregistered_collision_is_not_allowed_by_retirement_branch(self):
        self.write_csv(self.paths["CLAIMS"], module.CLAIM_HEADER, [self.claim("C-1996")])
        with self.assertRaisesRegex(RuntimeError, "colisionan"):
            module.build()

    def test_succession_chain_preserves_intermediate_and_resolves_only_for_support(self):
        self.write_csv(self.spare, module.CLAIM_HEADER, [self.claim("C-033"), self.claim("C-099")])
        target, retired = self.prepare_retirement(refs=("C-099", "C-033"))
        middle = self.retired_row("C-099", ("C-032",))
        self.write_csv(self.spare, module.CLAIM_HEADER, [self.claim("C-033"), middle])
        ledger = [self.succession("C-1996", ("C-099", "C-033")), self.succession("C-099", ("C-032",))]
        self.write_csv(self.paths["SUCCESSIONS"], module.successions.HEADER, ledger)
        value = "Sustitutas terminales [C-032; C-033]"
        header, corrections = module._read(self.paths["CORRECTIONS"])
        correction = next(r for r in corrections if r["claim_id"] == "C-1996")
        correction.update(contenido_corregido=value, contenido_corregido_sha256=module._digest(value))
        self.write_csv(self.paths["CORRECTIONS"], header, corrections)
        self.update_retired_cell(target, value, ("C-032", "C-033"))
        before = self.paths["SUCCESSIONS"].read_bytes()
        claims_raw, _, _ = module.build()
        self.assertEqual(next(r for r in csv.DictReader(io.StringIO(claims_raw.decode())) if r["#"] == "C-1996"), retired)
        self.assertEqual(self.paths["SUCCESSIONS"].read_bytes(), before)
        self.assertEqual(module._read(self.spare)[1][-1], middle)

    def test_cycles_in_retirement_chain_still_block(self):
        self.prepare_retirement()
        self.write_csv(self.spare, module.CLAIM_HEADER, [self.retired_row("C-033", ("C-1996",))])
        self.write_csv(self.paths["SUCCESSIONS"], module.successions.HEADER,
                       [self.succession("C-1996", ("C-032", "C-033")), self.succession("C-033", ("C-1996",))])
        with self.assertRaisesRegex(RuntimeError, "Ciclo"):
            module.build()

    def test_retired_row_cannot_be_a_premise_of_other_generated_claims(self):
        self.prepare_retirement()
        header, targets = module._read(self.paths["TARGET_FILES"][0])
        targets[1]["afirmaciones_previas"] = "C-1996"
        self.write_csv(self.paths["TARGET_FILES"][0], header, targets)
        with self.assertRaisesRegex(RuntimeError, "dependencia inexistente C-1996"):
            module.build()

    def test_succession_change_and_aba_during_generation_are_rejected(self):
        self.prepare_retirement()
        path = self.paths["SUCCESSIONS"]
        before = path.read_bytes()
        for restore in (False, True):
            path.write_bytes(before)
            def mutate():
                path.write_bytes(before + b"\n")
                if restore:
                    path.write_bytes(before)
            with self.subTest(restore=restore), self.assertRaisesRegex(RuntimeError, "Entradas cambiaron"):
                self.mutate_during_generation(mutate)

    def test_retired_target_does_not_skip_historical_id_sequence_validation(self):
        self.prepare_retirement()
        header, targets = module._read(self.paths["TARGET_FILES"][0])
        targets[0], targets[1] = targets[1], targets[0]
        self.write_csv(self.paths["TARGET_FILES"][0], header, targets)
        with self.assertRaisesRegex(RuntimeError, "secuencia C atómica"):
            module.build()

    def test_retired_target_outside_claims15_is_not_permitted(self):
        _, retired = self.prepare_retirement()
        header, rows = module._read(self.paths["CLAIMS"])
        self.write_csv(self.paths["CLAIMS"], header, [r for r in rows if r["#"] != retired["#"]])
        self.write_csv(self.spare, module.CLAIM_HEADER, [self.claim("C-033"), retired])
        with self.assertRaisesRegex(RuntimeError, "existe fuera"):
            module.build()

    def test_retired_cell_and_manifest_cannot_add_unknown_or_retired_support(self):
        target, _ = self.prepare_retirement()
        for extra in ("C-999", "C-1996"):
            value = f"Terminales con soporte inválido [C-032; C-033; {extra}]"
            header, corrections = module._read(self.paths["CORRECTIONS"])
            row = next(r for r in corrections if r["claim_id"] == "C-1996")
            row.update(contenido_corregido=value, contenido_corregido_sha256=module._digest(value))
            self.write_csv(self.paths["CORRECTIONS"], header, corrections)
            self.update_retired_cell(target, value, ("C-032", "C-033", extra))
            with self.subTest(extra=extra), self.assertRaisesRegex(RuntimeError, "inexistentes|apoyo científico"):
                module.build()

    def test_succession_parser_uses_frozen_bytes_even_after_aba(self):
        self.prepare_retirement()
        original = module._succession_terminals
        path = self.paths["SUCCESSIONS"]
        seen = []
        def mutate(inputs, claim_files):
            before = path.read_bytes()
            path.write_bytes(before.replace(b"C-033", b"C-999"))
            try:
                value = original(inputs, claim_files)
                seen.append(value["C-1996"])
                return value
            finally:
                path.write_bytes(before)
        with patch.object(module, "_succession_terminals", side_effect=mutate):
            with self.assertRaisesRegex(RuntimeError, "Entradas cambiaron"):
                module.build()
        self.assertEqual(seen, [("C-032", "C-033")])

    def test_succession_mutation_after_its_reread_is_rejected(self):
        self.prepare_retirement()
        original = module._snapshot_input
        counts = {}
        def mutate(path):
            value = original(path)
            counts[path] = counts.get(path, 0) + 1
            if path == self.paths["MANIFEST"] and counts[path] == 2:
                p = self.paths["SUCCESSIONS"]
                p.write_bytes(p.read_bytes() + b"\n")
            return value
        with patch.object(module, "_snapshot_input", side_effect=mutate):
            with self.assertRaisesRegex(RuntimeError, "perdieron vigencia"):
                module.build()

    def test_claim_membership_change_during_reread_is_rejected(self):
        original = module._snapshot_input
        counts = {}
        def mutate(path):
            value = original(path)
            counts[path] = counts.get(path, 0) + 1
            if path == self.paths["MANIFEST"] and counts[path] == 2:
                self.write_csv(self.root / "data/afirmaciones/nested/new.csv", module.CLAIM_HEADER, [self.claim("C-099")])
            return value
        with patch.object(module, "_snapshot_input", side_effect=mutate):
            with self.assertRaisesRegex(RuntimeError, "Membresía"):
                module.build()

    def test_duplicate_manifest_key_is_not_last_wins(self):
        self.prepare_retirement()
        header, rows = module._read(self.paths["MANIFEST"])
        rows.append(dict(rows[0], estado_revision="REVISADA"))
        self.write_csv(self.paths["MANIFEST"], header, rows)
        with self.assertRaisesRegex(RuntimeError, "duplicadas"):
            module.build()


if __name__ == "__main__":
    unittest.main()

"""Ficciones documentales: estas pruebas no revisan ni aprueban ciencia real."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import check_claim_successions as module


def claim(key, targets=()):
    row = dict.fromkeys(module.CLAIM_HEADER, "n/a")
    row.update({"#": key, "Afirmación": "Proposición ficticia", "Objeto": "objeto",
                "Atribución": "expresa", "Predicado": "posee_rasgo", "Vigencia": "vigente"})
    if targets:
        row.update({"Atribución": "glosa", "Predicado": "tiene_estado*", "Vigencia": "superada",
                    "Afirmación": "Registro retirado; sustitutas " + ", ".join(targets)})
    return row


def succession(key="C-001", targets=("C-002", "C-003"), **overrides):
    return {"fila_retirada": key, "filas_sustitutas": "; ".join(targets),
            "motivo": "Ficción de prueba; no es evidencia ni dictamen",
            "fecha": "2026-09-27T16:00:00Z", **overrides}


class ClaimSuccessionsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.claims = [claim("C-001", ("C-002", "C-003")), claim("C-002"), claim("C-003")]
        self.rows = [succession()]
        self.write()

    def write_csv(self, path, header, rows):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(module._csv_bytes(header, rows))

    def write(self):
        self.write_csv(module.CLAIMS / "01.csv", module.CLAIM_HEADER, self.claims)
        self.write_csv(module.SUCCESSIONS, module.HEADER, self.rows)

    def assert_bad(self, message=None):
        with self.assertRaisesRegex(module.SuccessionError, message or ".+"):
            module.validate(self.root)

    def test_valid_is_repeatable_read_only_and_not_approval(self):
        before = {p: p.read_bytes() for p in self.root.rglob("*.csv")}
        first = module.validate(self.root)
        self.assertEqual(first, module.validate(self.root))
        self.assertEqual(first["sucesiones"], 1)
        self.assertEqual(first["afirmaciones"], 3)
        self.assertFalse(first["aprobacion_cientifica"])
        self.assertEqual(first["historial_original"], "NO_VERIFICADO_POR_ESTE_CONTROL")
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.rglob("*.csv")})

    def test_empty_successions_valid_only_without_retired_records(self):
        self.rows = []
        self.write()
        self.assert_bad("sin inscripción")
        self.claims[0] = claim("C-001")
        self.write()
        self.assertEqual(module.validate(self.root)["sucesiones"], 0)

    def test_schema_width_encoding_quotes_and_line_endings(self):
        good = (self.root / module.SUCCESSIONS).read_bytes()
        payloads = [good.replace(b'"fecha"', b'"otra"', 1), good.replace(b'"fecha"', b'"motivo"', 1),
                    good.replace(b"\n", b"\r\n"), b"\xef\xbb\xbf" + good,
                    good.replace(b'"C-001"', b'C-001', 1), good + b"\n", good[:-1],
                    good.replace(b'"C-001",', b'"C-001","extra",', 1),
                    good.replace(b',"2026-09-27T16:00:00Z"', b'', 1),
                    good.replace(b'"C-001"', b'"\xff"', 1)]
        for payload in payloads:
            with self.subTest(payload=payload[:70]):
                (self.root / module.SUCCESSIONS).write_bytes(payload)
                self.assert_bad()

    def test_duplicate_retirement_cannot_be_last_wins(self):
        self.rows.append(succession(targets=("C-003",)))
        for rows in (self.rows, list(reversed(self.rows))):
            self.rows = rows
            self.write()
            self.assert_bad("duplicada")

    def test_missing_retired_or_target(self):
        for index, expected in ((0, "Retirada ausente"), (2, "Sustitutas ausentes")):
            original = list(self.claims)
            self.claims.pop(index)
            self.write()
            self.assert_bad(expected)
            self.claims = original

    def test_retired_id_cannot_be_reused_as_science_or_partial_record(self):
        for field, value in (("Atribución", "expresa"), ("Atribución", "sintesis(C-002)"),
                             ("Predicado", "posee_rasgo"), ("Vigencia", "vigente")):
            with self.subTest(field=field, value=value):
                old = self.claims[0][field]
                self.claims[0][field] = value
                self.write()
                self.assert_bad("reutilizado")
                self.claims[0][field] = old

    def test_other_historical_claim_is_not_implicitly_a_succession(self):
        self.claims.append(claim("C-004"))
        self.claims[-1]["Vigencia"] = "superada"
        self.write()
        self.assertEqual(module.validate(self.root)["afirmaciones"], 4)

    def test_targets_exact_grammar_no_ranges_duplicates_or_autocites(self):
        for targets in ("C-002–C-003", "C-002;C-003", "C-002, C-003", " C-002", "C-002; ",
                        "", "C-002; C-002", "C-001; C-002", "C-0002", "C-000"):
            self.rows[0]["filas_sustitutas"] = targets
            self.write()
            self.assert_bad()

    def test_targets_must_be_explicit_in_record_not_motivo_or_substring(self):
        self.claims[0]["Motivo"] = "C-002; C-003"
        for text in ("Sin destinos", "C-0020 y C-0030", "XXC-002 y XXC-003", "C-002_extra C-003_extra"):
            self.claims[0]["Afirmación"] = text
            self.write()
            self.assert_bad("no nombradas")
        self.claims[0]["Objeto"] = "Sustitución por C-002 y C-003."
        self.write()
        module.validate(self.root)

    def test_utc_calendar_and_exact_format(self):
        for date in ("2026-02-29T16:00:00Z", "2026-09-27", "2026-09-27T16:00:00+00:00",
                     "2026-09-27T16:00:00.000Z", "2026-09-27T24:00:00Z", "2026-09-27T16:00:60Z",
                     "__UTC_REAL_DE_INTEGRACION__", "2026-9-27T16:00:00Z", "0000-01-01T00:00:00Z"):
            with self.subTest(date=date):
                self.rows[0]["fecha"] = date
                self.write()
                self.assert_bad("Fecha UTC")
        self.rows[0]["fecha"] = "2024-02-29T00:00:00Z"
        self.write()
        module.validate(self.root)

    def test_missing_motivo_fails_but_claimed_history_is_not_evidence(self):
        self.rows[0]["motivo"] = " "
        self.write()
        self.assert_bad("Motivo ausente")
        self.rows[0]["motivo"] = "Original supuestamente conservado; no se verifica desde este texto"
        self.write()
        self.assertEqual(module.validate(self.root)["historial_original"], "NO_VERIFICADO_POR_ESTE_CONTROL")

    def test_chain_keeps_intermediate_history_and_requires_its_registration(self):
        self.claims[1] = claim("C-002", ("C-004",))
        self.claims.append(claim("C-004"))
        self.write()
        self.assert_bad("sin inscripción")
        self.rows.append(succession("C-002", ("C-004",)))
        self.write()
        before = (self.root / module.SUCCESSIONS).read_bytes()
        self.assertEqual(module.validate(self.root)["sucesiones"], 2)
        self.assertEqual((self.root / module.SUCCESSIONS).read_bytes(), before)

    def test_cycles_rejected_and_diamond_allowed(self):
        self.claims = [claim("C-001", ("C-002", "C-003")), claim("C-002", ("C-004",)),
                       claim("C-003", ("C-004",)), claim("C-004")]
        self.rows += [succession("C-002", ("C-004",)), succession("C-003", ("C-004",))]
        self.write()
        module.validate(self.root)
        self.claims[-1] = claim("C-004", ("C-001",))
        self.rows.append(succession("C-004", ("C-001",)))
        for rows in (self.rows, list(reversed(self.rows))):
            self.rows = rows
            self.write()
            self.assert_bad("Ciclo")

    def test_long_chain_is_iterative(self):
        self.claims = [claim(f"C-{i:03d}", (f"C-{i+1:03d}",)) for i in range(1, 1500)] + [claim("C-1500")]
        self.rows = [succession(f"C-{i:03d}", (f"C-{i+1:03d}",)) for i in range(1, 1500)]
        self.write()
        self.assertEqual(module.validate(self.root)["sucesiones"], 1499)

    def test_all_csvs_including_nested_and_unused_are_parsed(self):
        extra = module.CLAIMS / "nested/unused.CSV"
        self.write_csv(extra, module.CLAIM_HEADER, [claim("C-099")])
        self.assertEqual(module.validate(self.root)["afirmaciones"], 4)
        self.write_csv(extra, module.CLAIM_HEADER, [claim("C-002")])
        self.assert_bad("duplicado")
        self.write_csv(extra, ["bad"], [{"bad": "value"}])
        self.assert_bad("Cabecera")

    def test_malformed_unrelated_claim_identity_or_width_fails(self):
        self.claims.append(claim("bad"))
        self.write()
        self.assert_bad("ID C inválido")
        path = self.root / module.CLAIMS / "01.csv"
        path.write_bytes(module._csv_bytes(module.CLAIM_HEADER, self.claims[:-1]) + b'"C-099"\n')
        self.assert_bad("Número de campos")

    def test_missing_inputs_and_empty_catalog(self):
        path = self.root / module.SUCCESSIONS
        path.unlink()
        self.assert_bad("ausente")
        self.write()
        (self.root / module.CLAIMS / "01.csv").unlink()
        self.assert_bad("vacío")

    def test_symlink_file_and_parent_are_rejected(self):
        real = self.root / "real.csv"
        real.write_bytes(module._csv_bytes(module.CLAIM_HEADER, [claim("C-099")]))
        alias = self.root / module.CLAIMS / "alias.csv"
        alias.symlink_to(real)
        self.assert_bad("Symlink")
        alias.unlink()
        (self.root / module.CLAIMS / "linked").symlink_to(self.root, target_is_directory=True)
        self.assert_bad("Symlink")

    def test_change_any_input_after_validation_fails(self):
        extra = module.CLAIMS / "unused.csv"
        self.write_csv(extra, module.CLAIM_HEADER, [claim("C-099")])
        original = module._validate_rows
        for target in (module.SUCCESSIONS, module.CLAIMS / "01.csv", extra):
            with self.subTest(target=target):
                self.write()
                self.write_csv(extra, module.CLAIM_HEADER, [claim("C-099")])
                def mutate(inputs):
                    result = original(inputs)
                    path = self.root / target
                    path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
                    return result
                with patch.object(module, "_validate_rows", side_effect=mutate):
                    self.assert_bad("cambió")

    def test_membership_change_after_validation_fails(self):
        original = module._validate_rows
        def mutate(inputs):
            result = original(inputs)
            self.write_csv(module.CLAIMS / "late.csv", module.CLAIM_HEADER, [claim("C-099")])
            return result
        with patch.object(module, "_validate_rows", side_effect=mutate):
            self.assert_bad("membresía")

    def test_member_deletion_after_validation_fails(self):
        extra = module.CLAIMS / "unused.csv"
        self.write_csv(extra, module.CLAIM_HEADER, [claim("C-099")])
        original = module._validate_rows
        def mutate(inputs):
            result = original(inputs)
            (self.root / extra).unlink()
            return result
        with patch.object(module, "_validate_rows", side_effect=mutate):
            self.assert_bad("membresía")

    def test_membership_added_during_final_reread_fails(self):
        original = module._snapshot
        counts = {}
        def mutate(root, relative):
            result = original(root, relative)
            counts[relative] = counts.get(relative, 0) + 1
            if relative == module.CLAIMS / "01.csv" and counts[relative] == 2:
                self.write_csv(module.CLAIMS / "late.csv", module.CLAIM_HEADER, [claim("C-099")])
            return result
        with patch.object(module, "_snapshot", side_effect=mutate):
            self.assert_bad("membresía")

    def test_header_only_catalog_is_not_a_canonical_universe(self):
        self.claims, self.rows = [], []
        self.write()
        self.assert_bad("sin afirmaciones")

    def test_same_bytes_replaced_inode_is_stale(self):
        original = module._validate_rows
        def mutate(inputs):
            result = original(inputs)
            path = self.root / module.CLAIMS / "01.csv"
            replacement = self.root / "replacement"
            replacement.write_bytes(path.read_bytes())
            replacement.replace(path)
            return result
        with patch.object(module, "_validate_rows", side_effect=mutate):
            self.assert_bad("cambió")

    def test_nonregular_csv_is_not_opened(self):
        os.mkfifo(self.root / module.CLAIMS / "pipe.csv")
        self.assert_bad("no regular")

    def test_symlink_in_successions_parent_is_not_followed(self):
        directory = self.root / "data/auditoria"
        moved = self.root / "elsewhere"
        directory.rename(moved)
        directory.symlink_to(moved, target_is_directory=True)
        self.assert_bad("Symlink")

    def test_change_during_capture_fails_even_when_bytes_are_equal(self):
        original = Path.read_bytes
        target = self.root / module.SUCCESSIONS
        def mutate(path):
            raw = original(path)
            if path == target:
                path.write_bytes(raw)
            return raw
        with patch.object(Path, "read_bytes", mutate):
            self.assert_bad("durante la captura")

    def test_later_recheck_cannot_hide_change_of_already_rechecked_input(self):
        original = module._snapshot
        counts = {}
        def mutate(root, relative):
            result = original(root, relative)
            counts[relative] = counts.get(relative, 0) + 1
            if relative == module.CLAIMS / "01.csv" and counts[relative] == 2:
                target = root / module.SUCCESSIONS
                target.write_bytes(target.read_bytes() + b"\n")
            return result
        with patch.object(module, "_snapshot", side_effect=mutate):
            self.assert_bad("perdió vigencia")

    def test_cli_is_deterministic_across_hash_seeds_and_cwd(self):
        script = Path(module.__file__).resolve()
        outputs = []
        for seed in ("0", "7", "12345"):
            result = subprocess.run([sys.executable, "-B", str(script), "--root", str(self.root)],
                                    env={**os.environ, "PYTHONHASHSEED": seed}, cwd=self.root,
                                    capture_output=True, text=True, check=True)
            outputs.append(result.stdout)
        self.assertEqual(len(set(outputs)), 1)
        self.assertEqual(json.loads(outputs[0])["sucesiones"], 1)
        (self.root / module.SUCCESSIONS).unlink()
        result = subprocess.run([sys.executable, "-B", str(script), "--root", str(self.root)],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("SUCESIONES NO VÁLIDAS", result.stdout)


if __name__ == "__main__":
    unittest.main()

"""Author tests using EXPLICITLY FICTITIOUS reviews only, always in /tmp.

No actual corpus block is adjudicated. Fixture signatures are not evidence.
"""
import copy
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import reviewed_sentence_spans as spans

REPO = Path(__file__).resolve().parents[1]
PATH = "docs/secciones/fixture.md"
REGISTRY = "docs/auditorias/fixture_boundaries.json"
AS_OF = "2026-09-27T12:00:00Z"


class FictitiousCase:
    def __init__(self, root, text="Hubo pérdidas en B. floridanus. [C-001]", choice="abreviatura"):
        self.root = root
        self.paths = [PATH]
        self.write(spans.SEGMENTER, (REPO / spans.SEGMENTER).read_bytes())
        self.write(PATH, (text + "\n").encode())
        self.inventory = spans.capture_inventory(root, self.paths)
        self.registry = {"version": 1, "inventario_sha256": spans.fingerprint(self.inventory), "entradas": []}
        self.reviews = {}
        parser = spans._segmenter((root / spans.SEGMENTER).read_bytes())
        for number, block in enumerate(self.inventory["bloques"]):
            if not block["fronteras"]:
                continue
            choices = [{"id_frontera": b["id_frontera"], "alternativa": choice,
                        "motivo": "FICCIÓN para probar contrato, no dictamen real"} for b in block["fronteras"]]
            proposal = {"version": 1, "inventario_sha256": spans.fingerprint(self.inventory),
                        "bloque": copy.deepcopy(block), "autor_texto": "AUTOR FICTICIO A",
                        "autor_propuesta": "PROPONENTE FICTICIO C",
                        "fecha_version_utc": "2026-09-27T10:00:00Z", "elecciones": choices,
                        "spans_elegidos": spans._compose(block, choices, parser)}
            note = "FICCIÓN CONTEXTUAL αβ: no acredita una lectura real ni apoyo científico.\n"
            note_path = f"{spans.EVIDENCE_DIR}/nota-{number}.txt"
            self.write(note_path, note.encode())
            review = {"version": 1, "tipo": "REVISION_FRONTERAS", "propuesta_sha256": spans.fingerprint(proposal),
                      "revisor": "REVISOR FICTICIO B", "independencia": True, "lectura_contextual": True,
                      "fecha_revision_utc": "2026-09-27T11:00:00Z", "dictamen": "CONFORME_FRONTERAS",
                      "motivo": "Contrato ficticio completo; no revisión de corpus", "limite": spans.LIMIT,
                      "evidencias": [{"ruta": note_path, "sha256": spans._digest(note.encode()),
                                      "inicio": 0, "fin": len(note) - 1, "fragmento": note[:-1]}]}
            review_path = f"{spans.EVIDENCE_DIR}/revision-{number}.json"
            self.reviews[review_path] = review
            self.registry["entradas"].append({"propuesta": proposal, "revision": {"ruta": review_path, "sha256": ""}})
        self.flush()

    def write(self, path, raw):
        full = self.root / path
        full.parent.mkdir(parents=True, exist_ok=True)
        full.write_bytes(raw)

    def flush(self, rebind=False):
        for entry in self.registry["entradas"]:
            path = entry["revision"]["ruta"]
            if path not in self.reviews:
                continue
            review = self.reviews[path]
            if rebind:
                review["propuesta_sha256"] = spans.fingerprint(entry["propuesta"])
            raw = spans.canonical_bytes(review)
            self.write(path, raw)
            entry["revision"]["sha256"] = spans._digest(raw)
        self.write(REGISTRY, spans.canonical_bytes(self.registry))

    @property
    def proposal(self): return self.registry["entradas"][0]["propuesta"]
    @property
    def review(self): return self.reviews[self.registry["entradas"][0]["revision"]["ruta"]]
    def run(self, **kwargs): return spans.consume_reviews(self.root, self.paths, REGISTRY, as_of_utc=kwargs.get("as_of_utc", AS_OF))


class ReviewedSentenceSpansTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="FICTION-sentence-boundary-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def case(self, *args, **kwargs): return FictitiousCase(self.root, *args, **kwargs)

    def test_explicit_merge_and_cut_preserve_exact_unicode(self):
        for choice, expected in [("abreviatura", ["Ámbito 🧬 B. floridanus. [C-001]"]),
                                 ("corte", ["Ámbito 🧬 B.", "floridanus. [C-001]"])]:
            with self.subTest(choice=choice):
                f = self.case("  Ámbito 🧬 B. floridanus. [C-001]  ", choice)
                result = f.run(); values = next(iter(result.values()))
                self.assertEqual([x["texto"] for x in values], expected)
                self.assertEqual(f.proposal["bloque"]["base_offsets"], spans.OFFSETS)
                for s in values:
                    self.assertEqual(f.proposal["bloque"]["texto"][s["inicio"]:s["fin"]], s["texto"])
                self.assertEqual(result, f.run())

    def test_non_ambiguous_input_returns_no_approval(self):
        f = self.case("Una proposición científica sin C. Otra sin cita.")
        self.assertEqual(f.registry["entradas"], [])
        self.assertEqual(f.run(), {})
        self.assertEqual(len(f.inventory["bloques"]), 1)

    def test_no_claim_inheritance_when_cut_selected(self):
        f = self.case("Modelo B. este segundo tiene la cita. [C-001]", "corte")
        result = next(iter(f.run().values()))
        self.assertNotIn("C-001", result[0]["texto"])
        self.assertIn("C-001", result[1]["texto"])
        self.assertEqual(set(result[0]), {"inicio", "fin", "texto"})

    def test_multiple_boundaries_compose_without_omission(self):
        text = "Modelo B. este usa C. elegans. [C-001] Otro resultado. [C-002]"
        f = self.case(text, "abreviatura")
        self.assertEqual(len(f.proposal["elecciones"]), 2)
        result = next(iter(f.run().values()))
        self.assertEqual([s["texto"] for s in result], ["Modelo B. este usa C. elegans. [C-001]", "Otro resultado. [C-002]"])
        self.assertNotIn("C-002", result[0]["texto"])

    def test_terminal_abbreviation_choice_does_not_grant_science(self):
        f = self.case("Se analizaron spp. [SIN FUENTE] Otro dato. [C-001]", "corte")
        values = next(iter(f.run().values()))
        self.assertEqual([v["texto"] for v in values], ["Se analizaron spp.", "[SIN FUENTE] Otro dato. [C-001]"])

    def test_missing_registry_or_review_or_note_blocks(self):
        for missing in [REGISTRY, "review", "note"]:
            with self.subTest(missing=missing):
                f = self.case()
                path = (f.registry["entradas"][0]["revision"]["ruta"] if missing == "review" else
                        f.review["evidencias"][0]["ruta"] if missing == "note" else missing)
                (self.root / path).unlink()
                with self.assertRaises(spans.SpanReviewError): f.run()

    def test_exact_block_and_frontier_population(self):
        for mutation in ["entry_missing", "entry_duplicate", "frontier_missing", "frontier_duplicate", "candidate_missing", "foreign_block"]:
            with self.subTest(mutation=mutation):
                f = self.case()
                if mutation == "entry_missing": f.registry["entradas"] = []
                elif mutation == "entry_duplicate": f.registry["entradas"] *= 2
                elif mutation == "frontier_missing": f.proposal["elecciones"] = []
                elif mutation == "frontier_duplicate": f.proposal["elecciones"] *= 2
                elif mutation == "candidate_missing": f.proposal["bloque"]["fronteras"] = []
                else: f.proposal["bloque"]["id_bloque"] = "B-ajeno"
                f.flush(rebind=True)
                with self.assertRaises(spans.SpanReviewError): f.run()

    def test_two_blocks_require_two_distinct_reviews(self):
        f = self.case("Modelo B. este no tiene C.\n\nOtro C. este tampoco tiene C.")
        self.assertEqual(len(f.run()), 2)
        f.registry["entradas"].pop(); f.flush()
        with self.assertRaises(spans.SpanReviewError): f.run()

    def test_closed_schema_at_all_levels(self):
        for level in ["registry", "entry", "proposal", "block", "choice", "review", "evidence", "reference"]:
            with self.subTest(level=level):
                f = self.case()
                obj = {"registry": f.registry, "entry": f.registry["entradas"][0], "proposal": f.proposal,
                       "block": f.proposal["bloque"], "choice": f.proposal["elecciones"][0],
                       "review": f.review, "evidence": f.review["evidencias"][0],
                       "reference": f.registry["entradas"][0]["revision"]}[level]
                obj["autoaprobacion"] = True; f.flush(rebind=True)
                with self.assertRaises(spans.SpanReviewError): f.run()

    def test_duplicate_json_keys_and_nonfinite_constants_block(self):
        for raw in [b'{"version":1,"version":1}', b'{"version":NaN}', b'{"version":Infinity}']:
            f = self.case(); f.write(REGISTRY, raw)
            with self.assertRaises(spans.SpanReviewError): f.run()

    def test_revision_binds_whole_proposal(self):
        f = self.case(); f.proposal["elecciones"][0]["motivo"] += " editado"; f.flush()
        with self.assertRaisesRegex(spans.SpanReviewError, "no liga"): f.run()

    def test_exact_alternative_and_selected_span(self):
        for mutation in ["unknown_choice", "negative_offset", "byte_offset", "bool_offset", "span_omit", "overlap", "literal", "extra_span"]:
            with self.subTest(mutation=mutation):
                f = self.case("Ámbito 🧬 B. floridanus. [C-001]")
                item = f.proposal["spans_elegidos"][0]
                if mutation == "unknown_choice": f.proposal["elecciones"][0]["alternativa"] = "aprobar_por_regex"
                elif mutation == "negative_offset": item["inicio"] = -1
                elif mutation == "byte_offset": item["fin"] = len(item["texto"].encode())
                elif mutation == "bool_offset": item["inicio"] = False
                elif mutation == "span_omit": f.proposal["spans_elegidos"] = []
                elif mutation in {"overlap", "extra_span"}: f.proposal["spans_elegidos"].append(copy.deepcopy(item))
                else: item["texto"] += " inventado"
                f.flush(rebind=True)
                with self.assertRaises(spans.SpanReviewError): f.run()

    def test_context_text_position_order_and_code_are_bound(self):
        for mutation in ["text", "neighbor", "move", "code", "order"]:
            with self.subTest(mutation=mutation):
                f = self.case()
                if mutation == "text": f.write(PATH, b"Modelo B. otro resultado.\n")
                elif mutation == "neighbor": f.write(PATH, (self.root / PATH).read_bytes() + b"\nNuevo vecino.\n")
                elif mutation == "move": f.write(PATH, b"\n" + (self.root / PATH).read_bytes())
                elif mutation == "code": f.write(spans.SEGMENTER, (self.root / spans.SEGMENTER).read_bytes() + b"\n# Cambio observado\n")
                else:
                    f.write("docs/secciones/otro.md", b"Otro bloque.\n")
                    f.paths.insert(0, "docs/secciones/otro.md")
                with self.assertRaises(spans.SpanReviewError): f.run()

    def test_author_identity_independence_and_date_order(self):
        cases = [("revisor", " autor ficticio a "), ("revisor", " proponente ficticio c "),
                 ("revisor", "ＲＥＶＩＳＯＲ ＦＩＣＴＩＣＩＯ Ｂ"), ("independencia", False), ("independencia", 1),
                 ("lectura_contextual", False), ("dictamen", "NO_CONFORME"), ("limite", "CIENCIA_APROBADA"),
                 ("fecha_revision_utc", "2026-09-27T09:59:59Z"), ("fecha_revision_utc", "2026-09-27T12:00:01Z"),
                 ("fecha_revision_utc", "2026-02-30T11:00:00Z"), ("fecha_revision_utc", "2026-09-27"),
                 ("fecha_revision_utc", "2026-09-27T11:00:00+00:00"), ("motivo", " ")]
        for field, value in cases:
            with self.subTest(field=field, value=value):
                f = self.case(); f.review[field] = value; f.flush()
                if value == "ＲＥＶＩＳＯＲ ＦＩＣＴＩＣＩＯ Ｂ":
                    f.proposal["autor_propuesta"] = "revisor ficticio b"; f.flush(rebind=True)
                with self.assertRaises(spans.SpanReviewError): f.run()
        f = self.case(); f.proposal["fecha_version_utc"] = "2026-09-27T11:30:00Z"; f.flush(rebind=True)
        with self.assertRaises(spans.SpanReviewError): f.run()

    def test_exact_evidence_hash_quote_and_coordinates(self):
        for mutation in ["empty", "duplicate", "hash", "quote", "offset", "bool", "blank", "file"]:
            with self.subTest(mutation=mutation):
                f = self.case(); note = f.review["evidencias"][0]
                if mutation == "empty": f.review["evidencias"] = []
                elif mutation == "duplicate": f.review["evidencias"] *= 2
                elif mutation == "hash": note["sha256"] = "0" * 64
                elif mutation == "quote": note["fragmento"] = "No existe"
                elif mutation == "offset": note["fin"] += 1
                elif mutation == "bool": note["inicio"] = False
                elif mutation == "blank": note.update(inicio=7, fin=8, fragmento=" ")
                else: f.write(note["ruta"], b"Nota alterada\n")
                f.flush()
                with self.assertRaises(spans.SpanReviewError): f.run()

    def test_external_noncanonical_and_circular_evidence(self):
        for path in ["../escape.txt", "/tmp/escape.txt", "docs//x.txt", "docs/../x.txt",
                     "manifest.json", REGISTRY, PATH, spans.SEGMENTER,
                     spans.EVIDENCE_DIR + "/revision-0.json"]:
            with self.subTest(path=path):
                f = self.case(); f.review["evidencias"][0]["ruta"] = path; f.flush()
                with self.assertRaises(spans.SpanReviewError): f.run()

    def test_symlinks_and_hardlink_aliases_are_rejected(self):
        f = self.case(); path = self.root / f.review["evidencias"][0]["ruta"]
        original = path.read_bytes(); real = self.root / "actual-note.txt"; real.write_bytes(original)
        path.unlink(); path.symlink_to(real)
        with self.assertRaises(spans.SpanReviewError): f.run()
        path.unlink(); path.hardlink_to(self.root / PATH)
        f.review["evidencias"][0]["sha256"] = spans._digest((self.root / PATH).read_bytes()); f.flush()
        with self.assertRaisesRegex(spans.SpanReviewError, "Alias"): f.run()

    def test_final_recheck_detects_bytes_replacement_and_ABA(self):
        for kind in ["edit", "replace", "ABA"]:
            with self.subTest(kind=kind):
                f = self.case(); original_verify = spans._Inputs.verify
                def mutate(inputs):
                    path = self.root / PATH; raw = path.read_bytes()
                    if kind == "replace":
                        new = self.root / "replacement.tmp"; new.write_bytes(raw); new.replace(path)
                    else:
                        path.write_bytes(raw + b"changed")
                        if kind == "ABA": path.write_bytes(raw)
                    original_verify(inputs)
                with patch.object(spans._Inputs, "verify", mutate):
                    with self.assertRaises(spans.SpanReviewError): f.run()

    def test_scope_duplicates_empty_and_unclosed_citation_block(self):
        f = self.case()
        for scope in [[], [PATH, PATH], ["../escape.md"]]:
            with self.subTest(scope=scope):
                with self.assertRaises(spans.SpanReviewError): spans.capture_inventory(self.root, scope)
        f.write(PATH, b"Dato [C-001 sin cierre.\n")
        with self.assertRaisesRegex(spans.SpanReviewError, "mal formado"):
            spans.capture_inventory(self.root, [PATH])

    def test_non_ambiguous_cuts_cannot_be_removed(self):
        text = "Antes. [C-002] Modelo B. este dato. [C-001] Después. [C-003]"
        f = self.case(text)
        f.proposal["spans_elegidos"] = [{"inicio": 0, "fin": len(text), "texto": text}]
        f.flush(rebind=True)
        with self.assertRaisesRegex(spans.SpanReviewError, "Spans elegidos"):
            f.run()

    def test_block_order_review_reuse_and_frontier_order_are_exact(self):
        for variant in ["block_order", "review_reuse", "frontier_order"]:
            with self.subTest(variant=variant):
                f = self.case("Modelo B. este usa C. elegans.\n\nOtro D. dato.")
                if variant == "block_order": f.registry["entradas"].reverse()
                elif variant == "review_reuse":
                    f.registry["entradas"][1]["revision"] = copy.deepcopy(f.registry["entradas"][0]["revision"])
                else: f.proposal["elecciones"].reverse()
                f.flush(rebind=True)
                with self.assertRaises(spans.SpanReviewError): f.run()

    def test_version_types_are_not_boolean_or_float(self):
        for value in [True, 1.0, "1", 2]:
            for layer in ["registry", "proposal", "review"]:
                with self.subTest(value=value, layer=layer):
                    f = self.case()
                    {"registry": f.registry, "proposal": f.proposal, "review": f.review}[layer]["version"] = value
                    f.flush(rebind=True)
                    with self.assertRaises(spans.SpanReviewError): f.run()

    def test_impossible_or_false_diagnostic_blocks_instead_of_dropping_it(self):
        text = "Modelo B. este dato."
        parser = spans._segmenter((REPO / spans.SEGMENTER).read_bytes())
        original = parser.sentence_boundary_diagnostics(text)[0]
        for kind in ["false_literal", "omission", "overlap", "bool", "unknown_reason", "extra"]:
            with self.subTest(kind=kind):
                d = copy.deepcopy(original)
                if kind == "false_literal": d["literal"] = "Texto inexistente"
                elif kind == "omission": d["lectura_corte"][1] = (14, len(text))
                elif kind == "overlap": d["lectura_corte"][1] = (0, len(text))
                elif kind == "bool": d["offset_punto"] = True
                elif kind == "unknown_reason": d["razon"] = "APROBACION_LEXICAL"
                else: d["alternativa_secreta"] = []
                with self.assertRaises(spans.SpanReviewError): spans._boundary(text, d, parser.TERMINAL_CLOSERS)

    def test_diagnostic_cannot_point_at_a_different_cut(self):
        text = "Modelo B. este D. dato."
        parser = spans._segmenter((REPO / spans.SEGMENTER).read_bytes())
        d = copy.deepcopy(parser.sentence_boundary_diagnostics(text)[0])
        d["lectura_corte"] = [(0, 17), (18, len(text))]
        d["lectura_abreviatura"] = [(0, len(text))]
        d["literal"] = text[7:]
        with self.assertRaisesRegex(spans.SpanReviewError, "no corresponde"):
            spans._boundary(text, d, parser.TERMINAL_CLOSERS)

    def test_final_recheck_also_covers_review_notes_and_code(self):
        for role in ["review", "note", "code"]:
            with self.subTest(role=role):
                f = self.case(); original_verify = spans._Inputs.verify
                relative = (f.registry["entradas"][0]["revision"]["ruta"] if role == "review" else
                            f.review["evidencias"][0]["ruta"] if role == "note" else spans.SEGMENTER)
                def mutate(inputs):
                    path = self.root / relative
                    path.write_bytes(path.read_bytes() + b"\n")
                    original_verify(inputs)
                with patch.object(spans._Inputs, "verify", mutate):
                    with self.assertRaises(spans.SpanReviewError): f.run()

    def test_late_note_read_cannot_hide_prior_input_changes(self):
        for role in ["prose", "code", "registry", "review"]:
            for mutation in ["edit", "ABA", "identical_replacement"]:
                with self.subTest(role=role, mutation=mutation):
                    f = self.case()
                    note_path = self.root / f.review["evidencias"][0]["ruta"]
                    relative = {"prose": PATH, "code": spans.SEGMENTER,
                                "registry": REGISTRY,
                                "review": f.registry["entradas"][0]["revision"]["ruta"]}[role]
                    original_read = Path.read_bytes
                    observed = {"note_reads": 0, "mutated": False}
                    def during_last_read(path):
                        raw = original_read(path)
                        if path == note_path:
                            observed["note_reads"] += 1
                            if observed["note_reads"] == 2:
                                target = self.root / relative
                                before = original_read(target)
                                if mutation == "identical_replacement":
                                    replacement = self.root / "replacement.tmp"
                                    replacement.write_bytes(before); replacement.replace(target)
                                else:
                                    target.write_bytes(before + b"\nFICTION late mutation\n")
                                    if mutation == "ABA": target.write_bytes(before)
                                observed["mutated"] = True
                        return raw
                    with patch.object(Path, "read_bytes", during_last_read):
                        with self.assertRaisesRegex(spans.SpanReviewError, "durante relecturas"):
                            f.run()
                    self.assertTrue(observed["mutated"])
                    self.assertEqual(observed["note_reads"], 2)

    def test_explicit_absence_markers_are_not_nominal_identities_or_reasons(self):
        for field in ["autor_texto", "autor_propuesta", "revisor", "motivo_revision", "motivo_eleccion"]:
            for marker in ["PENDIENTE", " n/a ", "Desconocido", "ＰＥＮＤＩＥＮＴＥ"]:
                with self.subTest(field=field, marker=marker):
                    f = self.case()
                    if field in {"autor_texto", "autor_propuesta"}: f.proposal[field] = marker
                    elif field == "motivo_eleccion": f.proposal["elecciones"][0]["motivo"] = marker
                    elif field == "motivo_revision": f.review["motivo"] = marker
                    else: f.review[field] = marker
                    f.flush(rebind=True)
                    with self.assertRaisesRegex(spans.SpanReviewError, "marcador explícito"):
                        f.run()

    def test_marker_rejection_is_not_semantic_authentication(self):
        f = self.case()
        f.review["motivo"] = "Revisión ficticia pendiente de integración, con fronteras ya adjudicadas."
        f.flush()
        self.assertEqual(len(f.run()), 1)

    def test_postposed_nominal_citation_cannot_be_detached_by_reviewed_cut(self):
        for citation in ["[C-001]", "[S10 p. 3]", "[BN-114]", "[C-001] [S10 p. 3] [BN-114]",
                         "[C-001][S10 p. 3]", "[C-001](https://example.org/a_(b))",
                         '[C-001](https://example.org/a "título") [S10 p. 3]']:
            for closer in ["", "»", "**"]:
                with self.subTest(citation=citation, closer=closer):
                    text = f"Se analizaron spp.{closer} {citation} Otro resultado. [C-002]"
                    f = self.case(text, "abreviatura")
                    self.assertEqual(len(f.run()), 1)
                    boundary = f.proposal["bloque"]["fronteras"][0]
                    cut = boundary["alternativas"]["corte"][0]["fin"]
                    next_statement = text.index("Otro resultado.")
                    # The invalid expected proposal is explicit, not generated
                    # through the production composer under test.
                    starts_ends = [(0,cut),(cut+1,next_statement-1),(next_statement,len(text))]
                    f.proposal["elecciones"][0]["alternativa"] = "corte"
                    f.proposal["spans_elegidos"] = [{"inicio":a,"fin":b,"texto":text[a:b]} for a,b in starts_ends]
                    f.flush(rebind=True)
                    before = copy.deepcopy(f.proposal)
                    with self.assertRaisesRegex(spans.SpanReviewError, "Cita pospuesta separada"):
                        f.run()
                    self.assertEqual(f.proposal, before)

    def test_leading_citations_are_not_blindly_joined_to_prior_or_following_spans(self):
        for text in ["[C-001]. Modelo B. este dato. [C-002]",
                     "[S10 p. 3] [BN-114]. Modelo B. este dato. [C-002]",
                     "[C-001] Modelo B. este dato. [C-002]"]:
            with self.subTest(text=text):
                f = self.case(text, "corte")
                actual = next(iter(f.run().values()))
                self.assertEqual(actual, f.proposal["spans_elegidos"])
                self.assertIn("C-002", actual[-1]["texto"])
                self.assertNotIn("C-002", actual[0]["texto"])

    def test_postposed_chain_anchor_is_not_replaced_by_last_citation(self):
        text = 'Resultado.» [C-001](https://example.org/a_(b)) [S10 p. 3] [BN-114]'
        parser = spans._segmenter((REPO / spans.SEGMENTER).read_bytes())
        groups = [(m.start(),parser.citation_end(text,m.start())) for m in parser.CITATION_START.finditer(text)]
        by_end = {end:start for start,end in groups}
        expected = text.index('.')
        for start,_ in groups:
            self.assertEqual(spans._postposed_anchor(text,start,by_end,parser),expected)


if __name__ == "__main__": unittest.main()

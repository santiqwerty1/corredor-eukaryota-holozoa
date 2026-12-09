"""Own adversaries; all proposals/reviews are FICTION in /tmp, never corpus approval."""
import copy
import hashlib
import itertools
import json
import os
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
from scripts import reviewed_sentence_spans as mod

SOURCE = "docs/secciones/ficcion-propia.md"
REGISTRY = "docs/auditorias/ledger-ficticio.json"
NOTE = "docs/auditorias/evidencias_fronteras/nota-propia.txt"
REVIEW = "docs/auditorias/evidencias_fronteras/revision-propia.json"
TEXT = "Ámbito B. floridanus. [C-001] Otro resultado. [C-002]"
HORIZON = "2026-09-27T19:00:00Z"
CODE_SHA = "66db11c8fcb359ca5e162ebec2d31a9b99d750e735677f7f00ac29282854f574"


def sha(raw): return hashlib.sha256(raw).hexdigest()
def json_bytes(value): return (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode()
def fingerprint(value): return sha(json_bytes(value))
def utc(): return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def own_spans(text, cuts):
    """Independent cut builder over specified offsets; does not call _compose."""
    spans = []; start = 0
    for point in sorted(set(cuts)) + [len(text)]:
        finish = point
        while finish > start and text[finish - 1].isspace(): finish -= 1
        spans.append({"inicio": start, "fin": finish, "texto": text[start:finish]})
        start = point
        while start < len(text) and text[start].isspace(): start += 1
    return spans


class Case:
    def __init__(self, code, text=TEXT, alternatives=None):
        self.root = Path(tempfile.mkdtemp(prefix="FICCION-fronteras-independiente-v2-"))
        self.paths = [SOURCE]; self.registry_path = REGISTRY; self.horizon = HORIZON
        self.put(mod.SEGMENTER, code); self.put(SOURCE, (text + "\n").encode())
        self.inventory = mod.capture_inventory(self.root, self.paths)
        self.registry = {"version": 1, "inventario_sha256": fingerprint(self.inventory), "entradas": []}
        self.reviews = {}; self.notes = {}
        for number, block in enumerate(self.inventory["bloques"]):
            if not block["fronteras"]: continue
            choices = alternatives or ["abreviatura"] * len(block["fronteras"])
            chosen = []
            for boundary, alt in zip(block["fronteras"], choices):
                chosen.append({"id_frontera": boundary["id_frontera"], "alternativa": alt,
                               "motivo": "FICCIÓN: decisión explícita para ensayo de fronteras, no lectura real."})
            normalized = block["texto"]
            cuts = [normalized.index("Otro resultado.")] if "Otro resultado." in normalized else []
            cuts += [b["offset_punto"] + 1 for b, alt in zip(block["fronteras"], choices) if alt == "corte"]
            proposal = {"version": 1, "inventario_sha256": fingerprint(self.inventory), "bloque": copy.deepcopy(block),
                        "autor_texto": "AUTOR FICTICIO PROPIO", "autor_propuesta": "PROPONENTE FICTICIO PROPIO",
                        "fecha_version_utc": "2026-09-27T10:00:00Z", "elecciones": chosen,
                        "spans_elegidos": own_spans(normalized, cuts)}
            note_path = NOTE if number == 0 else NOTE.replace(".txt", f"-{number}.txt")
            review_path = REVIEW if number == 0 else REVIEW.replace(".json", f"-{number}.json")
            note = "FICCIÓN 🧬. Pasaje contextual de ensayo, no prueba de lectura científica.\n"
            self.put(note_path, note.encode()); self.notes[note_path] = note
            review = {"version": 1, "tipo": "REVISION_FRONTERAS", "propuesta_sha256": fingerprint(proposal),
                      "revisor": "REVISOR FICTICIO PROPIO", "independencia": True, "lectura_contextual": True,
                      "fecha_revision_utc": "2026-09-27T11:00:00Z", "dictamen": "CONFORME_FRONTERAS",
                      "motivo": "FICCIÓN independiente de la factoría autoral; no adjudicación del corpus.",
                      "evidencias": [{"ruta": note_path, "sha256": sha(note.encode()), "inicio": 0,
                                      "fin": len(note) - 1, "fragmento": note[:-1]}], "limite": mod.LIMIT}
            self.reviews[review_path] = review
            self.registry["entradas"].append({"propuesta": proposal, "revision": {"ruta": review_path, "sha256": ""}})
        self.flush()

    def put(self, path, raw):
        target = self.root / path; target.parent.mkdir(parents=True, exist_ok=True); target.write_bytes(raw)
    @property
    def proposal(self): return self.registry["entradas"][0]["propuesta"]
    @property
    def review(self): return self.reviews[self.registry["entradas"][0]["revision"]["ruta"]]
    def flush(self, bind=True):
        for entry in self.registry["entradas"]:
            path = entry["revision"]["ruta"]
            if path not in self.reviews: continue
            review = self.reviews[path]
            if bind: review["propuesta_sha256"] = fingerprint(entry["propuesta"])
            raw = json_bytes(review); self.put(path, raw); entry["revision"]["sha256"] = sha(raw)
        self.put(REGISTRY, json_bytes(self.registry))
    def run(self): return mod.consume_reviews(self.root, self.paths, self.registry_path, as_of_utc=self.horizon)


def main():
    start = utc(); code_path = ROOT / "scripts/reviewed_sentence_spans.py"
    code = code_path.read_bytes(); segmenter = (ROOT / mod.SEGMENTER).read_bytes()
    assert sha(code) == CODE_SHA
    captured = {p: (ROOT / p).read_bytes() for p in (
        "scripts/reviewed_sentence_spans.py", mod.SEGMENTER, "tests/test_reviewed_sentence_spans.py",
        "docs/auditorias/CONTRATO_AUTOR_CONSUMIDOR_FRONTERAS_V2_2026-09-27.md")}
    results = []

    def record(name, fixture, accept, expected=None, runner=None, observed=None):
        try:
            output = (runner or fixture.run)()
            received = True; error = None; exception = None
        except Exception as exc:
            output = None; received = False; error = str(exc); exception = type(exc).__name__
        ok = received == accept and (received or exception == "SpanReviewError")
        if accept and expected is not None: ok = ok and output == expected
        if observed is not None: ok = ok and observed.get("mutated", False)
        results.append({"caso": name, "debe_aceptar": accept, "aceptado": received, "pass": ok,
                        "error": error, "excepcion": exception, "salida": output,
                        "observado": observed, "fixture_temporal": str(fixture.root)})

    for choice in ["abreviatura", "corte"]:
        f = Case(segmenter, alternatives=[choice])
        expected = {f.proposal["bloque"]["id_bloque"]: copy.deepcopy(f.proposal["spans_elegidos"])}
        record("positivo_unicode_" + choice, f, True, expected)
    for choices in itertools.product(["abreviatura", "corte"], repeat=2):
        f = Case(segmenter, "Modelo B. este usa C. elegans. [C-001] Otro resultado. [C-002]", list(choices))
        expected = {f.proposal["bloque"]["id_bloque"]: copy.deepcopy(f.proposal["spans_elegidos"])}
        record("composicion_dos_" + "_".join(choices), f, True, expected)
    f = Case(segmenter, "Texto sin ambigüedad ni cita científica.")
    record("sin_diagnostico_no_aprueba", f, True, {})
    f = Case(segmenter); ev = f.review["evidencias"][0]; note = f.notes[NOTE]
    ev.update(inicio=note.index("Pasaje"), fin=note.index("científica") + len("científica"), fragmento=note[note.index("Pasaje"):note.index("científica") + len("científica")]); f.flush()
    record("pasaje_unicode_offset_no_bytes", f, True)

    mutations = [
        ("falta_bloque", lambda f: f.registry.update(entradas=[])),
        ("bloque_repetido", lambda f: f.registry["entradas"].append(copy.deepcopy(f.registry["entradas"][0]))),
        ("propuesta_extra", lambda f: f.proposal.update(aprobacion_ciencia=True)),
        ("bloque_extra", lambda f: f.proposal["bloque"].update(aprobacion=True)),
        ("candidato_omitido", lambda f: f.proposal["bloque"].update(fronteras=[])),
        ("eleccion_omitida", lambda f: f.proposal.update(elecciones=[])),
        ("eleccion_repetida", lambda f: f.proposal["elecciones"].append(copy.deepcopy(f.proposal["elecciones"][0]))),
        ("alternativa_inventada", lambda f: f.proposal["elecciones"][0].update(alternativa="inferida")),
        ("sin_spans", lambda f: f.proposal.update(spans_elegidos=[])),
        ("span_bool", lambda f: f.proposal["spans_elegidos"][0].update(inicio=False)),
        ("span_literales_falsos", lambda f: f.proposal["spans_elegidos"][0].update(texto="Otro texto")),
        ("span_solapado", lambda f: f.proposal["spans_elegidos"][1].update(inicio=0)),
        ("corte_cierto_eliminado", lambda f: f.proposal.update(spans_elegidos=own_spans(TEXT, []))),
        ("review_dictamen_negativo", lambda f: f.review.update(dictamen="NO_CONFORME")),
        ("review_limite_ciencia", lambda f: f.review.update(limite="CIENCIA")),
        ("review_independencia_numerica", lambda f: f.review.update(independencia=1)),
        ("review_lectura_falsa", lambda f: f.review.update(lectura_contextual=False)),
        ("revisor_igual_texto_NFKC", lambda f: f.review.update(revisor=" ＡＵＴＯＲ  ＦＩＣＴＩＣＩＯ  ＰＲＯＰＩＯ ")),
        ("revisor_igual_proponente", lambda f: f.review.update(revisor=" proponente  ficticio propio ")),
        ("revision_antes_version", lambda f: f.review.update(fecha_revision_utc="2026-09-27T09:59:59Z")),
        ("revision_futura", lambda f: f.review.update(fecha_revision_utc="2026-09-27T19:00:01Z")),
        ("dia_imposible", lambda f: f.review.update(fecha_revision_utc="2026-02-30T11:00:00Z")),
        ("version_fecha_sinUTC", lambda f: f.proposal.update(fecha_version_utc="2026-09-27T10:00:00+00:00")),
        ("evidencia_ausente", lambda f: f.review.update(evidencias=[])),
        ("pasaje_repetido", lambda f: f.review["evidencias"].append(copy.deepcopy(f.review["evidencias"][0]))),
        ("pasaje_fuera_rango", lambda f: f.review["evidencias"][0].update(fin=1000)),
        ("pasaje_offset_bool", lambda f: f.review["evidencias"][0].update(inicio=False)),
        ("pasaje_literal_falso", lambda f: f.review["evidencias"][0].update(fragmento="No está")),
        ("evidencia_huella_falsa", lambda f: f.review["evidencias"][0].update(sha256="0" * 64)),
        ("registro_version_bool", lambda f: f.registry.update(version=True)),
        ("propuesta_version_float", lambda f: f.proposal.update(version=1.0)),
        ("revision_version_string", lambda f: f.review.update(version="1")),
    ]
    for name, mutation in mutations:
        f = Case(segmenter); mutation(f); f.flush(); record(name, f, False)
    for field in ["autor_texto", "autor_propuesta", "revisor", "motivo_revision", "motivo_eleccion"]:
        for marker in [" PENDIENTE ", " ｎ／ａ ", "DESCONOCIDO"]:
            f = Case(segmenter)
            if field in {"autor_texto", "autor_propuesta"}: f.proposal[field] = marker
            elif field == "motivo_revision": f.review["motivo"] = marker
            elif field == "motivo_eleccion": f.proposal["elecciones"][0]["motivo"] = marker
            else: f.review[field] = marker
            f.flush(); record(field + ":" + marker, f, False)
    for path in ["../externa.txt", "/tmp/externa.txt", "docs//nota.txt", "docs/./nota.txt", "docs/auditorias/evidencias_fronteras/../nota.txt", "manifest.json", REGISTRY, SOURCE, mod.SEGMENTER, REVIEW]:
        f = Case(segmenter); f.review["evidencias"][0]["ruta"] = path; f.flush(); record("ruta:" + path, f, False)
    for role in ["prosa", "code", "note", "review"]:
        f = Case(segmenter); path = {"prosa": SOURCE, "code": mod.SEGMENTER, "note": NOTE, "review": REVIEW}[role]
        f.put(path, (f.root / path).read_bytes() + (b"\n# CAMBIO\n" if role == "code" else b"\nCAMBIO\n"))
        record("obsoleto:" + role, f, False)
    for role in ["prosa", "note", "review"]:
        f = Case(segmenter); path = f.root / {"prosa": SOURCE, "note": NOTE, "review": REVIEW}[role]
        target = f.root / "alternativo.tmp"; target.write_bytes(path.read_bytes()); path.unlink(); path.symlink_to(target)
        record("symlink:" + role, f, False)
    f = Case(segmenter); note = f.root / NOTE; note.unlink(); note.hardlink_to(f.root / SOURCE)
    f.review["evidencias"][0].update(sha256=sha((f.root / SOURCE).read_bytes()),inicio=0,fin=len(TEXT),fragmento=TEXT); f.flush()
    record("hardlink_entre_roles", f, False)
    for raw in [b'{"version":1,"version":1}', b'{"version":NaN}', b'{"version":Infinity}', b'\xff']:
        f = Case(segmenter); f.put(REGISTRY, raw); record("json_malformado:" + repr(raw), f, False)
    f = Case(segmenter); f.proposal["autor_texto"] += " cambiado"; f.flush(bind=False)
    record("revision_no_religada", f, False)
    f = Case(segmenter); f.put(SOURCE, (TEXT + "\n\nNuevo contexto sin cambiar línea.\n").encode())
    record("contexto_vecino_con_misma_linea", f, False)
    f = Case(segmenter); f.put(SOURCE, ("\n" + TEXT + "\n").encode())
    record("posicion_con_mismo_texto", f, False)
    f = Case(segmenter); f.put("docs/secciones/otro.md", b"Otro bloque.\n"); f.paths.insert(0, "docs/secciones/otro.md")
    record("nuevo_ambito_orden", f, False)
    for mutation in ["orden", "falta", "review_reutilizada"]:
        f = Case(segmenter, TEXT + "\n\nModelo C. elegans.")
        if mutation == "orden": f.registry["entradas"].reverse()
        elif mutation == "falta": f.registry["entradas"].pop()
        else: f.registry["entradas"][1]["revision"] = copy.deepcopy(f.registry["entradas"][0]["revision"])
        f.flush(); record("dos_bloques:" + mutation, f, False)

    for role in [SOURCE, mod.SEGMENTER, REGISTRY, REVIEW]:
        for mutation in ["edit", "ABA", "replace"]:
            f = Case(segmenter); original = Path.read_bytes
            observed = {"note_reads": 0, "mutated": False}
            def hook(path):
                raw = original(path)
                if path == f.root / NOTE:
                    observed["note_reads"] += 1
                    if observed["note_reads"] == 2:
                        target = f.root / role; before = original(target)
                        if mutation == "replace":
                            replacement = f.root / "sustituto.tmp"; replacement.write_bytes(before); replacement.replace(target)
                        else:
                            target.write_bytes(before + b"\nMUTACION\n")
                            if mutation == "ABA": target.write_bytes(before)
                        observed["mutated"] = True
                return raw
            with patch.object(Path, "read_bytes", hook):
                record("carrera_relectura:" + role + ":" + mutation, f, False, observed=observed)

    # Additional independently discovered edge: a postponed nominal citation
    # cannot become a separate unit merely by selecting an abbreviation cut.
    for label, text in [
        ("C", "Se analizaron spp. [C-001] Otro resultado. [C-002]"),
        ("S", "Se analizaron spp. [S10 p. 3] Otro resultado. [C-002]"),
        ("BN", "Se analizaron spp. [BN-114] Otro resultado. [C-002]"),
    ]:
        f = Case(segmenter, text, ["corte"])
        record("cita_pospuesta_separada:" + label, f, False)

    same = {p: (ROOT / p).read_bytes() == raw for p, raw in captured.items()}
    report = {"tipo": "REVISION_INDEPENDIENTE_AMPLIADA_FRONTERAS_V2_FICCIONES",
              "revisor": "/root/verificacion_fuentes_nuevas", "fecha_inicio_utc": start, "fecha_fin_utc": utc(),
              "codigo_sha256": sha(code), "segmentador_sha256": sha(segmenter),
              "entradas_sha256": {p: sha(v) for p, v in captured.items()}, "entradas_intactas": same,
              "fixture_sha256": sha(Path(__file__).read_bytes()), "total": len(results),
              "fallos": [r for r in results if not r["pass"]], "resultados": results,
              "limites": "Expedientes ficticios; no es revisión de fronteras vivas, densidad o ciencia. No altera código ni corpus."}
    output = Path(sys.argv[1]); assert str(output.resolve()).startswith("/tmp/")
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"total": len(results), "fallos": [{k: r[k] for k in ("caso", "aceptado", "error")} for r in report["fallos"]], "entradas_intactas": same, "salida": str(output)}, ensure_ascii=False))
    return bool(report["fallos"])


if __name__ == "__main__": raise SystemExit(main())

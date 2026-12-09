"""Strict nominal boundary adjudications, NOT density or scientific approval.

Contract: docs/auditorias/CONTRATO_AUTOR_CONSUMIDOR_FRONTERAS_V3_2026-09-27.md.
No CLI, corpus edits, lexical approvals, inherited claims or automatic dates.
The caller supplies the full ordered scope; its completeness is a separate gate.
"""
from __future__ import annotations

import hashlib
import json
import re
import stat
import sys
import types
import unicodedata
import uuid
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

SEGMENTER = "scripts/build_content_trace.py"
EVIDENCE_DIR = "docs/auditorias/evidencias_fronteras"
OFFSETS = "UNICODE_BLOQUE_NORMALIZADO"
LIMIT = "SOLO_FRONTERAS_NO_DENSIDAD_NO_CIENCIA"
HEX = re.compile(r"[0-9a-f]{64}")
UTC = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")
MISSING_NOMINAL_MARKERS = frozenset({"pendiente", "n/a", "desconocido"})


class SpanReviewError(ValueError):
    """No usable adjudication may be emitted after this exception."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise SpanReviewError(message)


def _closed(value: object, keys: set[str], label: str) -> dict:
    _require(type(value) is dict and set(value) == keys, f"{label}: esquema cerrado incompatible")
    return value


def _text(value: object, label: str) -> str:
    _require(type(value) is str and bool(value.strip()), f"{label}: texto no vacío requerido")
    return value


def _identity(value: str) -> str:
    return " ".join(unicodedata.normalize("NFKC", value).casefold().split())


def _nominal(value: object, label: str) -> str:
    text = _text(value, label)
    # An explicit missing marker is not a nominal identity or reason. This
    # bounded rejection does not authenticate any other text or actual reading.
    _require(_identity(text) not in MISSING_NOMINAL_MARKERS,
             f"{label}: marcador explícito de ausencia o pendiente")
    return text


def _version(value: object) -> None:
    _require(type(value) is int and value == 1, "Versión de contrato incompatible")


def _digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def canonical_bytes(value: object) -> bytes:
    return (json.dumps(value, ensure_ascii=False, sort_keys=True,
                       separators=(",", ":"), allow_nan=False) + "\n").encode("utf-8")


def fingerprint(value: object) -> str:
    return _digest(canonical_bytes(value))


def _date(value: object) -> datetime:
    _require(type(value) is str and UTC.fullmatch(value) is not None, "Se requiere instante UTC con segundos")
    try:
        return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError as exc:
        raise SpanReviewError("Fecha UTC imposible") from exc


def _json(raw: bytes) -> object:
    def pairs(items):
        result = {}
        for key, value in items:
            _require(key not in result, f"Clave JSON duplicada: {key}")
            result[key] = value
        return result
    def invalid(value):
        raise SpanReviewError(f"Constante JSON no permitida: {value}")
    try:
        return json.loads(raw.decode("utf-8"), object_pairs_hook=pairs, parse_constant=invalid)
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise SpanReviewError("JSON UTF-8 inválido") from exc


def _relative(value: object) -> str:
    path = _text(value, "ruta")
    _require(path == path.strip() and "\\" not in path and ":" not in path
             and not any(ord(c) < 32 for c in path), "Ruta no canónica")
    parts = path.split("/")
    _require(not path.startswith("/") and all(p not in {"", ".", ".."} for p in parts), "Ruta externa o no normalizada")
    _require(PurePosixPath(path).as_posix() == path, "Ruta no normalizada")
    return path


def _stat(path: Path) -> tuple:
    result = path.stat()
    _require(stat.S_ISREG(result.st_mode), f"No es archivo regular: {path}")
    return result.st_dev, result.st_ino, result.st_size, result.st_mtime_ns, result.st_ctime_ns


class _Inputs:
    def __init__(self, root: Path):
        self.root = Path(root).resolve(strict=True)
        self.values: dict[str, tuple[bytes, tuple]] = {}

    def path(self, relative: str) -> Path:
        path = self.root
        try:
            for part in _relative(relative).split("/"):
                path = path / part
                _require(not path.is_symlink(), f"Symlink prohibido: {relative}")
            _require(path.resolve(strict=True).is_relative_to(self.root), "Ruta fuera del repositorio")
        except OSError as exc:
            raise SpanReviewError(f"Archivo ausente o inaccesible: {relative}") from exc
        return path

    def read(self, relative: str) -> bytes:
        relative = _relative(relative)
        if relative in self.values:
            return self.values[relative][0]
        path = self.path(relative)
        try:
            before = _stat(path); raw = path.read_bytes(); after = _stat(path)
        except OSError as exc:
            raise SpanReviewError(f"Lectura fallida: {relative}") from exc
        _require(before == after, f"Archivo cambió durante captura: {relative}")
        _require(all(before[:2] != previous[1][:2] for previous in self.values.values()),
                 f"Alias de archivo/hardlink entre roles: {relative}")
        self.values[relative] = raw, before
        return raw

    def verify(self) -> None:
        for relative, (expected, identity) in self.values.items():
            path = self.path(relative)
            try:
                before = _stat(path); raw = path.read_bytes(); after = _stat(path)
            except OSError as exc:
                raise SpanReviewError(f"Entrada desapareció: {relative}") from exc
            _require(before == identity == after and raw == expected,
                     f"Entrada cambió antes de emitir resultado: {relative}")
        # A late read can coincide with a write to an entry already rechecked.
        # Recheck every identity after all byte reads; isolation remains needed
        # for writes after these last observations (this is not a transaction).
        for relative, (_, identity) in self.values.items():
            try:
                current = _stat(self.path(relative))
            except OSError as exc:
                raise SpanReviewError(f"Entrada desapareció en barrido final: {relative}") from exc
            _require(current == identity,
                     f"Entrada cambió durante relecturas: {relative}")


def _segmenter(raw: bytes):
    # Execute only the captured trusted repository segmenter, never review or
    # evidence content. Fresh bytes avoid binding an old import to a new hash.
    name = "_captured_sentence_segmenter_" + uuid.uuid4().hex
    module = types.ModuleType(name)
    module.__file__ = str(Path(__file__).resolve().with_name("build_content_trace.py"))
    sys.modules[name] = module
    try:
        exec(compile(raw, SEGMENTER, "exec"), module.__dict__)
    finally:
        del sys.modules[name]
    return module


def _span(text: str, start: int, end: int) -> dict:
    _require(type(start) is int and type(end) is int and 0 <= start < end <= len(text),
             "Offsets Unicode inválidos")
    return {"inicio": start, "fin": end, "texto": text[start:end]}


def _coverage(text: str, spans: list[dict], start: int = 0, end: int | None = None) -> None:
    end = len(text) if end is None else end
    cursor = start
    _require(type(spans) is list and bool(spans), "Spans ausentes")
    for span in spans:
        _closed(span, {"inicio", "fin", "texto"}, "span")
        _require(span == _span(text, span["inicio"], span["fin"]), "Literal de span no coincide")
        _require(cursor <= span["inicio"] < span["fin"] <= end, "Solapamiento o span fuera de alcance")
        _require(not text[cursor:span["inicio"]].strip(), "Texto omitido entre spans")
        cursor = span["fin"]
    _require(not text[cursor:end].strip(), "Texto final omitido")


def _cuts(spans: list[dict]) -> set[tuple[int, int]]:
    return {(a["fin"], b["inicio"]) for a, b in zip(spans, spans[1:])}


def _boundary(text: str, diagnostic: dict, terminal_closers: str) -> dict:
    _closed(diagnostic, {"razon", "offset_punto", "literal", "lectura_corte", "lectura_abreviatura"}, "diagnóstico")
    point = diagnostic["offset_punto"]
    _require(type(point) is int and 0 <= point < len(text) and text[point] == ".", "Punto ambiguo inválido")
    _require(diagnostic["razon"] in {"AMBIGUA_INICIAL_EPITETO", "AMBIGUA_ABREVIATURA_TERMINAL"}, "Diagnóstico no soportado")
    alternatives = {}
    for name, count in [("corte", 2), ("abreviatura", 1)]:
        raw = diagnostic["lectura_" + name]
        _require(type(raw) is list and len(raw) == count, "Alternativas incompletas")
        result = []
        for pair in raw:
            _require(type(pair) in {list, tuple} and len(pair) == 2, "Par de offsets inválido")
            result.append(_span(text, *pair))
        alternatives[name] = result
    cut, merged = alternatives["corte"], alternatives["abreviatura"][0]
    _require(cut[0]["inicio"] == merged["inicio"] and cut[-1]["fin"] == merged["fin"], "Alternativas de distinto alcance")
    _coverage(text, cut, merged["inicio"], merged["fin"])
    _require(cut[0]["inicio"] <= point < cut[0]["fin"], "Frontera fuera de su alternativa")
    _require(all(c in terminal_closers for c in text[point + 1:cut[0]["fin"]]),
             "Corte no corresponde al punto ambiguo y sus cierres")
    literal = _text(diagnostic["literal"], "literal diagnóstico")
    literal_start = merged["fin"] - len(literal)
    _require(merged["inicio"] <= literal_start <= point
             and text[literal_start:merged["fin"]] == literal, "Literal diagnóstico fuera de su contexto exacto")
    return {"id_frontera": f"F-{point}", "razon": diagnostic["razon"],
            "offset_punto": point, "literal": literal,
            "alternativas": alternatives}


def _capture(inputs: _Inputs, paths: list[str]) -> tuple[dict, object]:
    _require(type(paths) is list and bool(paths), "Ámbito ordenado explícito requerido")
    scope = [_relative(p) for p in paths]
    _require(len(scope) == len(set(scope)), "Ruta de ámbito duplicada")
    _require(all(p.endswith(".md") and not p.startswith(EVIDENCE_DIR + "/") for p in scope), "Ámbito Markdown inválido/circular")
    code = inputs.read(SEGMENTER); parser = _segmenter(code)
    files = []; blocks = []
    for order, relative in enumerate(scope):
        raw = inputs.read(relative)
        try:
            decoded = raw.decode("utf-8")
        except UnicodeError as exc:
            raise SpanReviewError("Prosa no UTF-8") from exc
        file_hash = _digest(raw)
        files.append({"ruta": relative, "sha256": file_hash, "orden": order})
        class CapturedText:
            def read_text(self, **kwargs): return decoded
        for ordinal, (first, last, kind, text) in enumerate(parser.narrative_blocks(CapturedText())):
            if kind != "prosa":
                continue
            provisional = [_span(text, a, b) for a, b in parser.sentence_spans(text)]
            _coverage(text, provisional)
            for match in parser.CITATION_START.finditer(text):
                _require(parser.citation_end(text, match.start()) is not None, "Cita nominal o enlace mal formado")
            boundaries = [_boundary(text, d, parser.TERMINAL_CLOSERS)
                          for d in parser.sentence_boundary_diagnostics(text)]
            boundaries.sort(key=lambda d: d["offset_punto"])
            _require(len({d["id_frontera"] for d in boundaries}) == len(boundaries), "Frontera duplicada")
            boundary_cuts = [next(iter(_cuts(d["alternativas"]["corte"]))) for d in boundaries]
            _require(len(set(boundary_cuts)) == len(boundary_cuts), "Dos fronteras adjudican el mismo corte")
            locator = f"L{first}" if first == last else f"L{first}-L{last}"
            identity = {"ruta": relative, "localizador": locator, "ordinal_bloque": ordinal}
            context = {**identity, "orden_archivo": order, "sha256_archivo": file_hash}
            blocks.append({"id_bloque": "B-" + fingerprint(identity), "ruta": relative,
                "localizador": locator, "texto": text, "sha256_texto_lf": _digest((text + "\n").encode()),
                "sha256_contexto": fingerprint(context), "base_offsets": OFFSETS,
                "spans_provisionales": provisional, "fronteras": boundaries})
    inventory = {"version": 1, "segmentador": {"ruta": SEGMENTER, "sha256": _digest(code)},
                 "archivos": files, "bloques": blocks}
    return inventory, parser


def capture_inventory(root: Path, paths: list[str]) -> dict:
    """Diagnostic catalog, never an approval ledger or a complete density census."""
    inputs = _Inputs(root)
    result, _ = _capture(inputs, paths)
    inputs.verify()
    return result


def _postposed_anchor(text: str, start: int, citation_by_end: dict[int, int], parser) -> int | None:
    """Find the preceding terminal through closers/nominal citation chains.

    This only recognizes formal postposition. A leading/inline citation is not
    assigned to an earlier statement by guessing, and no cut is moved here.
    """
    cursor = start
    while cursor:
        if text[cursor - 1].isspace():
            cursor -= 1
        elif cursor in citation_by_end:
            cursor = citation_by_end[cursor]
        elif text[cursor - 1] in parser.TERMINALS:
            return cursor - 1
        elif text[cursor - 1] in parser.TERMINAL_CLOSERS:
            cursor -= 1
        else:
            return None
    return None


def _compose(block: dict, choices: object, parser) -> list[dict]:
    _require(type(choices) is list and len(choices) == len(block["fronteras"]), "Faltan o sobran elecciones")
    cuts = _cuts(block["spans_provisionales"])
    for boundary, choice in zip(block["fronteras"], choices):
        _closed(choice, {"id_frontera", "alternativa", "motivo"}, "elección")
        _require(choice["id_frontera"] == boundary["id_frontera"], "Elección omitida, repetida o desordenada")
        _nominal(choice["motivo"], "motivo nominal de frontera")
        _require(type(choice["alternativa"]) is str and choice["alternativa"] in {"corte", "abreviatura"}, "Elección fuera de alternativas")
        cut = next(iter(_cuts(boundary["alternativas"]["corte"])))
        if choice["alternativa"] == "corte": cuts.add(cut)
        else: cuts.discard(cut)
    text = block["texto"]
    start = block["spans_provisionales"][0]["inicio"]
    end = block["spans_provisionales"][-1]["fin"]
    spans = []
    for left, right in sorted(cuts):
        _require(start < left <= right < end and not text[left:right].strip(), "Fronteras incompatibles o solapadas")
        spans.append(_span(text, start, left)); start = right
    spans.append(_span(text, start, end)); _coverage(text, spans)
    citations = [(m.start(), parser.citation_end(text, m.start()))
                 for m in parser.CITATION_START.finditer(text)]
    citation_by_end = {end: start for start, end in citations if end is not None}
    for start, finish in citations:
        owners = [s for s in spans if finish is not None and s["inicio"] <= start and finish <= s["fin"]]
        _require(len(owners) == 1,
                 "Grupo de cita dividido o no asignable a su span propio")
        anchor = _postposed_anchor(text, start, citation_by_end, parser)
        _require(anchor is None or owners[0]["inicio"] <= anchor < owners[0]["fin"],
                 "Cita pospuesta separada del tramo precedente; requiere propuesta compatible nueva")
    return spans


def _reference(inputs: _Inputs, ref: object, *, suffixes: set[str], forbidden: set[str]) -> tuple[str, bytes]:
    _closed(ref, {"ruta", "sha256"}, "referencia")
    path = _relative(ref["ruta"])
    _require(path.startswith(EVIDENCE_DIR + "/") and PurePosixPath(path).suffix in suffixes
             and path not in forbidden, "Referencia externa al directorio de evidencia o circular")
    _require(type(ref["sha256"]) is str and HEX.fullmatch(ref["sha256"]) is not None, "Huella de evidencia inválida")
    raw = inputs.read(path)
    _require(_digest(raw) == ref["sha256"], "Evidencia desactualizada")
    return path, raw


def consume_reviews(root: Path, paths: list[str], registry_path: str, *, as_of_utc: str) -> dict[str, list[dict]]:
    """Return ONLY explicitly reviewed ambiguous blocks, never inferred C/density.

    Reads a closed registry and independent review files. All missing, stale,
    negative or contradictory objects fail as one unit; no partial approval.
    """
    horizon = _date(as_of_utc)
    inputs = _Inputs(root); inventory, parser = _capture(inputs, paths)
    registry_path = _relative(registry_path)
    _require(registry_path not in inputs.values and not registry_path.startswith(EVIDENCE_DIR + "/"), "Registro circular")
    registry = _closed(_json(inputs.read(registry_path)), {"version", "inventario_sha256", "entradas"}, "registro")
    _version(registry["version"])
    inventory_hash = fingerprint(inventory)
    _require(registry["inventario_sha256"] == inventory_hash, "Inventario/contexto/segmentador obsoleto")
    _require(type(registry["entradas"]) is list, "Entradas no son lista")
    expected = {b["id_bloque"]: b for b in inventory["bloques"] if b["fronteras"]}
    selected = {}; review_paths = set()
    for entry in registry["entradas"]:
        _closed(entry, {"propuesta", "revision"}, "entrada")
        proposal = _closed(entry["propuesta"], {"version", "inventario_sha256", "bloque", "autor_texto", "autor_propuesta", "fecha_version_utc", "elecciones", "spans_elegidos"}, "propuesta")
        _version(proposal["version"])
        _require(type(proposal["bloque"]) is dict, "Bloque no es objeto")
        key = proposal["bloque"].get("id_bloque")
        _require(type(key) is str and key in expected and key not in selected, "Bloque ajeno, repetido o no ambiguo")
        block = expected[key]
        _require(proposal["inventario_sha256"] == inventory_hash
                 and canonical_bytes(proposal["bloque"]) == canonical_bytes(block), "Bloque/candidatos no son los actuales completos")
        author = _nominal(proposal["autor_texto"], "autor del texto")
        proposal_author = _nominal(proposal["autor_propuesta"], "autor de la propuesta")
        version_time = _date(proposal["fecha_version_utc"])
        composed = _compose(block, proposal["elecciones"], parser)
        _require(canonical_bytes(proposal["spans_elegidos"]) == canonical_bytes(composed), "Spans elegidos distintos de elecciones exactas")
        path, raw = _reference(inputs, entry["revision"], suffixes={".json"}, forbidden=set(paths) | {SEGMENTER, registry_path})
        _require(path not in review_paths, "Expediente de revisión reutilizado")
        review_paths.add(path)
        review = _closed(_json(raw), {"version", "tipo", "propuesta_sha256", "revisor", "independencia", "lectura_contextual", "fecha_revision_utc", "dictamen", "motivo", "evidencias", "limite"}, "revisión independiente")
        _version(review["version"])
        _require(review["tipo"] == "REVISION_FRONTERAS" and review["propuesta_sha256"] == fingerprint(proposal), "Revisión no liga esta propuesta")
        reviewer = _nominal(review["revisor"], "revisor")
        _require(_identity(reviewer) not in {_identity(author), _identity(proposal_author)} and review["independencia"] is True
                 and review["lectura_contextual"] is True, "Conflicto de autoría o independencia/lectura no declarada")
        _require(version_time <= _date(review["fecha_revision_utc"]) <= horizon, "Orden UTC imposible o posterior al horizonte observado")
        _require(review["dictamen"] == "CONFORME_FRONTERAS" and review["limite"] == LIMIT, "Frontera pendiente/negativa o alcance indebido")
        _nominal(review["motivo"], "motivo del revisor")
        _require(type(review["evidencias"]) is list and bool(review["evidencias"]), "Falta evidencia contextual")
        seen_evidence = set()
        for evidence in review["evidencias"]:
            _closed(evidence, {"ruta", "sha256", "inicio", "fin", "fragmento"}, "evidencia contextual")
            ref = {k: evidence[k] for k in ("ruta", "sha256")}
            note_path, note_raw = _reference(inputs, ref, suffixes={".md", ".txt"}, forbidden=set(paths) | {SEGMENTER, registry_path, path})
            try: note = note_raw.decode("utf-8")
            except UnicodeError as exc: raise SpanReviewError("Nota contextual no UTF-8") from exc
            span = _span(note, evidence["inicio"], evidence["fin"])
            _require(span["texto"] == evidence["fragmento"] and bool(span["texto"].strip()), "Pasaje contextual inexistente o vacío")
            identity = note_path, evidence["inicio"], evidence["fin"]
            _require(identity not in seen_evidence, "Pasaje contextual duplicado")
            seen_evidence.add(identity)
        selected[key] = composed
    _require(set(selected) == set(expected), "Faltan adjudicaciones de bloques ambiguos")
    _require(list(selected) == list(expected), "Adjudicaciones fuera del orden de bloques del ámbito")
    inputs.verify()
    return selected

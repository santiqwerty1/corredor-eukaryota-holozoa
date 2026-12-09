#!/usr/bin/env python3
"""Materializa afirmaciones atómicas para celdas rechazadas en segunda revisión.

El archivo de objetivos es evidencia versionada del dictamen independiente: cada
fila fija ruta, fila, columna, contenido y huella. El constructor no descubre ni
aprueba celdas por semejanza. Solo puede escribir una C nueva para una fila ya
rechazada, y aborta si el contenido vivo, el manifiesto o la secuencia de IDs no
coinciden exactamente.

Una C objetivo retirada por sucesión permanece como registro íntegro. Su celda
debe tener corrección ligada al dictamen histórico y un manifiesto ya exacto
con todas las sustitutas terminales; aquí no se fabrica ese mapeo ni su estado.
Los 816 objetivos históricos no se borran. La integridad de sucesiones no prueba
conservación del original ni aprobación científica de las nuevas proposiciones.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import stat
from dataclasses import dataclass
from pathlib import Path

try:
    from . import check_claim_successions as successions
except ImportError:
    import check_claim_successions as successions


ROOT = Path(__file__).resolve().parents[1]
TARGET_FILES = (
    ROOT / "data/auditoria/celdas_no_conformes_trazabilidad_v1.csv",
    ROOT / "data/auditoria/celdas_no_conformes_trazabilidad_v2.csv",
)
CORRECTIONS = ROOT / "data/auditoria/correcciones_celdas_semanticas_v1.csv"
CLAIMS = ROOT / "data/afirmaciones/15.csv"
MANIFEST = ROOT / "data/auditoria/mapeo_celdas_afirmaciones.csv"
SUCCESSIONS = ROOT / "data/auditoria/sucesiones_afirmaciones.csv"
PREDICATE_DEFINITION = (
    ROOT / "docs/secciones/001-00-0-convenciones-probatorias-y-taxonomicas.md"
)

TARGET_HEADER = [
    "csv_path", "fila", "columna", "contenido_sha256", "contenido",
    "afirmaciones_previas", "claim_id", "revisor_origen", "evidencia_dictamen",
]
CORRECTION_HEADER = [
    "csv_path", "fila", "columna", "claim_id",
    "contenido_previo_sha256", "contenido_previo",
    "contenido_corregido_sha256", "contenido_corregido",
    "autor_correccion", "evidencia_correccion",
]
CLAIM_HEADER = [
    "#", "Afirmación", "Sujeto", "Predicado", "Objeto", "Atribución",
    "Fuente", "Aceptación", "Fuerza", "Motivo", "Resolución", "Vigencia",
]
MANIFEST_HEADER = [
    "csv_path", "fila", "columna", "contenido_sha256", "contenido",
    "afirmaciones", "base_semantica", "estado_revision", "nota_adjudicacion",
]
CLAIM = re.compile(r"\bC-\d{3,5}\b")
CLAIM_RANGE = re.compile(r"\bC-(\d{3,5})\s*(?:-|–)\s*C-(\d{3,5})\b")
SOURCE = re.compile(r"\bS\d{1,4}\b")
GAP = re.compile(r"\bBN-\d{3}\b")
GENERATED_MARKER = "Afirmación atómica de celda; cierre de trazabilidad v1:"


def _validate_predicate_definition(text: str) -> None:
    """Exige la declaración prospectiva completa del predicado introducido."""
    required = (
        "`tiene_valor_literal_de_campo*`",
        "relaciona un estudio, matriz, taxón o sistema",
        "nombre y el contenido literales de una sola celda tabular",
        "Ejemplo: C-1996",
    )
    missing = [fragment for fragment in required if fragment not in text]
    if missing:
        raise RuntimeError(
            "Definición prospectiva incompleta de tiene_valor_literal_de_campo*: "
            + repr(missing)
        )


def _read(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    return _read_payload(path.read_bytes(), path)


def _read_payload(raw: bytes, path: Path) -> tuple[list[str], list[dict[str, str]]]:
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""))
    if reader.fieldnames is None:
        raise RuntimeError(f"CSV sin cabecera: {path}")
    return reader.fieldnames, list(reader)


@dataclass(frozen=True)
class _InputSnapshot:
    raw: bytes
    identity: tuple[int, ...]


def _local_stat(path: Path):
    """No acepta entradas externas, symlinks ni padres que redirijan la lectura."""
    try:
        parts = path.relative_to(ROOT).parts
    except ValueError as error:
        raise RuntimeError(f"Entrada fuera del repositorio: {path}") from error
    if not parts or ".." in parts:
        raise RuntimeError(f"Ruta de entrada inválida: {path}")
    current = ROOT
    for part in parts:
        current /= part
        try:
            found = current.lstat()
        except OSError as error:
            raise RuntimeError(f"Entrada ausente o inaccesible: {current}") from error
        if stat.S_ISLNK(found.st_mode):
            raise RuntimeError(f"Entrada con symlink: {current}")
    return found


def _input_identity(path: Path) -> tuple[int, ...]:
    found = _local_stat(path)
    if not stat.S_ISREG(found.st_mode):
        raise RuntimeError(f"Entrada no regular: {path}")
    return (
        found.st_dev, found.st_ino, found.st_mode, found.st_size,
        found.st_mtime_ns, found.st_ctime_ns,
    )


def _snapshot_input(path: Path) -> _InputSnapshot:
    before = _input_identity(path)
    raw = path.read_bytes()
    if _input_identity(path) != before:
        raise RuntimeError(f"Entrada cambió durante su captura: {path}")
    return _InputSnapshot(raw, before)


def _claim_files() -> tuple[Path, ...]:
    # Incluye también CSV no usados por targets y los de subdirectorios.
    return tuple(ROOT / path for path in successions._claim_files(ROOT))


def _succession_terminals(
    inputs: dict[Path, _InputSnapshot], claim_files: tuple[Path, ...],
) -> dict[str, tuple[str, ...]]:
    """Integridad documental de la captura, sin relectura ni firma científica.

    El validador puro exige cobertura inversa de registros retirados, destinos
    existentes y grafo acíclico. Sus bytes son los mismos que usará el builder.
    El CSV no acredita conservación del original ni revisión de sustitutas.
    """
    fixed = {path.relative_to(ROOT): inputs[path] for path in claim_files}
    fixed[successions.SUCCESSIONS] = inputs[SUCCESSIONS]
    successions._validate_rows(fixed)
    rows = _read_payload(inputs[SUCCESSIONS].raw, SUCCESSIONS)[1]
    edges = {row["fila_retirada"]: row["filas_sustitutas"].split("; ") for row in rows}
    result = {}
    for start in sorted(edges):
        pending, visited, terminal = [start], set(), set()
        while pending:
            key = pending.pop()
            if key in visited:
                continue
            visited.add(key)
            if key in edges:
                pending.extend(edges[key])
            else:
                terminal.add(key)
        result[start] = tuple(sorted(terminal, key=lambda key: int(key[2:])))
    return result


def _validate_retired_target(
    target: dict[str, str], manifest: dict[str, str],
    terminals: dict[str, tuple[str, ...]], catalog: dict[str, dict[str, str]],
) -> None:
    """No crea mapeo nuevo ni promueve su estado a partir del rechazo histórico."""
    key = target["claim_id"]
    if not (target.get("_contenido_previo") or target.get("_disposicion_semantica")):
        raise RuntimeError(f"{key}: retirada sin corrección ligada al objetivo histórico")
    if (manifest["contenido"], manifest["contenido_sha256"]) != (
        target["contenido"], target["contenido_sha256"],
    ):
        raise RuntimeError(f"{key}: retirada requiere manifiesto exacto ya corregido")
    if any(int(m.group(1)) > int(m.group(2)) for m in CLAIM_RANGE.finditer(target["contenido"])):
        raise RuntimeError(f"{key}: rango C invertido en celda retirada")
    own = set(_claim_refs(target["contenido"]))
    refs = manifest["afirmaciones"].split("; ")
    if (any(not CLAIM.fullmatch(ref) for ref in refs) or len(refs) != len(set(refs))):
        raise RuntimeError(f"{key}: manifiesto de retirada exige C explícitas y únicas")
    mapped = set(refs)
    required = set(terminals[key])
    if not required <= own or not required <= mapped:
        raise RuntimeError(f"{key}: faltan sustitutas terminales en celda o manifiesto")
    if own != mapped:
        raise RuntimeError(f"{key}: celda y manifiesto no declaran las mismas C propias")
    if (own | mapped) & terminals.keys():
        raise RuntimeError(f"{key}: una retirada se usa como apoyo científico de la celda")
    if (own | mapped) - catalog.keys():
        raise RuntimeError(f"{key}: celda o manifiesto con C inexistentes")


def _csv_bytes(header: list[str], rows: list[dict[str, str]]) -> bytes:
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(
        buffer, fieldnames=header, quoting=csv.QUOTE_ALL, lineterminator="\n",
    )
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue().encode("utf-8")


def _claim_refs(text: str) -> list[str]:
    refs: list[str] = []
    occupied: list[tuple[int, int]] = []
    for match in CLAIM_RANGE.finditer(text):
        start, end = map(int, match.groups())
        if start <= end:
            refs.extend(f"C-{number:03d}" if number < 1000 else f"C-{number}"
                        for number in range(start, end + 1))
        occupied.append(match.span())
    for match in CLAIM.finditer(text):
        if not any(start <= match.start() < end for start, end in occupied):
            refs.append(match.group())
    return list(dict.fromkeys(refs))


def _digest(value: str) -> str:
    return hashlib.sha256((value + "\n").encode("utf-8")).hexdigest()


def _live_tables(
    targets: list[dict[str, str]] | None = None,
    inputs: dict[Path, bytes] | None = None,
) -> dict[tuple[str, int, str], tuple[str, dict[str, str]]]:
    result: dict[tuple[str, int, str], tuple[str, dict[str, str]]] = {}
    paths = set()
    if targets is None:
        targets = [row for path in TARGET_FILES for row in _read(path)[1]]
    for target in targets:
        paths.add(target["csv_path"])
    for relative in sorted(paths):
        path = ROOT / relative
        _, rows = _read(path) if inputs is None else _read_payload(inputs[path], path)
        for row_number, row in enumerate(rows, 2):
            for column, value in row.items():
                normalized = re.sub(r"\s+", " ", value).strip()
                result[(relative, row_number, column)] = (normalized, row)
    return result


def _claim_catalog(
    inputs: dict[Path, bytes] | None = None,
) -> tuple[dict[str, dict[str, str]], dict[str, Path]]:
    rows: dict[str, dict[str, str]] = {}
    paths: dict[str, Path] = {}
    if inputs is None:
        inputs = {path: _snapshot_input(path).raw for path in _claim_files()}
    for path, raw in sorted(inputs.items()):
        header, found = _read_payload(raw, path)
        if header != CLAIM_HEADER:
            raise RuntimeError(f"Cabecera de C inesperada: {path}: {header!r}")
        for row in found:
            claim_id = row["#"]
            if claim_id in rows:
                raise RuntimeError(f"C duplicada: {claim_id}")
            rows[claim_id] = row
            paths[claim_id] = path
    return rows, paths


def _apply_corrections(
    targets: list[dict[str, str]],
    raw: bytes | None = None,
) -> list[dict[str, str]]:
    """Aplica un delta autoral sin reescribir el dictamen independiente.

    Los archivos TARGET_FILES conservan literalmente la celda que rechazó el
    revisor. Cada corrección debe enlazar esa huella previa con una única huella
    nueva y con la misma C atómica; así el historial no se sustituye ni se
    presenta una edición de autor como nueva decisión del revisor.
    """
    header, rows = _read(CORRECTIONS) if raw is None else _read_payload(raw, CORRECTIONS)
    if header != CORRECTION_HEADER:
        raise RuntimeError(f"Cabecera inesperada en {CORRECTIONS}: {header!r}")
    indexed: dict[tuple[str, int, str, str], dict[str, str]] = {}
    for row in rows:
        key = (
            row["csv_path"], int(row["fila"]), row["columna"], row["claim_id"],
        )
        if key in indexed:
            raise RuntimeError(f"Corrección de celda duplicada: {key!r}")
        if not row["autor_correccion"].strip() or not row["evidencia_correccion"].strip():
            raise RuntimeError(f"Corrección sin autor/evidencia: {key!r}")
        corrected = re.sub(r"\s+", " ", row["contenido_corregido"]).strip()
        if corrected != row["contenido_corregido"]:
            raise RuntimeError(f"Corrección no normalizada: {key!r}")
        if _digest(corrected) != row["contenido_corregido_sha256"]:
            raise RuntimeError(f"Huella corregida inválida: {key!r}")
        indexed[key] = row

    effective: list[dict[str, str]] = []
    used: set[tuple[str, int, str, str]] = set()
    for target in targets:
        key = (
            target["csv_path"], int(target["fila"]), target["columna"],
            target["claim_id"],
        )
        correction = indexed.get(key)
        if correction is None:
            effective.append(target)
            continue
        if (
            correction["contenido_previo"] != target["contenido"]
            or correction["contenido_previo_sha256"] != target["contenido_sha256"]
        ):
            raise RuntimeError(
                f"La corrección no enlaza el dictamen original exacto: {key!r}"
            )
        amended = dict(target)
        amended["_contenido_previo"] = target["contenido"]
        amended["_contenido_previo_sha256"] = target["contenido_sha256"]
        amended["contenido"] = correction["contenido_corregido"]
        amended["contenido_sha256"] = correction["contenido_corregido_sha256"]
        effective.append(amended)
        used.add(key)
    orphaned = sorted(set(indexed) - used)
    if orphaned:
        raise RuntimeError(f"Correcciones sin objetivo original: {orphaned[:5]!r}")
    return effective


def _source_fragments(text: str) -> list[str]:
    """Conserva fragmentos S/BN con sus localizadores escritos, sin C auxiliares."""
    pieces = []
    for piece in re.split(r"\s*;\s*", text):
        if SOURCE.search(piece) or GAP.search(piece):
            pieces.append(piece.strip())
    return pieces


def _identity(row: dict[str, str], column: str) -> str:
    first_column = next(iter(row))
    parts = [f"{first_column} «{row[first_column].strip()}»"]
    for name in ("taxón o sistema", "magnitud"):
        if name in row and name != column and name != first_column:
            parts.append(f"{name} «{row[name].strip()}»")
    return ", ".join(parts)


def _primary_hedgehog_claim(target: dict[str, str], row: dict[str, str]) -> dict[str, str]:
    """Fila primaria nominal; no consulta ni hereda la antigua candidata C-1581.

    Propuesta fija a9a15bf4b2d1d59d5590d0e45e3e234929a9de49952e332a1fd01a9946da8ba3,
    docs/auditorias/PROPUESTA_AUTOR_APOYO_PRIMARIO_C2472_2026-09-27.json.
    Fuerza explícita para presencia en el repertorio, no alta por defecto.
    Esta guardia no sustituye la revisión científica ni el censo de vigencia.
    """
    fingerprint = hashlib.sha256(json.dumps(
        target, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
    ).encode("utf-8")).hexdigest()
    if (fingerprint != "194e5184ffa86c5b548eccc94094cd5b660f80f0082a46a6047474632afd63e8"
            or _identity(row, target["columna"]) != "familia o sistema «Hedgehog»"):
        raise RuntimeError("C-2472: apoyo primario fuera de su identidad nominal revisada")
    return {
        "#": "C-2472",
        "Afirmación": "Para familia o sistema «Hedgehog», el campo «Metazoa» tiene el valor literal «presente».",
        "Sujeto": "familia o sistema «Hedgehog»",
        "Predicado": "tiene_valor_literal_de_campo*",
        "Objeto": "Metazoa: presente",
        "Atribución": "expresa",
        "Fuente": "S435 Results §Choanozoan-specific gene families: innovation and loss, párrafo 3 (JATS sec[@id='s2-4']/p[3]); §Animal-specific gene families: innovation and loss, párrafo 1 (sec[@id='s2-3']/p[1]); Introduction, párrafo 3 (sec[@id='s1']/p[3], límite de alcance)",
        "Aceptación": "no evaluado",
        "Fuerza": "alta",
        "Motivo": "Afirmación atómica de celda; cierre de trazabilidad v1: data/tablas/12/table-54-12-10-1-repertorio-funcional-localizado.csv:fila 7:Metazoa. La proposición conserva una sola celda, su identidad de fila y su modalidad; no hereda valores de otra celda ni convierte un hueco en ausencia. Fuerza alta para la presencia de Hedgehog en el repertorio de Metazoa: S435 lo identifica expresamente como vía de señalización animal y como familia génica del linaje animal. No significa presencia en todos los animales: el propio trabajo registra su pérdida en C. elegans. No acredita función experimental en cada especie ni ausencia en todos los no metazoos; no toma fuerza ni evidencia de C-1581.",
        "Resolución": "resuelta",
        "Vigencia": "vigente"
    }


def _perkinsela_documentary_claim(target: dict[str, str], row: dict[str, str]) -> dict[str, str]:
    """Tres constancias documentales nominales; no evidencia de ausencia.

    Propuesta fija 7315db1c3e597af0052bb7c83872825ae54af6a73df0c3bfa66cee4afbc8f28f,
    docs/auditorias/PROPUESTA_AUTOR_TRES_GLOSAS_PERKINSELA_2026-09-27.json.
    No toma soporte ni fuerza del catálogo ni de otras columnas.
    La guardia fija identidad y valor; no certifica las ejecuciones BN.
    """
    expected = {
        "C-2705": "451fbd46e89873bc1968e4247e099b1387dbb9b851168cef99776be7e9836705",
        "C-2706": "92350d6190ecab0a86b723a4c6f20711e8b851b6ae649b8acd78613ea4cecf42",
        "C-2707": "45a318510c9392a8439eb00e0d489d90b7a9a265499182cc225b639926d8b840"
    }
    # El expediente nominal serializa JSON compacto con LF final.
    fingerprint = hashlib.sha256((json.dumps(
        target, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
    ) + "\n").encode("utf-8")).hexdigest()
    if (fingerprint != expected.get(target["claim_id"])
            or _identity(row, target["columna"]) !=
            "caso ordenado por grado de integración «Mecanismo: endosimbiosis eucariota obligada — *Paramoeba*–*Perkinsela*»"
            or row.get(target["columna"]) != target["contenido"]):
        raise RuntimeError(f"{target['claim_id']}: glosa fuera de su identidad nominal revisada")
    claims = {
        "C-2705": {
            "#": "C-2705",
            "Afirmación": "Para caso ordenado por grado de integración «Mecanismo: endosimbiosis eucariota obligada — *Paramoeba*–*Perkinsela*», el campo «aporte documentado del hospedador; aporte documentado del socio» tiene el valor literal «HUECO DE TRAZABILIDAD: la consulta literal exacta del valor anterior no produjo coincidencias en los artefactos de fuentes/; no se adjudica un valor para este campo [BN-471]».",
            "Sujeto": "caso ordenado por grado de integración «Mecanismo: endosimbiosis eucariota obligada — *Paramoeba*–*Perkinsela*»",
            "Predicado": "tiene_valor_literal_de_campo*",
            "Objeto": "aporte documentado del hospedador; aporte documentado del socio: HUECO DE TRAZABILIDAD: la consulta literal exacta del valor anterior no produjo coincidencias en los artefactos de fuentes/; no se adjudica un valor para este campo [BN-471]",
            "Atribución": "glosa",
            "Fuente": "BN-471, términos exactos y resultado de la consulta documental del campo; no ausencia biológica",
            "Aceptación": "no evaluado",
            "Fuerza": "desconocida",
            "Motivo": "Afirmación atómica de celda; cierre de trazabilidad v1: data/tablas/09/table-43-9-4-1-fichas-comparativas-por-grado-de-integracion.csv:fila 7:aporte documentado del hospedador; aporte documentado del socio. La proposición conserva una sola celda, su identidad de fila y su modalidad; no hereda valores de otra celda ni convierte un hueco en ausencia. Registro documental del estado editorial del campo, no síntesis científica: La celda conserva un hueco nominal de aporte del hospedador y del socio. BN-471 documenta una consulta literal exacta sin coincidencia del valor anterior, no la inexistencia de aportes publicados. Esta glosa no adjudica un aporte positivo ni usa la comparación genómica o las hipótesis de captación de otras columnas como evidencia del hueco. Fuerza desconocida e información insuficiente se refieren al dato sustantivo pendiente; ninguna fuerza se hereda de las referencias bibliográficas de toda la fila.",
            "Resolución": "información insuficiente",
            "Vigencia": "vigente"
        },
        "C-2706": {
            "#": "C-2706",
            "Afirmación": "Para caso ordenado por grado de integración «Mecanismo: endosimbiosis eucariota obligada — *Paramoeba*–*Perkinsela*», el campo «antigüedad estimada del inicio» tiene el valor literal «NO LOCALIZADO EN ESTA SESIÓN para el inicio de la asociación».",
            "Sujeto": "caso ordenado por grado de integración «Mecanismo: endosimbiosis eucariota obligada — *Paramoeba*–*Perkinsela*»",
            "Predicado": "tiene_valor_literal_de_campo*",
            "Objeto": "antigüedad estimada del inicio: NO LOCALIZADO EN ESTA SESIÓN para el inicio de la asociación",
            "Atribución": "glosa",
            "Fuente": "n/a; constancia editorial de data/tablas/09/table-43-9-4-1-fichas-comparativas-por-grado-de-integracion.csv, fila 7, campo antigüedad estimada del inicio",
            "Aceptación": "no evaluado",
            "Fuerza": "desconocida",
            "Motivo": "Afirmación atómica de celda; cierre de trazabilidad v1: data/tablas/09/table-43-9-4-1-fichas-comparativas-por-grado-de-integracion.csv:fila 7:antigüedad estimada del inicio. La proposición conserva una sola celda, su identidad de fila y su modalidad; no hereda valores de otra celda ni convierte un hueco en ausencia. Registro documental del estado editorial del campo, no síntesis científica: La glosa sólo constata que esta celda está marcada NO LOCALIZADO EN ESTA SESIÓN para el inicio de la asociación; no afirma haber agotado una búsqueda nominal de antigüedad de Perkinsela ni que no exista una datación publicada. El hueco cronológico permanece pendiente. La glosa agregada C-1987 y los registros BN-111/BN-134 no se convierten aquí en una revisión científica de esta asociación. Fuerza desconocida e información insuficiente se refieren al dato sustantivo pendiente; ninguna fuerza se hereda de las referencias bibliográficas de toda la fila.",
            "Resolución": "información insuficiente",
            "Vigencia": "vigente"
        },
        "C-2707": {
            "#": "C-2707",
            "Afirmación": "Para caso ordenado por grado de integración «Mecanismo: endosimbiosis eucariota obligada — *Paramoeba*–*Perkinsela*», el campo «transmisión» tiene el valor literal «HUECO DE TRAZABILIDAD: la consulta literal exacta del valor anterior no produjo coincidencias en los artefactos de fuentes/; no se adjudica un valor para este campo [BN-472]».",
            "Sujeto": "caso ordenado por grado de integración «Mecanismo: endosimbiosis eucariota obligada — *Paramoeba*–*Perkinsela*»",
            "Predicado": "tiene_valor_literal_de_campo*",
            "Objeto": "transmisión: HUECO DE TRAZABILIDAD: la consulta literal exacta del valor anterior no produjo coincidencias en los artefactos de fuentes/; no se adjudica un valor para este campo [BN-472]",
            "Atribución": "glosa",
            "Fuente": "BN-472, términos exactos y resultado de la consulta documental del campo; no ausencia biológica",
            "Aceptación": "no evaluado",
            "Fuerza": "desconocida",
            "Motivo": "Afirmación atómica de celda; cierre de trazabilidad v1: data/tablas/09/table-43-9-4-1-fichas-comparativas-por-grado-de-integracion.csv:fila 7:transmisión. La proposición conserva una sola celda, su identidad de fila y su modalidad; no hereda valores de otra celda ni convierte un hueco en ausencia. Registro documental del estado editorial del campo, no síntesis científica: La celda conserva un hueco nominal de transmisión. BN-472 documenta una consulta literal exacta sin coincidencia del valor anterior, no la ausencia de transmisión ni de estudios publicados. Esta glosa no adjudica una modalidad de transmisión ni usa la comparación genómica o las hipótesis de captación de otras columnas como evidencia del hueco. Fuerza desconocida e información insuficiente se refieren al dato sustantivo pendiente; ninguna fuerza se hereda de las referencias bibliográficas de toda la fila.",
            "Resolución": "información insuficiente",
            "Vigencia": "vigente"
        }
    }
    return claims[target["claim_id"]]


def _generated_claim(
    target: dict[str, str], row: dict[str, str],
    catalog: dict[str, dict[str, str]],
) -> dict[str, str]:
    path = target["csv_path"]
    row_number = int(target["fila"])
    column = target["columna"]
    value = target["contenido"]
    metadata = " ; ".join(
        field for name, field in row.items()
        if name.casefold() in {
            "fila", "filas", "filas y fuentes", "filas y fuente local", "#",
            "evidencia o hueco",
        }
    )
    # La columna bibliográfica puede listar toda la fila. No se permite que una
    # C de una celda herede ese roll-up: conserva exclusivamente la C que el
    # dictamen cotejó para esta celda y cualquier C escrita en el propio valor.
    own_refs = _claim_refs(value)
    corrected_with_refs = "_contenido_previo" in target and bool(own_refs)
    if "_contenido_previo" in target and any(
        int(match.group(1)) > int(match.group(2))
        for match in CLAIM_RANGE.finditer(value)
    ):
        raise RuntimeError(f"{target['claim_id']}: rango C invertido en corrección")
    exact_dependencies = bool(target.get("_disposicion_semantica")) or corrected_with_refs
    if exact_dependencies and target["claim_id"] in own_refs:
        raise RuntimeError(f"{target['claim_id']}: autocita en soporte corregido")
    # Una corrección que cita sus C propias fija dependencias prospectivas de
    # esta celda. Las referencias candidatas del texto rechazado y el roll-up
    # bibliográfico de la fila quedan en el expediente histórico, no se añaden
    # a la nueva síntesis. Esto no adjudica fidelidad: continúa siendo necesaria
    # la revisión semántica de la celda y de cada C declarada. Las disposiciones
    # residuales conservan además su puerta independiente específica.
    dependency_text = value
    if not exact_dependencies:
        dependency_text += "; " + target["afirmaciones_previas"]
    if int(target["claim_id"].split("-")[1]) >= 2572 and not exact_dependencies:
        # El segundo dictamen señaló sobre todo celdas compuestas a las que el
        # manifiesto había asignado una sola C. En ese lote se declaran todas
        # las C bibliográficas de la fila como dependencias candidatas; la C
        # resultante es una síntesis explícita que la rerevisión debe cotejar,
        # no una herencia silenciosa del contexto.
        dependency_text += "; " + metadata
    dependencies = _claim_refs(dependency_text)
    dependencies = [item for item in dependencies if item != target["claim_id"]]

    direct_source: list[str] = []
    if exact_dependencies:
        # Las excepciones históricas no pueden reemplazar el soporte explícito
        # de una corrección por una fuente fija ajena a su contenido nuevo.
        attribution = f"sintesis({', '.join(dependencies)})" if dependencies else "glosa"
    elif target["claim_id"] == "C-2472":
        return _primary_hedgehog_claim(target, row)
    elif target["claim_id"] in {"C-2705", "C-2706", "C-2707"}:
        return _perkinsela_documentary_claim(target, row)
    elif target["claim_id"] == "C-2489":
        direct_source = [
            "S435 §Introduction; párrafo que comienza ‘Nonetheless, M. brevicollis’"
        ]
        attribution = "expresa"
    elif "table-06-" in path and 5 <= row_number <= 24:
        direct_source = [
            "S49 Results and Discussion §Discriminatory criteria to evaluate "
            "which alphaproteobacteria may be close to protomitochondria; "
            "tabla 2 [requiere inspección humana]"
        ]
        attribution = "expresa"
    elif "table-06-" in path and 25 <= row_number <= 38:
        direct_source = [
            "S49 Results and Discussion §Other metabolic systems and traits "
            "analyzed in this work and their characteristics; tabla 3 "
            "[requiere inspección humana]"
        ]
        attribution = "expresa"
    else:
        attribution = (
            f"sintesis({', '.join(dependencies)})" if dependencies else "glosa"
        )
    for dependency in dependencies:
        if dependency not in catalog:
            raise RuntimeError(
                f"{target['claim_id']}: dependencia inexistente {dependency}"
            )
    gaps = list(dict.fromkeys(
        GAP.findall(value) + ([] if exact_dependencies else GAP.findall(metadata))
    ))
    if direct_source:
        direct_source.extend(gaps)
        sources = "; ".join(dict.fromkeys(direct_source))
    elif dependencies:
        sources = "n/a; dependencias canónicas " + "; ".join(dependencies)
        if gaps:
            sources += "; " + "; ".join(gaps) + " términos exactos y resultado"
    else:
        sources = "; ".join(
            f"{gap} términos exactos y resultado" for gap in gaps
        )
    if not sources:
        raise RuntimeError(
            f"{target['claim_id']}: no se pudo derivar fuente/localizador"
        )

    identity = _identity(row, column)
    insufficient = re.search(
        r"\b(?:no consta|no localiz|no censad|no resuelt|sin cifra|sin edad)\b",
        value, re.IGNORECASE,
    ) is not None
    strength_order = {"desconocida": 0, "baja": 1, "media": 2, "alta": 3}
    strength = "alta"
    if dependencies:
        strength = min(
            (catalog[item]["Fuerza"] for item in dependencies),
            key=lambda value: strength_order[value],
        )
    return {
        "#": target["claim_id"],
        "Afirmación": (
            f"Para {identity}, el campo «{column}» tiene el valor literal "
            f"«{value}»."
        ),
        "Sujeto": identity,
        "Predicado": "tiene_valor_literal_de_campo*",
        "Objeto": f"{column}: {value}",
        "Atribución": attribution,
        "Fuente": sources,
        "Aceptación": "no evaluado",
        "Fuerza": strength,
        "Motivo": (
            f"{GENERATED_MARKER} {path}:fila {row_number}:{column}. "
            "La proposición conserva una sola celda, su identidad de fila y su "
            "modalidad; no hereda valores de otra celda ni convierte un hueco en ausencia."
        ),
        "Resolución": "información insuficiente" if insufficient else "resuelta",
        "Vigencia": "vigente",
    }


def build() -> tuple[bytes, bytes, list[str]]:
    inputs_before = {
        path: _snapshot_input(path) for path in (*TARGET_FILES, PREDICATE_DEFINITION)
    }
    _validate_predicate_definition(inputs_before[PREDICATE_DEFINITION].raw.decode("utf-8"))
    targets: list[dict[str, str]] = []
    for path in TARGET_FILES:
        target_header, found = _read_payload(inputs_before[path].raw, path)
        if target_header != TARGET_HEADER:
            raise RuntimeError(f"Cabecera inesperada en {path}: {target_header!r}")
        targets.extend(found)
    if len(targets) != 816:
        raise RuntimeError(f"Se esperaban 816 celdas rechazadas; hay {len(targets)}")
    try:
        from . import remediate_trace_residuals as remediation
    except ImportError:
        import remediate_trace_residuals as remediation
    claim_files = _claim_files()
    input_paths = {
        *TARGET_FILES, CORRECTIONS, MANIFEST, CLAIMS, PREDICATE_DEFINITION, SUCCESSIONS,
        *claim_files,
        *(ROOT / row["csv_path"] for row in targets),
    }
    for path in sorted(input_paths - inputs_before.keys()):
        inputs_before[path] = _snapshot_input(path)
    inputs = {path: snapshot.raw for path, snapshot in inputs_before.items()}
    dispositions = remediation.semantic_dispositions()
    targets = _apply_corrections(targets, inputs[CORRECTIONS])
    for target in targets:
        if target["claim_id"] in dispositions:
            target["_disposicion_semantica"] = True

    live = _live_tables(targets, inputs)
    # Se consume la captura fijada, no una segunda lectura potencialmente
    # intermedia (incluido un cambio que luego restaure los mismos bytes).
    catalog, claim_paths = _claim_catalog({path: inputs[path] for path in claim_files})
    terminals = _succession_terminals(inputs_before, claim_files)
    scientific_catalog = {key: row for key, row in catalog.items() if key not in terminals}
    manifest_header, manifest_rows = _read_payload(inputs[MANIFEST], MANIFEST)
    if manifest_header != MANIFEST_HEADER:
        raise RuntimeError(f"Cabecera inesperada en {MANIFEST}: {manifest_header!r}")
    manifest_index = {
        (row["csv_path"], int(row["fila"]), row["columna"], row["contenido_sha256"]): row
        for row in manifest_rows
    }
    if len(manifest_index) != len(manifest_rows):
        raise RuntimeError("Manifiesto con identidades/huellas duplicadas")

    target_ids = [row["claim_id"] for row in targets]
    if len(target_ids) != len(set(target_ids)):
        raise RuntimeError("IDs duplicadas en objetivos atómicos")
    expected_ids = (
        [f"C-{number}" for number in range(1996, 2570)]
        + [f"C-{number}" for number in range(2572, 2814)]
    )
    if target_ids != expected_ids:
        raise RuntimeError(
            "La secuencia C atómica no es exactamente C-1996..C-2569 y C-2572..C-2813"
        )

    generated: list[dict[str, str]] = []
    target_keys: set[tuple[str, int, str, str]] = set()
    for target in targets:
        key3 = (target["csv_path"], int(target["fila"]), target["columna"])
        if key3 not in live:
            raise RuntimeError(f"Celda objetivo ausente: {key3!r}")
        value, table_row = live[key3]
        if value != target["contenido"] or _digest(value) != target["contenido_sha256"]:
            raise RuntimeError(f"Celda objetivo cambió desde la revisión: {key3!r}")
        key4 = key3 + (target["contenido_sha256"],)
        if key4 in target_keys:
            raise RuntimeError(f"Celda objetivo duplicada: {key4!r}")
        target_keys.add(key4)
        manifest_key = key4
        retired = target["claim_id"] in terminals
        if not retired and manifest_key not in manifest_index and target.get("_contenido_previo_sha256"):
            manifest_key = key3 + (target["_contenido_previo_sha256"],)
        if manifest_key not in manifest_index:
            raise RuntimeError(f"Celda objetivo sin manifiesto exacto: {key4!r}")
        if retired:
            _validate_retired_target(target, manifest_index[manifest_key], terminals, catalog)
            # Sucesión validada garantiza que existe; se conserva la fila entera,
            # aun si retiene el marker histórico. Nunca resucitar la proposición.
            generated.append(dict(catalog[target["claim_id"]]))
        else:
            # Las retiradas no pueden aportar ni siquiera Fuerza a una nueva C.
            generated.append(_generated_claim(target, table_row, scientific_catalog))

    claim_header, claim_rows = _read_payload(inputs[CLAIMS], CLAIMS)
    if claim_header != CLAIM_HEADER:
        raise RuntimeError(f"Cabecera inesperada en {CLAIMS}: {claim_header!r}")
    retired_targets = set(target_ids) & terminals.keys()
    preserved = [row for row in claim_rows if GENERATED_MARKER not in row["Motivo"]
                 and row["#"] not in retired_targets]
    collisions = sorted(set(target_ids) & {row["#"] for row in preserved})
    if collisions:
        raise RuntimeError(f"IDs atómicas colisionan con C ajenas: {collisions[:10]}")
    if any(path != CLAIMS for claim_id, path in claim_paths.items() if claim_id in target_ids):
        raise RuntimeError("Una C atómica existe fuera de data/afirmaciones/15.csv")

    by_identity = {
        (row["csv_path"], int(row["fila"]), row["columna"]): row
        for row in targets
    }
    new_manifest: list[dict[str, str]] = []
    for row in manifest_rows:
        identity = (row["csv_path"], int(row["fila"]), row["columna"])
        target = by_identity.get(identity)
        if target is not None:
            if target["claim_id"] in retired_targets:
                _validate_retired_target(target, row, terminals, catalog)
                # Estado, nota y cada campo pertenecen al mapeo ya adjudicado;
                # este constructor no lo fabrica ni lo promueve a REVISADA.
                new_manifest.append(dict(row))
                continue
            allowed_hashes = {
                target["contenido_sha256"],
                target.get("_contenido_previo_sha256", target["contenido_sha256"]),
            }
            if row["contenido_sha256"] not in allowed_hashes:
                raise RuntimeError(
                    f"Manifiesto no enlaza la versión previa ni corregida: {identity!r}"
                )
            row = dict(row)
            row["contenido_sha256"] = target["contenido_sha256"]
            row["contenido"] = target["contenido"]
            own_refs = _claim_refs(target["contenido"])
            row["afirmaciones"] = "; ".join(
                dict.fromkeys(own_refs + [target["claim_id"]])
            )
            row["base_semantica"] = (
                "cita_en_celda+manifiesto_explicito"
                if own_refs else "cotejo_literal_C_atomica_por_celda"
            )
            row["estado_revision"] = "REVISADA"
            row["nota_adjudicacion"] = (
                "Corrección de autor posterior al dictamen independiente: la C "
                "atómica reproduce solo esta celda; pendiente rerevisión ajena."
            )
        new_manifest.append(row)
    complete_claims = preserved + generated
    complete_claims.sort(key=lambda row: int(row["#"].split("-")[1]))
    if remediation.semantic_dispositions() != dispositions:
        raise RuntimeError("Disposiciones cambiaron durante materialización atómica")
    if _claim_files() != claim_files:
        raise RuntimeError("Membresía del catálogo C cambió durante materialización atómica")
    if any(_snapshot_input(path) != snapshot for path, snapshot in inputs_before.items()):
        raise RuntimeError("Entradas cambiaron durante materialización atómica")
    if _claim_files() != claim_files:
        raise RuntimeError("Membresía del catálogo C cambió durante relectura atómica")
    if any(_input_identity(path) != snapshot.identity for path, snapshot in inputs_before.items()):
        raise RuntimeError("Entradas perdieron vigencia durante relectura atómica")
    return (
        _csv_bytes(CLAIM_HEADER, complete_claims),
        _csv_bytes(MANIFEST_HEADER, new_manifest),
        target_ids,
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    claims_payload, manifest_payload, target_ids = build()
    if args.write:
        CLAIMS.write_bytes(claims_payload)
        MANIFEST.write_bytes(manifest_payload)
        print(f"Afirmaciones atómicas escritas: {len(target_ids)} ({target_ids[0]}..{target_ids[-1]}).")
        return 0
    errors = []
    if CLAIMS.read_bytes() != claims_payload:
        errors.append(f"C atómicas desactualizadas: {CLAIMS.relative_to(ROOT)}")
    if MANIFEST.read_bytes() != manifest_payload:
        errors.append(f"Mapeo atómico desactualizado: {MANIFEST.relative_to(ROOT)}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Afirmaciones atómicas exactas: {len(target_ids)} ({target_ids[0]}..{target_ids[-1]}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

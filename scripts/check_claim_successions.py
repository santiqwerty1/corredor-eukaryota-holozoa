#!/usr/bin/env python3
"""Valida la integridad documental del CSV de sucesiones; nunca aprueba ciencia.

Contrato: docs/auditorias/PROTOCOLO_SUCESIONES_AFIRMACIONES.md. La inscripción
debe tener las cuatro columnas exactas, UTF-8, comillas y LF. Las sustitutas se
nombran explícitamente en Afirmación u Objeto de la fila retirada. Se conservan
los eslabones intermedios: no se expanden ni se reescriben las sucesiones.
La terna glosa/tiene_estado*/superada identifica un registro de retirada por
sucesión bajo este protocolo: todos esos registros deben estar inscritos; no se
reclasifican las demás proposiciones históricas o superadas.

El motivo debe estar presente, pero NO es prueba de conservación del original.
El protocolo no fija un formato verificable de archivo histórico: este control
no afirma comprobarlo, ni adjudica atomicidad, soporte, autorización o revisión.
La fecha sólo se valida sintáctica/calendáricamente, no acredita una ejecución.

Se captura y relee todo CSV del catálogo C, usado o no, junto con su membresía,
bytes e identidad del sistema de archivos. No escribe ni usa reloj/red/Git. Esta
comprobación detecta cambios durante sus lecturas, pero no constituye un bloqueo
transaccional del sistema de archivos ni garantiza estabilidad tras retornar.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import os
import re
import stat
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUCCESSIONS = Path("data/auditoria/sucesiones_afirmaciones.csv")
CLAIMS = Path("data/afirmaciones")
HEADER = ["fila_retirada", "filas_sustitutas", "motivo", "fecha"]
CLAIM_HEADER = [
    "#", "Afirmación", "Sujeto", "Predicado", "Objeto", "Atribución",
    "Fuente", "Aceptación", "Fuerza", "Motivo", "Resolución", "Vigencia",
]
CLAIM_ID = re.compile(r"C-\d{3,5}")
MENTION = re.compile(r"(?<![\w-])C-\d{3,5}(?![\w-])")
UTC = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z")


class SuccessionError(RuntimeError):
    """Contrato incompleto, incoherente o entrada que perdió vigencia."""


@dataclass(frozen=True)
class Snapshot:
    raw: bytes
    identity: tuple[int, ...]


def _local_stat(root: Path, relative: Path):
    current = root
    if relative.is_absolute() or ".." in relative.parts:
        raise SuccessionError(f"Ruta fuera del repositorio: {relative}")
    for part in relative.parts:
        current /= part
        try:
            found = current.lstat()
        except OSError as error:
            raise SuccessionError(f"Entrada ausente o inaccesible: {relative}") from error
        if stat.S_ISLNK(found.st_mode):
            raise SuccessionError(f"Symlink no permitido: {relative}")
    return found


def _identity(root: Path, relative: Path) -> tuple[int, ...]:
    found = _local_stat(root, relative)
    if not stat.S_ISREG(found.st_mode):
        raise SuccessionError(f"Entrada no regular: {relative}")
    return (found.st_dev, found.st_ino, found.st_mode, found.st_size,
            found.st_mtime_ns, found.st_ctime_ns)


def _snapshot(root: Path, relative: Path) -> Snapshot:
    before = _identity(root, relative)
    try:
        raw = (root / relative).read_bytes()
    except OSError as error:
        raise SuccessionError(f"No se pudo leer: {relative}") from error
    if _identity(root, relative) != before:
        raise SuccessionError(f"Entrada cambió durante la captura: {relative}")
    return Snapshot(raw, before)


def _claim_files(root: Path) -> tuple[Path, ...]:
    if not stat.S_ISDIR(_local_stat(root, CLAIMS).st_mode):
        raise SuccessionError("El catálogo C no es un directorio")
    paths = []

    def failed(error):
        raise SuccessionError("No se pudo enumerar el catálogo C") from error

    for directory, folders, files in os.walk(root / CLAIMS, onerror=failed):
        folders.sort()
        for folder in folders:
            relative = (Path(directory) / folder).relative_to(root)
            if not stat.S_ISDIR(_local_stat(root, relative).st_mode):
                raise SuccessionError(f"Subdirectorio C no regular: {relative}")
        paths.extend((Path(directory) / name).relative_to(root)
                     for name in sorted(files) if Path(name).suffix.lower() == ".csv")
    if not paths:
        raise SuccessionError("Catálogo C vacío")
    return tuple(sorted(paths))


def _csv_bytes(header: list[str], rows: list[dict[str, str]]) -> bytes:
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, header, quoting=csv.QUOTE_ALL, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8")


def _rows(raw: bytes, relative: Path, header: list[str]) -> list[dict[str, str]]:
    try:
        reader = csv.DictReader(io.StringIO(raw.decode("utf-8"), newline=""), strict=True)
        if reader.fieldnames != header:
            raise SuccessionError(f"Cabecera inesperada: {relative}")
        rows = list(reader)
    except (UnicodeError, csv.Error) as error:
        raise SuccessionError(f"CSV inválido: {relative}") from error
    for number, row in enumerate(rows, 2):
        if None in row or any(value is None for value in row.values()):
            raise SuccessionError(f"Número de campos inválido: {relative}:{number}")
    if relative == SUCCESSIONS and _csv_bytes(header, rows) != raw:
        raise SuccessionError("Sucesiones exige UTF-8 sin BOM, comillas y LF canónicos")
    return rows


def _valid_id(value: str) -> bool:
    return bool(CLAIM_ID.fullmatch(value)) and int(value[2:]) > 0 and value == f"C-{int(value[2:]):03d}"


def _validate_rows(inputs: dict[Path, Snapshot]) -> tuple[int, int]:
    claims = {}
    for path in sorted(inputs):
        if path == SUCCESSIONS:
            continue
        for row in _rows(inputs[path].raw, path, CLAIM_HEADER):
            key = row["#"]
            if not _valid_id(key):
                raise SuccessionError(f"ID C inválido en {path}: {key!r}")
            if key in claims:
                raise SuccessionError(f"ID C duplicado: {key}")
            claims[key] = row
    if not claims:
        raise SuccessionError("Catálogo C sin afirmaciones")
    rows = _rows(inputs[SUCCESSIONS].raw, SUCCESSIONS, HEADER)
    graph = {}
    for row in rows:
        key = row["fila_retirada"]
        if not _valid_id(key):
            raise SuccessionError(f"ID retirado inválido: {key!r}")
        if key in graph:
            raise SuccessionError(f"Sucesión duplicada: {key}")
        if key not in claims:
            raise SuccessionError(f"Retirada ausente del catálogo: {key}")
        retired = claims[key]
        if tuple(retired[field] for field in ("Atribución", "Predicado", "Vigencia")) != (
            "glosa", "tiene_estado*", "superada",
        ):
            raise SuccessionError(f"ID retirado reutilizado o sin estado de retirada: {key}")
        targets = row["filas_sustitutas"].split("; ")
        if not targets or any(not _valid_id(target) for target in targets):
            raise SuccessionError(f"Sustitutas deben ser IDs explícitos separados por '; ': {key}")
        if len(targets) != len(set(targets)):
            raise SuccessionError(f"Sustituta duplicada: {key}")
        if key in targets:
            raise SuccessionError(f"Autocita en sucesión: {key}")
        missing = sorted(set(targets) - claims.keys())
        if missing:
            raise SuccessionError(f"Sustitutas ausentes de {key}: {', '.join(missing)}")
        mentions = set(MENTION.findall(retired["Afirmación"] + "\n" + retired["Objeto"]))
        unnamed = sorted(set(targets) - mentions)
        if unnamed:
            raise SuccessionError(f"Sustitutas no nombradas en Afirmación/Objeto de {key}: {', '.join(unnamed)}")
        if not row["motivo"].strip():
            raise SuccessionError(f"Motivo ausente: {key}")
        try:
            if not UTC.fullmatch(row["fecha"]):
                raise ValueError
            datetime.strptime(row["fecha"], "%Y-%m-%dT%H:%M:%SZ")
        except ValueError as error:
            raise SuccessionError(f"Fecha UTC inválida: {key}") from error
        graph[key] = tuple(sorted(targets))

    retired_keys = {key for key, row in claims.items()
                    if tuple(row[field] for field in ("Atribución", "Predicado", "Vigencia"))
                    == ("glosa", "tiene_estado*", "superada")}
    omitted = sorted(retired_keys - graph.keys())
    if omitted:
        raise SuccessionError("Retiradas sin inscripción de sucesión: " + ", ".join(omitted))

    # DFS iterativo; destinos retirados conservan sus propias aristas históricas.
    finished = set()
    for start in sorted(graph):
        if start in finished:
            continue
        path, active = [start], {start: 0}
        stack = [iter(graph[start])]
        while stack:
            target = next(stack[-1], None)
            if target is None:
                ended = path.pop()
                active.pop(ended)
                finished.add(ended)
                stack.pop()
            elif target in active:
                raise SuccessionError("Ciclo de sucesión: " + " -> ".join(path[active[target]:] + [target]))
            elif target in graph and target not in finished:
                active[target] = len(path)
                path.append(target)
                stack.append(iter(graph[target]))
    return len(rows), len(claims)


def validate(root: Path = ROOT) -> dict:
    root = root.resolve()
    paths = _claim_files(root)
    inputs = {path: _snapshot(root, path) for path in (SUCCESSIONS, *paths)}
    count, claims = _validate_rows(inputs)
    if _claim_files(root) != paths:
        raise SuccessionError("Cambió la membresía del catálogo C")
    for path, original in inputs.items():
        if _snapshot(root, path) != original:
            raise SuccessionError(f"Entrada cambió durante la validación: {path}")
    if _claim_files(root) != paths:
        raise SuccessionError("Cambió la membresía del catálogo C durante la relectura")
    # Detecta también cambios en un archivo ya releído mientras se leía otro.
    for path, original in inputs.items():
        if _identity(root, path) != original.identity:
            raise SuccessionError(f"Entrada perdió vigencia tras su relectura: {path}")
    return {
        "resultado": "INTEGRIDAD_DOCUMENTAL_VALIDA",
        "sucesiones": count,
        "afirmaciones": claims,
        "historial_original": "NO_VERIFICADO_POR_ESTE_CONTROL",
        "aprobacion_cientifica": False,
        "entradas_sha256": {str(path): hashlib.sha256(inputs[path].raw).hexdigest()
                            for path in sorted(inputs)},
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        result = validate(args.root)
    except SuccessionError as error:
        print(f"SUCESIONES NO VÁLIDAS: {error}")
        return 1
    print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Evalúa operaciones nominales en memoria; emite parches, jamás los escribe."""
import argparse
import copy
import csv
import difflib
import hashlib
import io
import json
from datetime import datetime
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def evaluate(operations, date, include_payloads=False):
    datetime.strptime(date, "%Y-%m-%dT%H:%M:%SZ")
    before, current, headers, identities, dialects = {}, {}, {}, {}, {}

    def csv_bytes(fields, rows, quoting, ending):
        buffer = io.StringIO(newline="")
        writer = csv.DictWriter(buffer, fieldnames=fields, quoting=quoting,
                                lineterminator=ending)
        writer.writeheader()
        writer.writerows(rows)
        return buffer.getvalue().encode()

    def get(path, kind):
        if path not in before:
            file = ROOT / path
            if file.is_symlink() or not file.resolve().is_relative_to(ROOT):
                raise RuntimeError(f"Ruta no local regular: {path}")
            raw = file.read_bytes() if file.exists() else None
            before[path] = raw
            identities[path] = file.stat() if raw is not None else None
            if kind == "archivo":
                current[path] = None if raw is None else raw.decode()
            elif kind == "disposicion":
                current[path] = json.loads(raw)
            elif kind == "texto":
                current[path] = raw.decode()
            else:
                reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""))
                headers[path] = reader.fieldnames
                current[path] = list(reader)
                matches = [(q, e) for q in (csv.QUOTE_ALL, csv.QUOTE_MINIMAL)
                           for e in ("\n", "\r\n")
                           if csv_bytes(headers[path], current[path], q, e) == raw]
                if not matches:
                    raise RuntimeError(f"Serialización previa no reproducible: {path}")
                dialects[path] = matches[0]
        return current[path]

    for index, obj in enumerate(operations):
        path, old, new, kind = obj["ruta"], obj["antes"], copy.deepcopy(obj["despues"]), obj["tipo"]
        data = get(path, kind)
        label = f"operación {index} {path} {obj['origen']}"
        if kind == "archivo":
            if data != old:
                raise RuntimeError(f"Archivo previo no exacto: {label}")
            current[path] = new
        elif kind == "texto":
            if not old or data.count(old) != 1:
                raise RuntimeError(f"Fragmento previo no único: {label}")
            current[path] = data.replace(old, new, 1)
        elif kind == "disposicion":
            if data["version"] != 1 or old is not None:
                raise RuntimeError(f"Contrato de disposición inválido: {label}")
            if any(r["claim_id"] == new["claim_id"] for r in data["disposiciones"]):
                raise RuntimeError(f"Disposición ya existe: {label}")
            data["disposiciones"].append(new)
        else:
            if kind == "sucesion":
                if new["fecha"] is not None:
                    raise RuntimeError(f"Fecha prospectiva prefijada: {label}")
                new["fecha"] = date
                if any(r["fila_retirada"] == new["fila_retirada"] for r in data):
                    raise RuntimeError(f"Sucesión ya inscrita: {label}")
            news = new if kind == "filas" else [new]
            if any(set(r) != set(headers[path]) for r in news):
                raise RuntimeError(f"Columnas distintas: {label}")
            if old is None:
                if any(r in data for r in news):
                    raise RuntimeError(f"Alta idéntica ya existe: {label}")
                if path.startswith("data/afirmaciones/") and any(
                        existing["#"] == r["#"] for existing in data for r in news):
                    raise RuntimeError(f"ID C existente en alta: {label}")
                data.extend(news)
            else:
                indexes = [i for i, r in enumerate(data) if r == old]
                if len(indexes) != 1:
                    raise RuntimeError(f"Fila previa no única ({len(indexes)}): {label}")
                offset = indexes[0]
                data[offset:offset + 1] = news

    result = []
    for path in sorted(current):
        data = current[path]
        if path in headers:
            if path.startswith("data/afirmaciones/"):
                data.sort(key=lambda r: int(r["#"][2:]))
                if len({r["#"] for r in data}) != len(data):
                    raise RuntimeError(f"C duplicadas: {path}")
            raw = csv_bytes(headers[path], data, *dialects[path])
        elif isinstance(data, dict):
            raw = (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode()
        else:
            raw = data.encode()
        original = before[path]
        file = ROOT / path
        if (file.exists() != (original is not None)
                or (original is not None and (file.read_bytes() != original or file.stat() != identities[path]))):
            raise RuntimeError(f"Entrada cambió durante el plan: {path}")
        if raw == original:
            continue
        if original is None:
            patch = f"*** Add File: {ROOT / path}\n" + "".join("+" + line for line in raw.decode().splitlines(keepends=True))
        else:
            delta = list(difflib.unified_diff(original.decode().splitlines(keepends=True),
                                             raw.decode().splitlines(keepends=True), n=3))[2:]
            patch = f"*** Update File: {ROOT / path}\n" + "".join(
                "@@\n" if line.startswith("@@ ") else line for line in delta)
        result.append({"ruta": path, "sha256_antes": digest(original) if original is not None else None,
                       "sha256_despues": digest(raw), "bytes_despues": len(raw),
                       "patch": "*** Begin Patch\n" + patch + "*** End Patch\n"})
        if include_payloads:
            result[-1]["contenido_despues"] = raw.decode()
    return {"fecha_plan_utc": date, "operaciones": len(operations), "archivos": result,
            "limite": "Solo materialización prospectiva en memoria; no aprobación ni escritura canónica"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--fecha-utc", required=True)
    parser.add_argument("--patch-path")
    parser.add_argument("--solo-resumen", action="store_true")
    args = parser.parse_args()
    from plan_integracion_s10_c1664_dtl_20260927 import plan
    result = evaluate(plan(), args.fecha_utc)
    if args.patch_path:
        print(next(x["patch"] for x in result["archivos"] if x["ruta"] == args.patch_path), end="")
    else:
        if args.solo_resumen:
            for obj in result["archivos"]:
                obj["bytes_patch"] = len(obj.pop("patch").encode())
        print(json.dumps(result, ensure_ascii=False, indent=2))

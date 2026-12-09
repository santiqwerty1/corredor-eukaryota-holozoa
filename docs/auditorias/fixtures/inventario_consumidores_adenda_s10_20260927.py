"""Inventario independiente de consumidores C-2598/C-2601/C-2612, sólo lectura.

Expande rangos completos y abreviados; registra ocurrencias exactas y claves
JSON. No ejecuta comandos contenidos en celdas ni propone sustituciones.
"""
import csv
import hashlib
import io
import json
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TARGETS = {2598, 2601, 2612}
RANGES = re.compile(r"\bC-(\d{1,5})\s*[-–—]\s*(?:C-)?(\d{1,5})\b")
SINGLE = re.compile(r"\bC-(\d{1,5})\b")
CORE_AUDITS = (
    "matriz_afirmaciones_2026-08-08.csv",
    "matriz_fuentes_2026-08-08.csv",
    "matriz_requisitos_2026-08-08.csv",
    "mapa_claves_inicial_final_2026-08-08.csv",
    "matriz_trazabilidad_contenido_2026-08-08.csv",
    "registro_busquedas_2026-08-08.csv",
    "segunda_revision_2026-08-08.csv",
    "revision_manual_requisitos_2026-08-08.csv",
    "delta_apendices_2026-08-08.csv",
)

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def row_digest(value):
    return digest((json.dumps(value, ensure_ascii=False, sort_keys=True,
                              separators=(",", ":")) + "\n").encode())

def occurrences(text):
    found, occupied = [], []
    for m in RANGES.finditer(text):
        first, last = map(int, m.groups())
        occupied.append(m.span())
        matches = sorted(n for n in TARGETS if first <= n <= last)
        if matches:
            found.append({"inicio": m.start(), "fin": m.end(), "literal": m[0],
                          "tipo": "RANGO", "destinos": [f"C-{n:03d}" for n in matches]})
    for m in SINGLE.finditer(text):
        if int(m[1]) in TARGETS and not any(a <= m.start() < b for a, b in occupied):
            found.append({"inicio": m.start(), "fin": m.end(), "literal": m[0],
                          "tipo": "DIRECTA", "destinos": [f"C-{int(m[1]):03d}"]})
    return sorted(found, key=lambda x: x["inicio"])

def identity(row, number):
    for key in ("id_afirmacion", "claim_id", "id_requisito", "id_magnitud",
                "clave", "clave_inicial", "id_revision", "magnitud",
                "etiqueta preferida", "control", "#"):
        if row.get(key):
            return key + "=" + row[key]
    if row.get("csv_path"):
        return "|".join(row.get(x, "") for x in ("csv_path", "fila", "columna"))
    if row.get("ruta"):
        return "|".join(row.get(x, "") for x in ("ruta", "fila_csv", "campo"))
    return "fila=" + str(number)

paths = sorted(set(
    list((ROOT / "data").rglob("*.csv"))
    + list((ROOT / "data").rglob("*.json"))
    + list((ROOT / "docs/secciones").glob("*.md"))
    + list((ROOT / "docs/auditorias/controles_requisitos").glob("*.csv"))
    + [ROOT / "docs/auditorias" / n for n in CORE_AUDITS
       if (ROOT / "docs/auditorias" / n).exists()]
))
before = {p.relative_to(ROOT).as_posix(): p.read_bytes() for p in paths}
records = []
for path, raw in before.items():
    text = raw.decode("utf-8-sig")
    if path.endswith(".csv"):
        reader = csv.DictReader(io.StringIO(text, newline=""))
        for number, row in enumerate(reader, 2):
            matched = {k: {"texto": value, "ocurrencias": occurrences(value)}
                       for k, value in row.items() if k and value and occurrences(value)}
            if matched:
                records.append({"ruta": path, "tipo": "CSV", "fila_csv": number,
                                "identidad": identity(row, number),
                                "sha256_fila_json_lf": row_digest(row),
                                "contexto": row, "campos": matched})
    elif path.endswith(".md"):
        for number, line in enumerate(text.splitlines(), 1):
            matches = occurrences(line)
            if matches:
                records.append({"ruta": path, "tipo": "MD", "linea": number,
                                "identidad": "linea=" + str(number),
                                "sha256_linea_lf": digest((line + "\n").encode()),
                                "texto": line, "ocurrencias": matches})
    else:
        def walk(value, pointer=""):
            if isinstance(value, dict):
                for key, item in value.items():
                    ptr = pointer + "/" + key.replace("~", "~0").replace("/", "~1")
                    if occurrences(key):
                        records.append({"ruta": path, "tipo": "JSON_CLAVE",
                                        "identidad": ptr, "sha256_valor_json_lf": row_digest(item),
                                        "texto": key, "ocurrencias": occurrences(key)})
                    walk(item, ptr)
            elif isinstance(value, list):
                for i, item in enumerate(value):
                    walk(item, pointer + "/" + str(i))
            elif isinstance(value, str) and occurrences(value):
                records.append({"ruta": path, "tipo": "JSON_VALOR",
                                "identidad": pointer, "texto": value,
                                "ocurrencias": occurrences(value),
                                "sha256_valor_json_lf": row_digest(value)})
        walk(json.loads(text))
after = {p.relative_to(ROOT).as_posix(): digest(p.read_bytes()) for p in paths}
result = {"version": 1, "fecha_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
          "objetivos": ["C-2598", "C-2601", "C-2612"],
          "regla": "Rangos C completos/abreviados ASCII/en/em-dash; offsets Python Unicode. Las coincidencias son inventario, no decisiones de retarget.",
          "scope": "data/**/*.csv, data/**/*.json, docs/secciones/*.md, nueve matrices operativas explícitas si existen, y controles_requisitos/*.csv. No archive/, exports/ ni expedientes históricos/propuestas sueltas de docs/auditorias.",
          "archivos": len(paths), "huellas_antes": {p: digest(v) for p, v in before.items()},
          "huellas_despues": after,
          "entradas_estables": all(digest(before[p]) == after[p] for p in before),
          "conteo_por_ruta": dict(sorted(Counter(x["ruta"] for x in records).items())),
          "registros": records}
if "--summary" in sys.argv:
    result["numero_registros"] = len(records)
    result.pop("registros")
elif "--slice" in sys.argv:
    at = sys.argv.index("--slice")
    start, end = map(int, sys.argv[at + 1:at + 3])
    result = {"fecha_utc": result["fecha_utc"], "inicio": start, "fin": end,
              "entradas_estables": result["entradas_estables"],
              "registros": records[start:end]}
print(json.dumps(result, ensure_ascii=False, separators=(",", ":")))

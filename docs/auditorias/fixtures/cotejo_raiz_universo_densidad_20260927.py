#!/usr/bin/env python3
"""Coteja literales/membresía del inventario; no adjudica densidad o ciencia."""
import collections
import csv
import hashlib
import io
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / "docs/auditorias/inventario_autor_universo_densidad_2026-09-27"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def objsha(obj):
    return sha((json.dumps(obj, ensure_ascii=False, sort_keys=True,
                           separators=(",", ":")) + "\n").encode())


def main():
    start = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    captured = {}
    checks = collections.Counter()

    def read(p):
        if p not in captured:
            before = p.stat()
            raw = p.read_bytes()
            assert before == p.stat(), p
            captured[p] = (raw, before)
        return captured[p][0]

    def check(category, truth, locator):
        checks[category] += 1
        if not truth:
            raise AssertionError((category, locator))

    raw_index = read(BASE / "indice.json")
    check("huella_indice", sha(raw_index) == "d723fe70ed78cf1b212028c07243f8f5903206b7eee0c55ed13d56002cf5fbd1", "indice")
    inv = json.loads(raw_index)
    families = collections.defaultdict(list)
    check("membresia_partes", {p.name for p in BASE.glob("*.json")} == {"indice.json", *(p["ruta_relativa"] for p in inv["partes"])}, "74 partes exactas")
    for part in inv["partes"]:
        raw = read(BASE / part["ruta_relativa"])
        check("huella_parte", sha(raw) == part["sha256_bytes"], part["ruta_relativa"])
        data = json.loads(raw)
        families[data["familia"]].extend(data["elementos"])
    for item in inv["archivos"]:
        raw = read(ROOT / item["ruta"])
        check("entrada_actual", sha(raw) == item["sha256"] and len(raw) == item["bytes"], item["ruta"])

    order = [s.strip() for s in read(ROOT / "docs/order.txt").decode().splitlines() if s.strip()]
    entries = json.loads(read(ROOT / "data/table_index.json"))["tables"]
    entry_by_id = {e["id"]: e for e in entries}
    check("orden", order == inv["orden"] and len(order) == len(set(order)), "order")
    actual_templates = sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / "docs/secciones").glob("*.md"))
    check("membresia_plantillas", sorted(order) == actual_templates == inv["membresia_templates"], "secciones")
    actual_csv = {p.relative_to(ROOT).as_posix() for d in ("afirmaciones", "apendices", "busquedas_negativas", "tablas") for p in (ROOT / "data" / d).rglob("*.csv")}
    check("membresia_csv", actual_csv == {e["csv_path"] for e in entries}, "CSV no indexados")
    check("orden_plantillas_inventariadas", [p["ruta"] for p in families["plantillas"]] == order, "shards")
    placeholder = re.compile(r"<!-- TABLE:([a-z0-9-]+) -->")
    expected_occurrences = []
    totals = collections.Counter()
    for file_number, template in enumerate(families["plantillas"]):
        path = template["ruta"]
        raw = read(ROOT / path)
        text = raw.decode()
        units = template["unidades_linea"]
        check("plantilla_bytes", "".join(u["literal"] for u in units).encode() == raw, path)
        check("plantilla_hash", template["sha256_bytes"] == sha(raw), path)
        uoffset = boffset = 0
        for lineno, unit in enumerate(units, 1):
            literal = unit["literal"]
            expected = {"id": f"{file_number:02d}:L{lineno}", "ruta": path, "orden_archivo": file_number,
                        "linea": lineno, "localizador": f"L{lineno}", "inicio_unicode_archivo": uoffset,
                        "fin_unicode_archivo": uoffset + len(literal), "inicio_byte_utf8": boffset,
                        "fin_byte_utf8": boffset + len(literal.encode()), "sha256_literal_bytes": sha(literal.encode())}
            for key, value in expected.items():
                check("coordenada_literal_plantilla", unit[key] == value, f"{path}:{lineno}:{key}")
            uoffset += len(literal)
            boffset += len(literal.encode())
        totals["lineas"] += len(units)
        totals["bytes_plantillas"] += len(raw)
        for local_number, match in enumerate(placeholder.finditer(text)):
            expected_occurrences.append((f"{file_number:02d}:TABLE:{local_number}", match[1], path,
                                         text.count("\n", 0, match.start()) + 1, match.start(), match.end(), match[0]))

    decoded_csv = {}
    grouped = collections.defaultdict(list)
    for item in families["tablas"]:
        grouped[item["id_tabla"]].append(item)
    check("tablas_exactas", set(grouped) == set(entry_by_id), "índice vs shards")
    for table_id, entry in entry_by_id.items():
        path = entry["csv_path"]
        raw = read(ROOT / path)
        reader = csv.reader(io.StringIO(raw.decode(), newline=""))
        expected_rows = []
        previous = 0
        for num, values in enumerate(reader, 1):
            expected_rows.append({"fila_csv_incluida_cabecera": num, "linea_fisica_inicio": previous + 1,
                                  "linea_fisica_fin": reader.line_num, "sha256_valores": objsha(values), "valores": values})
            previous = reader.line_num
        parts = grouped[table_id]
        listed = [r for part in parts for r in part["filas"]]
        check("filas_csv_exactas", listed == expected_rows, path)
        for part in parts:
            check("metadatos_csv", part["entrada_indice"] == entry and part["ruta"] == path and part["sha256_bytes"] == sha(raw), path)
            check("intervalo_shard", part["intervalo_filas_incluidas"] == [part["filas"][0]["fila_csv_incluida_cabecera"], part["filas"][-1]["fila_csv_incluida_cabecera"]], path)
        for a, b in zip(listed, expected_rows, strict=True):
            for actual, expected in zip(a["valores"], b["valores"], strict=True):
                check("valor_celda_individual", actual == expected, path)
        decoded_csv[path] = [r["valores"] for r in expected_rows]
        totals["filas_csv_datos"] += len(expected_rows) - 1
        totals["celdas_con_cabeceras"] += sum(len(r["valores"]) for r in expected_rows)

    observed_occurrences = [(o["id_ocurrencia"], o["id_tabla"], o["ruta_plantilla"], o["linea"], o["inicio_unicode_archivo"], o["fin_unicode_archivo"], o["literal"]) for o in inv["ocurrencias_tabla"]]
    check("ocurrencias_exactas", observed_occurrences == expected_occurrences, "plantillas")
    check("ocurrencia_unica_por_tabla", collections.Counter(x[1] for x in expected_occurrences) == collections.Counter(entry_by_id.keys()), "97")

    def projection(entry, mode):
        header, *rows = decoded_csv[entry["csv_path"]]
        if mode == "full" or entry["readable_policy"] == "inline":
            def cell(s): return s.replace("|", r"\|").replace("\r\n", "<br>").replace("\n", "<br>")
            def line(r): return "| " + " | ".join(cell(c) for c in r) + " |"
            return "\n".join([line(header), line(["---"] * len(header)), *(line(r) for r in rows)])
        label = {"claims": "Registro de afirmaciones", "appendix": "Apéndice procesable", "negative": "Búsquedas negativas"}.get(entry["category"], "Datos procesables")
        return f"> **{label}:** [{entry['csv_path']}](../{entry['csv_path']}) ({len(rows)} filas; {len(header)} columnas). La versión autocontenida reproduce aquí la tabla Markdown generada desde ese CSV."

    for occurrence in inv["ocurrencias_tabla"]:
        entry = entry_by_id[occurrence["id_tabla"]]
        for mode, stored in occurrence["proyecciones"].items():
            text = projection(entry, mode)
            check("proyeccion_placeholder", sha(text.encode()) == stored["sha256_texto"] and len(text) == stored["caracteres"], occurrence["id_ocurrencia"] + mode)
            if "literal_texto_sintetico" in stored:
                check("literal_sintetico", text == stored["literal_texto_sintetico"], occurrence["id_ocurrencia"])
                totals["textos_sinteticos"] += 1
    reports = []
    for stored in inv["cotejo_informes_derivados"]:
        chunks = [placeholder.sub(lambda m: projection(entry_by_id[m[1]], stored["modo"]), read(ROOT / p).decode()).rstrip() for p in order]
        expected = ("\n\n".join(chunks).rstrip() + "\n").encode()
        actual = read(ROOT / stored["ruta"])
        check("informe_proyectado", sha(expected) == stored["sha256_bytes_regenerados_en_memoria"] and len(expected) == stored["bytes_regenerados"], stored["ruta"])
        check("informe_observado", sha(actual) == stored["sha256_bytes_observados"] and (actual == expected) == stored["coincide_con_proyeccion_actual"], stored["ruta"])
        reports.append({"ruta": stored["ruta"], "sha256_proyeccion_propia": sha(expected), "sha256_observado": sha(actual), "desfase_bytes": len(expected) - len(actual)})
    for p, (raw, identity) in captured.items():
        check("entrada_relectura_final", p.read_bytes() == raw and p.stat() == identity, p.as_posix())
    for p, (_, identity) in captured.items():
        check("barrido_final_identidades", p.stat() == identity, p.as_posix())
    result = {"tipo": "COTEJO_INDEPENDIENTE_COBERTURA_LITERAL_NO_CENSO_SEMANTICO", "revisor": "/root", "inicio_utc": start,
              "fin_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "indice_sha256": sha(raw_index),
              "comprobaciones_por_tipo": dict(checks), "comprobaciones": sum(checks.values()), "fallos": 0,
              "totales": dict(totals), "archivos_capturados": len(captured), "informes": reports,
              "limites": ["No utiliza generador autoral para reconstruir unidades ni textos esperados.",
                          "No clasifica tipos semánticos, no aprueba fronteras, NO_APLICA, densidad o apoyo científico.",
                          "La proyección propia reproduce el formato del renderer leído; no certifica su seguridad o corrección universal.",
                          "La cobertura vale para estos bytes y membresías, no para una futura edición silenciosa."]}
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

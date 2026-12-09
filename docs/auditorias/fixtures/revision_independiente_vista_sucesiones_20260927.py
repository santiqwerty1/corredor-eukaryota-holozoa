"""Cotejo independiente de una vista editorial; no escribe el corpus vivo."""
import csv
import hashlib
import io
import json
import re
import sys
import tempfile
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
from scripts import audit_full

PROPOSAL = "docs/auditorias/PROPUESTA_AUTOR_VISTA_SUCESIONES_2026-09-27.json"
PROPOSAL_SHA = "16e915adf59cee9100515742fe8c83076b2e1f5d40f6bd13c322dbc2f6fe6d6b"
SECTION = "docs/secciones/001-00-0-convenciones-probatorias-y-taxonomicas.md"
SUCCESSIONS = "data/auditoria/sucesiones_afirmaciones.csv"
IDS = ["C-029", "C-030", "C-034", "C-681", "C-1581", "C-1664",
       "C-2468", "C-2469", "C-2474", "C-2475", "C-2598", "C-2601",
       "C-2612", "C-2708", "C-2709"]


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def row_sha(row):
    return sha((json.dumps(row, ensure_ascii=False, sort_keys=True,
                           separators=(",", ":")) + "\n").encode())


def rows(raw):
    return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline="")))


def main():
    started = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    captured, checks = {}, []

    def read(path):
        raw = (ROOT / path).read_bytes()
        if path in captured and captured[path] != raw:
            raise ValueError("Entrada cambiada: " + path)
        captured[path] = raw
        return raw

    def check(name, passed):
        checks.append({"id": name, "pass": bool(passed)})

    proposal = json.loads(read(PROPOSAL))
    check("propuesta_fija", sha(captured[PROPOSAL]) == PROPOSAL_SHA)
    for path, expected in proposal["snapshot"].items():
        check("snapshot:" + path, sha(read(path)) == expected)
    for path in ("scripts/audit_full.py", "scripts/claim_dependency_graph.py",
                 "scripts/audit_chronology.py"):
        read(path)
    index = json.loads(read("data/table_index.json"))
    sections = [line.strip() for line in read("docs/order.txt").decode().splitlines() if line.strip()]
    for path in sections:
        read(path)
    for table in index["tables"]:
        read(table["csv_path"])
    read("data/auditoria/mapeo_celdas_afirmaciones.csv")
    claims = [row for table in index["tables"] if table["category"] == "claims"
              for row in rows(captured[table["csv_path"]])]
    by_id = {row["#"]: row for row in claims}
    successions = rows(captured[SUCCESSIONS])
    check("claves_C_unicas", len(claims) == len(by_id))
    check("quince_sucesiones_exactas", sorted([row["fila_retirada"] for row in successions], key=lambda k: int(k[2:])) == IDS)
    check("quince_fundamentos_exactos", [item["fila_C"]["#"] for item in proposal["fundamento_nominal"]] == IDS)
    check("una_operacion_textual", len(proposal["operaciones"]) == 1)
    operation = proposal["operaciones"][0]
    check("operacion_seccion0", operation["tipo"] == "texto" and operation["ruta"] == SECTION)
    old_text = captured[SECTION].decode()
    check("ancla_unica", old_text.count(operation["antes"]) == 1)
    check("sin_subapartado_previo", "### 0.0.4." not in old_text)
    new_text = old_text.replace(operation["antes"], operation["despues"], 1)
    expected_insert = "### 0.0.4. Sucesiones documentadas de filas\n\n"
    objects = []
    for item in proposal["fundamento_nominal"]:
        key, row = item["fila_C"]["#"], item["fila_C"]
        check(key + ":C_completa_exacta", by_id[key] == row)
        check(key + ":fila_en_ruta_exacta", rows(captured[item["ruta_C"]]).count(row) == 1)
        check(key + ":huella_fila_LF", row_sha(row) == item["sha256_fila_C_json_lf"])
        succession = item["fila_sucesion"]
        check(key + ":sucesion_completa_exacta", successions.count(succession) == 1)
        successors = re.findall(r"C-\d+", succession["filas_sustitutas"])
        check(key + ":sucesoras_existentes_y_distintas", len(successors) == len(set(successors)) and all(c in by_id and c != key for c in successors))
        check(key + ":sucesoras_no_retiradas", all(by_id[c]["Vigencia"] != "superada" for c in successors))
        mention_ids = set(re.findall(r"C-\d+", row["Afirmación"])) - {key}
        check(key + ":texto_registro_enumera_sucesoras", mention_ids == set(successors))
        check(key + ":glosa_superada_sin_fuenteS", row["Atribución"] == "glosa" and row["Vigencia"] == "superada" and row["Predicado"] == "tiene_estado*" and not re.search(r"\bS\d+\b", row["Fuente"]))
        if key == "C-1581":
            history_path = "data/auditoria/historial_afirmaciones/C-1581_2026-09-27.csv"
            historical = rows(read(history_path))
            check(key + ":historial_documental_no_bibliografico", len(historical) == 1 and row_sha(historical[0]) == "9bdb1a21bbf293aed15a0e5a71b4bc62ac893567a672da0f7a356d3fd3f0ce16" and row["Fuente"].startswith("n/a; historial íntegro en " + history_path + ";"))
        literal = row["Afirmación"] + " [" + key + "; glosa documental de sucesión]"
        check(key + ":parrafo_literal_unico", operation["despues"].count(literal) == 1)
        expected_insert += literal + "\n\n"
        objects.append({"clave": key, "ruta_C": item["ruta_C"], "fila_C_sha256_json_lf": row_sha(row),
                        "fila_sucesion_sha256_json_lf": row_sha(succession), "sustitutas": successors,
                        "parrafo_exacto": literal, "linea_prospectiva": new_text.splitlines().index(literal) + 1})
    expected_insert += operation["antes"]
    check("delta_solo_quince_literales_y_rotulo", operation["despues"] == expected_insert)
    check("resto_seccion_identico", new_text.replace(operation["despues"], operation["antes"], 1) == old_text)
    check("C1990_fuera_delta", "C-1990" not in operation["despues"])

    private = Path(tempfile.mkdtemp(prefix="vista-sucesiones-independiente-20260927."))
    for path, raw in captured.items():
        target = private / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(raw)
    ctx = audit_full.AuditContext(private)
    before, after, repeat = [], [], []
    audit_full.audit_claim_bidirectionality(ctx, before, set(by_id))
    (private / SECTION).write_text(new_text, encoding="utf-8")
    audit_full.audit_claim_bidirectionality(ctx, after, set(by_id))
    audit_full.audit_claim_bidirectionality(ctx, repeat, set(by_id))
    removed = sorted(set(f.key for f in before) - set(f.key for f in after), key=lambda k: int(k[2:]))
    check("AF140_todos_registros_citados_despues", not (set(IDS) & {f.key for f in after}))
    check("AF140_sin_supresion_ajena", after == [f for f in before if f.key not in IDS])
    check("AF140_repetible", repeat == after)
    for path, raw in captured.items():
        check("entrada_viva_intacta:" + path, (ROOT / path).read_bytes() == raw)
        if path != SECTION:
            check("copia_sin_cambios:" + path, (private / path).read_bytes() == raw)
    result = {"tipo": "COTEJO_INDEPENDIENTE_EDITORIAL_VISTA_SUCESIONES",
              "revisor": "/root/verificacion_fuentes_nuevas", "fecha_inicio_utc": started,
              "fecha_fin_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
              "propuesta": {"ruta": PROPOSAL, "sha256": PROPOSAL_SHA},
              "fixture_sha256": sha(Path(__file__).read_bytes()),
              "entradas_sha256": {p: sha(b) for p, b in sorted(captured.items())},
              "seccion_antes_sha256": sha(captured[SECTION]), "seccion_despues_sha256": sha(new_text.encode()),
              "copia_privada": str(private), "objetos": objects,
              "AF140_antes": [asdict(f) for f in before], "AF140_despues": [asdict(f) for f in after],
              "AF140_retirados_por_la_vista": removed,
              "comprobaciones": checks, "total": len(checks), "fallos": [c for c in checks if not c["pass"]],
              "limite": "Pruebas documentales/editoriales. No adjudican la ciencia de las sustitutas ni censo o controles globales."}
    output = Path(sys.argv[1])
    if not str(output.resolve()).startswith("/tmp/"):
        raise ValueError("La evidencia de ejecución debe escribirse inicialmente en /tmp")
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"resultado": str(output), "total": result["total"], "fallos": result["fallos"],
                      "AF140_antes": [f.key for f in before], "AF140_despues": [f.key for f in after]}, ensure_ascii=False))
    return bool(result["fallos"])


if __name__ == "__main__":
    raise SystemExit(main())

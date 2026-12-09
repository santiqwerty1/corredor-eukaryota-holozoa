"""Comprobaciones autorales de ligaduras; no dictamen ni integración científica."""
import csv
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from scripts import build_atomic_cell_claims as atomic

PROPOSAL = ROOT / "docs/auditorias/PROPUESTA_AUTOR_S10_C028_C036_V3_2026-09-27.json"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def rowhash(row):
    return sha((json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode())


def csvrows(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def main():
    p = json.loads(PROPOSAL.read_bytes())
    evidence_path = ROOT / p["evidencia_autor"]["ruta"]
    e = json.loads(evidence_path.read_bytes())
    checks, failures = [], []

    def check(kind, key, truth):
        checks.append((kind, key))
        if not truth:
            failures.append({"tipo": kind, "id": key})

    paths = set(p["huellas_base"]) | set(p["fuentes"]) | {
        str(PROPOSAL), str(evidence_path), str(Path(__file__)),
        p["codigo_constructor"]["ruta"],
    }
    before = {name: sha((ROOT / name).read_bytes()) for name in sorted(paths)}
    for name, expected in p["huellas_base"].items():
        check("archivo_base", name, before[name] == expected)
    check("evidencia", str(evidence_path), before[str(evidence_path)] == p["evidencia_autor"]["sha256"])
    check("constructor", "sha", before[p["codigo_constructor"]["ruta"]] == p["codigo_constructor"]["sha256"])
    for name, info in p["fuentes"].items():
        check("fuente", name, before[name] == info["sha256"] and (ROOT / name).stat().st_size == info["bytes"])
    current, _ = atomic._claim_catalog()
    future = dict(current)
    for obj in p["objetos"] + p["materializacion_atomica_prospectiva"]:
        old, new = obj["antes"], obj["despues"]
        key = obj["tipo"] + ":" + obj["identidad"]
        check("hash_antes", key, obj["sha256_antes"] == (None if old is None else rowhash(old)))
        check("hash_despues", key, obj["sha256_despues"] == rowhash(new))
        if old is not None:
            live = csvrows(obj["ruta"]) if obj["ruta"].endswith(".csv") else (ROOT / obj["ruta"]).read_text()
            check("antes_vivo", key, sum(x == old for x in live) == 1 if isinstance(live, list) else live.count(old) == 1)
        if "campos_modificados" in obj:
            check("campos_modificados", key, obj["campos_modificados"] == [k for k in old if old[k] != new[k]])
        if obj["tipo"] in {"C", "C_ALTA", "C_ATOMICA_VISTA_PROSPECTIVA"}:
            check("esquema_C", key, list(new) == atomic.CLAIM_HEADER)
            if obj["tipo"] == "C_ALTA":
                check("ID_nuevo", key, obj["identidad"] not in current)
            future[obj["identidad"]] = new
    for obj in p["conservados"]:
        check("conservada", obj["identidad"], current[obj["identidad"]] == obj["fila"])
    for obj in e["C_propuestas"]:
        check("evidencia_C", obj["identidad"], future[obj["identidad"]] == obj["fila"] and rowhash(obj["fila"]) == obj["sha256"])
    tables = {o["fila_csv"]: o for o in p["objetos"] if o["tipo"].startswith("TABLA")}
    for m in p["mapeos_propuestos"]:
        old, new = m["antes"], m["despues"]
        check("mapa_antes", m["identidad"], sum(x == old for x in csvrows(m["ruta"])) == 1)
        check("mapa_hashes", m["identidad"], m["sha256_antes"] == rowhash(old) and m["sha256_despues"] == rowhash(new))
        check("mapa_celda", m["identidad"], new["contenido"] == tables[int(new["fila"])]["despues"][new["columna"]] and new["contenido_sha256"] == atomic._digest(new["contenido"]))
        check("mapa_claves", m["identidad"], all(k in future for k in atomic._claim_refs(new["afirmaciones"])))
    originals = {r["claim_id"]: r for path in atomic.TARGET_FILES for r in atomic._read(path)[1]}
    previews = {o["identidad"]: o["despues"] for o in p["materializacion_atomica_prospectiva"]}
    for c in p["correcciones_celdas_propuestas"]:
        key = c["claim_id"]
        target = dict(originals[key])
        check("correccion_previa", key, target["contenido"] == c["contenido_previo"] and target["contenido_sha256"] == c["contenido_previo_sha256"])
        check("correccion_nueva", key, c["contenido_corregido_sha256"] == atomic._digest(c["contenido_corregido"]) and c["contenido_corregido"] == tables[int(c["fila"])]["despues"][c["columna"]])
        target.update(_contenido_previo=target["contenido"], contenido=c["contenido_corregido"], contenido_sha256=c["contenido_corregido_sha256"])
        check("atomica_exacta_constructor", key, previews[key] == atomic._generated_claim(target, tables[int(c["fila"])]["despues"], future))
        check("sin_dependencia_retirada", key, not set(atomic._claim_refs(previews[key]["Atribución"])) & {"C-029", "C-030", "C-034"})
    for d in p["disposiciones_propuestas"]:
        check("disposicion_sin_firma", d["claim_id"], d["revision_independiente"] is None)
        check("disposicion_evidencia", d["claim_id"], d["evidencia_autor"] == p["evidencia_autor"])
        for key, digest in d["afirmaciones_soporte"].items():
            check("disposicion_soporte", d["claim_id"] + ":" + key, rowhash(future[key]) == digest and future[key]["Atribución"] == "expresa")
    history = json.loads((ROOT / p["historial_originales"]["ruta"]).read_bytes())
    for s in p["sucesiones_propuestas"]:
        key = s["fila_retirada"]
        original = next(x for x in history["transiciones"] if x["fila_retirada"] == key)
        check("original_integro", key, original["original_integro"] == current[key] and original["sha256_original"] == rowhash(current[key]))
        check("registro_superado", key, (future[key]["Atribución"], future[key]["Predicado"], future[key]["Vigencia"]) == ("glosa", "tiene_estado*", "superada"))
        check("sucesion_propuesta_no_fechada", key, s["fecha"] is None)
        check("sustitutas_expresas_nuevas", key, all(k not in current and future[k]["Atribución"] == "expresa" for k in s["filas_sustitutas"].split("; ")))
    xml = ET.parse(ROOT / next(path for path in p["fuentes"] if path.endswith(".xml"))).getroot()
    supplement = next(path for path in p["fuentes"] if path.startswith("/tmp/"))
    for key, info in p["pasajes"].items():
        if key.startswith("supl_pdf_"):
            page = key.rsplit("_", 1)[-1]
            raw = subprocess.run(["pdftotext", "-layout", "-f", page, "-l", page, supplement, "-"], capture_output=True, check=True).stdout.decode()
        else:
            raw = "".join(xml.find(f'.//*[@id="{key}"]').itertext())
        check("pasaje", key, atomic._digest(" ".join(raw.split())) == info["sha256"])
    for claim_id, element_id in (("C-035", "P19"), ("C-2897", "F3")):
        passage = " ".join("".join(xml.find(f'.//*[@id="{element_id}"]').itertext()).split())
        literals = re.findall("«([^»]+)»", future[claim_id]["Fuente"])
        check("literal_primario", claim_id, bool(literals) and all(literal in passage for literal in literals))
    check("inputs_estables", "todos", before == {name: sha((ROOT / name).read_bytes()) for name in sorted(paths)})
    print(json.dumps({"rol": "COTEJO_AUTORAL_NO_DICTAMEN", "utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "propuesta_sha256": before[str(PROPOSAL)], "evidencia_sha256": before[str(evidence_path)], "comprobaciones": len(checks), "fallos": failures, "cobertura": e["componentes_del_lote"], "consumidor_residual_real_ejecutado": False}, ensure_ascii=False))
    return bool(failures)


if __name__ == "__main__":
    raise SystemExit(main())

"""Cotejo documental independiente; sólo lectura, sin aprobación científica.

No importa el constructor ni ejecuta el consumidor contra archivos futuros.
"""
import csv
import hashlib
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
A = "docs/auditorias/ADENDA_AUTOR_S10_V3_2026-09-27.json"
E = "docs/auditorias/EVIDENCIA_AUTOR_ADENDA_S10_V3_2026-09-27.json"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def rh(x):
    return sha((json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode())


def th(x):
    return sha((x + "\n").encode())


def rows(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def read(name):
    return json.loads((ROOT / name).read_bytes())


a, e = read(A), read(E)
p = read(a["base"]["ruta"])
paths = {A, E, a["base"]["ruta"], a["dictamen_base"]["ruta"], str(Path(__file__).relative_to(ROOT))}
paths |= set(p["huellas_base"]) | set(e["fuentes"])
paths |= {str(x.relative_to(ROOT)) for x in (ROOT / "data/afirmaciones").glob("*.csv")}
paths |= {"data/auditoria/residuales_trazabilidad_no_conformes_v3.csv"}
signed_paths = sorted((ROOT / "docs/auditorias").glob("revision_disposicion_s10_v3_C*_2026-09-27.json"))
paths |= {str(x.relative_to(ROOT)) for x in signed_paths}
before = {x: sha((ROOT / x).read_bytes()) for x in sorted(paths)}
checks = []


def ck(kind, key, value):
    checks.append({"tipo": kind, "id": key, "pass": bool(value)})


ck("adenda_fija", A, before[A] == "14e8801162fc15592de8bcfc655a8db2c129b354ee5a1130bd0e2f971ff2894e")
ck("evidencia_fija", E, before[E] == "a8e6aa8f6bd1f33ff7d98605b56bf49ec3534be804480ee29f654c198a2d4438")
for link in (a["base"], a["dictamen_base"], a["evidencia_autor"]):
    ck("ancla", link["ruta"], before[link["ruta"]] == link["sha256"])
for path, digest in p["huellas_base"].items():
    ck("base_viva", path, before[path] == digest)
catalog = {r["#"]: r for name in (ROOT / "data/afirmaciones").glob("*.csv") for r in rows(name)}
future = dict(catalog)
objects = list(p["objetos"])
for x in objects + p["materializacion_atomica_prospectiva"]:
    if x["tipo"] in {"C", "C_ALTA", "C_ATOMICA_VISTA_PROSPECTIVA"}:
        future[x["despues"]["#"]] = x["despues"]
for x in a["cambios_objetos"]:
    i = x["indice_v3"]
    ck("antes_V3", str(i), objects[i]["despues"] == x["antes_v3"])
    ck("hash_despues", str(i), rh(x["despues"]) == x["sha256_despues"])
    objects[i] = dict(objects[i], despues=x["despues"])
    if x["tipo"] == "F":
        ck("F_solo_identificador", str(i), {k:v for k,v in x["antes_v3"].items() if k != "#"} == {k:v for k,v in x["despues"].items() if k != "#"})
        target = future[x["despues"]["#"]]
        ck("F_proposicion_vigente_expresa", str(i), target["Atribución"] == "expresa" and target["Vigencia"] == "vigente")
for x in a["altas_C"]:
    key = x["identidad"]
    ck("alta_sin_reutilizacion", key, key not in catalog)
    ck("hash_alta", key, rh(x["despues"]) == x["sha256_despues"])
    future[key] = x["despues"]
for x in a["retiradas_C"]:
    key = x["identidad"]
    ck("original_canonico_integro", key, catalog[key] == x["antes_canon"] and rh(catalog[key]) == x["sha256_antes_canon"])
    ck("propuesta_rechazada_separada", key, future[key] == x["propuesta_v3_no_integrada"] and future[key] != catalog[key])
    ck("hash_registro_retirado", key, rh(x["despues"]) == x["sha256_despues"])
    ck("retirada_no_ciencia", key, x["despues"]["Atribución"] == "glosa" and x["despues"]["Vigencia"] == "superada")
    future[key] = x["despues"]
    # C2894/95/96 son contrastes documentales sintéticos ya revisados en V3,
    # no transcripciones expresas ni glosas de retirada. No exigir aquí
    # incorrectamente que todos los tipos de sucesora sean "expresa".
    ck("sustitutas_vigentes_no_registros", key, all(future[k]["Vigencia"] == "vigente" and future[k]["Predicado"] != "tiene_estado*" for k in x["filas_sustitutas"]))
for x in a["historial_canónico"]:
    key = x["identidad"]
    ck("historia_original_y_huella", key, x["fila_original_integra"] == catalog[key] and rh(catalog[key]) == x["sha256_fila_original"])
    ck("historia_propuesta_y_huella", key, rh(x["propuesta_v3_rechazada_nunca_canonica"]) == x["sha256_propuesta_rechazada"])
    ck("fecha_no_fingida", key, x["fecha_retirada"] is None)
for x in a["sucesiones_propuestas"]:
    ck("fecha_sucesion_no_fingida", x["fila_retirada"], x["fecha"] is None)
tables = {x["fila_csv"]: x["despues"] for x in objects if x["tipo"].startswith("TABLA_")}
maps = {x["identidad"]: x["despues"] for x in p["mapeos_propuestos"]}
for x in a["cambios_mapeos"]:
    key, m = x["identidad"], x["despues"]
    ck("mapa_antes_V3", key, x["antes_v3"] == maps[key])
    ck("mapa_hash", key, rh(m) == x["sha256_despues"] and th(m["contenido"]) == m["contenido_sha256"])
    ck("mapa_celda_exacta", key, m["contenido"] == tables[int(m["fila"])][m["columna"]])
    ck("mapa_sin_retiradas", key, all(future[c]["Vigencia"] == "vigente" and future[c]["Predicado"] != "tiene_estado*" for c in re.findall(r"C-\d+", m["afirmaciones"])))
for x in a["cambios_correcciones"]:
    old, new = x["antes_v3"], x["despues"]
    ck("correccion_antes_V3", new["claim_id"], old in p["correcciones_celdas_propuestas"])
    ck("correccion_cell", new["claim_id"], new["contenido_corregido"] == tables[int(new["fila"])][new["columna"]] and th(new["contenido_corregido"]) == new["contenido_corregido_sha256"])
    ck("correccion_historica_preservada", new["claim_id"], all(new[k] == old[k] for k in ("claim_id", "contenido_previo", "contenido_previo_sha256")))
residual = {x["claim_id"]: x for x in rows("data/auditoria/residuales_trazabilidad_no_conformes_v3.csv")}
d = a["cambios_disposiciones"][0]["despues"]
ck("disposicion_antes_V3", d["claim_id"], a["cambios_disposiciones"][0]["antes_v3"] in p["disposiciones_propuestas"])
ck("residual_historico_exacto", d["claim_id"], rh(residual[d["claim_id"]]) == d["sha256_residual"])
ck("disposicion_cell", d["claim_id"], d["contenido_nuevo"] == tables[12]["modelo"] and th(d["contenido_nuevo"]) == d["sha256_nuevo"])
ck("disposicion_soportes", d["claim_id"], all(rh(future[k]) == h for k,h in d["afirmaciones_soporte"].items()))
ck("disposicion_prueba", d["claim_id"], d["evidencia_autor"]["sha256"] == before[E] and d["revision_independiente"] is None)
ck("siete_firmas_no_reemitidas", "cantidad", len(signed_paths) == 7)
for path in signed_paths:
    r = json.loads(path.read_bytes())
    old = next(x for x in p["disposiciones_propuestas"] if x["claim_id"] == r["claim_id"])
    ck("firma_V3_permanece_ligada", r["claim_id"], rh({k:v for k,v in old.items() if k != "revision_independiente"}) == r["disposicion_sha256"])
for path, info in e["fuentes"].items():
    ck("fuente_artefacto", path, before[path] == info["sha256"] and (ROOT/path).stat().st_size == info["bytes"])
xml = ET.parse(ROOT / next(x for x in e["fuentes"] if x.endswith(".xml"))).getroot()
si = next(x for x in e["fuentes"] if x.startswith("/tmp/"))
for key, info in e["pasajes"].items():
    if key.startswith("supl_pdf_"):
        page = key.rsplit("_",1)[1]
        raw = subprocess.run(["pdftotext","-layout","-f",page,"-l",page,si,"-"], check=True,capture_output=True).stdout.decode()
    else:
        raw = "".join(xml.find(f'.//*[@id="{key}"]').itertext())
    ck("pasaje_reextraido", key, th(" ".join(raw.split())) == info["sha256"])
retired = {x["identidad"] for x in a["retiradas_C"]}
for key, value in future.items():
    ck("no_dependencia_cientifica_de_retirada", key, not (set(re.findall(r"C-\d+", value["Atribución"])) & retired))
after = {x:sha((ROOT/x).read_bytes()) for x in sorted(paths)}
print(json.dumps({"version":1,"fecha_utc":datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00","Z"),"rol":"COTEJO_DOCUMENTAL_NO_DICTAMEN_CIENTIFICO","inputs_before":before,"inputs_after":after,"inputs_stable":before==after,"n_comprobaciones":len(checks),"fallos":[x for x in checks if not x["pass"]],"comprobaciones_no_dag":[x for x in checks if x["tipo"] != "no_dependencia_cientifica_de_retirada"],"disposicion_sha256":rh({k:v for k,v in d.items() if k != "revision_independiente"}),"consumidor_real_ejecutado":False,"suplemento_futuro_existe":(ROOT/p["destino_suplemento"]).exists()},ensure_ascii=False))

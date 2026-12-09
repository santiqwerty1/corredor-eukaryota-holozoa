"""Sólo cotejo documental de la adenda C1664; no adjudica las primarias."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PATH = "docs/auditorias/ADENDA_AUTOR_SUCESION_C1664_2026-09-27.json"
REVIEW = "docs/auditorias/dictamenes_reinspeccion_c1664_c1642_c1121_v4_2026-09-27.csv"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def rh(x):
    return sha((json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode())


def rows(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as h:
        return list(csv.DictReader(h))


def get(obj, pointer):
    for key in pointer.split("/"):
        obj = obj[int(key)] if isinstance(obj, list) else obj[key]
    return obj


a = json.loads((ROOT / PATH).read_bytes())
v = json.loads((ROOT / a["base"]["ruta"]).read_bytes())
paths = {PATH, a["base"]["ruta"], REVIEW, str(Path(__file__).relative_to(ROOT))}
paths |= set(a["huellas_archivos_base"])
paths |= {x["ruta"] for x in a["mapeos_desde_canon"] + a["controles_desde_canon"]}
paths |= {str(x.relative_to(ROOT)) for x in (ROOT / "data/afirmaciones").glob("*.csv")}
paths.add("docs/auditorias/mapa_claves_inicial_final_2026-08-08.csv")
before = {p:sha((ROOT/p).read_bytes()) for p in sorted(paths)}
checks = []


def ck(kind, key, value):
    checks.append({"tipo":kind, "id":key, "pass":bool(value)})


ck("adenda_fija", PATH, before[PATH] == "c5bebb5244b87ab30467d08f29b2bddabb261774352f82ed9e01b7bbe5a577b5")
ck("base_V4_fija", a["base"]["ruta"], before[a["base"]["ruta"]] == a["base"]["sha256"])
for p,h in a["huellas_archivos_base"].items():
    ck("base_viva", p, before[p] == h)
catalog = {r["#"]:r for p in (ROOT/"data/afirmaciones").glob("*.csv") for r in rows(p)}
old = a["historial"]["original_canonico"]
prospective = a["historial"]["propuesta_v4_nunca_integrada"]
new = a["C_alta"]["fila"]
ck("original_preservado", "C-1664", old == catalog["C-1664"] == a["C_retiro"]["antes"] and rh(old) == a["historial"]["sha256_original"])
ck("V4_separada_no_canonica", "C-1664", prospective == v["C_correcciones"][0]["propuesta"] and prospective != old and rh(prospective) == a["historial"]["sha256_propuesta_v4"])
ck("11_campos_cientificos_identicos", "C-2910", {k:x for k,x in prospective.items() if k != "#"} == {k:x for k,x in new.items() if k != "#"})
ck("alta_ID_nuevo", "C-2910", new["#"] == "C-2910" and new["#"] not in catalog and rh(new) == a["C_alta"]["sha256_fila"])
ck("retirada_glosa_superada", "C-1664", a["C_retiro"]["despues"]["Atribución"] == "glosa" and a["C_retiro"]["despues"]["Vigencia"] == "superada" and rh(a["C_retiro"]["despues"]) == a["C_retiro"]["sha256_despues"])
ck("fechas_no_fingidas", "C-1664", a["historial"]["fecha_retirada"] is None and a["sucesion_propuesta"]["fecha"] is None)
reviews = rows(REVIEW)
ck("antecedente_review_objeto_exacto", "C-1664_V4", any(r["objeto"]=="C-1664" and r["sha256_objeto"]==rh(prospective) and r["sha256_propuesta"]==a["base"]["sha256"] and r["dictamen"]=="CONFORME_ALCANCE_REVISADO" for r in reviews))
future = dict(catalog)
future.update({r["fila"]["#"]:r["fila"] for r in v["C_altas"]})
future["C-2910"] = new
future["C-1664"] = a["C_retiro"]["despues"]
expected = {"C-2910","C-2879","C-2880","C-2881","C-2882"}
ck("sucesion_componentes_exactos", "C-1664", set(re.findall(r"C-\d+",a["sucesion_propuesta"]["filas_sustitutas"])) == expected)
for item in v["C_altas"]:
    key = item["fila"]["#"]
    ck("sucesora_V4_hash_y_review", key, rh(item["fila"]) == item["sha256_fila"] and any(r["objeto"]==key and r["sha256_objeto"]==item["sha256_fila"] for r in reviews))
for x in a["deltas_desde_v4"]:
    key = x["puntero"]
    ck("antes_V4_exacto", key, get(v,key) == x["antes_v4"])
    ck("delta_solo_ID", key, x["despues"] == json.loads(json.dumps(x["antes_v4"],ensure_ascii=False).replace("C-1664","C-2910")))
    ck("hash_delta", key, rh(x["despues"]) == x["sha256_despues"])
table = next(x["despues"] for x in a["deltas_desde_v4"] if x["puntero"].startswith("tablas_"))
for x in a["mapeos_desde_canon"]:
    key, m = str(x["fila"]), x["despues"]
    ck("mapa_base", key, before[x["ruta"]] == x["sha256_archivo_base"] and rows(x["ruta"])[x["fila"]-2] == x["antes"])
    ck("mapa_hash_y_texto", key, rh(m)==x["sha256_despues"] and m["contenido"]==table[m["columna"]] and sha((m["contenido"]+"\n").encode())==m["contenido_sha256"])
    ck("mapa_no_retirada", key, "C-1664" not in m["afirmaciones"] and all(c in future for c in re.findall(r"C-\d+",m["afirmaciones"])))
for x in a["controles_desde_canon"]:
    key = x["identidad"]
    ck("control_base", key, before[x["ruta"]]==x["sha256_archivo_base"] and x["antes"] in rows(x["ruta"]))
    ck("control_solo_cobertura", key, {k:v for k,v in x["antes"].items() if k!="afirmaciones_exactas"}=={k:v for k,v in x["despues"].items() if k!="afirmaciones_exactas"})
    ck("control_hash_cobertura", key, rh(x["despues"])==x["sha256_despues"] and expected|{"C-1664","C-2883"} <= set(re.findall(r"C-\d+",x["despues"]["afirmaciones_exactas"])))
dep = a["C_dependiente_desde_canon"]
ck("dependiente_antes_vivo", "C-1666", dep["antes"]==catalog["C-1666"] and before[dep["ruta"]]==dep["sha256_archivo_base"])
ck("dependiente_solo_fuente_y_atribucion", "C-1666", {k:x for k,x in dep["antes"].items() if k not in {"Atribución","Fuente"}}=={k:x for k,x in dep["despues"].items() if k not in {"Atribución","Fuente"}})
ck("dependiente_delta_premisas", "C-1666", set(re.findall(r"C-\d+",dep["despues"]["Atribución"])) == (set(re.findall(r"C-\d+",dep["antes"]["Atribución"]))-{"C-1664"})|{"C-2910","C-2880","C-2883"})
ck("dependiente_hash", "C-1666", rh(dep["despues"])==dep["sha256_despues"])
future["C-1666"]=dep["despues"]
left = [key for key,val in future.items() if "C-1664" in re.findall(r"C-\d+",val["Atribución"])]
ck("no_premisa_cientifica_retirada", "catalogo_prospectivo", not left)
aliases = rows("docs/auditorias/mapa_claves_inicial_final_2026-08-08.csv")
ck("alias_initial1582_final1664", "C-1664", any(r["clave_pre_renumeracion"]=="C-1582" and r["clave_final"]=="C-1664" for r in aliases))
ck("no_confundir_initial1664_final1759", "C-1664", any(r["clave_pre_renumeracion"]=="C-1664" and r["clave_final"]=="C-1759" for r in aliases))
after={p:sha((ROOT/p).read_bytes()) for p in sorted(paths)}
print(json.dumps({"version":1,"fecha_utc":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),"alcance":"COTEJO_DOCUMENTAL_NO_REVISION_PRIMARIA_NUEVA","inputs_before":before,"inputs_after":after,"inputs_stable":before==after,"n_comprobaciones":len(checks),"comprobaciones":checks,"fallos":[x for x in checks if not x["pass"]],"ejecucion_integracion":False},ensure_ascii=False))

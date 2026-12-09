"""Sólo lectura: delta ortográfico DTL y gramática existente, no ciencia."""
import csv
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
import audit_full

P = "docs/auditorias/PROPUESTA_NORMALIZACION_PREDICADO_DTL_2026-09-27.json"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def rh(x):
    return sha((json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",", ":"))+"\n").encode())


p=json.loads((ROOT/P).read_bytes())
paths={P,"scripts/audit_full.py",str(Path(__file__).relative_to(ROOT))}|set(p["archivos_base"])
before={k:sha((ROOT/k).read_bytes()) for k in sorted(paths)}
checks=[]


def ck(name,key,value):
    checks.append({"tipo":name,"id":key,"pass":bool(value)})


ck("propuesta_fija",P,before[P]=="6744435248350d55bb0162657ca01714e908e96fabdcb8e30ac14532bc8bd1e7")
for path,digest in p["archivos_base"].items():
    ck("base_viva",path,before[path]==digest)
ck("poblacion_exacta","C",[x["antes"]["#"] for x in p["C_deltas"]]==["C-2836","C-2837"])
for x in p["C_deltas"]:
    with (ROOT/x["ruta"]).open(encoding="utf-8-sig",newline="") as f:
        rows=list(csv.DictReader(f))
    old,new=x["antes"],x["despues"]
    key=old["#"]
    ck("antes_canonico_exacto",key,sum(r==old for r in rows)==1)
    ck("delta_solo_predicado",key,[k for k in old if old[k]!=new[k]]==["Predicado"])
    ck("normalizacion_exacta",key,old["Predicado"]=="tiene_parametro_DTL*" and new["Predicado"]=="tiene_parametro_dtl*")
    ck("huellas_objeto",key,rh(old)==x["sha256_antes"] and rh(new)==x["sha256_despues"])
    ck("AF110_rechaza_anterior",key,not audit_full.CUSTOM_PREDICATE.fullmatch(old["Predicado"]))
    ck("AF110_admite_nuevo",key,bool(audit_full.CUSTOM_PREDICATE.fullmatch(new["Predicado"])))
    ck("no_AF111",key,new["Predicado"][:-1] not in audit_full.CLOSED_PREDICATES)
d=p["definicion"]
text=(ROOT/d["ruta"]).read_text()
ck("definicion_antes_unica","§0",text.count(d["antes"])==1)
ck("definicion_solo_nombre","§0",d["despues"]==d["antes"].replace("tiene_parametro_DTL*","tiene_parametro_dtl*"))
ck("gramatica_no_ampliada","regex",audit_full.CUSTOM_PREDICATE.pattern==r"^[a-z0-9_áéíóúñ]+\*$")
for bad in ["tiene_parametro_DTL*","tiene_parametro_dtl","tiene parametro dtl*","tiene_parametro_dtl**"]:
    ck("contraejemplo_rechazado",bad,not audit_full.CUSTOM_PREDICATE.fullmatch(bad))
after={k:sha((ROOT/k).read_bytes()) for k in sorted(paths)}
print(json.dumps({"version":1,"fecha_utc":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),"rol":"REVISION_EDITORIAL_NO_CIENTIFICA","inputs_before":before,"inputs_after":after,"inputs_stable":before==after,"n_comprobaciones":len(checks),"fallos":[x for x in checks if not x["pass"]],"comprobaciones":checks,"auditoria_global_ejecutada":False},ensure_ascii=False))

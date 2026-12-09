"""Reextracción probatoria y ligadura de C2472; no decide ciencia por regex."""
import csv
import hashlib
import json
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
P="docs/auditorias/PROPUESTA_AUTOR_APOYO_PRIMARIO_C2472_2026-09-27.json"
T="data/auditoria/celdas_no_conformes_trazabilidad_v1.csv"
C="data/afirmaciones/15.csv"
M="data/auditoria/mapeo_celdas_afirmaciones.csv"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def rh(x):
    return sha((json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":"))+"\n").encode())


def rh_no_lf(x):
    return sha(json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode())


def rows(path):
    with (ROOT/path).open(encoding="utf-8-sig",newline="") as h:
        return list(csv.DictReader(h))


p=json.loads((ROOT/P).read_bytes())
x=p["target_historico"]
paths={P,T,C,M,x["csv_path"],str(Path(__file__).relative_to(ROOT)),
       "docs/C01-PROMPT-INVESTIGACION.md",
       "docs/auditorias/protocolo_censo_semantico_2026-08-13.md",
       "docs/secciones/001-00-0-convenciones-probatorias-y-taxonomicas.md",
       "docs/secciones/013-12-12-multicelularidad-y-el-repertorio-preanimal.md"}
paths|={e["ruta"] for e in p["evidencias"]}
before={k:sha((ROOT/k).read_bytes()) for k in sorted(paths)}
checks=[]


def ck(kind,identity,value):
    checks.append({"tipo":kind,"id":identity,"pass":bool(value)})


ck("propuesta_fija",P,before[P]=="a9a15bf4b2d1d59d5590d0e45e3e234929a9de49952e332a1fd01a9946da8ba3")
live=next(r for r in rows(C) if r["#"]=="C-2472")
ck("antes_vivo","C-2472",live==p["antes"] and rh_no_lf(live)==p["sha256_antes"])
ck("solo_fuente_motivo","C-2472",[k for k in live if live[k]!=p["despues"][k]]==["Fuente","Motivo"])
target=next(r for r in rows(T) if r["claim_id"]=="C-2472")
ck("target_historico_exacto","C-2472",target==x)
table=rows(x["csv_path"])[int(x["fila"])-2]
ck("identidad_fila","Hedgehog",table["familia o sistema"]=="Hedgehog")
ck("celda_y_huella","Metazoa",table[x["columna"]]==x["contenido"]=="presente" and sha((x["contenido"]+"\n").encode())==x["contenido_sha256"])
mapping=next(r for r in rows(M) if all(r[k]==x[k] for k in ("csv_path","fila","columna")))
ck("mapa_exacto","C-2472",mapping["afirmaciones"]=="C-2472" and mapping["contenido"]=="presente" and mapping["contenido_sha256"]==x["contenido_sha256"])
passages=[]
for e in p["evidencias"]:
    root=ET.parse(ROOT/e["ruta"]).getroot()
    text=" ".join("".join(root.find(e["localizador"]).itertext()).split())
    digest=sha((text+"\n").encode())
    ck("artefacto",e["localizador"],before[e["ruta"]]==e["sha256_artefacto"])
    ck("pasaje_sin_lf_segun_propuesta",e["localizador"],sha(text.encode())==e["sha256_pasaje_normalizado"])
    ck("fragmento",e["localizador"],e["fragmento_control"] in text)
    passages.append({"ruta":e["ruta"],"sha256_artefacto":before[e["ruta"]],"xpath":e["localizador"],"sha256_pasaje_lf":digest,"sha256_pasaje_sin_lf":sha(text.encode())})
after={k:sha((ROOT/k).read_bytes()) for k in sorted(paths)}
print(json.dumps({"version":1,"fecha_utc":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),"rol":"COTEJO_MECANICO_NO_ADJUDICACION_CIENTIFICA","inputs_before":before,"inputs_after":after,"inputs_stable":before==after,"n_comprobaciones":len(checks),"fallos":[x for x in checks if not x["pass"]],"comprobaciones":checks,"normalizacion":"Objetos JSON compacto, claves ordenadas, UTF-8; se consignan con/sin LF. Pasajes: join(itertext) y blancos colapsados; se consignan con/sin LF. La propuesta usa sin LF.","sha256_objeto_despues_lf":rh(p["despues"]),"sha256_objeto_despues_sin_lf":rh_no_lf(p["despues"]),"sha256_target_historico_lf":rh(target),"sha256_target_historico_sin_lf":rh_no_lf(target),"sha256_fila_tabla_lf":rh(table),"sha256_mapeo_lf":rh(mapping),"pasajes":passages,"constructor_ejecutado":False},ensure_ascii=False))

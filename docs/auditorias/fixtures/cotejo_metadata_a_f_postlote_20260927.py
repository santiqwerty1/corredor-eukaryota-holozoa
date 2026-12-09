"""Cotejo editorial y de recuentos de cinco operaciones, sólo en memoria."""
import csv
import hashlib
import io
import json
import re
import sys
from collections import defaultdict
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT));sys.path.insert(0,str(ROOT/"scripts"));sys.path.insert(0,str(Path(__file__).parent))
from revision_independiente_plan_final_20260927 import own_sources
from scripts import audit_full

P="docs/auditorias/PROPUESTA_AUTOR_METADATA_A_F_POSTLOTE_2026-09-27.json"
H="fbd0ba5d2b0ce7498a0c2243f044cfcd8bc90cfe84858fbe49f8abb785de3e6f"
A="data/apendices/A_fuentes.csv";F="data/apendices/F_magnitudes.csv"
def sha(raw):return hashlib.sha256(raw).hexdigest()
def rh(obj):return sha((json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(",",":"))+"\n").encode())
def rows(raw):return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"),newline="")))

def main():
    start=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ");captured={};checks=[]
    def read(p):
        b=(ROOT/p).read_bytes()
        if p in captured and captured[p]!=b:raise ValueError("Entrada cambió: "+p)
        captured[p]=b;return b
    def ck(k,ok):checks.append({"id":k,"pass":bool(ok)})
    proposal=json.loads(read(P));ck("propuesta_fija",sha(captured[P])==H)
    a=rows(read(A));f=rows(read(F));claims=[r for p in sorted((ROOT/"data/afirmaciones").glob("*.csv")) for r in rows(read(p.relative_to(ROOT).as_posix()))]
    read("scripts/audit_full.py")
    antecedent="docs/auditorias/dictamenes_reinspeccion_independiente_delta_hgt_2026-09-27.csv"
    prior=next(r for r in rows(read(antecedent)) if r["id_afirmacion"]=="C-2832")
    ck("antecedente_Highlights4_expreso","Highlights4" in " ".join(prior.values()) and "Highlights, cuarto punto" in " ".join(prior.values()))
    used=defaultdict(set);sole=defaultdict(set)
    for c in claims:
        refs=own_sources(c["Fuente"])
        ck("parser_independiente:"+c["#"],refs==set(audit_full.expanded_refs(c["Fuente"],"S")))
        for s in refs:used[s].add(c["#"])
        if len(refs)==1:sole[next(iter(refs))].add(c["#"])
    sort=lambda values:sorted(values,key=lambda c:int(c[2:]))
    for s in proposal["usos"]:
        ck(s+":usos_exactos",sort(used[s])==proposal["usos"][s])
        ck(s+":fuente_unica_exacta",sort(sole[s])==proposal["fuente_unica_declarada"][s])
    ck("poblacion4A1F",len(proposal["operaciones"])==5 and [o["ruta"] for o in proposal["operaciones"]]==[A]*4+[F])
    objects=[]
    for i,o in enumerate(proposal["operaciones"]):
        table=a if o["ruta"]==A else f;old,new=o["antes"],o["despues"]
        offsets=[n for n,r in enumerate(table) if r==old];key=new.get("clave",new.get("#"))
        ck(key+":antes_unico",len(offsets)==1)
        if len(offsets)!=1:raise ValueError("Antes no único")
        changed={k for k in old if old[k]!=new[k]}
        ck(key+":campo_unico",changed==({"notas de calidad"} if i<4 else {"fuente con localizador"}))
        if i<4:
            ck(key+":fecha_no_modificada",old["fecha de consulta"]==new["fecha de consulta"])
            if key!="S517":ck(key+":nota_anterior_preservada",new["notas de calidad"].startswith(old["notas de calidad"]+" "))
            if key in {"S517","S561","S562"}:
                suffix=new["notas de calidad"].split("[SOPORTE ÚNICO ACTUAL]",1)[1]
                ck(key+":IDs_marcador_exactos",set(re.findall(r"C-\d+",suffix))==sole[key] and "bibliográfica, no aprobación de suficiencia científica" in suffix)
            else:ck(key+":uso_no_soporte_unico",used[key]=={"C-2839"} and not sole[key] and new["notas de calidad"].endswith("[USO EN UNA SOLA C] C-2839."))
            if key=="S517":
                ck(key+":historia1664_no_borrada","[USO EN UNA SOLA C]" not in new["notas de calidad"] and "[USO HISTÓRICO] C-1664 está retirada por sucesión" in new["notas de calidad"] and next(c for c in claims if c["#"]=="C-1664")["Vigencia"]=="superada")
        else:ck(key+":solo_simbolo_apartado",new["fuente con localizador"]==old["fuente con localizador"].replace("S291 Highlights","S291 §Highlights") and old["fuente con localizador"]=="S291 Highlights, cuarto punto")
        table[offsets[0]]=new
        objects.append({"ruta":o["ruta"],"clave":key,"antes_sha256":rh(old),"despues_sha256":rh(new),"despues_adjudicado":new,"dictamen":"CONFORME_EDITORIAL_LIMITADO"})
    ctx=audit_full.AuditContext(ROOT);before=[];after=[]
    audit_full.audit_sources(ctx,before,claims)
    with patch.object(audit_full,"load_sources",return_value=(a,{r["clave"]:r for r in a})):
        audit_full.audit_sources(ctx,after,claims)
    relevant=lambda fs:[asdict(v) for v in fs if v.code in {"AF224","AF227"} and v.key in proposal["usos"]]
    before_r,after_r=relevant(before),relevant(after)
    ck("cuatro_alertas_nominales_antes",{(v["code"],v["key"]) for v in before_r}=={("AF224","S517"),("AF224","S561"),("AF224","S562"),("AF227","S563")})
    ck("cero_alertas_nominales_despues",not after_r)
    ck("otros_hallazgos_fuentes_no_suprimidos",[v for v in before if not(v.code in {"AF224","AF227"} and v.key in proposal["usos"])]==after)
    for p,b in captured.items():ck("relectura:"+p,(ROOT/p).read_bytes()==b)
    fails=[c for c in checks if not c["pass"]]
    result={"version":1,"revisor":"/root/verificacion_fuentes_nuevas","independencia":"SIN_AUTORIA_DE_LA_PROPUESTA_EDITORIAL_A_F","inicio_utc":start,"fin_utc":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),"propuesta":{"ruta":P,"sha256":H},"dictamen":"CONFORME_EDITORIAL_METADATA_A_F" if not fails else "NO_CONFORME","fixture_sha256":sha(Path(__file__).read_bytes()),"entradas_sha256":{p:sha(b) for p,b in captured.items()},"objetos":objects,"usos_recontados":{s:sort(used[s]) for s in proposal["usos"]},"clave_unica_recontada":{s:sort(sole[s]) for s in proposal["usos"]},"consumidor_fuentes_antes":before_r,"consumidor_fuentes_despues":after_r,"comprobaciones":checks,"fallos":fails,"canon_escrito":False,"limites":["Fuente única significa única clave S en Fuente, no suficiencia epistémica ni verdad científica. Uso en una C no significa soporte único de esa C.","El añadido § sólo tipifica el apartado Highlights ya declarado, no añade un localizador más preciso ni prueba lectura nueva de cuerpo completo.","No renueva dictámenes anteriores de las filas A cuyos hashes cambian. Mantener la historia y actualizar derivaciones no equivale a reeditar firmas.","No modifica ni aprueba notas científicas/editoriales anteriores, fechas de consulta, estado de fuentes ni censos/globales."]}
    if len(sys.argv)>1:
        target=Path(sys.argv[1])
        if not target.resolve().is_relative_to(Path("/tmp")) or target.exists():raise ValueError("Salida nueva sólo /tmp")
        target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        print(json.dumps({"dictamen":result["dictamen"],"inicio":start,"fin":result["fin_utc"],"comprobaciones":len(checks),"fallos":fails,"salida":str(target),"sha256":sha(target.read_bytes())},ensure_ascii=False,indent=2))
    else:print(json.dumps(result,ensure_ascii=False,indent=2))
    return bool(fails)

if __name__=="__main__":raise SystemExit(main())

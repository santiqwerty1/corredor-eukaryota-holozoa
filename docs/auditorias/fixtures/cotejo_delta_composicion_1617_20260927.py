"""Coteja composición 1617 frente a 1613. Sin escritura ni aprobación de G."""
import csv
import hashlib
import io
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(Path(__file__).parent))
import plan_integracion_conjunta_20260927 as base
import plan_acceso_tras_integracion_20260927 as access
import plan_integracion_adenda_final_20260927 as revised
import evaluar_plan_integracion_20260927 as evaluator


def sha(raw):return hashlib.sha256(raw).hexdigest()
def rh(obj,lf=True):return sha((json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(",",":"))+("\n" if lf else "")).encode())
def parsed(text):return list(csv.DictReader(io.StringIO(text,newline="")))


def main():
    start=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    fixed={
        "docs/auditorias/PROPUESTA_AUTOR_TRES_GLOSAS_PERKINSELA_2026-09-27.json":"7315db1c3e597af0052bb7c83872825ae54af6a73df0c3bfa66cee4afbc8f28f",
        "docs/auditorias/revision_independiente_tres_glosas_perkinsela_2026-09-27.json":"76459421e684f2fa9a98eb18fa3ce97ee7430510d80d124399c4d93be5a30e7c",
        "docs/auditorias/ADENDA_AUTOR_MECANICA_NC_PLAN_G01_2026-09-27.json":"67a0649e024725e5d637093fa749033ab1cfa2803bbd1741db39951799964500",
        "docs/auditorias/evidencia_revision_independiente_plan_final_2026-09-27.json":"2d703b7278d8d90637d8e6079f58477de2ae1b0b57c688656d96afb58b1198e0",
    }
    captured={p:(ROOT/p).read_bytes() for p in fixed}
    checks=[]
    def ck(name,value):checks.append({"id":name,"pass":bool(value)})
    for p,h in fixed.items():ck("hash_fijo:"+p,sha(captured[p])==h)
    science=base.plan();old=science+access.plan(science);new=revised.plan()
    ck("plan1613_identico_fijado",len(old)==1613 and rh(old)=="a17c2a940c94b678deb1006bc00cc294ea9fe22a4a3898b2be5f21a03b0db7fb")
    ck("plan1617_hash_anunciado",len(new)==1617 and rh(new)=="6ef599428bda97cb4062340cdac7a26a3d2dc07ec5aa2da68e31dd45dcaa52fc")
    ck("1607_operaciones_previas_identicas",new[:1607]==old[:1607])
    ck("6_operaciones_acceso_identicas",new[-6:]==old[-6:])
    added=new[1607:-6]
    p=json.loads(captured[next(k for k in fixed if "/PROPUESTA_AUTOR_TRES" in k)])
    r=json.loads(captured[next(k for k in fixed if "/revision_independiente_tres" in k)])
    g=json.loads(captured[next(k for k in fixed if "/ADENDA_AUTOR_MECANICA" in k)])
    ck("exactamente_tres_C_y_G",len(added)==4 and {o["despues"]["#"] for o in added[:3]}=={"C-2705","C-2706","C-2707"} and added[3]==g["operaciones"][0])
    for o in added[:3]:
        key=o["despues"]["#"]
        d=next(x for x in p["C_deltas"] if x["claim_id"]==key)
        rr=next(x for x in r["objetos"] if x["claim_id"]==key)
        ck(key+"_antes_despues_exactos",o["ruta"]==d["ruta"] and o["antes"]==d["antes"] and o["despues"]==d["despues_propuesto"])
        ck(key+"_huellas_sin_LF_exactas",rh(o["antes"],False)==d["sha256_antes"] and rh(o["despues"],False)==d["sha256_despues"]==rr["sha256_fila_sin_lf"])
        ck(key+"_ligadura_firma_ajena",rr["fila_adjudicada"]==o["despues"] and r["propuesta"]["sha256"]==fixed[next(k for k in fixed if "/PROPUESTA_AUTOR_TRES" in k)] and r["revisor"]!=p["autor"])
        ck(key+"_cinco_campos_anunciados",{k for k in o["antes"] if o["antes"][k]!=o["despues"][k]}=={"Atribución","Fuente","Fuerza","Motivo","Resolución"})
    # Mismo UTC real de ensayo en ambos overlays: no fecha de futura inscripción.
    old_eval=evaluator.evaluate(old,start,include_payloads=True)
    new_eval=evaluator.evaluate(new,start,include_payloads=True)
    old_files={o["ruta"]:o for o in old_eval["archivos"]};new_files={o["ruta"]:o for o in new_eval["archivos"]}
    ck("49_archivos_mismos",set(old_files)==set(new_files) and len(new_files)==49)
    differences=[k for k in old_files if old_files[k]["contenido_despues"]!=new_files[k]["contenido_despues"]]
    ck("solo_dos_archivos_difieren_del_plan1613",set(differences)=={"data/afirmaciones/15.csv","data/auditoria/integracion_material_g.csv"})
    for path in old_files:
        ck("mismo_antes:"+path,old_files[path]["sha256_antes"]==new_files[path]["sha256_antes"])
        if path not in differences:ck("payload_no_afectado:"+path,old_files[path]["sha256_despues"]==new_files[path]["sha256_despues"])
    old_c={x["#"]:x for x in parsed(old_files["data/afirmaciones/15.csv"]["contenido_despues"])}
    new_c={x["#"]:x for x in parsed(new_files["data/afirmaciones/15.csv"]["contenido_despues"])}
    ck("solo_tres_filas_C_diferentes",set(old_c)==set(new_c) and {k for k in old_c if old_c[k]!=new_c[k]}=={"C-2705","C-2706","C-2707"})
    for o in added[:3]:ck("C_final_exacta:"+o["despues"]["#"],new_c[o["despues"]["#"]]==o["despues"])
    old_g=parsed(old_files[g["operaciones"][0]["ruta"]]["contenido_despues"])
    new_g=parsed(new_files[g["operaciones"][0]["ruta"]]["contenido_despues"])
    ck("G_solo_operacion_exacta_sin_autoaprobar",len(old_g)==len(new_g) and [(a,b) for a,b in zip(old_g,new_g) if a!=b]==[(added[3]["antes"],added[3]["despues"])])
    ck("acceso_payload_identico",old_files["exports/acceso_fuentes.csv"]["contenido_despues"]==new_files["exports/acceso_fuentes.csv"]["contenido_despues"])
    for path,raw in captured.items():ck("expediente_releido_identico:"+path,(ROOT/path).read_bytes()==raw)
    result={"version":1,"revisor":"/root/verificacion_fuentes_nuevas","inicio_utc":start,"fin_utc":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),"alcance":"Sólo composición mecánica delta1617/1613 y ligaduras exactas, no ciencia ni aprobación de adenda G propia.","conflicto_autoria":"La operación G fue propuesta por este agente; su aprobación independiente corresponde a raíz, no se emite aquí.","fixture_sha256":sha(Path(__file__).read_bytes()),"plan_final_fixture_sha256":sha(Path(revised.__file__).read_bytes()),"plan1613_sha256":rh(old),"plan1617_sha256":rh(new),"entradas_fijas_sha256":fixed,"deltas_adicionales":[{"ruta":o["ruta"],"id":o["despues"].get("#",o["despues"].get("material")),"sha256_antes_con_LF":rh(o["antes"]),"sha256_despues_con_LF":rh(o["despues"])} for o in added],"archivos_diferentes":differences,"archivos_finales":[{k:v for k,v in o.items() if k not in {"patch","contenido_despues"}} for o in new_eval["archivos"]],"comprobaciones":checks,"fallos":[c for c in checks if not c["pass"]],"canon_escrito":False,"ciencia_aprobada":False,"G_aprobada_independientemente":False,"punto_fijo_verificado":False,"nota_fecha":"UTC real de este ensayo, no fecha de integración de sucesiones; recalcular al materializar."}
    result["dictamen"]="COINCIDENCIA_MECANICA_DELTA_1617_1613" if not result["fallos"] else "NO_CONFORME"
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return bool(result["fallos"])


if __name__=="__main__":raise SystemExit(main())

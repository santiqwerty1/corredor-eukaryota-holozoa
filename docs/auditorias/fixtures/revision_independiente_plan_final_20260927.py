"""Revisión mecánica independiente prospectiva. Sólo salidas/copia privada /tmp.

No ejecuta comandos de CSV, no firma ciencia, no importa aprobación global.
Segunda materialización propia y cotejos nominales separados del evaluador.
"""
import copy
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
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).parent))
import plan_integracion_conjunta_20260927 as joint
import plan_integracion_s10_c1664_dtl_20260927 as root_plan
import plan_integracion_bn455_20260927 as bn_plan
import plan_acceso_tras_integracion_20260927 as access
import evaluar_plan_integracion_20260927 as evaluator
from scripts import residual_semantic_dispositions as dispositions
from scripts import check_claim_successions as successions
from scripts import build_material_g_trace as g_trace
from scripts.corpus_io import expand_source_refs
from scripts.sync_requirement_closures import expand_claim_refs

AUD = "docs/auditorias/"
S240 = AUD + "PLAN_AUTOR_MATERIALIZACION_S240_S352_2026-09-27.json"
REG = "data/auditoria/disposiciones_residuales_semanticas_v1.json"
SUC = "data/auditoria/sucesiones_afirmaciones.csv"
DATES = "data/auditoria/fechas_ejecuciones_bn.csv"
COR = "data/auditoria/correcciones_celdas_semanticas_v1.csv"
MAP = "data/auditoria/mapeo_celdas_afirmaciones.csv"
TARGETS = ["data/auditoria/celdas_no_conformes_trazabilidad_v1.csv", "data/auditoria/celdas_no_conformes_trazabilidad_v2.csv"]
RES = "data/auditoria/residuales_trazabilidad_no_conformes_v3.csv"
IMPACTS = {"afirmaciones_que_la_citan", "de_las_cuales_fuente_unica"}


def sha(raw): return hashlib.sha256(raw).hexdigest()
def rh(value): return sha((json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode())
def utc(): return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def norm(value): return " ".join(value.split())
def parsed(raw):
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""))
    return reader.fieldnames, list(reader)
def serialize(header, rows, quoting, ending):
    b = io.StringIO(newline="")
    w = csv.DictWriter(b, fieldnames=header, quoting=quoting, lineterminator=ending)
    w.writeheader(); w.writerows(rows)
    return b.getvalue().encode()
def full_rows(value):
    if isinstance(value, dict):
        if set(value) == set(successions.CLAIM_HEADER): yield value
        for child in value.values(): yield from full_rows(child)
    elif isinstance(value, list):
        for child in value: yield from full_rows(child)


def own_sources(value):
    refs = set()
    token = re.compile(r"\bS(\d{2,3})(?:\s*[-–]\s*S?(\d{2,3}))?\b")
    for match in token.finditer(value):
        prefix = value[max(0, match.start()-48):match.start()].casefold()
        if re.search(r"(?:\bfig(?:s|ures?|uras?)?\.?|\btable|\btabla|\bsuppl(?:ementary)?\.?(?:\s+data)?|\bsupplementary(?:\s+data)?|\bvideo)\s*$", prefix):
            continue
        first = int(match[1]); last = int(match[2] or match[1])
        if first > last: raise ValueError("Rango descendente")
        refs.update(f"S{i:02d}" for i in range(first, last+1))
    return refs


def main(destination):
    if not destination.is_dir() or any(destination.iterdir()): raise RuntimeError("Se exige /tmp nuevo vacío")
    if not destination.resolve().is_relative_to(Path("/tmp")): raise RuntimeError("Sólo /tmp")
    start = utc(); checks = []; capture = {}; details = {}
    def ck(kind, key, result): checks.append({"tipo": kind, "id": str(key), "pass": bool(result)})
    def read(path):
        p = ROOT / path
        if p.is_symlink() or not p.resolve().is_relative_to(ROOT): raise RuntimeError("Ruta no local: "+path)
        raw = p.read_bytes()
        if path in capture and capture[path] != raw: raise RuntimeError("Entrada cambió: "+path)
        capture[path] = raw
        return raw
    scoped = sorted([p.relative_to(ROOT).as_posix() for directory in ("data", "docs/secciones") for p in (ROOT/directory).rglob("*") if p.is_file()] + ["exports/acceso_fuentes.csv"])
    for path in scoped: read(path)
    for module in (joint, root_plan, bn_plan, access, evaluator, dispositions, successions, g_trace): read(Path(module.__file__).relative_to(ROOT).as_posix())
    m240 = json.loads(read(S240))
    for group in ("artefactos_fijados", "revisiones_adicionales", "inputs_sha256"):
        for path, digest in m240[group].items(): ck("expediente_S240_fijo", path, sha(read(path)) == digest)
    ops = joint.plan(); rootops = root_plan.plan(); bnops = bn_plan.plan(); aops = access.plan(ops); ops += aops
    ck("poblacion_operaciones", "211+172+1224+6", (len(rootops),len(m240["operaciones"]),len(bnops),len(aops),len(ops)) == (211,172,1224,6,1613))
    evaluated = evaluator.evaluate(ops, start, include_payloads=True)
    future = {r["ruta"]: r["contenido_despues"].encode() for r in evaluated["archivos"]}
    ck("49_archivos", "evaluador", len(future) == 49)
    # Segundo materializador: conserva dialecto y exige antes único en cada paso.
    state = {}; dialect = {}; absent = []
    for number, op in enumerate(ops):
        path, kind = op["ruta"], op["tipo"]
        if path not in state:
            original = read(path) if (ROOT/path).exists() else None
            if original is None: absent.append(path)
            if kind in {"archivo", "texto"}: state[path] = None if original is None else original.decode()
            elif kind == "disposicion": state[path] = json.loads(original)
            else:
                header, records = parsed(original)
                candidates = [(q,e) for q in (csv.QUOTE_MINIMAL,csv.QUOTE_ALL) for e in ("\n","\r\n") if serialize(header,records,q,e)==original]
                ck("dialecto_exactamente_reproducible",path,bool(candidates)); dialect[path]=(header,*candidates[0]); state[path]=records
        old = op["antes"]; new = copy.deepcopy(op["despues"]); current = state[path]
        if "sha256_antes" in op:
            ck("hash_operacion_previo",number,op["sha256_antes"] == (None if old is None else sha(old.encode()) if isinstance(old,str) else rh(old)))
            ck("hash_operacion_nuevo",number,op["sha256_despues"] == (sha(new.encode()) if isinstance(new,str) else rh(new)))
        if kind == "archivo":
            ck("antes_archivo_exacto",number,current == old); state[path]=new
        elif kind == "texto":
            ck("antes_texto_unico",number,current.count(old)==1); state[path]=current.replace(old,new,1)
        elif kind == "disposicion":
            ck("disposicion_no_preexistente",number,old is None and not any(r["claim_id"]==new["claim_id"] for r in current["disposiciones"]))
            current["disposiciones"].append(new)
        else:
            if kind == "sucesion":
                ck("fecha_sucesion_no_prefijada",new["fila_retirada"],new["fecha"] is None); new["fecha"]=start
            additions = new if kind == "filas" else [new]
            ck("cabeceras_invariables",number,all(set(r)==set(dialect[path][0]) for r in additions))
            if old is None:
                ck("alta_no_duplicada",number,not any(r in current for r in additions)); current.extend(additions)
            else:
                offsets=[i for i,r in enumerate(current) if r==old]
                ck("antes_fila_unico",number,len(offsets)==1)
                if len(offsets)!=1: raise RuntimeError("Antes no único")
                current[offsets[0]:offsets[0]+1]=additions
    for path,value in state.items():
        if path in dialect:
            if path.startswith("data/afirmaciones/"): value.sort(key=lambda r:int(r["#"][2:]))
            raw=serialize(dialect[path][0],value,*dialect[path][1:])
        elif isinstance(value,dict): raw=(json.dumps(value,ensure_ascii=False,indent=2)+"\n").encode()
        else: raw=value.encode()
        ck("segundo_materializador_igual",path,raw==future[path])
    def final(path): return future.get(path) if path in future else read(path)
    def rows(path): return parsed(final(path))[1]
    old_claims={r["#"]:r for p in scoped if p.startswith("data/afirmaciones/") and p.endswith(".csv") for r in parsed(capture[p])[1]}
    claim_list=[r for p in scoped if p.startswith("data/afirmaciones/") and p.endswith(".csv") for r in rows(p)]
    claims={r["#"]:r for r in claim_list}
    new_ids={f"C-{n}" for n in range(2839,2911)}
    ck("72_altas_sin_renumerar","corpus",len(old_claims)==2838 and len(claims)==len(claim_list)==2910 and set(claims)-set(old_claims)==new_ids and set(old_claims)<=set(claims))
    claim_ops={o["despues"]["#"]:o for o in ops if o["ruta"].startswith("data/afirmaciones/")}
    for key,row in old_claims.items(): ck("C_previas_fuera_operacion_intactas",key,key in claim_ops or claims[key]==row)
    details["altas_C"]=[{"id":key,"sha256":rh(claims[key])} for key in sorted(new_ids)]
    # Identidades de todas las dependencias, y DAG; no pertinencia científica.
    graph={key:set(expand_claim_refs(row["Atribución"])) for key,row in claims.items()}
    visited=set(); visiting=set()
    def dfs(key):
        if key in visiting: return False
        if key in visited: return True
        visiting.add(key)
        valid=all(child in claims and dfs(child) for child in graph[key])
        visiting.remove(key);visited.add(key);return valid
    for key in claims: ck("dependencias_C_DAG_nominal",key,dfs(key))
    succession_rows=rows(SUC); previous_succ=parsed(capture[SUC])[1]
    ck("15_sucesiones_con_681_preservada",SUC,len(succession_rows)==15 and succession_rows[:len(previous_succ)]==previous_succ and len(previous_succ)==1 and previous_succ[0]["fila_retirada"]=="C-681")
    retired={r["fila_retirada"] for r in succession_rows}
    for r in succession_rows:
        key=r["fila_retirada"];targets=r["filas_sustitutas"].split("; ")
        ck("retirada_glosa_no_reutilizada",key,tuple(claims[key][f] for f in ("Atribución","Predicado","Vigencia"))==("glosa","tiene_estado*","superada"))
        ck("sucesoras_explicitas_presentes",key,set(targets)<=set(claims) and len(set(targets))==len(targets) and key not in targets)
    details["sucesiones"] = succession_rows
    # Históricos nuevos y prueba durable del original de TODA nueva retirada.
    historic_ops=[o for o in ops if o["tipo"]=="archivo"]
    ck("13_historicos_distintos",len(historic_ops),len(historic_ops)==13 and len({o["ruta"] for o in historic_ops})==13)
    projection_author=json.loads(read(AUD+"PROPUESTA_AUTOR_RETIRADA_SEIS_CONTENEDORES_2026-09-27.json"))
    for op in historic_ops:
        hrows=parsed(future[op["ruta"]])[1];key=hrows[0]["#"]
        ck("historia_fila_completa",op["ruta"],len(hrows)==1 and set(hrows[0])==set(successions.CLAIM_HEADER))
        if "proyeccion_no_integrada" not in op["ruta"]: ck("historia_original_igual_canon",key,hrows[0]==old_claims[key])
        else:
            history=next(r["historial_proyeccion_no_integrada"] for r in projection_author["registros"] if r["claim_id"]==key)
            ck("proyeccion_separada_igual_autor",key,hrows[0]!=old_claims[key] and future[op["ruta"]]==history["contenido_csv_utf8"].encode() and sha(future[op["ruta"]])==history["sha256_bytes"] and rh(hrows[0])==history["sha256_fila"])
    for row in succession_rows[1:]:
        key=row["fila_retirada"]
        paths=re.findall(r"(?:docs/auditorias|data/auditoria/historial_afirmaciones)/[^\s;,()]+\.(?:json|csv)",row["motivo"])
        stored=[]
        for path in paths:
            raw=final(path)
            stored.extend(full_rows(json.loads(raw)) if path.endswith(".json") else parsed(raw)[1])
        ck("original_retirada_en_historia_durable",key,old_claims[key] in stored)
    # Citas y mapeos cruzados de los objetos cambiados, no lectura científica.
    for number,op in enumerate(ops):
        if not (op["ruta"].startswith("data/apendices/") or op["ruta"].startswith("docs/secciones/") or op["ruta"].startswith("data/tablas/")):continue
        value=op["despues"]
        parts=[value] if isinstance(value,str) else [str(v) for r in (value if isinstance(value,list) else [value]) for v in r.values()]
        refs=set(expand_claim_refs("\n".join(parts)))
        ck("consumidores_C_resuelven",number,refs<=set(claims))
    maps=[]
    for op in ops:
        if op["ruta"]!=MAP:continue
        r=op["despues"];value=norm(rows(r["csv_path"])[int(r["fila"])-2][r["columna"]]);refs=set(expand_claim_refs(r["afirmaciones"]))
        ck("mapeo_celda_y_hash_exactos",len(maps),value==r["contenido"] and sha((value+"\n").encode())==r["contenido_sha256"])
        ck("mapeo_sin_contenedor_retirado",len(maps),bool(refs) and refs<=set(claims) and not refs&retired)
        maps.append({"ruta":r["csv_path"],"fila":r["fila"],"columna":r["columna"],"afirmaciones":r["afirmaciones"],"sha256":rh(r)})
    details["mapeos"] = maps
    for op in ops:
        if op["ruta"]=="data/auditoria/requisitos_disposiciones.csv":
            ck("control_no_autocerrado",op["despues"]["id_requisito"],all(op["antes"][k]==op["despues"][k] for k in ("tipo","estado_disposicion","resultado_control","huella_control_sha256")))
    # BN455: antes inalterado salvo universo, fechas ligadas una a una.
    bnchanges=[o for o in ops if o["ruta"].startswith("data/busquedas_negativas/")]
    ck("408_BN_sin_bajas",len(bnchanges),len(bnchanges)==408)
    oldinv="62fe8db317f35c6679f79343610a8ebd1e1069944c66769b477742860e2791bc";newinv="3750d9fa24ff5e6ed83d6a0a1fa088498d669380579671c6bfb899d03986956f"
    bnhashes={}
    for op in bnchanges:
        key=op["despues"]["clave"];bnhashes[key]=rh(op["despues"])
        ck("BN_solo_universo_hash",key,op["despues"]=={k:v.replace(oldinv,newinv).replace("(451 artefactos)","(455 artefactos)") for k,v in op["antes"].items()})
    dates_before=parsed(capture[DATES])[1];dates_after=rows(DATES)
    ck("2065_fechas_previas_intactas",DATES,len(dates_before)==2065 and dates_after[:2065]==dates_before and final(DATES).startswith(capture[DATES]))
    ck("816_fechas_nuevas",DATES,len(dates_after)==2881)
    date_counts=Counter()
    for i,r in enumerate(dates_after[2065:],2066):
        proof=read(r["evidencia_local"]);proof_rows=parsed(proof)[1]
        n=int(re.search(r"fila CSV (\d+)",r["localizador_evidencia"])[1]);pr=proof_rows[n-2]
        date_field="fin_consulta_utc" if "fin_consulta_utc" in pr else "fecha_ejecucion"
        hash_field="sha256_fila_prospectiva455" if "sha256_fila_prospectiva455" in pr else "huella_fila_bn_sha256"
        ck("fecha_real_ligada_a_prueba",i,sha(proof)==r["huella_evidencia_sha256"] and r["clave_bn"]==pr["clave_bn"] and r["fecha_ejecucion"]==pr[date_field] and r["huella_fila_bn_sha256"]==pr[hash_field]==bnhashes[r["clave_bn"]] and r["clase_fecha"]=="REINSPECCION" and r["fecha_ejecucion"]<start)
        datetime.strptime(r["fecha_ejecucion"],"%Y-%m-%dT%H:%M:%SZ")
        date_counts[r["evidencia_local"]]+=1
    details["fechas_agregadas_por_prueba"]=dict(date_counts)
    # Acceso e impactos propios por todas las C finales, no cifras heredadas.
    accesses=rows("exports/acceso_fuentes.csv");old_access=parsed(capture["exports/acceso_fuentes.csv"])[1];a_index={r["clave"]:r for r in accesses}
    a_sources=rows("data/apendices/A_fuentes.csv")
    ck("528_fuentes_A_acceso_unicas","indices",len(accesses)==len(a_index)==528 and set(a_index)=={r["clave"] for r in a_sources})
    count=Counter();only=Counter()
    for key,row in claims.items():
        refs=own_sources(row["Fuente"])
        ck("parser_S_independiente_mismo_contrato",key,refs==set(expand_source_refs(row["Fuente"])))
        count.update(refs)
        if len(refs)==1:only.update(refs)
    for row in accesses:
        key=row["clave"]
        ck("impactos_finales_recomputados",key,row["afirmaciones_que_la_citan"]==str(count[key]) and row["de_las_cuales_fuente_unica"]==str(only[key]))
        ck("acceso_sin_placeholders",key,all(isinstance(v,str) for v in row.values()))
    for row in old_access:
        if row["clave"]=="S517":continue
        ck("526_metadatos_acceso_preservados",row["clave"],all(a_index[row["clave"]][k]==v for k,v in row.items() if k not in IMPACTS))
    proposed_access=json.loads(read(AUD+"PROPUESTA_AUTOR_ACCESO_S517_S563_2026-09-27.json"))
    for delta in proposed_access["cambios"]:
        r=delta["despues"];ck("acceso_dos_deltas_nominales",r["clave"],all(a_index[r["clave"]][k]==v for k,v in r.items() if k not in IMPACTS))
    details["impactos_modificados"]=[{"clave":o["despues"]["clave"],"citas":o["despues"]["afirmaciones_que_la_citan"],"unicas":o["despues"]["de_las_cuales_fuente_unica"]} for o in aops]
    # Firmas ajenas: resolver todos los artefactos contra bytes y propuestas.
    records=json.loads(final(REG))["disposiciones"];ck("14_disposiciones",REG,len(records)==14)
    signature_details=[]
    for r in records:
        refs=[r["evidencia_autor"],r["revision_independiente"]]+[{"ruta":p,"sha256":h} for p,h in r["artefactos_soporte"].items()]
        for ref in refs:ck("artefacto_firma_vigente",r["claim_id"]+" "+ref["ruta"],sha(read(ref["ruta"]))==ref["sha256"])
        review=json.loads(read(r["revision_independiente"]["ruta"]))
        ck("firma_propuesta_exacta",r["claim_id"],review["disposicion_sha256"]==rh({k:v for k,v in r.items() if k!="revision_independiente"}) and review["claim_id"]==r["claim_id"] and review["dictamen"]=="CONFORME" and review["revisor"]!=r["autor"])
        for key,h in r["afirmaciones_soporte"].items():ck("C_firmada_igual_prospectiva",r["claim_id"]+" "+key,rh(claims[key])==h)
        signature_details.append({"claim_id":r["claim_id"],"revision":r["revision_independiente"],"autor":r["autor"],"revisor":review["revisor"],"fecha_autor":r["fecha_utc"],"fecha_revision":review["fecha_utc"],"componentes":len(r["componentes"])})
    details["firmas_ligadas"]=signature_details
    # Copia privada generada, con mismos bytes de las entradas; nunca repo vivo.
    sandbox=destination/"corpus_prospectivo";sandbox.mkdir()
    for path,raw in capture.items():
        target=sandbox/path;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
    for path,raw in future.items():
        target=sandbox/path;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
    validation={}
    try:
        got=dispositions.load(sandbox,rows(RES),[r for p in TARGETS for r in rows(p)],rows(COR),start_bn=147,positive_claims={"C-2472","C-2489"})
        validation["disposiciones"]={"resultado":"VALIDO_NOMINAL", "n":len(got)};ck("consumidor_disposiciones_real","14",len(got)==14)
    except Exception as e:validation["disposiciones"]={"error":repr(e)};ck("consumidor_disposiciones_real","error",False)
    try:
        validation["sucesiones"]=successions.validate(sandbox);ck("consumidor_sucesiones_real","15",validation["sucesiones"]["sucesiones"]==15)
    except Exception as e:validation["sucesiones"]={"error":repr(e)};ck("consumidor_sucesiones_real","error",False)
    try:
        g_output=g_trace.build(sandbox)
        target_row=next(r for r in rows("data/auditoria/integracion_material_g.csv") if r["material"]=="repertorio preanimal")
        ck("G_proyeccion_real_fila_nominal","repertorio preanimal",target_row in parsed(g_output)[1])
        generated_row=next(r for r in parsed(g_output)[1] if r["material"]=="repertorio preanimal")
        validation["G"]={"sha256_generado":sha(g_output),"sha256_prospectivo":sha(final("data/auditoria/integracion_material_g.csv")),"igual_archivo_completo":g_output==final("data/auditoria/integracion_material_g.csv"),"diferencias_fila":{k:{"plan":target_row[k],"build":generated_row[k]} for k in target_row if target_row[k]!=generated_row[k]}}
    except Exception as e:validation["G"]={"error":repr(e)};ck("G_proyeccion_real_fila_nominal","error",False)
    # Ningún dato/propuesta leído cambió; destinos nuevos siguen ausentes en vivo.
    for path,raw in capture.items():ck("entrada_viva_sin_escritura",path,(ROOT/path).read_bytes()==raw)
    ck("membresia_canon_invariable","scope",scoped==sorted([p.relative_to(ROOT).as_posix() for directory in ("data","docs/secciones") for p in (ROOT/directory).rglob("*") if p.is_file()]+["exports/acceso_fuentes.csv"]))
    for path in absent:ck("nuevo_historico_no_escrito",path,not (ROOT/path).exists())
    end=utc()
    result={"version":1,"revisor":"/root/verificacion_fuentes_nuevas","independencia":"COTEJO_MECANICO_INDEPENDIENTE_SIN_AUTORIA_DEL_PLAN_NI_FIRMAS_CIENTIFICAS_NUEVAS","inicio_utc":start,"fin_utc":end,"fecha_sucesiones_ficticia_de_ensayo":start,"canon_escrito":False,"ciencia_adjudicada":False,"fixture_sha256":sha(Path(__file__).read_bytes()),"operaciones":len(ops),"operaciones_sha256":rh(ops),"archivos":[{k:v for k,v in r.items() if k not in {"patch","contenido_despues"}} for r in evaluated["archivos"]],"entradas_sha256":{p:sha(b) for p,b in sorted(capture.items())},"detalles":details,"validadores_en_copia_privada":validation,"comprobaciones":checks,"fallos":[c for c in checks if not c["pass"]],"limites":["La fecha de sucesiones de este ensayo no es la futura inscripción canónica; debe sustituirse por UTC real al aplicar.","Las firmas ajenas son cotejadas por ligadura/huellas, no reemitidas ni convertidas en aprobación del censo.","El remediador recién corregido no se ejecuta ni aprueba aquí. Código y make verify requieren sus controles propios.","Copias y evaluadores sólo en /tmp; no prueba conservación transaccional ante escrituras posteriores."]}
    result["dictamen"]="CONFORME_MECANICO_NOMINAL" if not result["fallos"] else "NO_CONFORME"
    out=destination/"evidencia_revision_independiente_plan_final_2026-09-27.json"
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"dictamen":result["dictamen"],"comprobaciones":len(checks),"fallos":result["fallos"],"inicio":start,"fin":end,"salida":str(out),"sha256":sha(out.read_bytes()),"validadores":validation},ensure_ascii=False,indent=2))
    return bool(result["fallos"])


if __name__=="__main__":sys.exit(main(Path(sys.argv[1])))

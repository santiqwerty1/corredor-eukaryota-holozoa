"""Cotejo posterior en sólo lectura contra snapshot prospectivo independiente.

No reconstruye un antes desde el canon integrado ni ejecuta apply_patch/build write.
La copia previa debe satisfacer todas sus huellas fijadas antes de integrar.
"""
import csv
import hashlib
import io
import json
import re
import stat
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).parent))
from revision_independiente_plan_final_20260927 import own_sources
from scripts import residual_semantic_dispositions as dispositions
from scripts import check_claim_successions as successions
from scripts import audit_chronology
from scripts.corpus_io import expand_source_refs

AUD = "docs/auditorias/"
FIXED = {
    AUD + "evidencia_revision_independiente_plan_final_2026-09-27.json": "2d703b7278d8d90637d8e6079f58477de2ae1b0b57c688656d96afb58b1198e0",
    AUD + "cotejo_delta_composicion_1617_NC_HUELLAS_2026-09-27.json": "6fa57e24109e368031c10677a6b5555c8a6279c1ab36be6678e7099aefa0757a",
    AUD + "MATERIALIZACION_LOTE_NOMINAL_1617_2026-09-27.json": "659b93f672bd03602b6289a7beaa452dfe7142dc5b7ed311b85269ec4480ad55",
    AUD + "PROPUESTA_AUTOR_TRES_GLOSAS_PERKINSELA_2026-09-27.json": "7315db1c3e597af0052bb7c83872825ae54af6a73df0c3bfa66cee4afbc8f28f",
    AUD + "ADENDA_AUTOR_MECANICA_NC_PLAN_G01_2026-09-27.json": "67a0649e024725e5d637093fa749033ab1cfa2803bbd1741db39951799964500",
    AUD + "COTEJO_INDEPENDIENTE_ADENDA_MECANICA_G01_2026-09-27.md": "9ba7a2ddc28e76400ee35e15c3204ecd6b01737f6e987dac459cca7c5d477a06",
    AUD + "cotejo_independiente_fe_serializacion_glosas_2026-09-27.json": "5bcbbc4d7e9e13a6a0bfb4e5bb0b453d11e6812982489baa4e3214fd7ab5aae2",
    AUD + "evidencia_revision_independiente_bn455_2026-09-27.json": "51e03c9ca65ba6a07d6e16295c4e901e57c8ceead9ac96433a50555e85514eea",
}
SUC = "data/auditoria/sucesiones_afirmaciones.csv"
REG = "data/auditoria/disposiciones_residuales_semanticas_v1.json"
DATES = "data/auditoria/fechas_ejecuciones_bn.csv"
MAP = "data/auditoria/mapeo_celdas_afirmaciones.csv"
C15 = "data/afirmaciones/15.csv"
G = "data/auditoria/integracion_material_g.csv"
IMPACTS = {"afirmaciones_que_la_citan", "de_las_cuales_fuente_unica"}


def sha(raw): return hashlib.sha256(raw).hexdigest()
def rh(obj): return sha((json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode())
def utc(): return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def parsed(raw):
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""))
    return reader.fieldnames, list(reader)
def serial(header, rows, quoting, ending):
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=header, quoting=quoting, lineterminator=ending)
    writer.writeheader(); writer.writerows(rows)
    return out.getvalue().encode()
def mutate_csv(raw, transform):
    header, rows = parsed(raw)
    dialects = [(q,e) for q in (csv.QUOTE_MINIMAL,csv.QUOTE_ALL) for e in ("\n","\r\n") if serial(header,rows,q,e)==raw]
    if not dialects: raise ValueError("Dialecto previo no reproducible")
    transform(rows)
    return serial(header, rows, *dialects[0])
def identity(p):
    s=p.lstat()
    if not stat.S_ISREG(s.st_mode): raise ValueError("Ruta no regular: "+str(p))
    return [s.st_dev,s.st_ino,s.st_mode,s.st_size,s.st_mtime_ns,s.st_ctime_ns]


def main(snapshot, destination):
    if not snapshot.is_dir() or not snapshot.resolve().is_relative_to(Path("/tmp")): raise ValueError("Snapshot previo local requerido")
    if not destination.is_dir() or any(destination.iterdir()) or not destination.resolve().is_relative_to(Path("/tmp")): raise ValueError("Destino /tmp vacío requerido")
    start=utc(); checks=[]; captured={}; ids={}; details={}
    def ck(kind,key,ok): checks.append({"tipo":kind,"id":str(key),"pass":bool(ok)})
    def read(path):
        p=ROOT/path
        if not p.resolve().is_relative_to(ROOT): raise ValueError("Ruta fuera de raíz")
        before=identity(p); raw=p.read_bytes()
        if identity(p)!=before: raise ValueError("Carrera de entrada: "+path)
        if path in captured and captured[path]!=raw: raise ValueError("Entrada cambió: "+path)
        captured[path]=raw; ids[path]=before
        return raw
    for p,h in FIXED.items(): ck("expediente_fijo",p,sha(read(p))==h)
    previous=json.loads(captured[list(FIXED)[0]]); composition=json.loads(captured[list(FIXED)[1]])
    journal=json.loads(captured[list(FIXED)[2]]); glosas=json.loads(captured[list(FIXED)[3]])
    g=json.loads(captured[list(FIXED)[4]]); bnproof=json.loads(captured[list(FIXED)[7]])
    previous_files={r["ruta"]:r for r in previous["archivos"]}
    composition_files={r["ruta"]:r for r in composition["archivos_finales"]}
    author_files={r["ruta"]:r for r in journal["archivos"]}
    ck("poblacion_49_exacta","rutas",len(journal["archivos"])==len(author_files)==49 and set(author_files)==set(previous_files)==set(composition_files))
    ck("plan_final_misma_identidad","1617",journal["operaciones"]==1617 and journal["sha256_operaciones_json_compacto_con_lf"]==composition["plan1617_sha256"]=="6ef599428bda97cb4062340cdac7a26a3d2dc07ec5aa2da68e31dd45dcaa52fc")
    inscription=journal["fecha_inscripcion_sucesiones_utc"]
    datetime.strptime(inscription,"%Y-%m-%dT%H:%M:%SZ")
    ck("fecha_inscripcion_posterior_real","18:10:53",inscription=="2026-09-27T18:10:53Z" and composition["fin_utc"]<inscription<=journal["fin_cotejo_utc"]<=start)
    expected={}
    for p,meta in previous_files.items():
        raw=(snapshot/p).read_bytes()
        ck("snapshot_previo_fijado",p,sha(raw)==meta["sha256_despues"])
        if sha(raw)!=meta["sha256_despues"]: raise ValueError("Snapshot previo caducó: "+p)
        expected[p]=raw
        ck("antes_autor_contra_prueba_independiente",p,author_files[p]["sha256_antes"]==meta["sha256_antes"])
    def update_glosas(rows):
        for obj in glosas["C_deltas"]:
            offsets=[i for i,r in enumerate(rows) if r==obj["antes"]]
            ck("delta_glosa_antes_unico",obj["claim_id"],len(offsets)==1)
            if len(offsets)!=1: raise ValueError("Antes glosa no único")
            rows[offsets[0]]=obj["despues_propuesto"]
    expected[C15]=mutate_csv(expected[C15],update_glosas)
    def update_g(rows):
        op=g["operaciones"][0]; offsets=[i for i,r in enumerate(rows) if r==op["antes"]]
        ck("adenda_G_antes_unico","sin_autoaprobacion",len(offsets)==1)
        if len(offsets)!=1: raise ValueError("Antes G no único")
        rows[offsets[0]]=op["despues"]
    expected[G]=mutate_csv(expected[G],update_g)
    original_succ=parsed(expected[SUC])[1]
    def update_dates(rows):
        ck("15_sucesiones_14_fechas_ensayo","snapshot",len(rows)==15 and rows[0]["fila_retirada"]=="C-681" and all(r["fecha"]==previous["fecha_sucesiones_ficticia_de_ensayo"] for r in rows[1:]))
        for r in rows[1:]: r["fecha"]=inscription
    expected[SUC]=mutate_csv(expected[SUC],update_dates)
    summary=[]
    for p,raw in expected.items():
        live=read(p);author=author_files[p]
        ck("bytes_materializados_igual_snapshot_mas_adendas",p,live==raw)
        ck("diario_autor_igual_bytes_independientes",p,sha(raw)==author["sha256_despues"] and len(raw)==author["bytes_despues"])
        ck("composicion1617_previa_igual_salvo_fecha",p,p==SUC or sha(raw)==composition_files[p]["sha256_despues"])
        summary.append({"ruta":p,"sha256_antes_fijado":previous_files[p]["sha256_antes"],"sha256_prospectivo1613":previous_files[p]["sha256_despues"],"sha256_esperado_materializado":sha(raw),"sha256_vivo":sha(live),"bytes":len(live)})
    # Datos científicos fuera de las49rutas: comparación con el snapshot anterior,
    # no con derivados que raíz está regenerando por separado.
    science_prefix=("data/afirmaciones/","data/apendices/","data/tablas/","data/busquedas_negativas/","docs/secciones/")
    science_paths=sorted(p.relative_to(ROOT).as_posix() for directory in ("data/afirmaciones","data/apendices","data/tablas","data/busquedas_negativas","docs/secciones") for p in (ROOT/directory).rglob("*") if p.is_file())
    old_science=sorted(p for p in previous["entradas_sha256"] if p.startswith(science_prefix))
    ck("sin_altas_ni_bajas_archivos_ciencia","membresia",science_paths==old_science)
    for p in science_paths:
        raw=read(p)
        ck("ciencia_fuera_49_intacta",p,p in expected or sha(raw)==previous["entradas_sha256"][p])
    def rows(p): return parsed(read(p))[1]
    claims_list=[r for p in science_paths if p.startswith("data/afirmaciones/") for r in rows(p)]
    claims={r["#"]:r for r in claims_list}
    ck("2910C_unicas_72altas_contiguas","indices",len(claims)==len(claims_list)==2910 and {k for k in claims if int(k[2:])>=2839}=={f"C-{n}" for n in range(2839,2911)})
    for item in previous["detalles"]["altas_C"]: ck("alta_C_exacta_antes_ensayada",item["id"],rh(claims[item["id"]])==item["sha256"])
    for obj in glosas["C_deltas"]: ck("tres_glosas_filas_exactas",obj["claim_id"],claims[obj["claim_id"]]==obj["despues_propuesto"])
    succ=rows(SUC)
    ck("C681_sucesion_intacta","historia",succ[0]==original_succ[0])
    for i,r in enumerate(succ[1:],1): ck("14_sucesiones_solo_fecha_efectiva",r["fila_retirada"],r=={**original_succ[i],"fecha":inscription})
    histories=[p for p in expected if "historial_afirmaciones/" in p]
    ck("13_historicos_7originales_6proyecciones","historias",len(histories)==13 and sum("proyeccion_no_integrada" in p for p in histories)==6)
    history_records={p:rows(p)[0] for p in histories}
    for p,r in history_records.items(): ck("historico_fila_completa",p,set(r)==set(successions.CLAIM_HEADER))
    ck("C1581_historial_completo_preservado","fila",history_records["data/auditoria/historial_afirmaciones/C-1581_2026-09-27.csv"]["#"]=="C-1581")
    # Todos los54mapas ya cotejados por celda, ahora frente a los bytes vivos.
    map_index={(r["csv_path"],r["fila"],r["columna"]):r for r in rows(MAP)}
    for m in previous["detalles"]["mapeos"]:
        key=(m["ruta"],m["fila"],m["columna"]);r=map_index[key]
        value=" ".join(rows(m["ruta"])[int(m["fila"])-2][m["columna"]].split())
        ck("mapeo_vivo_nominal",key,rh(r)==m["sha256"] and value==r["contenido"] and sha((value+"\n").encode())==r["contenido_sha256"])
    # Ligadura de cada firma, no reemisión científica.
    records=json.loads(read(REG))["disposiciones"]; signature_details=[]
    ck("14_disposiciones_sin_altas_extra","registro",len(records)==14 and len({r["claim_id"] for r in records})==14)
    for r in records:
        references=[r["evidencia_autor"],r["revision_independiente"]]+[{"ruta":p,"sha256":h} for p,h in r["artefactos_soporte"].items()]
        for ref in references: ck("artefacto_firma_vigente",r["claim_id"]+" "+ref["ruta"],sha(read(ref["ruta"]))==ref["sha256"])
        review=json.loads(read(r["revision_independiente"]["ruta"]))
        ck("disposicion_firma_exacta",r["claim_id"],review["disposicion_sha256"]==rh({k:v for k,v in r.items() if k!="revision_independiente"}) and review["claim_id"]==r["claim_id"] and review["dictamen"]=="CONFORME" and review["revisor"]!=r["autor"] and review["fecha_utc"]<inscription)
        for c,h in r["afirmaciones_soporte"].items(): ck("C_soporte_firma_exacta",r["claim_id"]+" "+c,rh(claims[c])==h)
        signature_details.append({"claim_id":r["claim_id"],"revision":r["revision_independiente"],"autor":r["autor"],"revisor":review["revisor"],"fecha_utc":review["fecha_utc"]})
    ck("ocho_S10_seis_otras","firmas",sum("s10" in r["revision"]["ruta"] for r in signature_details)==8 and len(signature_details)==14)
    #408filas BN ligadas a las consultas independientes; no nueva búsqueda aquí.
    bnrows=[r for p in science_paths if p.startswith("data/busquedas_negativas/") for r in rows(p)]
    bn={r["clave"]:r for r in bnrows}
    ck("494BN_sin_duplicadas","poblacion",len(bnrows)==len(bn)==494)
    for q in bnproof["consultas"]:
        if "clave_bn" not in q: continue
        ck("408BN_igual_fila_ejecutada",q["clave_bn"],rh(bn[q["clave_bn"]])==q["sha256_fila_prospectiva455"])
    dates=rows(DATES); previous_dates=parsed((snapshot/DATES).read_bytes())[1]
    ck("2881fechas_con2065anteriores","poblacion",len(dates)==2881 and dates==previous_dates)
    counts=Counter()
    for i,r in enumerate(dates[2065:],2066):
        proof=read(r["evidencia_local"]); proof_rows=parsed(proof)[1]
        n=int(re.search(r"fila CSV (\d+)",r["localizador_evidencia"])[1]);q=proof_rows[n-2]
        date_field="fin_consulta_utc" if "fin_consulta_utc" in q else "fecha_ejecucion"
        hash_field="sha256_fila_prospectiva455" if "sha256_fila_prospectiva455" in q else "huella_fila_bn_sha256"
        ck("816fechas_ejecutadas_antes_inscripcion",i,sha(proof)==r["huella_evidencia_sha256"] and r["clave_bn"]==q["clave_bn"] and r["fecha_ejecucion"]==q[date_field] and r["huella_fila_bn_sha256"]==q[hash_field]==rh(bn[r["clave_bn"]]) and r["clase_fecha"]=="REINSPECCION" and r["fecha_ejecucion"]<inscription)
        counts[r["evidencia_local"]]+=1
    ck("dos_ejecuciones408","fechas",len(counts)==2 and set(counts.values())=={408})
    # Impactos recalculados desde2910C y metadatos ya fijos del prospectivo.
    accesses=rows("exports/acceso_fuentes.csv"); aindex={r["clave"]:r for r in accesses}
    sources=rows("data/apendices/A_fuentes.csv")
    ck("528S_A_acceso_indices_exactos","fuentes",len(sources)==len(accesses)==len(aindex)==528 and {r["clave"] for r in sources}==set(aindex))
    count=Counter();only=Counter()
    for key,r in claims.items():
        refs=own_sources(r["Fuente"])
        ck("parser_fuentes_independiente",key,refs==set(expand_source_refs(r["Fuente"])))
        count.update(refs)
        if len(refs)==1: only.update(refs)
    for key,r in aindex.items(): ck("impactos_acceso_recalculados",key,r["afirmaciones_que_la_citan"]==str(count[key]) and r["de_las_cuales_fuente_unica"]==str(only[key]) and all(isinstance(v,str) for v in r.values()))
    prospective_access={r["clave"]:r for r in parsed((snapshot/"exports/acceso_fuentes.csv").read_bytes())[1]}
    for key,r in aindex.items(): ck("metadatos_acceso_prospectivos_sin_delta",key,all(r[k]==v for k,v in prospective_access[key].items() if k not in IMPACTS))
    # Fuentes455: mismas identidades de contenido antes/después de esta lectura.
    source_paths=sorted(p for p in (ROOT/"fuentes").iterdir() if p.is_file()); source_records={}
    old_inventory=bnproof["inventario"]["snapshot"]
    for p in source_paths:
        relative=p.relative_to(ROOT).as_posix();ident=identity(p);h=hashlib.sha256()
        with p.open("rb") as f:
            for block in iter(lambda:f.read(1048576),b""): h.update(block)
        source_records[relative]={"sha256":h.hexdigest(),"identidad":ident}
        ck("fuente455_sin_mutacion",relative,relative in old_inventory and h.hexdigest()==old_inventory[relative]["sha256"] and ident[3]==old_inventory[relative]["identidad"][3] and identity(p)==ident)
    inv=sha(("\n".join("\0".join((Path(p).name,r["sha256"],str(r["identidad"][3]))) for p,r in source_records.items())+"\n").encode())
    ck("inventario455_contenido_exacto","digest",len(source_records)==455 and set(source_records)==set(old_inventory) and inv==bnproof["inventario"]["sha256"])
    # Consumidores reales en modo sólo lectura. No se ejecuta build --write.
    validations={}
    for module in (dispositions,successions,audit_chronology): read(Path(module.__file__).relative_to(ROOT).as_posix())
    try:
        got=dispositions.load(ROOT,rows("data/auditoria/residuales_trazabilidad_no_conformes_v3.csv"),rows("data/auditoria/celdas_no_conformes_trazabilidad_v1.csv")+rows("data/auditoria/celdas_no_conformes_trazabilidad_v2.csv"),rows("data/auditoria/correcciones_celdas_semanticas_v1.csv"),start_bn=147,positive_claims={"C-2472","C-2489"})
        validations["disposiciones"]={"n":len(got)};ck("consumidor_real_disposiciones","14",len(got)==14)
    except Exception as e: validations["disposiciones"]={"error":repr(e)};ck("consumidor_real_disposiciones","error",False)
    try:
        validations["sucesiones"]=successions.validate(ROOT);ck("consumidor_real_sucesiones","15",validations["sucesiones"]["sucesiones"]==15)
    except Exception as e: validations["sucesiones"]={"error":repr(e)};ck("consumidor_real_sucesiones","error",False)
    try:
        registry=audit_chronology.load_search_dates(ROOT)
        validations["cronologia"]={"errores":registry.errors,"filas":len(dates)};ck("consumidor_real_cronologia","registro",not registry.errors)
    except Exception as e: validations["cronologia"]={"error":repr(e)};ck("consumidor_real_cronologia","error",False)
    for p,raw in captured.items(): ck("relectura_final_estable",p,(ROOT/p).read_bytes()==raw and identity(ROOT/p)==ids[p])
    ck("membresia_fuentes_final_estable","455",source_paths==sorted(p for p in (ROOT/"fuentes").iterdir() if p.is_file()))
    for p,r in source_records.items(): ck("identidad_fuente_final_estable",p,identity(ROOT/p)==r["identidad"])
    end=utc();failed=[c for c in checks if not c["pass"]]
    result={"version":1,"revisor":"/root/verificacion_fuentes_nuevas","independencia":"COTEJO_INDEPENDIENTE_DE_MATERIALIZACION_SIN_AUTORIA_DE_LA_EJECUCION","inicio_utc":start,"fin_utc":end,"fecha_inscripcion_cotejada_utc":inscription,"dictamen":"CONFORME_MATERIALIZACION_MECANICA_NOMINAL" if not failed else "NO_CONFORME","fixture_sha256":sha(Path(__file__).read_bytes()),"snapshot_previo":str(snapshot),"entradas_sha256":{p:sha(raw) for p,raw in sorted(captured.items())},"archivos49":summary,"firmas14":signature_details,"fechas_agregadas_por_prueba":dict(counts),"inventario_fuentes":{"n":len(source_records),"sha256":inv},"consumidores_reales":validations,"comprobaciones":checks,"fallos":failed,"canon_escrito":False,"aprobacion_cientifica_nueva":False,"G_autoaprobada":False,"limites":["Se coteja el estado final contra bytes prospectivos independientes y tres glosas/G/UTC declaradas; no se observa retrospectivamente el orden físico de escritura.","El orden históricos primero y sucesiones último consta en el diario autoral, no se eleva aquí a observación independiente durante la ejecución.","La adenda G fue escrita por este agente; se verifica su materialización y la ligadura del cotejo ajeno de raíz, no se autoaprueba su justificación.","Ocho firmas S10 de este agente son antecedente científico propio; se comprueba su integridad sin emitir una segunda aprobación independiente de sí mismo. Las otras seis conservan sus revisores.","Derivados fuera de49rutas, código integral, punto fijo, censos,210controles y make verify no se aprueban por este cotejo.","Registros BN se ligan a consultas reales anteriores; no se ejecutan nuevamente410consultas ni se convierte cero literal en ausencia biológica.","Snapshot y relecturas detectan cambios durante estas lecturas; no prometen transacción ni resistencia a modificaciones posteriores."]}
    path=destination/"cotejo_independiente_materializacion_1617_2026-09-27.json"
    path.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"dictamen":result["dictamen"],"inicio":start,"fin":end,"comprobaciones":len(checks),"fallos":failed,"consumidores":validations,"salida":str(path),"sha256":sha(path.read_bytes())},ensure_ascii=False,indent=2))
    return bool(failed)


if __name__=="__main__": raise SystemExit(main(Path(sys.argv[1]),Path(sys.argv[2])))

"""Revisión propia de selección nominal BN455; canon sólo lectura.

No implementa deduplicador ni modifica el consumidor. Construye un candidato
desde las408 preimágenes completas fijadas y lo prueba en /tmp con adversarios.
"""
import csv
import hashlib
import io
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
from scripts import audit_chronology as chronology

P="docs/auditorias/PROPUESTA_AUTOR_REPARACION_FECHAS_BN455_2026-09-27.json"
MD="docs/auditorias/PROPUESTA_REPARACION_CRONOLOGIA_BN455_2026-09-27.md"
REG="data/auditoria/fechas_ejecuciones_bn.csv"
ARCH="docs/auditorias/historial_fechas_bn_2881_antes_reparacion_2026-09-27.csv"
AUTHOR="docs/auditorias/ejecuciones_autor_bn_prospectivas_inventario455_2026-09-27.csv"
REVIEW="docs/auditorias/ejecuciones_revision_independiente_bn455_2026-09-27.csv"
PRIOR="docs/auditorias/cotejo_independiente_materializacion_1617_NC_2026-09-27.json"
FIXED={P:"4d2bb496c0d4680212a58a235b64553ef4be40b0141a215afde0a551820479ff",MD:"e564e3ca69c6a19a972666198faeffddddadca7d6b42e76a31e854d08e0e061b",PRIOR:"f340c80c68c2e15ceab96f56ee3ba2976f927c948948c8461eab0efec2e3b040"}

def utc():return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def sha(raw):return hashlib.sha256(raw).hexdigest()
def rh(obj):return sha((json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(",",":"))+"\n").encode())
def rows(raw):return list(csv.DictReader(io.StringIO(raw.decode("utf-8"),newline="")))
def serialized(rs):
    stream=io.StringIO(newline="");w=csv.DictWriter(stream,fieldnames=chronology.SEARCH_HEADER,quoting=csv.QUOTE_ALL,lineterminator="\n");w.writeheader();w.writerows(rs);return stream.getvalue().encode()

def main(destination):
    if not destination.is_dir() or any(destination.iterdir()) or not destination.resolve().is_relative_to(Path("/tmp")):raise ValueError("Destino /tmp vacío requerido")
    start=utc();checks=[];captured={};stats={}
    def ck(k,ok):checks.append({"id":k,"pass":bool(ok)})
    def read(path):
        p=ROOT/path
        if p.is_symlink() or not p.resolve().is_relative_to(ROOT):raise ValueError("Ruta no local regular")
        s=p.stat();b=p.read_bytes()
        if p.stat()!=s:raise ValueError("Entrada cambió durante lectura")
        if path in captured and b!=captured[path]:raise ValueError("Entrada cambió: "+path)
        captured[path]=b;stats[path]=s;return b
    for p,h in FIXED.items():ck("expediente_fijo:"+p,sha(read(p))==h)
    proposal=json.loads(captured[P]);prior=json.loads(captured[PRIOR]);original=read(REG);history=read(ARCH)
    ck("historia_preexistente_identica_2881",original==history and len(history)==1121176 and sha(history)==proposal["archivo_historico_previo"]["sha256"]==proposal["registro"]["sha256_antes"]=="ce3d5777ad85dcc134ffb4f67b1edb9dec030b5c61b832dca75e34cce52b15b3")
    ck("version_del_fallo_previo_exacta",sha(original)==prior["entradas_sha256"][REG])
    ck("sin_implementacion_ni_autofirma",proposal["revision_independiente"] is None and proposal["autor"]!="/root/verificacion_fuentes_nuevas" and proposal["estado"]=="PENDIENTE_REVISION_INDEPENDIENTE")
    for key in ("ruta","consumidor"):
        p=proposal["contrato"][key];h=proposal["contrato"]["sha256" if key=="ruta" else "consumidor_sha256"]
        ck("contrato_consumidor_intacto:"+p,sha(read(p))==h)
    for e in proposal["evidencias_preservadas"]:ck("ambas_series_preservadas:"+e["ruta"],sha(read(e["ruta"]))==e["sha256"])
    before=rows(original);lines=original.splitlines(keepends=True)
    ck("2881_filas_sin_saltos_internos",len(before)==2881 and len(lines)==2882 and serialized(before)==original and all(len(rows(lines[0]+line))==1 for line in lines[1:]))
    ck("2065_prefijo_hash_historico",sha(b"".join(lines[:2066]))==proposal["resultado_exacto"]["prefijo_2065_mas_cabecera_sha256"]=="089cd9b1a227238a9574084d649a77070a41a72d48143133835623b391873b57")
    pairs=proposal["parejas"];ck("408_parejas_completas",len(pairs)==408 and len({p["clave_bn"] for p in pairs})==408)
    groups=defaultdict(list)
    for index,r in enumerate(before,2):groups[(r["clave_bn"],r["huella_fila_bn_sha256"])].append((index,r))
    duplicate_keys={k for k,v in groups.items() if len(v)>1}
    ck("408_identidades_duplicadas_exactas",duplicate_keys=={(p["clave_bn"],p["huella_fila_bn_sha256"]) for p in pairs} and all(len(groups[k])==2 for k in duplicate_keys))
    author=rows(captured[AUTHOR]);review=rows(captured[REVIEW]);ck("dos_series408",len(author)==len(review)==408)
    bns={r["clave"]:r for p in sorted((ROOT/"data/busquedas_negativas").glob("*.csv")) for r in rows(read(p.relative_to(ROOT).as_posix()))}
    removals=set();retained=set();pair_results=[];a_times=[];r_times=[]
    for p in pairs:
        key=p["clave_bn"];h=p["huella_fila_bn_sha256"];old=p["retirar_solo_del_registro_operativo"];keep=p["conservar_operativa_sin_modificar"]
        ni=p["fila_csv_origen_retirar"];nk=p["fila_csv_origen_conservar"];n=p["fila_csv_en_ambas_evidencias"]
        a=author[n-2];r=review[n-2]
        same=lambda row:(row["clave_bn"],row["huella_fila_bn_sha256"])
        ck(key+":siete_campos_y_filas_exactos",set(old)==set(keep)==set(chronology.SEARCH_HEADER) and old==before[ni-2] and keep==before[nk-2] and before.count(old)==before.count(keep)==1)
        ck(key+":par_nominal_exacto",groups[(key,h)]==[(ni,old),(nk,keep)] and same(old)==same(keep)==(key,h) and ni==2065+n and nk==2473+n)
        ck(key+":hash_BN_viva",rh(bns[key])==h==a["huella_fila_bn_sha256"]==r["sha256_fila_prospectiva455"])
        ck(key+":consulta_resultado_inventario_iguales",a["clave_bn"]==r["clave_bn"]==key and a["claim_id_residual"]==r["claim_id"] and a["consulta_exacta"]==r["consulta_exacta"] and a["coincidencias_artefactos"]==r["coincidencias"]=="0" and a["artefactos_censados"]==r["artefactos_censados"]=="455" and a["huella_inventario_fuentes_sha256"]==r["inventario_sha256"]=="3750d9fa24ff5e6ed83d6a0a1fa088498d669380579671c6bfb899d03986956f")
        ck(key+":horas_originales_sin_retoque",old["fecha_ejecucion"]==a["fecha_ejecucion"] and keep["fecha_ejecucion"]==r["fin_consulta_utc"] and old["clase_fecha"]==keep["clase_fecha"]=="REINSPECCION")
        for name,value in (("autoral",old["fecha_ejecucion"]),("independiente_inicio",r["inicio_consulta_utc"]),("independiente_fin",keep["fecha_ejecucion"])):ck(key+":calendario:"+name,chronology.parse_date(value) is not None)
        ck(key+":orden_real_del_par",old["fecha_ejecucion"]<r["inicio_consulta_utc"]<=keep["fecha_ejecucion"]<proposal["fecha_propuesta_utc"]<=start)
        for row,path,cid in ((old,AUTHOR,a["claim_id_residual"]),(keep,REVIEW,r["claim_id"])):
            ck(key+":ligadura:"+path,row["evidencia_local"]==path and row["huella_evidencia_sha256"]==sha(captured[path]) and row["localizador_evidencia"]==f"fila CSV {n}; clave_bn={key}; claim_id={cid}; universo455; ejecución real sobre payload prospectivo, no hora de inscripción canónica")
        removals.add(ni);retained.add(nk);a_times.append(old["fecha_ejecucion"]);r_times.append(keep["fecha_ejecucion"])
        pair_results.append({"clave_bn":key,"huella_bn":h,"fila_csv_retirada_operativa":ni,"fila_csv_conservada":nk,"sha256_siete_campos_retirados":rh(old),"sha256_siete_campos_conservados":rh(keep),"fecha_autoral_preservada":old["fecha_ejecucion"],"fecha_independiente_conservada":keep["fecha_ejecucion"]})
    ck("seleccion_explicita_no_general",removals==set(range(2067,2475)) and retained==set(range(2475,2883)))
    ck("rangos_fechas_recalculados",[min(a_times),max(a_times)]==proposal["decision"]["fechas_retiradas_solo_operativo"] and [min(r_times),max(r_times)]==proposal["decision"]["fechas_conservadas_operativas"])
    # Selección por las preimágenes nominales, manteniendo bytes de cada fila.
    candidate=lines[0]+b"".join(line for number,line in enumerate(lines[1:],2) if number not in removals)
    expected_rows=before[:2065]+[before[i-2] for i in sorted(retained)]
    ck("candidato2473_exacto",rows(candidate)==expected_rows and len(expected_rows)==2473 and len(candidate)==proposal["resultado_exacto"]["bytes"]==957266 and sha(candidate)==proposal["resultado_exacto"]["sha256"]=="8caa116a397914959d962796d02d2ebe74118c1db0ea50232316e32120843763")
    ck("prefijo2065_y_408_independientes_intactos",candidate.startswith(b"".join(lines[:2066])) and candidate==b"".join(lines[:2066]+lines[2474:]))
    # Consumidor real en copia temporal con las mismas pruebas ligadas.
    trial=destination/"corpus_prueba";trial.mkdir()
    for path in sorted({r["evidencia_local"] for r in before}):
        raw=read(path);out=trial/path;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(raw)
    registry=trial/REG;registry.parent.mkdir(parents=True,exist_ok=True)
    experiments=[]
    def run(name,raw,expected_errors,expected_rows):
        registry.write_bytes(raw);loaded=chronology.load_search_dates(trial)
        ck("consumidor_real:"+name,len(loaded.errors)==expected_errors and len(loaded.rows)==expected_rows)
        experiments.append({"caso":name,"sha256_registro":sha(raw),"cantidad_errores":len(loaded.errors),"filas_utilizables":len(loaded.rows),"primer_error":loaded.errors[0] if loaded.errors else None,"ultimo_error":loaded.errors[-1] if loaded.errors else None})
        return loaded
    run("preimagen_2881_rechazada",original,408,0)
    good=run("candidato_2473_valido",candidate,0,2473)
    ck("fechas_efectivamente_consumidas_exactas",all(good.rows[(p["clave_bn"],p["huella_fila_bn_sha256"])]==p["conservar_operativa_sin_modificar"] for p in pairs))
    run("duplicado_autoral_primero_reintroducido",candidate+lines[pairs[0]["fila_csv_origen_retirar"]-1],1,0)
    run("duplicado_autoral_intermedio_reintroducido",candidate+lines[pairs[204]["fila_csv_origen_retirar"]-1],1,0)
    run("duplicado_independiente_ultimo_identico",candidate+lines[pairs[-1]["fila_csv_origen_conservar"]-1],1,0)
    (trial/REVIEW).write_bytes(captured[REVIEW]+b"\n")
    run("prueba_independiente_alterada",candidate,408,0)
    (trial/REVIEW).write_bytes(captured[REVIEW])
    mutated=list(expected_rows);mutated[-1]={**mutated[-1],"huella_evidencia_sha256":"0"*64}
    run("una_ligadura_SHA_alterada",serialized(mutated),1,0)
    mutated=list(expected_rows);mutated[-1]={**mutated[-1],"fecha_ejecucion":"2026-09-31T17:30:41Z"}
    run("fecha_imposible_alterada",serialized(mutated),1,0)
    run("candidato_restaurado",candidate,0,2473)
    # Sin simular que el validador comprueba el contenido semántico del localizador:
    # una hora válida pero distinta se rechaza por nuestro cotejo nominal, no por
    # atribuir al guard una función que no tiene en su contrato.
    ck("fecha_valida_ajena_no_pasa_preimagen_nominal",{**pairs[-1]["conservar_operativa_sin_modificar"],"fecha_ejecucion":"2026-09-27T17:30:40Z"}!=pairs[-1]["conservar_operativa_sin_modificar"])
    for path,raw in captured.items():ck("relectura_estable:"+path,(ROOT/path).read_bytes()==raw and (ROOT/path).stat()==stats[path])
    end=utc();fails=[c for c in checks if not c["pass"]]
    result={"version":1,"revisor":"/root/verificacion_fuentes_nuevas","independencia":"SIN_AUTORIA_DE_LA_PROPUESTA_DE_SELECCION_NI_MODIFICACION_DEL_REGISTRO; EJECUTOR_DE_LA_SERIE_INDEPENDIENTE_PREVIA_DECLARADO","inicio_utc":start,"fin_utc":end,"propuesta":{"ruta":P,"sha256":FIXED[P]},"dictamen":"CONFORME_REPARACION_PROPUESTA_NC_MAT_CHR01" if not fails else "NO_CONFORME","fixture_sha256":sha(Path(__file__).read_bytes()),"entradas_sha256":{p:sha(b) for p,b in captured.items()},"historico2881_sha256":sha(history),"candidato2473_sha256":sha(candidate),"candidato_bytes":len(candidate),"parejas408":pair_results,"experimentos":experiments,"comprobaciones":checks,"fallos":fails,"canon_escrito":False,"NC_canonica_cerrada":False,"limites":["Conformidad de propuesta exacta y candidato temporal; NC-MAT-CHR01 sigue en canon hasta aplicación y cotejo posterior.","La elección es nominal explícita de estas408 ejecuciones posteriores, no política automática de preferir revisor/última fila; no afirma que sean la última observación posible de cada BN.","Ambas series y el registro2881 previo quedan íntegros. La historia no se utiliza como prueba circular de fecha.","No reejecuta las consultas ni acredita ciencia: este agente ejecutó previamente la serie elegida y declara ese antecedente, sin revisar científicamente su propia firma.","El consumidor valida calendario, unicidad, ruta y hash; la igualdad de fecha/consulta/localizador con la fila de prueba fue cotejada aquí nominalmente, no se atribuye al consumidor.","No se cambia contrato, validador, términos BN, fuentes, controles o Q históricas; no se aprueba regeneración posterior ni make verify.","Instantánea y relecturas acotan este estado; una preimagen distinta exige nueva revisión, no una deduplicación genérica."]}
    output=destination/"revision_independiente_reparacion_fechas_bn455_2026-09-27.json"
    output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"dictamen":result["dictamen"],"inicio":start,"fin":end,"n":len(checks),"fallos":fails,"experimentos":experiments,"salida":str(output),"sha256":sha(output.read_bytes())},ensure_ascii=False,indent=2))
    return bool(fails)

if __name__=="__main__":raise SystemExit(main(Path(sys.argv[1])))

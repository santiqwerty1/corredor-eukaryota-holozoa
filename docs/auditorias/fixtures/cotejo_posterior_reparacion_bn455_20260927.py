"""Postcotejo de fechas aplicadas y proyección Q, sin escribir derivados vivos."""
import csv
import hashlib
import io
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT));sys.path.insert(0,str(ROOT/"scripts"))
from scripts import audit_chronology as chronology
from scripts import build_audit_deliverables as builder

AUD="docs/auditorias/"
PROP=AUD+"PROPUESTA_AUTOR_REPARACION_FECHAS_BN455_2026-09-27.json"
REVIEW=AUD+"revision_independiente_reparacion_fechas_bn455_2026-09-27.json"
JOURNAL=AUD+"MATERIALIZACION_REPARACION_FECHAS_BN455_2026-09-27.json"
ARCH=AUD+"historial_fechas_bn_2881_antes_reparacion_2026-09-27.csv"
Q=AUD+"registro_busquedas_2026-08-08.csv"
MAP=AUD+"mapa_claves_inicial_final_2026-08-08.csv"
REG="data/auditoria/fechas_ejecuciones_bn.csv"
INPUT="data/auditoria/entradas_congeladas_reconstruidas"

def sha(raw):return hashlib.sha256(raw).hexdigest()
def rh(obj):return sha((json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(",",":"))+"\n").encode())
def utc():return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def rows(raw):return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"),newline="")))

def main(destination):
    if not destination.is_dir() or any(destination.iterdir()) or not destination.resolve().is_relative_to(Path("/tmp")):raise ValueError("Destino /tmp vacío requerido")
    start=utc();captured={};stats={};checks=[]
    def read(path):
        p=ROOT/path
        if p.is_symlink() or not p.resolve().is_relative_to(ROOT):raise ValueError("Ruta no local regular")
        s=p.stat();raw=p.read_bytes()
        if p.stat()!=s or path in captured and captured[path]!=raw:raise ValueError("Entrada cambió: "+path)
        captured[path]=raw;stats[path]=s;return raw
    def ck(k,ok):checks.append({"id":k,"pass":bool(ok)})
    fixed={PROP:"4d2bb496c0d4680212a58a235b64553ef4be40b0141a215afde0a551820479ff",REVIEW:"d84691e849e54843445b5fd49675cab925dd1554d04381840a42e270a2c27e58",JOURNAL:"93590dadba4401d9476d3886a5aa9b440280636c6a7e87f79b49e0b501c3f694","scripts/audit_chronology.py":"7d977bae7c206eb61f20bae52035a133f31983fc05ae58c3f890f96b5ec7dba0","scripts/build_audit_deliverables.py":"1bba155d719359d0d1009b8329bd061890725c88cf64a597418c2077c063596f"}
    for p,h in fixed.items():ck("huella_fija:"+p,sha(read(p))==h)
    proposal=json.loads(captured[PROP]);previous=json.loads(captured[REVIEW]);journal=json.loads(captured[JOURNAL])
    historical=read(ARCH);live=read(REG);before=rows(historical);current=rows(live)
    ck("archivo_historico2881_intacto",sha(historical)==previous["historico2881_sha256"]=="ce3d5777ad85dcc134ffb4f67b1edb9dec030b5c61b832dca75e34cce52b15b3" and len(before)==2881)
    ck("candidato_materializado_exacto",sha(live)==previous["candidato2473_sha256"]==journal["archivo"]["sha256_despues"]=="8caa116a397914959d962796d02d2ebe74118c1db0ea50232316e32120843763" and len(live)==957266 and len(current)==2473)
    ck("antes_diario_exacto",journal["archivo"]["sha256_antes"]==sha(historical))
    lines=historical.splitlines(keepends=True)
    ck("bytes2065previas_y408elegidas",live==b"".join(lines[:2066]+lines[2474:]) and current[:2065]==before[:2065])
    for e in proposal["evidencias_preservadas"]:ck("evidencia_preservada:"+e["ruta"],sha(read(e["ruta"]))==e["sha256"])
    for r in current:read(r["evidencia_local"])
    index=json.loads(read("data/table_index.json"))
    for entry in index["tables"]:
        if entry["category"]=="negative":read(entry["csv_path"])
    for p in sorted((ROOT/INPUT).glob("*")):
        if p.is_file():read(p.relative_to(ROOT).as_posix())
    read(MAP);q_before=rows(read(Q))
    registry=chronology.load_search_dates(ROOT)
    ck("consumidor_real2473_sin_errores",not registry.errors and len(registry.rows)==2473)
    bn=builder.load_negative_rows(ROOT);selected={}
    for pair in proposal["parejas"]:
        key=pair["clave_bn"];h=pair["huella_fila_bn_sha256"];r=pair["conservar_operativa_sin_modificar"]
        ck(key+":una_inscripcion_exacta",current.count(r)==1 and current.count(pair["retirar_solo_del_registro_operativo"])==0 and registry.rows.get((key,h))==r)
        proof=rows(captured[r["evidencia_local"]])[pair["fila_csv_en_ambas_evidencias"]-2]
        ck(key+":fecha_prueba_y_BN_viva",r["fecha_ejecucion"]==proof["fin_consulta_utc"] and rh(bn[key])==h==proof["sha256_fila_prospectiva455"] and r["clase_fecha"]=="REINSPECCION")
        selected[key]=r
    # Se llama únicamente la construcción Q y sus entradas históricas validadas.
    frozen=builder.load_and_validate_reconstructed(ROOT/INPUT)
    history,_=builder.build_negative_history(frozen["history"],bn)
    history_index={r["clave_original"]:r for r in history}
    _,keymap=builder.load_key_map(ROOT/MAP)
    q=builder.build_search_matrix(frozen["searches"],set(bn),history_index,bn,keymap,root=ROOT)
    payload=builder.csv_payload(builder.SEARCH_MATRIX_COLUMNS,q)
    second=builder.build_search_matrix(frozen["searches"],set(bn),history_index,bn,keymap,root=ROOT)
    ck("Q_dos_construcciones_identicas",q==second and payload==builder.csv_payload(builder.SEARCH_MATRIX_COLUMNS,second))
    ck("165Q_historicas_completas_igual_derivado_previo",q[:165]==q_before[:165] and len(frozen["searches"])==165)
    historical_diffs=[]
    for n,(initial,out) in enumerate(zip(frozen["searches"],q[:165]),1):
        historical_fields=("fecha","bloque","objetivo","consulta_exacta","servicio","fuentes_evaluadas","resultado")
        ck(f"Q-{n:04d}:campos_originales_intactos",all(initial[k]==out[k] for k in historical_fields) and out["accion_inicial"]==initial["accion"] and out["huella_inicial_sha256"]==initial["huella_fila_original_sha256"] and out["id_busqueda"]==f"Q-{n:04d}")
        if out!=q_before[n-1]:historical_diffs.append({"id":out["id_busqueda"],"columnas":[k for k in out if out[k]!=q_before[n-1].get(k)]})
    q_selected=[]
    for key,r in selected.items():
        matches=[x for x in q[165:] if x["clave_bn"]==key]
        ck(key+":Q_posterior_unica",len(matches)==1)
        if len(matches)!=1:continue
        out=matches[0];fingerprint=r["huella_fila_bn_sha256"]
        ck(key+":Q_fecha_y_ligadura_exactas",out["fecha"]==r["fecha_ejecucion"] and f"sha256_fila_bn={fingerprint}" in out["evidencia_final"] and "clase_fecha=REINSPECCION" in out["evidencia_final"] and r["evidencia_local"] in out["evidencia_final"] and r["localizador_evidencia"] in out["evidencia_final"] and r["huella_evidencia_sha256"] in out["evidencia_final"] and "la reinspección no acredita la fecha original" in out["evidencia_final"])
        ck(key+":Q_no_autocierra_hueco",out["estado_registro"]=="HUECO_CIENTIFICO_ETIQUETADO")
        q_selected.append({"clave_bn":key,"id_Q":out["id_busqueda"],"fecha":out["fecha"],"sha256_Q":rh(out),"sha256_BN":fingerprint})
    ck("408Q_fechas_elegidas","408"==str(len(q_selected)))
    # El bloqueo del consumidor anterior también se reproduce por la entrada Q.
    trial=destination/"preimagen_rechazada";trial.mkdir()
    for path in {r["evidencia_local"] for r in before}:
        out=trial/path;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(read(path))
    (trial/REG).parent.mkdir(parents=True,exist_ok=True);(trial/REG).write_bytes(historical)
    rejected=None
    try:builder.build_search_matrix(frozen["searches"],set(bn),history_index,bn,keymap,root=trial)
    except builder.BuildError as exc:rejected=str(exc)
    ck("builder_Q_sigue_rechazando_2881_duplicadas",rejected is not None and rejected.count("metadato temporal duplicado para objeto y huella")==408)
    for p,b in captured.items():ck("relectura_estable:"+p,(ROOT/p).read_bytes()==b and (ROOT/p).stat()==stats[p])
    output=destination/"Q_generadas_en_memoria.csv";output.write_bytes(payload)
    end=utc();failed=[c for c in checks if not c["pass"]]
    result={"version":1,"revisor":"/root/verificacion_fuentes_nuevas","independencia":"SIN_AUTORIA_DE_LA_APLICACION_CANONICA; EJECUTOR_PREVIO_DE_LA_SERIE_INDEPENDIENTE_DECLARADO","inicio_utc":start,"fin_utc":end,"dictamen":"CONFORME_CIERRE_TECNICO_NC_MAT_CHR01" if not failed else "NO_CONFORME","NC_MAT_CHR01_cerrada_en_alcance":not failed,"fixture_sha256":sha(Path(__file__).read_bytes()),"entradas_sha256":{p:sha(b) for p,b in captured.items()},"registro":{"filas":len(current),"bytes":len(live),"sha256":sha(live),"errores":registry.errors},"Q_en_memoria":{"total":len(q),"sha256_payload":sha(payload),"historicas165_identicas":q[:165]==q_before[:165],"diferencias_historicas":historical_diffs,"seleccionadas408":q_selected,"archivo_temporal":str(output),"rango_fuera_alcance":"Las restantesQ no se certifican científicamente ni se completan fechas que falten."},"comprobaciones":checks,"fallos":failed,"canon_y_derivados_escritos":False,"limites":["Cierra sólo incompatibilidad cardinalidad/ligadura temporal NC-MAT-CHR01 para el registro exacto y sus408Qproyectadas.","No valida la ciencia de consultas, literal negativo, C/S, requisitos ni datos ausentes de las otrasQ.","No se sobrescribe matrizQ: las165históricas se comparan completas con el derivado previo y sus campos originales con la reconstrucción validada.","La ejecución de build_search_matrix es parcial y explícita; no elude ni declara satisfechas las puertas globales deS,censos o segunda revisión.","Fecha del diario autoral no es observación independiente del instante físico de apply_patch; se inspecciona el estado posterior.","Relectura estable no es garantía transaccional ante modificaciones posteriores."]}
    out=destination/"cotejo_posterior_reparacion_bn455_2026-09-27.json";out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"dictamen":result["dictamen"],"inicio":start,"fin":end,"comprobaciones":len(checks),"fallos":failed,"Q_total":len(q),"Q_sha256":sha(payload),"historicas165":result["Q_en_memoria"]["historicas165_identicas"],"deltas_historicas":historical_diffs,"salida":str(out),"sha256":sha(out.read_bytes())},ensure_ascii=False,indent=2));return bool(failed)

if __name__=="__main__":raise SystemExit(main(Path(sys.argv[1])))

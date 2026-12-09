"""Reejecución independiente literal; no ciencia y nunca aplica payloads.

Consulta propia construida desde residual y primera columna de la tabla. La
comparación directa no utiliza nominal_query/nominal_components ni la caché.
build() se ejecuta aparte y sólo en memoria. Salidas nuevas exclusivas en /tmp.
"""
import csv
import hashlib
import io
import json
import stat
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
from scripts import remediate_trace_residuals as m

AUTHOR="docs/auditorias/evidencia_autor_bn_prospectivas_inventario455_2026-09-27.json"
AUTHOR_CSV="docs/auditorias/ejecuciones_autor_bn_prospectivas_inventario455_2026-09-27.csv"
AUTHOR_MD="docs/auditorias/REINSPECCION_AUTOR_BN_PROSPECTIVAS_INVENTARIO455_2026-09-27.md"
INTEGRATION="docs/auditorias/integracion_fuentes_s10_s352_s517_s563_2026-09-27.json"
RESIDUAL="data/auditoria/residuales_trazabilidad_no_conformes_v3.csv"
OLD="62fe8db317f35c6679f79343610a8ebd1e1069944c66769b477742860e2791bc"
NEW="3750d9fa24ff5e6ed83d6a0a1fa088498d669380579671c6bfb899d03986956f"


def sha(raw):return hashlib.sha256(raw).hexdigest()
def utc():return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def rh(x):return sha((json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":"))+"\n").encode())
def norm(x):return " ".join(x.casefold().split())
def parse(raw):return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"),newline="")))
def rows(path):return parse((ROOT/path).read_bytes())


def ident(path):
    s=path.lstat()
    if not stat.S_ISREG(s.st_mode):raise RuntimeError(f"No regular: {path}")
    return [s.st_dev,s.st_ino,s.st_mode,s.st_size,s.st_mtime_ns,s.st_ctime_ns]


def snapshot(paths):
    out={}
    for path in paths:
        a=ident(path);h=hashlib.sha256()
        with path.open("rb") as f:
            for block in iter(lambda:f.read(1048576),b""):h.update(block)
        if ident(path)!=a:raise RuntimeError(f"Cambio durante lectura: {path}")
        out[path.relative_to(ROOT).as_posix()]={"sha256":h.hexdigest(),"identidad":a}
    return out


def canonical_paths():
    return sorted({p for directory in ("data","docs/secciones","scripts") for p in (ROOT/directory).rglob("*") if p.is_file() and "__pycache__" not in p.parts})


def source_paths():return sorted(p for p in (ROOT/"fuentes").iterdir() if p.is_file())
def inventory(snap):return sha(("\n".join("\0".join((Path(p).name,x["sha256"],str(x["identidad"][3]))) for p,x in snap.items())+"\n").encode())


def main(destination):
    if not destination.is_dir() or any(destination.iterdir()):raise RuntimeError("Salida debe ser directorio temporal vacío")
    start=utc();checks=[]
    def ck(kind,key,value):checks.append({"tipo":kind,"id":key,"pass":bool(value)})
    author_raw=(ROOT/AUTHOR).read_bytes(); author=json.loads(author_raw)
    author_csv_raw=(ROOT/AUTHOR_CSV).read_bytes();author_csv=parse(author_csv_raw)
    integration_raw=(ROOT/INTEGRATION).read_bytes();integration=json.loads(integration_raw)
    for p,digest in ((AUTHOR,"59d3e858816917022a04630a5b870151ebc74b1de1d88306d4c83b9cdaed6b05"),(AUTHOR_CSV,"dc73e98141377beec010cf50724238ae1ac43853af1986ddc8487ccffa3d0696"),(AUTHOR_MD,"8c6d929bd55dc0a028e9b59a735364a9325b6383f83e10bf6a3f68d419c143c6")):
        ck("autor_hash",p,sha((ROOT/p).read_bytes())==digest)
    canon=snapshot(canonical_paths());sources=snapshot(source_paths())
    ck("inventario455","actual",len(sources)==455 and inventory(sources)==NEW)
    ck("inventario_autor_mismo",AUTHOR,sources==author["inventario_antes_y_despues"]["snapshot"])
    added={x["to"] for x in integration["archivos"]}
    for x in integration["archivos"]:
        ck("alta_exacta",x["key"],sources[x["to"]]["sha256"]==x["sha"] and sources[x["to"]]["identidad"][3]==x["bytes"])
    previous={p:x for p,x in sources.items() if p not in added}
    ck("451_preservados","inventario",len(added)==4 and len(previous)==451 and inventory(previous)==OLD)
    historical_inputs_changed=[p for p,x in author["inputs_antes_y_despues"].items() if canon.get(p)!=x]
    ck("mismos_datos_y_secciones_del_autor","snapshot",all(p.startswith("scripts/") for p in historical_inputs_changed))
    residuals=rows(RESIDUAL)
    ck("poblacion_residual","410",len(residuals)==410 and len({x["claim_id"] for x in residuals})==410 and sha((ROOT/RESIDUAL).read_bytes())==author["sha256_censo_residual"])
    ck("positivos_no_ampliados","dos",m.POSITIVE_CLAIMS=={"C-2472","C-2489"})
    if any(not x["pass"] for x in checks):raise RuntimeError(json.dumps([x for x in checks if not x["pass"]]))
    print(json.dumps({"fase":"build_real_independiente","utc":utc()}),flush=True)
    build_start=utc()
    payloads,probes=m.build()
    build_end=utc()
    print(json.dumps({"fase":"build_completado","utc":build_end,"payloads":len(payloads),"probes":len(probes)}),flush=True)
    payload_records=[]
    for path,raw in sorted(payloads.items()):
        relative=path.relative_to(ROOT).as_posix()
        record={"ruta":relative,"sha256_antes":sha(path.read_bytes()),"sha256_prospectivo":sha(raw),"bytes":len(raw),"diferente":path.read_bytes()!=raw}
        ck("payload_igual_autor",relative,record in author["payloads_build_no_integrados"])
        payload_records.append(record)
    ck("30_payloads","build",len(payloads)==30 and len(probes)==408)
    changed=[r for r in payload_records if r["diferente"]]
    ck("solo_siete_BN_diferentes","build",len(changed)==7 and all(r["ruta"].startswith("data/busquedas_negativas/") for r in changed))
    live={r["clave"]:(p.relative_to(ROOT).as_posix(),r) for p in (ROOT/"data/busquedas_negativas").glob("*.csv") for r in rows(p)}
    future={r["clave"]:(p.relative_to(ROOT).as_posix(),r) for p,raw in payloads.items() if p.parent==ROOT/"data/busquedas_negativas" for r in parse(raw)}
    author_rows={r["claim_id_residual"]:r for r in author["consultas_bn"]+author["positivos_literales"]}
    author_csv_by_bn={r["clave_bn"]:r for r in author_csv}
    ck("autor_poblaciones","408+2",len(author_rows)==410 and len(author_csv_by_bn)==len(author_csv)==408)
    texts=[];paths=source_paths()
    for path in paths:
        raw=path.read_bytes()
        ck("texto_de_artefacto_fijado",path.name,sha(raw)==sources[path.relative_to(ROOT).as_posix()]["sha256"])
        texts.append(norm(raw.decode("utf-8",errors="ignore")))
    print(json.dumps({"fase":"410_consultas_directas","utc":utc()}),flush=True)
    results=[];last_date=build_end;author_last=author["build_real"]["fin_utc"]
    for offset,residual in enumerate(residuals):
        begin=utc();table=rows(residual["csv_path"]);row=table[int(residual["fila"])-2]
        label=row[next(iter(row))].strip()
        raw_parts=[label,residual["columna"],residual["contenido_anterior"]]
        query=f"identidad=«{raw_parts[0]}»; campo=«{raw_parts[1]}»; valor=«{raw_parts[2]}»"
        parts=[norm(x) for x in raw_parts]
        # No función de consulta ni caché del autor participa en esta comparación.
        hits=[paths[i].relative_to(ROOT).as_posix() for i,t in enumerate(texts) if all(c in t for c in parts)]
        end=utc();key=residual["claim_id"];ar=author_rows[key]
        ck("consulta_propia_igual_autor",key,query==ar["consulta_exacta"] and parts==ar["componentes_normalizados"])
        ck("resultado_directo_igual_autor",key,len(hits)==ar["coincidencias_literal_directo"]==ar["coincidencias_cache"] and hits==ar["artefactos_coincidentes"])
        ck("fechas_propias_secuenciales",key,last_date<=begin<=end)
        last_date=end
        for t in (ar["inicio_consulta_utc"],ar["fecha_ejecucion"]):
            ck("fecha_autor_calendario",key,datetime.strptime(t,"%Y-%m-%dT%H:%M:%SZ").strftime("%Y-%m-%dT%H:%M:%SZ")==t)
        ck("orden_autor_consultas",key,author_last<=ar["inicio_consulta_utc"]<=ar["fecha_ejecucion"]<=author["fin_utc"]<=start)
        author_last=ar["fecha_ejecucion"]
        out={"orden_residual":offset,"claim_id":key,"consulta_exacta":query,"componentes_normalizados":parts,"inicio_consulta_utc":begin,"fin_consulta_utc":end,"artefactos_coincidentes":hits,"coincidencias":len(hits),"inventario_sha256":NEW,"artefactos_censados":455,"integracion_canónica":False}
        if key in {"C-2472","C-2489"}:
            ck("positivo_historico_no_ciencia",key,len(hits)>0)
            out["clase"]="POSITIVO_LITERAL_HISTORICO"
        else:
            bn=f"BN-{147+offset:03d}";lp,lr=live[bn];fp,fr=future[bn];ac=author_csv_by_bn[bn]
            expected={k:v.replace(OLD,NEW).replace("(451 artefactos)","(455 artefactos)") for k,v in lr.items()}
            ck("consulta_negativa_cero",bn,not hits)
            ck("delta_solo_universo",bn,lp==fp and fr==expected)
            ck("fila_autor_antes_y_despues",bn,lr==ar["fila_bn_viva_451"] and fr==ar["fila_bn_prospectiva_455"] and rh(lr)==ar["sha256_fila_bn_viva_451"] and rh(fr)==ar["sha256_fila_bn_prospectiva_455"])
            ck("consulta_ligada_a_build",bn,probes[bn]==(query,len(hits)) and query in " ".join(fr.values()))
            ck("csv_autor_nominal",bn,ac["huella_fila_bn_sha256"]==rh(fr) and ac["huella_fila_bn_anterior_sha256"]==rh(lr) and ac["consulta_exacta"]==query and ac["fecha_ejecucion"]==ar["fecha_ejecucion"] and ac["coincidencias_artefactos"]==str(len(hits)) and ac["artefactos_censados"]=="455" and ac["huella_inventario_fuentes_sha256"]==NEW and ac["integrada_en_canon"]=="false" and ac["clase_fecha"]=="REINSPECCION")
            out.update({"clase":"REINSPECCION_NEGATIVA_LITERAL_PROSPECTIVA","clave_bn":bn,"ruta_bn":lp,"sha256_fila_viva451":rh(lr),"sha256_fila_prospectiva455":rh(fr),"fecha_autor_cotejada":ar["fecha_ejecucion"]})
        results.append(out)
        if (offset+1)%50==0:print(json.dumps({"completadas":offset+1,"utc":end}),flush=True)
    ck("resultado_poblacion","408+2",sum(r["clase"].startswith("REINSPECCION") for r in results)==408 and sum(r["clase"].startswith("POSITIVO") for r in results)==2)
    sources_end=snapshot(source_paths());canon_end=snapshot(canonical_paths())
    ck("fuentes_estables","455",sources==sources_end and inventory(sources_end)==NEW)
    ck("canon_estable","data_secciones_scripts",canon==canon_end)
    ck("autor_estable",AUTHOR,(ROOT/AUTHOR).read_bytes()==author_raw and (ROOT/AUTHOR_CSV).read_bytes()==author_csv_raw and (ROOT/INTEGRATION).read_bytes()==integration_raw)
    ck("segunda_pasada_canon","snapshot",snapshot(canonical_paths())==canon)
    ck("ultima_identidad_fuentes","snapshot",{p.relative_to(ROOT).as_posix():ident(p) for p in source_paths()}=={p:x["identidad"] for p,x in sources.items()})
    end=utc()
    evidence={"version":1,"revisor_ejecutor":"/root/verificacion_fuentes_nuevas","independencia":"REVISION_INDEPENDIENTE_SIN_PARTICIPACION_EN_EJECUCION_AUTORAL","inicio_utc":start,"fin_utc":end,"dictamen":"CONFORME_EJECUCION_LITERAL_E_INTEGRIDAD" if all(c["pass"] for c in checks) else "NO_CONFORME","ciencia_biologica_adjudicada":False,"integracion_canonica":False,"fixture_sha256":sha(Path(__file__).read_bytes()),"autor_evidencia_sha256":sha(author_raw),"autor_csv_sha256":sha(author_csv_raw),"build_real":{"inicio_utc":build_start,"fin_utc":build_end,"sha256_script":canon["scripts/remediate_trace_residuals.py"]["sha256"],"payloads":payload_records},"inventario":{"artefactos":455,"sha256":NEW,"snapshot":sources,"anterior_reconstruido":OLD,"cuatro_altas":sorted(added)},"snapshot_entradas":canon,"diferencias_scripts_desde_autor":historical_inputs_changed,"consultas":results,"n_comprobaciones":len(checks),"fallos":[c for c in checks if not c["pass"]],"comprobaciones":checks,"limites":["Coocurrencia exacta de tres cadenas normalizadas por casefold/blancos en bytes decodificados UTF-8 ignorando errores; NO PDF/OCR, stemming ni lectura científica.","Las horas propias pertenecen a esta nueva ejecución real. Las autorales se cotejan por calendario, secuencia y ligadura; no se reemiten como ejecución independiente histórica.","Cero coincidencias no demuestra ausencia del dato o fenómeno. Positivo literal no prueba semántica de una C.","Filas455 y payloads sólo prospectivos; canon sigue451. No se escribió cronología ni se aplicó payload alguno.","Snapshot antes/después y segunda pasada; no garantía transaccional ni aprobación de modificaciones posteriores.","BN557/558 y disposiciones/ciencia/controles globales fuera del lote."]}
    jsonpath=destination/"evidencia_revision_independiente_bn455_2026-09-27.json"
    csvpath=destination/"ejecuciones_revision_independiente_bn455_2026-09-27.csv"
    with jsonpath.open("x",encoding="utf-8") as f:json.dump(evidence,f,ensure_ascii=False,indent=2);f.write("\n")
    fields=["clave_bn","claim_id","inicio_consulta_utc","fin_consulta_utc","sha256_fila_viva451","sha256_fila_prospectiva455","consulta_exacta","coincidencias","artefactos_censados","inventario_sha256","integracion_canónica"]
    with csvpath.open("x",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,quoting=csv.QUOTE_ALL,lineterminator="\n");w.writeheader()
        for r in results:
            if r["clase"].startswith("REINSPECCION"):w.writerow({k:r[k] for k in fields})
    print(json.dumps({"dictamen":evidence["dictamen"],"inicio_utc":start,"fin_utc":end,"n_comprobaciones":len(checks),"fallos":evidence["fallos"],"json":str(jsonpath),"json_sha256":sha(jsonpath.read_bytes()),"csv":str(csvpath),"csv_sha256":sha(csvpath.read_bytes()),"positivos":[r for r in results if r["clase"].startswith("POSITIVO")]},ensure_ascii=False),flush=True)
    return 0 if not evidence["fallos"] else 1


if __name__=="__main__":raise SystemExit(main(Path(sys.argv[1])))

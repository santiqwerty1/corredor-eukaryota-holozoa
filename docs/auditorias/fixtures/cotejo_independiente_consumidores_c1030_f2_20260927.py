"""Read-only prospective documentary checks; no scientific autoapproval."""
import csv
import hashlib
import io
import json
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
from scripts import build_content_trace as trace
from scripts.corpus_io import expand_source_refs
P = "docs/auditorias/PROPUESTA_AUTOR_CONSUMIDORES_C1030_FASE2_2026-09-27.json"
SHA = "7118316febd8575887fa98609996fafa4e3757a38c452b70f7ee97be6d354fc3"


def sha(raw): return hashlib.sha256(raw).hexdigest()
def jh(v): return sha((json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode())
def rows(raw): return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline="")))
def norm(v): return " ".join(v.split())
def ch(v): return sha((norm(v) + "\n").encode())
def xn(v): return norm("".join(v.itertext()))
def ids(v):
    found = set(re.findall(r"C-\d{3,5}", v))
    for a,b in re.findall(r"C-(\d+)\s*[–-]\s*C-(\d+)", v):
        found.update(f"C-{i:03d}" for i in range(int(a), int(b)+1))
    return found


def main():
    began = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    captured, checks = {}, []
    def read(path):
        raw = (ROOT/path).read_bytes()
        if path in captured and captured[path] != raw: raise RuntimeError("Entrada cambió: " + path)
        captured[path] = raw; return raw
    def ck(name, condition): checks.append({"id": name, "pass": bool(condition)})
    proposal = json.loads(read(P)); ck("propuesta_fija", sha(captured[P]) == SHA)
    for path, digest in proposal["snapshot_entradas"].items(): ck("snapshot:"+path, sha(read(path)) == digest)
    for ref in [proposal["base"], proposal["revision_fase1"], proposal["evidencia_autor"]]: ck("referencia:"+ref["ruta"], sha(read(ref["ruta"])) == ref["sha256"])
    read("scripts/build_content_trace.py"); read("scripts/residual_semantic_dispositions.py")
    claim_paths = sorted((ROOT/"data/afirmaciones").glob("*.csv"))
    claims = {row["#"]: row for path in claim_paths for row in rows(read(path.relative_to(ROOT).as_posix()))}
    before_claims = dict(claims)
    for part in ["afirmaciones_nuevas", "correcciones_C", "retiradas"]:
        for op in proposal[part]:
            key=op["despues"]["#"]
            ck(key+":preimagen", claims.get(key) == op["antes"])
            ck(key+":huella_antes", op["sha256_antes_json_lf"] == (jh(op["antes"]) if op["antes"] is not None else None))
            ck(key+":huella_despues", op["sha256_despues_json_lf"] == jh(op["despues"]))
            claims[key]=op["despues"]
    ck("21altas_continuas", [r["despues"]["#"] for r in proposal["afirmaciones_nuevas"]] == [f"C-{i}" for i in range(2911,2932)])
    old_successions=rows(read("data/auditoria/sucesiones_afirmaciones.csv"))
    for r in proposal["retiradas"]:
        key=r["despues"]["#"]; h=r["historia"]
        ck(key+":historia_original_completa",h["fila_original"]==r["antes"] and rows(h["csv_texto"].encode())==[r["antes"]])
        ck(key+":historia_hashes",sha(h["csv_texto"].encode())==h["sha256_csv_utf8"] and jh(r["antes"])==h["sha256_fila_original_json_lf"])
        ck(key+":sucesion_no_fechada",r["sucesion"]["fecha"] is None and r["sucesion"]["filas_sustitutas"]=="; ".join(r["sustitutas"]))
        ck(key+":sustitutas_vivas",all(k in claims and claims[k]["Vigencia"]!="superada" for k in r["sustitutas"]))
        ck(key+":no_reinscribe_sucesion",not any(s["fila_retirada"]==key for s in old_successions))
        ck(key+":vista_literal",r["despues"]["Afirmación"]+f" [{key}; glosa documental]" in proposal["vista_documental_retiradas"]["lineas"])
    table=proposal["tabla43"]; table_rows=rows(read(table["ruta"])); ck("tabla_preimagen_fila6",table_rows[int(table["fila_csv"])-2]==table["antes"])
    ck("tabla_huellas",jh(table["antes"])==table["sha256_antes_json_lf"] and jh(table["despues"])==table["sha256_despues_json_lf"])
    map_path="data/auditoria/mapeo_celdas_afirmaciones.csv"; maps=rows(read(map_path)); cells=[]; manifest={}
    for n,op in enumerate(proposal["mapeos_propuestos"],1):
        new=op["despues"]; col=new["columna"]
        ck(f"map{n}:preimagen",maps.count(op["antes"])==1)
        ck(f"map{n}:huellas",jh(op["antes"])==op["sha256_antes_json_lf"] and jh(new)==op["sha256_despues_json_lf"])
        ck(f"map{n}:celda_exacta",norm(table["despues"][col])==new["contenido"] and ch(new["contenido"])==new["contenido_sha256"])
        ck(f"map{n}:referencias_propias",ids(new["contenido"])==ids(new["afirmaciones"]) and all(c in claims and claims[c]["Vigencia"]!="superada" for c in ids(new["afirmaciones"])))
        cell=trace.TableCell(new["csv_path"],int(new["fila"]),col,new["contenido"],new["contenido"],trace.claim_refs(new["contenido"]))
        cells.append(cell);manifest[cell.manifest_key]=new
    with patch.object(trace,"claim_catalog",return_value=({k:r["Afirmación"] for k,r in claims.items()},{})):
        manifest_errors=trace.cell_manifest_errors(cells,manifest)
    for group in ["B_correcciones","A_correcciones","eventos","requisitos"]:
        for n,op in enumerate(proposal[group],1):
            ck(f"{group}{n}:preimagen_unica",rows(read(op["ruta"])).count(op["antes"])==1)
            ck(f"{group}{n}:sha_antes",jh(op["antes"])==op["sha256_antes_json_lf"])
            ck(f"{group}{n}:sha_despues",(jh(op["despues"]) if op["despues"] is not None else None)==op["sha256_despues_json_lf"])
    for group in ["B_altas_propuestas","F_propuestas","D_propuestas"]:
        for n,row in enumerate(proposal[group]):ck(f"{group}{n+1}:huella",jh(row)==proposal["huellas_anexos"][group][n])
    ck("F_retirada_exacta",rows(read("data/apendices/F_magnitudes.csv")).count(proposal["F_retirada"])==1 and jh(proposal["F_retirada"])==proposal["huella_F_retirada_json_lf"])
    b_first=[]
    for row in proposal["B_altas_propuestas"]+[op["despues"] for op in proposal["B_correcciones"] if op["despues"]]:
        label=row["etiqueta preferida"]
        normalize=lambda s:norm(unicodedata.normalize("NFKC",s).casefold())
        found=[key for key,r in sorted(claims.items(),key=lambda kv:int(kv[0][2:])) if normalize(label) in normalize(" ".join(r.values()))]
        expected=row["# de la fila del registro donde aparece por primera vez"]
        ck("B_primera_exacta:"+label, bool(found) and found[0]==expected)
        b_first.append({"etiqueta":label,"declarada":expected,"primera_literal":found[0] if found else None,"fila_sha256":jh(row)})
    sole=defaultdict(list)
    for key,row in claims.items():
        refs=set(expand_source_refs(row["Fuente"]))
        if len(refs)==1:sole[next(iter(refs))].append(key)
    a_counts={s:sorted(sole[s],key=lambda x:int(x[2:])) for s in ["S237","S238","S239"]}
    for op in proposal["A_correcciones"]:
        s=op["despues"]["clave"]; declared=re.search(r"por (\d+) afirmaciones",op["despues"]["notas de calidad"])
        ck(s+":fuente_unica_declarada",declared is not None and int(declared.group(1))==len(sole[s]))
    targets=rows(read("data/auditoria/celdas_no_conformes_trazabilidad_v2.csv"))
    residuals=rows(read("data/auditoria/residuales_trazabilidad_no_conformes_v3.csv"))
    for op in proposal["correcciones_objetivos"]:
        target=op["target_historico"]; c=op["correccion"]; key=c["claim_id"]
        ck(key+":target_historico",targets.count(target)==1 and jh(target)==op["sha256_target_historico_json_lf"])
        ck(key+":correccion_exacta",jh(c)==op["sha256_correccion_json_lf"] and c["contenido_corregido"]==table["despues"][c["columna"]] and ch(c["contenido_corregido"])==c["contenido_corregido_sha256"])
    bn_path="data/busquedas_negativas/15_5_15-5-asociacion-integracion-y-transferencia.csv"; bn_rows=rows(read(bn_path))
    dispositions=[]
    for d in proposal["disposiciones_pendientes"]:
        key=d["claim_id"]; r=[r for r in residuals if r["claim_id"]==key]
        ck(key+":residual_ligado",len(r)==1 and jh(r[0])==d["sha256_residual"])
        ck(key+":identidad_fila",all(table["despues"].get(k)==v for k,v in d["identidad_fila"].items()))
        ck(key+":soportes_exactos",ids(d["contenido_nuevo"])==set(d["afirmaciones_soporte"]) and all(jh(claims[c])==h for c,h in d["afirmaciones_soporte"].items()))
        ck(key+":contenido_nuevo",d["contenido_nuevo"]==table["despues"][d["columna"]] and ch(d["contenido_nuevo"])==d["sha256_nuevo"])
        for path,digest in d["artefactos_soporte"].items():ck(key+":artefacto",sha(read(path))==digest)
        dispositions.append({"claim_id":key,"disposicion_sha256":jh({k:v for k,v in d.items() if k!="revision_independiente"}),"componentes":d["componentes"],"bn":d["bn"]})
    prosa=[]
    for n,op in enumerate(proposal["prosa_cambios"],1):
        text=read(op["ruta"]).decode();ck(f"prosa{n}:ancla_unica",text.count(op["antes"])==1)
        ck(f"prosa{n}:hashes",sha((op["antes"]+"\n").encode())==op["sha256_antes_utf8_lf"] and sha((op["despues"]+"\n").encode())==op["sha256_despues_utf8_lf"])
        prosa.append({"operacion":n,"fuentes_en_cada_parrafo": [{"texto":p,"C":sorted(ids(p)),"S":expand_source_refs(p)} for p in op["despues"].split("\n\n")]})
    direct=[]
    selected={"S237":{"Introduction":{4},"Organisms and Growth Conditions":{1},"Genome Sequencing and Analysis, and Gene Calling and Annotation":{1},"Overall Genomic Content":{1,2,3}},
              "S239":{"INTRODUCTION":{3,4},"FtsZ and ETP9 show cell cycle–dependent localization at the ESDS":{1,2},"Symbiotic cells with reduced ETP9 levels show a weak division phenotype":{1,2,6},"Kinetoplastibacteria are in the gray zone between endosymbiont and organelle":{1},"Microbial strains and growth conditions":{1},"ETP9 is a nucleus-encoded effector essential for endosymbiont division":{1,2}}}
    for source,sections in selected.items():
        path=next((ROOT/"fuentes").glob(source+" *.xml")).relative_to(ROOT).as_posix(); raw=read(path); xml=ET.fromstring(raw)
        for sec in xml.findall(".//sec"):
            title=sec.find("title")
            if title is None or xn(title) not in sections:continue
            name=xn(title)
            for i,par in enumerate(sec.findall("p"),1):
                if i in sections[name]:
                    text=xn(par); direct.append({"fuente":source,"artefacto":path,"sha256_artefacto":sha(raw),"apartado":name,"parrafo":i,"sha256_pasaje_sinLF":sha(text.encode()),"pasaje":text})
        if source=="S237":
            for t in xml.findall(".//table-wrap"):
                if "Comparative Genome Statistics" in xn(t):
                    direct.append({"fuente":source,"artefacto":path,"sha256_artefacto":sha(raw),"apartado":"Table 1 Comparative Genome Statistics","sha256_pasaje_sinLF":sha(xn(t).encode()),"filas":[[xn(c) for c in tr] for tr in t.findall(".//tr")],"notas":[xn(fn) for fn in t.findall(".//fn")]})
    read("data/apendices/E_hipotesis.csv"); read("data/auditoria/integracion_material_g.csv")
    for path,raw in captured.items():ck("relectura:"+path,(ROOT/path).read_bytes()==raw)
    result={"tipo":"COTEJO_INDEPENDIENTE_CONSUMIDORES_C1030_FASE2_NO_CIERRE_GLOBAL","revisor":"/root/verificacion_fuentes_nuevas","inicio_utc":began,"fin_utc":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),"propuesta_sha256":SHA,"fixture_sha256":sha(Path(__file__).read_bytes()),"entradas_sha256":{p:sha(raw) for p,raw in captured.items()},"total":len(checks),"fallos":[c for c in checks if not c["pass"]],"comprobaciones":checks,"errores_consumidor_mapas":manifest_errors,"B_primeras":b_first,"A_fuente_unica":a_counts,"disposiciones":dispositions,"prosa":prosa,"lectura_primaria_directa":direct,"limite":"Cotejo mecánico y pasajes leídos; ningún resultado mecánico sustituye adjudicación nominal ni estado REVISADA."}
    output=Path(sys.argv[1]);assert str(output.resolve()).startswith("/tmp/");output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"total":result["total"],"fallos":result["fallos"],"errores_mapas":manifest_errors,"A_fuente_unica":a_counts,"resultado":str(output)},ensure_ascii=False))


if __name__=="__main__":main()

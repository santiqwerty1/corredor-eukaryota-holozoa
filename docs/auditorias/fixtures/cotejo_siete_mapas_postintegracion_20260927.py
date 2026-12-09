"""Delta nominal de siete mapas en memoria, no dictamen científico global."""
import csv
import hashlib
import io
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT));sys.path.insert(0,str(ROOT/"scripts"))
from scripts import build_content_trace as trace

PROPOSAL="docs/auditorias/PROPUESTA_AUTOR_SIETE_MAPAS_POSTINTEGRACION_2026-09-27.json"
EXPECTED="0090dca31eece1be43e8e247605d1ebb400d38fad6a470a49141852d4c630fd3"
MAP="data/auditoria/mapeo_celdas_afirmaciones.csv"

def sha(raw):return hashlib.sha256(raw).hexdigest()
def rh(obj):return sha((json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(",",":"))+"\n").encode())
def rows(raw):return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"),newline="")))

def main():
    start=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    captured={}
    def read(path):
        raw=(ROOT/path).read_bytes()
        if path in captured and captured[path]!=raw:raise ValueError("Entrada cambió: "+path)
        captured[path]=raw;return raw
    proposal=json.loads(read(PROPOSAL));mapping=rows(read(MAP));checks=[]
    def ck(key,ok):checks.append({"id":key,"pass":bool(ok)})
    ck("propuesta_fija",sha(captured[PROPOSAL])==EXPECTED)
    ck("siete_operaciones_sin_otras_rutas",len(proposal["operaciones"])==7 and all(o["ruta"]==MAP and o["tipo"]=="fila" for o in proposal["operaciones"]))
    claims={r["#"]:r for p in sorted((ROOT/"data/afirmaciones").glob("*.csv")) for r in rows(read(p.relative_to(ROOT).as_posix()))}
    read("scripts/build_content_trace.py")
    cells=trace.table_cells();before,load_errors=trace.load_cell_manifest()
    errors_before=trace.cell_manifest_errors(cells,before)
    ck("errores_antes_exactamente_documentados",not load_errors and sorted(errors_before)==sorted(proposal["errores_antes"]) and len(errors_before)==10)
    result_objects=[]
    motives=[
        "La celda contiene explícitamente C-2894 y C-2895: cada una conserva una discrepancia AU diferente entre texto y suplemento. Cambia sólo la etiqueta de base; no se elige valor único ni se elimina ninguna proposición.",
        "La celda contiene C-031, C-2893 y C-2896: rechazo condicionado a LG+C60+G4+F, valor suplementario y contraste documental. La etiqueta cita_en_celda corresponde a esas mismas citas y no resuelve la discrepancia.",
        "La celda cita C-032 para el nodo eucariotas/Heimdallarchaeota/MAG GC14_75 y C-2901 para la topología 2D. No se presta PP al árbol completo; se conserva el mismo par y el texto exacto.",
        "La celda cita C-033 para el clado tras SR4 y C-2902 para la topología 2D. La etiqueta explicita esas citas propias sin añadir soporte de otra fila.",
        "La fila está condicionada por baja disponibilidad de vitaminas B, Cornwallis2023 y 1.850 simbiosis/402 familias. C-1121 expresa ese correlato; Objeto contiene r=-0.32, CI[-0.54,-0.09], pMCMC0.006 y Motivo explicita intervalo creíble95%. No se transforma la correlación en causalidad ni en predictor universal.",
        "La vista V19-024 copia exactamente Afirmación de C-1188; el mapa conserva sólo C-1188 y la base literal. No vuelve a aprobar científicamente el protocolo ni sus componentes.",
        "La vista V19-025 copia exactamente Afirmación de C-1197; el mapa conserva sólo C-1197 y la base literal. No vuelve a aprobar sus premisas ni el caso HGT.",
    ]
    for i,op in enumerate(proposal["operaciones"]):
        a,b=op["antes"],op["despues"];label=f"{b['csv_path']}:{b['fila']}:{b['columna']}"
        indexes=[n for n,r in enumerate(mapping) if r==a]
        ck(label+":antes_unico",len(indexes)==1)
        if len(indexes)!=1:raise ValueError("Antes no único: "+label)
        table=rows(read(b["csv_path"]));cell=" ".join(table[int(b["fila"])-2][b["columna"]].split())
        ck(label+":contenido_hash_vivo",cell==b["contenido"] and sha((cell+"\n").encode())==b["contenido_sha256"])
        ck(label+":identidad_soportes_estado_no_cambian",all(a[k]==b[k] for k in ("csv_path","fila","columna","afirmaciones","estado_revision")))
        changed={k for k in a if a[k]!=b[k]}
        expected_changes={"base_semantica"} if i<4 else {"contenido","contenido_sha256","nota_adjudicacion"}|({"base_semantica"} if i==4 else set())
        ck(label+":delta_minimo_exacto",changed==expected_changes)
        refs=trace.claim_refs(b["afirmaciones"])
        ck(label+":todas_C_existen",all(c in claims for c in refs))
        if i<4:ck(label+":citas_propias_iguales",refs==trace.claim_refs(cell) and b["base_semantica"]=="cita_en_celda")
        if i==4:
            c=claims["C-1121"];fields=c["Afirmación"]+" "+c["Objeto"]+" "+c["Motivo"]
            ck(label+":valores_y_ambito_explicitos",all(s in fields for s in ("−0.32","−0.54","−0.09","pMCMC = 0.006","intervalo creíble del 95 %","entre nichos","vitaminas B")))
        if i>=5:ck(label+":copia_literal_C",len(refs)==1 and claims[refs[0]]["Afirmación"]==cell)
        mapping[indexes[0]]=b
        result_objects.append({"localizador":label,"fila_antes_sha256":rh(a),"fila_despues_sha256":rh(b),"despues_adjudicado":b,"soportes_C_sha256":{c:rh(claims[c]) for c in refs},"dictamen":"CONFORME_NOMINAL_MAPEO","motivo":motives[i]})
    after={(r["csv_path"],int(r["fila"]),r["columna"],r["contenido_sha256"]):r for r in mapping}
    ck("poblacion_mapas_conservada_sin_duplicados",len(after)==len(mapping)==len(before))
    errors_after=trace.cell_manifest_errors(cells,after)
    ck("consumidor_celdas_despues_cero_errores",not errors_after)
    for p,raw in captured.items():ck("relectura:"+p,(ROOT/p).read_bytes()==raw)
    failures=[c for c in checks if not c["pass"]]
    result={"version":1,"revisor":"/root/verificacion_fuentes_nuevas","independencia":"SIN_AUTORIA_DE_LA_PROPUESTA_DE_SIETE_MAPAS_NI_DE_LA_INTEGRACION","inicio_utc":start,"fin_utc":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),"propuesta":{"ruta":PROPOSAL,"sha256":EXPECTED},"dictamen":"CONFORME_DELTA_NOMINAL_SIETE_MAPAS" if not failures else "NO_CONFORME","fixture_sha256":sha(Path(__file__).read_bytes()),"entradas_sha256":{p:sha(b) for p,b in captured.items()},"objetos":result_objects,"errores_antes":errors_before,"errores_despues_en_memoria":errors_after,"comprobaciones":checks,"fallos":failures,"canon_escrito":False,"limites":["Cotejo nominal del mapa contra celda y C canónicas; no nueva revisión biológica de primarias, ni aprobación del censo.","La etiqueta REVISADA y notas históricas no se cambian ni importan como aprobación nueva; este dictamen se liga a los siete después exactos.","No aprueba la implementación del consumidor: el agente participó en su segmentador, no en esta propuesta de mapas. Sólo se observa la ejecución real de la comprobación de celdas.","No ejecuta segmentación narrativa ni resuelve NC-DEN01,192fronteras,oraciones sinC,cronología ni make verify global.","Relecturas de entradas estables durante el cotejo; cambios posteriores invalidan sus huellas."]}
    print(json.dumps(result,ensure_ascii=False,indent=2));return bool(failures)

if __name__=="__main__":raise SystemExit(main())

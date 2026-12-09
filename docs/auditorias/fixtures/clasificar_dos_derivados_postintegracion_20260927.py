"""Clasifica dos diferencias declaradas de derivados; no las oculta ni escribe."""
import csv
import hashlib
import io
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
SNAP=Path("/tmp/revision-plan-final-independiente-r2-20260927.v34AyZ/corpus_prospectivo")
sys.path.insert(0,str(ROOT))
from scripts import corpus_io, build_section19_claims

def sha(raw):return hashlib.sha256(raw).hexdigest()
def rows(raw):return list(csv.DictReader(io.StringIO(raw.decode(),newline="")))

def main():
    start=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    evidence=json.loads((ROOT/"docs/auditorias/cotejo_independiente_materializacion_1617_NC_2026-09-27.json").read_bytes())
    h="data/apendices/H_recuento_control.csv";view="data/tablas/19/claims-19.csv"
    captured={p:(ROOT/p).read_bytes() for p in (h,view,"scripts/corpus_io.py","scripts/build_section19_claims.py")}
    _,header,values=corpus_io.control_csv_payload()
    out=io.StringIO(newline="");w=csv.writer(out,quoting=csv.QUOTE_ALL,lineterminator="\n");w.writerow(header);w.writerows(values)
    generated={h:out.getvalue().encode(),view:build_section19_claims.build(ROOT)}
    checks=[];details=[]
    for p in (h,view):
        old=rows((SNAP/p).read_bytes());new=rows(captured[p])
        checks.append({"id":p+":misma_captura","pass":sha(captured[p])==evidence["entradas_sha256"][p]})
        checks.append({"id":p+":bytes_builder_reales","pass":captured[p]==generated[p]})
        details.append({"ruta":p,"antes_snapshot_sha256":sha((SNAP/p).read_bytes()),"despues_capturado_sha256":sha(captured[p]),"builder_sha256":sha(generated[p]),"deltas":[{"fila_csv":i+2,"antes":a,"despues":b} for i,(a,b) in enumerate(zip(old,new)) if a!=b],"n_filas_antes":len(old),"n_filas_despues":len(new)})
    for p,raw in captured.items():checks.append({"id":p+":relectura","pass":(ROOT/p).read_bytes()==raw})
    result={"version":1,"revisor":"/root/verificacion_fuentes_nuevas","inicio_utc":start,"fin_utc":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),"dictamen":"DERIVADOS_DECLARADOS_REPRODUCIDOS" if all(c["pass"] for c in checks) else "NO_CONFORME","fixture_sha256":sha(Path(__file__).read_bytes()),"entradas_sha256":{p:sha(b) for p,b in captured.items()},"detalles":details,"comprobaciones":checks,"fallos":[c for c in checks if not c["pass"]],"limite":"Los dos flags históricos no son cambios científicos fuera del lote: corresponden a regeneraciones anunciadas antes de la captura y reproducibles por sus builders. Se conserva el resultado original. No se adjudican científicamente las C1188/C1197 ni se interpreta el recuento H como conformidad global. La NC de duplicados cronológicos sigue abierta."}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return bool(result["fallos"])

if __name__=="__main__":raise SystemExit(main())

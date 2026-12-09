#!/usr/bin/env python3
"""Ensayo de consumidores reales del conjunto; sólo copia temporal completa de fuentes."""
import json
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from evaluar_plan_integracion_20260927 import evaluate, ROOT
from plan_integracion_adenda_final_20260927 import plan


if __name__ == "__main__":
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    proposal = evaluate(plan(), timestamp, include_payloads=True)
    with tempfile.TemporaryDirectory(prefix="ensayo-ciencia-conjunto-") as directory:
        copy = Path(directory)
        for name in ("data", "scripts", "docs", "fuentes", "exports"):
            shutil.copytree(ROOT / name, copy / name,
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        for item in proposal["archivos"]:
            path = copy / item["ruta"]
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(item["contenido_despues"], encoding="utf-8", newline="")
        command = '''import csv,io,json,hashlib
from scripts import build_atomic_cell_claims as b, remediate_trace_residuals as r
from scripts.claim_dependency_graph import dependency_issues
from scripts import check_claim_successions as s, build_material_g_trace as g
gp=g.build(b.ROOT)
print(json.dumps({'fase':'G','exacto':gp==(b.ROOT/g.OUTPUT).read_bytes(),'sha256':hashlib.sha256(gp).hexdigest()}),flush=True)
assert gp==(b.ROOT/g.OUTPUT).read_bytes()
c,m,ids=b.build()
old={row['#']:row for p in sorted((b.ROOT/'data/afirmaciones').glob('*.csv')) for row in b._read(p)[1]}
new={row['#']:row for row in csv.DictReader(io.StringIO(c.decode()))}
om=b._read(b.MANIFEST)[1];nm=list(csv.DictReader(io.StringIO(m.decode())))
atomic={'ids':len(ids),'C_cambiadas':[k for k in new if old.get(k)!=new[k]],'mapas_cambiados':[{'antes':a,'despues':z} for a,z in zip(om,nm) if a!=z],'C_exactas':c==b.CLAIMS.read_bytes(),'mapa_exacto':m==b.MANIFEST.read_bytes(),'segunda_igual':(c,m,ids)==b.build()}
print(json.dumps({'fase':'atomic','resultado':atomic,'C':len(old),'DAG_issues':dependency_issues(list(old.values()))},ensure_ascii=False),flush=True)
p,q=r.build(); changes=[str(k.relative_to(r.ROOT)) for k,v in p.items() if k.read_bytes()!=v]
print(json.dumps({'fase':'remediator','payloads':len(p),'probes':len(q),'diferencias':changes},ensure_ascii=False),flush=True)
p2,q2=r.build()
print(json.dumps({'fase':'remediator_segunda','identica':(p,q)==(p2,q2)},ensure_ascii=False),flush=True)
assert atomic['C_exactas'] and atomic['mapa_exacto'] and atomic['segunda_igual']
assert not changes and (p,q)==(p2,q2) and not dependency_issues(list(old.values()))
'''
        result = subprocess.run(["python3", "-c", command], cwd=copy, capture_output=True,
                                text=True, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
        print(json.dumps({"fecha_inicio_utc": timestamp,
                          "fecha_fin_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                          "huellas_codigo": {name: hashlib.sha256((ROOT/"scripts"/name).read_bytes()).hexdigest() for name in ("build_atomic_cell_claims.py", "remediate_trace_residuals.py", "build_material_g_trace.py")},
                          "operaciones": proposal["operaciones"], "archivos_prospectivos": len(proposal["archivos"]),
                          "alcance": "Copia temporal data/scripts/docs/fuentes/exports; no Git ni make verify aislado completo",
                          "exit_code": result.returncode, "stdout": result.stdout, "stderr": result.stderr,
                          "temporales_autodescartados": str(copy)}, ensure_ascii=False, indent=2), flush=True)
        raise SystemExit(result.returncode)

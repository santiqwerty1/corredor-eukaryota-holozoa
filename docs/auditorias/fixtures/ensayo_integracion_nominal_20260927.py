#!/usr/bin/env python3
"""Ensayo parcial explícito en copia temporal; no make verify ni revisión."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from evaluar_plan_integracion_20260927 import evaluate, ROOT
from plan_integracion_s10_c1664_dtl_20260927 import plan


if __name__ == "__main__":
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    proposal = evaluate(plan(), timestamp, include_payloads=True)
    with tempfile.TemporaryDirectory(prefix="ensayo-nominal-parcial-") as directory:
        copy = Path(directory)
        for name in ("data", "scripts", "docs"):
            shutil.copytree(ROOT / name, copy / name,
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        for item in proposal["archivos"]:
            path = copy / item["ruta"]
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(item["contenido_despues"], encoding="utf-8", newline="")
        registry = json.loads((copy / "data/auditoria/disposiciones_residuales_semanticas_v1.json").read_bytes())
        artifacts = {p for d in registry["disposiciones"] for p in d["artefactos_soporte"]}
        for path in sorted(artifacts):
            target = copy / path
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / path, target)
        command = '''import csv,io,json,hashlib
from scripts import build_atomic_cell_claims as b
c,m,ids=b.build()
old={r['#']:r for r in b._read(b.CLAIMS)[1]}
new={r['#']:r for r in csv.DictReader(io.StringIO(c.decode()))}
om=b._read(b.MANIFEST)[1];nm=list(csv.DictReader(io.StringIO(m.decode())))
print(json.dumps({'ids':len(ids),'cambiadas':[k for k in old if old[k]!=new[k]],'mapeos_cambiados':[{'antes':a,'despues':z} for a,z in zip(om,nm) if a!=z], 'C_exactas':c==b.CLAIMS.read_bytes(),'mapa_exacto':m==b.MANIFEST.read_bytes(),'segunda_igual':(c,m,ids)==b.build()},ensure_ascii=False))
'''
        result = subprocess.run(["python3", "-c", command], cwd=copy, capture_output=True,
                                text=True, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
        print(json.dumps({"fecha_ensayo_utc": timestamp, "alcance": "Ensayo parcial S10/C1664/DTL/C2472; sin lote S240/S352 ni make verify", "exit_code": result.returncode,
                          "stdout": result.stdout, "stderr": result.stderr,
                          "temporales_autodescartados": str(copy)}, ensure_ascii=False, indent=2))
        raise SystemExit(result.returncode)

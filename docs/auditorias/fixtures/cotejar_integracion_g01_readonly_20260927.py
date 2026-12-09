"""Cotejo mecánico POSTERIOR de G01, sólo lectura; no firma ciencia ni revisión.

Usar cuando el lote ya esté materializado. --root admite copia privada o repo.
No repara archivos ni sustituye el cotejo independiente de la adenda autoral.
"""
import argparse
import csv
import hashlib
import io
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(REPO))
from scripts import build_material_g_trace as builder


def sha(raw):return hashlib.sha256(raw).hexdigest()
def files(root):
    return sorted({builder.SOURCE.as_posix(),builder.OUTPUT.as_posix()}|{
        p.relative_to(root).as_posix() for pattern in
        ("data/afirmaciones/*.csv","data/tablas/**/*.csv","docs/secciones/*.md")
        for p in root.glob(pattern)})


def main(root):
    root=root.resolve()
    path=REPO/"docs/auditorias/ADENDA_AUTOR_MECANICA_NC_PLAN_G01_2026-09-27.json"
    proposal_raw=path.read_bytes();proposal=json.loads(proposal_raw)
    operation=proposal["operaciones"][0]
    before={p:(root/p).read_bytes() for p in files(root)}
    got=before[builder.OUTPUT.as_posix()]
    rows=list(csv.DictReader(io.StringIO(got.decode(),newline="")))
    matches=[r for r in rows if r["fila_g"]=="8" and r["material"]=="repertorio preanimal"]
    generated=builder.build(root)
    checks={
        "constructor_fijado":sha((REPO/proposal["constructor"]["ruta"]).read_bytes())==proposal["constructor"]["sha256"],
        "fila_adenda_exacta":matches==[operation["despues"]],
        "G_igual_constructor_actual":got==generated,
        "inputs_sin_cambio":files(root)==sorted(before) and all((root/p).read_bytes()==raw for p,raw in before.items()),
        "propuesta_sin_cambio":path.read_bytes()==proposal_raw,
    }
    output={"version":1,"fecha_ejecucion_utc":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),"raiz_leida":str(root),"adenda_sha256":sha(proposal_raw),"G_sha256":sha(got),"G_regenerado_sha256":sha(generated),"comprobaciones":checks,"resultado":"COINCIDE_MECANICAMENTE" if all(checks.values()) else "NO_COINCIDE","ciencia_aprobada":False,"revision_independiente_emitida":False,"canon_escrito":False,"alcance":"Sólo fila G01 y punto fijo estructural de G; no validación de las otras operaciones ni make verify."}
    print(json.dumps(output,ensure_ascii=False,indent=2))
    return 0 if all(checks.values()) else 1


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--root",type=Path,default=REPO)
    args=parser.parse_args();raise SystemExit(main(args.root))

"""Transporte de parches revisados; sólo stdout, no escribe el repositorio."""
import argparse
import json
from evaluar_plan_integracion_20260927 import evaluate
from plan_integracion_adenda_final_20260927 import plan

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--fecha-utc", required=True)
    p.add_argument("--chunk", type=int)
    args = p.parse_args()
    result = evaluate(plan(), args.fecha_utc)
    encoded = json.dumps(result, ensure_ascii=False)
    chunk_size = 40000
    if args.chunk is None:
        print(json.dumps({"caracteres": len(encoded),
                          "chunks": (len(encoded) + chunk_size - 1) // chunk_size,
                          "operaciones": result["operaciones"],
                          "archivos": len(result["archivos"])}))
    else:
        print(json.dumps(encoded[args.chunk * chunk_size:(args.chunk + 1) * chunk_size],
                         ensure_ascii=False))

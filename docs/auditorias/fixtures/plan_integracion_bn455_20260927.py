#!/usr/bin/env python3
"""Delta exacto BN455 y fechas reales ya ejecutadas, sin escribir canon."""
import csv
import hashlib
import io
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
AUDIT = "docs/auditorias/"
DATES = "data/auditoria/fechas_ejecuciones_bn.csv"


def fixed(path, expected):
    raw = (ROOT / path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError(f"Evidencia cambió: {path}")
    return raw


def row_hash(row):
    return hashlib.sha256((json.dumps(row, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":")) + "\n").encode()).hexdigest()


def plan():
    evidence = json.loads(fixed(AUDIT + "evidencia_autor_bn_prospectivas_inventario455_2026-09-27.json",
                               "59d3e858816917022a04630a5b870151ebc74b1de1d88306d4c83b9cdaed6b05"))
    fixed(AUDIT + "evidencia_revision_independiente_bn455_2026-09-27.json",
          "51e03c9ca65ba6a07d6e16295c4e901e57c8ceead9ac96433a50555e85514eea")
    operations = []
    hashes = {}
    for obj in evidence["consultas_bn"]:
        old, new = obj["fila_bn_viva_451"], obj["fila_bn_prospectiva_455"]
        assert row_hash(old) == obj["sha256_fila_bn_viva_451"]
        assert row_hash(new) == obj["sha256_fila_bn_prospectiva_455"]
        assert new["clave"] not in hashes
        hashes[new["clave"]] = row_hash(new)
        operations.append({"ruta": obj["csv_bn"], "antes": old, "despues": new,
                           "origen": "BN455 consulta real de autor y revisor; sólo universo/hash", "tipo": "fila"})
    assert len(hashes) == 408
    reports = [
        ("ejecuciones_autor_bn_prospectivas_inventario455_2026-09-27.csv",
         "dc73e98141377beec010cf50724238ae1ac43853af1986ddc8487ccffa3d0696",
         "huella_fila_bn_sha256", "fecha_ejecucion", "claim_id_residual"),
        ("ejecuciones_revision_independiente_bn455_2026-09-27.csv",
         "9cfbdb2c0deb82789710c1d49063678a36151dfcf21b3c92276a31819da402ae",
         "sha256_fila_prospectiva455", "fin_consulta_utc", "claim_id"),
    ]
    for name, expected, hash_field, date_field, claim_field in reports:
        path = AUDIT + name
        entries = list(csv.DictReader(io.StringIO(fixed(path, expected).decode())))
        assert len(entries) == 408 and {r["clave_bn"] for r in entries} == set(hashes)
        for number, row in enumerate(entries, 2):
            key = row["clave_bn"]
            assert row[hash_field] == hashes[key]
            after = {
                "clave_bn": key, "huella_fila_bn_sha256": hashes[key],
                "clase_fecha": "REINSPECCION", "fecha_ejecucion": row[date_field],
                "evidencia_local": path, "huella_evidencia_sha256": expected,
                "localizador_evidencia": f"fila CSV {number}; clave_bn={key}; claim_id={row[claim_field]}; universo455; ejecución real sobre payload prospectivo, no hora de inscripción canónica",
            }
            operations.append({"ruta": DATES, "antes": None, "despues": after,
                               "origen": "Fecha ejecutada conservada, no reconstruida ni retrofechada", "tipo": "fila"})
    return operations


if __name__ == "__main__":
    print(json.dumps({"autor": "/root", "operaciones": plan(),
                      "limite": "Sin integración ni aprobación científica"}, ensure_ascii=False))

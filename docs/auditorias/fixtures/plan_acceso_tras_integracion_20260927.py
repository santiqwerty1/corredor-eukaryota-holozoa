"""Calcula impactos contra C finales en memoria; no inventa metadatos de acceso."""
import copy
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from scripts.corpus_io import expand_source_refs


def fixed(name, expected):
    raw = (ROOT / "docs/auditorias" / name).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == expected
    return json.loads(raw)


def plan(scientific_operations):
    p = fixed("PROPUESTA_AUTOR_ACCESO_S517_S563_2026-09-27.json",
              "1e0e49844322d23d3fa7ad1749177fdf5d8a08d990c6c62012ceeaa16893fd4d")
    fixed("revision_independiente_acceso_s517_s563_2026-09-27.json",
          "6af929078c695aa2b8209ff450ae959522a2c1d8c4bfadbb7354bcfdd3bd4b08")
    claims = {r["#"]: r for path in sorted((ROOT / "data/afirmaciones").glob("*.csv"))
              for r in csv.DictReader(path.open(encoding="utf-8", newline=""))}
    for o in scientific_operations:
        if o["ruta"].startswith("data/afirmaciones/"):
            key = o["despues"]["#"]
            assert claims.get(key) == o["antes"]
            claims[key] = o["despues"]
    assert len(claims) == 2910
    uses, only = Counter(), Counter()
    for row in claims.values():
        keys = list(dict.fromkeys(expand_source_refs(row["Fuente"])))
        uses.update(keys)
        if len(keys) == 1:
            only.update(keys)
    path = p["ruta"]
    old = list(csv.DictReader((ROOT / path).open(encoding="utf-8", newline="")))
    new = copy.deepcopy(old)
    for delta in p["cambios"]:
        if delta["antes"] is None:
            assert not any(r["clave"] == delta["despues"]["clave"] for r in new)
            new.append(copy.deepcopy(delta["despues"]))
        else:
            assert new.count(delta["antes"]) == 1
            new[new.index(delta["antes"])] = copy.deepcopy(delta["despues"])
    assert len(new) == 528
    for row in new:
        row["afirmaciones_que_la_citan"] = str(uses[row["clave"]])
        row["de_las_cuales_fuente_unica"] = str(only[row["clave"]])
        assert all(isinstance(v, str) for v in row.values())
    previous = {r["clave"]: r for r in old}
    return [{"ruta": path, "antes": previous.get(r["clave"]), "despues": r,
             "origen": "Acceso S517/S563 nominal revisado; impactos recalculados desde 2910 C prospectivas", "tipo": "fila"}
            for r in new if previous.get(r["clave"]) != r]

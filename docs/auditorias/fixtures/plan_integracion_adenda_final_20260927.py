"""Adendas nominales posteriores al plan1613; conserva su antecedente fijo."""
import hashlib
import json
from pathlib import Path
from plan_integracion_conjunta_20260927 import plan as base_plan
from plan_acceso_tras_integracion_20260927 import plan as access_plan

ROOT = Path(__file__).resolve().parents[3]


def fixed(name, sha):
    raw = (ROOT / "docs/auditorias" / name).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == sha
    return json.loads(raw)


def plan():
    science = base_plan()
    p = fixed("PROPUESTA_AUTOR_TRES_GLOSAS_PERKINSELA_2026-09-27.json",
              "7315db1c3e597af0052bb7c83872825ae54af6a73df0c3bfa66cee4afbc8f28f")
    science.extend({"ruta": d["ruta"], "antes": d["antes"],
                    "despues": d["despues_propuesto"], "tipo": "fila",
                    "origen": "Tres glosas documentales Perkinsela; propuesta7315"}
                   for d in p["C_deltas"])
    g = fixed("ADENDA_AUTOR_MECANICA_NC_PLAN_G01_2026-09-27.json",
              "67a0649e024725e5d637093fa749033ab1cfa2803bbd1741db39951799964500")
    return science + g["operaciones"] + access_plan(science)

"""Composición exacta de planes nominales; sin escritura ni aprobación."""
import hashlib
import json
from pathlib import Path
from plan_integracion_s10_c1664_dtl_20260927 import plan as root_plan
from plan_integracion_bn455_20260927 import plan as bn_plan


def plan():
    root = Path(__file__).resolve().parents[3]
    raw = (root / "docs/auditorias/PLAN_AUTOR_MATERIALIZACION_S240_S352_2026-09-27.json").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == "efb6b7ad3facd05cf20d837e68c2d0c110e4c03deae91d0a7b64f31af96c15a7"
    return root_plan() + json.loads(raw)["operaciones"] + bn_plan()

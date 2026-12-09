#!/usr/bin/env python3
"""Plan en memoria de objetos nominales ya revisados; no escribe ni aprueba."""
import copy
import csv
import hashlib
import io
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
AUDIT = ROOT / "docs/auditorias"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def fixed(name, expected):
    raw = (AUDIT / name).read_bytes()
    if sha(raw) != expected:
        raise RuntimeError(f"Expediente cambió: {name}")
    return json.loads(raw)


def plan():
    operations = []

    def op(path, before, after, origin, kind=None):
        operations.append({"ruta": path, "antes": before, "despues": after,
                           "origen": origin, "tipo": kind or (
                               "texto" if isinstance(after, str) else "fila")})

    b = fixed("PROPUESTA_AUTOR_S10_C028_C036_V3_2026-09-27.json",
              "1de85ffcd16f8c9b1a1664a59cdd3275a3bd1349a8716ce7e2ad1201ffc38c10")
    a = fixed("ADENDA_AUTOR_S10_V3_2026-09-27.json",
              "14e8801162fc15592de8bcfc655a8db2c129b354ee5a1130bd0e2f971ff2894e")
    for delta in a["cambios_objetos"]:
        obj = b["objetos"][delta["indice_v3"]]
        assert obj["despues"] == delta["antes_v3"]
        obj["despues"] = delta["despues"]
    for obj in b["objetos"]:
        op(obj["ruta"], obj["antes"], obj["despues"], "S10 V3 + adenda")
    retired = {x["identidad"]: x for x in a["retiradas_C"]}
    for obj in b["materializacion_atomica_prospectiva"]:
        delta = retired.get(obj["identidad"])
        if delta:
            assert obj["antes"] == delta["antes_canon"]
        op(obj["ruta"], obj["antes"], delta["despues"] if delta else obj["despues"],
           "S10 materialización nominal + retiradas")
    for obj in a["altas_C"]:
        op(obj["ruta"], None, obj["despues"], "S10 adenda altas")
    map_deltas = {x["identidad"]: x for x in a["cambios_mapeos"]}
    for obj in b["mapeos_propuestos"]:
        delta = map_deltas.get(obj["identidad"])
        if delta:
            assert obj["despues"] == delta["antes_v3"]
        op(obj["ruta"], obj["antes"], delta["despues"] if delta else obj["despues"],
           "S10 mapeos nominales")
    corrections = copy.deepcopy(b["correcciones_celdas_propuestas"])
    for delta in a["cambios_correcciones"]:
        index = corrections.index(delta["antes_v3"])
        corrections[index] = delta["despues"]
    for obj in corrections:
        op("data/auditoria/correcciones_celdas_semanticas_v1.csv", None, obj,
           "S10 corrección histórica")
    dispositions = copy.deepcopy(b["disposiciones_propuestas"])
    for delta in a["cambios_disposiciones"]:
        index = dispositions.index(delta["antes_v3"])
        dispositions[index] = delta["despues"]
    for obj in dispositions:
        claim = obj["claim_id"].replace("-", "")
        label = "adenda" if claim == "C2612" else "v3"
        path = f"docs/auditorias/revision_disposicion_s10_{label}_{claim}_2026-09-27.json"
        review_raw = (ROOT / path).read_bytes()
        review = json.loads(review_raw)
        unsigned = {k: v for k, v in obj.items() if k != "revision_independiente"}
        digest = sha((json.dumps(unsigned, ensure_ascii=False, sort_keys=True,
                                 separators=(",", ":")) + "\n").encode())
        assert review["claim_id"] == obj["claim_id"]
        assert review["disposicion_sha256"] == digest
        assert review["dictamen"] == "CONFORME" and review["revisor"] != obj["autor"]
        obj["revision_independiente"] = {"ruta": path, "sha256": sha(review_raw)}
        op("data/auditoria/disposiciones_residuales_semanticas_v1.json", None, obj,
           "S10 disposición con firma ajena existente", "disposicion")
    for obj in b["sucesiones_propuestas"] + a["sucesiones_propuestas"]:
        op("data/auditoria/sucesiones_afirmaciones.csv", None, obj,
           "S10 inscripción con fecha real por materializar", "sucesion")

    v = fixed("PROPUESTA_REPARACION_C1664_C1642_C1121_V4_2026-09-27.json",
              "f617976321c0cc1d784812d57d7d08ff533c178e65ddea1877cdfe434126b7d4")
    d = fixed("ADENDA_AUTOR_SUCESION_C1664_2026-09-27.json",
              "c5bebb5244b87ab30467d08f29b2bddabb261774352f82ed9e01b7bbe5a577b5")
    for delta in d["deltas_desde_v4"]:
        current = v
        parts = delta["puntero"].split("/")
        for key in parts[:-1]:
            current = current[int(key)] if isinstance(current, list) else current[key]
        key = int(parts[-1]) if isinstance(current, list) else parts[-1]
        assert current[key] == delta["antes_v4"]
        current[key] = delta["despues"]
    for obj in v["C_correcciones"]:
        after = d["C_retiro"]["despues"] if obj["claim_id"] == "C-1664" else obj["propuesta"]
        op(obj["ruta"], obj["anterior"], after, "C1664 V4 + sucesión")
    for obj in v["C_altas"] + [d["C_alta"]]:
        op(obj["ruta"], None, obj["fila"], "C1664 altas nominales")
    for obj in v["prosa"] + v["tablas_correcciones"]:
        op(obj["ruta"], obj["anterior"], obj["propuesta"], "C1664 consumidores V4 + adenda")
    for obj in v["F_sustituciones"]:
        op("data/apendices/F_magnitudes.csv", obj["anterior"], obj["nuevas"],
           "C1664 F descomposición", "filas")
    for obj in v["F_altas"]:
        op("data/apendices/F_magnitudes.csv", None, obj, "C1664 F alta")
    for obj in v["B_altas"]:
        op("data/apendices/B_entidades.csv", None, obj, "C1664 B alta")
    for obj in d["mapeos_desde_canon"] + d["controles_desde_canon"] + [d["C_dependiente_desde_canon"]]:
        op(obj["ruta"], obj["antes"], obj["despues"], "C1664 adenda consumidores")
    op("data/auditoria/sucesiones_afirmaciones.csv", None, d["sucesion_propuesta"],
       "C1664 inscripción con fecha real por materializar", "sucesion")

    e = fixed("PROPUESTA_NORMALIZACION_PREDICADO_DTL_2026-09-27.json",
              "6744435248350d55bb0162657ca01714e908e96fabdcb8e30ac14532bc8bd1e7")
    for obj in e["C_deltas"] + [e["definicion"]]:
        op(obj["ruta"], obj["antes"], obj["despues"], "DTL delta editorial revisado")
    primary = fixed("PROPUESTA_AUTOR_APOYO_PRIMARIO_C2472_2026-09-27.json",
                    "a9a15bf4b2d1d59d5590d0e45e3e234929a9de49952e332a1fd01a9946da8ba3")
    review = fixed("revision_independiente_apoyo_primario_c2472_2026-09-27.json",
                   "80335b0fbf20970b8317a1865ed351c902da8163313135f1a3e8e895a01fe33f")
    op("data/afirmaciones/15.csv", primary["antes"], primary["despues"],
       "C2472 apoyo primario nominal revisado, no C1581")
    return operations


if __name__ == "__main__":
    print(json.dumps({"autor": "/root", "alcance": "PLAN MECANICO; NO FIRMA CIENTIFICA",
                      "operaciones": plan()}, ensure_ascii=False, indent=2))

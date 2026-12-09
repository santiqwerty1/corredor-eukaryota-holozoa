#!/usr/bin/env python3
"""Cotejo documental read-only de la adenda; no emite revisión científica."""
from pathlib import Path
import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from scripts.claim_dependency_graph import dependency_issues


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def row_hash(row):
    return digest((json.dumps(row, ensure_ascii=False, sort_keys=True,
                              separators=(",", ":")) + "\n").encode())


def cell_hash(text):
    return digest((text + "\n").encode())


def main():
    reads, checks = {}, []

    def raw(path):
        path = Path(path)
        if not path.is_absolute():
            path = ROOT / path
        payload = path.read_bytes()
        if path in reads and reads[path] != payload:
            raise RuntimeError(f"Entrada cambió: {path}")
        reads[path] = payload
        return payload

    def check(ok, label):
        checks.append({"control": label, "resultado": bool(ok)})

    def reference(item):
        payload = raw(item["ruta"])
        check(digest(payload) == item["sha256"], item["ruta"] + " SHA")
        return json.loads(payload)

    a = json.loads(raw("docs/auditorias/ADENDA_AUTOR_S10_V3_2026-09-27.json"))
    base = reference(a["base"])
    reference(a["dictamen_base"])
    evidence = reference(a["evidencia_autor"])
    catalog = {}
    for path in sorted((ROOT / "data/afirmaciones").glob("*.csv")):
        for row in csv.DictReader(raw(path).decode().splitlines()):
            check(row["#"] not in catalog, "C única " + row["#"])
            catalog[row["#"]] = row
    for old in a["historial_canónico"]:
        key = old["identidad"]
        check(catalog[key] == old["fila_original_integra"], key + " original vivo íntegro")
        check(digest(raw(old["ruta"])) == old["sha256_archivo"], key + " archivo original")
        check(row_hash(catalog[key]) == old["sha256_fila_original"], key + " huella original")
        projection = next(x for x in base["materializacion_atomica_prospectiva"]
                          if x["identidad"] == key)
        check(projection["despues"] == old["propuesta_v3_rechazada_nunca_canonica"],
              key + " propuesta rechazada distinta del original")
        check(row_hash(projection["despues"]) == old["sha256_propuesta_rechazada"],
              key + " huella propuesta rechazada")
    for change in a["cambios_objetos"]:
        original = base["objetos"][change["indice_v3"]]
        check(original["despues"] == change["antes_v3"], change["identidad"] + " enlace V3")
        check(original["ruta"] == change["ruta"], change["identidad"] + " ruta V3")
    for change in a["cambios_mapeos"]:
        original = next(x for x in base["mapeos_propuestos"]
                        if x["identidad"] == change["identidad"])
        check(original["despues"] == change["antes_v3"], change["identidad"] + " enlace mapeo V3")
        row = change["despues"]
        check(cell_hash(row["contenido"]) == row["contenido_sha256"], change["identidad"] + " celda")
    for change in (a["cambios_objetos"] + a["altas_C"] + a["retiradas_C"] + a["cambios_mapeos"]):
        check(row_hash(change["despues"]) == change["sha256_despues"], change["identidad"] + " SHA delta")
    for original in base["objetos"]:
        if original["tipo"] in {"C", "C_ALTA"}:
            catalog[original["despues"]["#"]] = original["despues"]
    for projection in base["materializacion_atomica_prospectiva"]:
        catalog[projection["identidad"]] = projection["despues"]
    for change in a["altas_C"] + a["retiradas_C"]:
        catalog[change["identidad"]] = change["despues"]
    check(not dependency_issues(list(catalog.values())), "grafo prospectivo sin premisas retiradas ni ciclos")
    for change in a["cambios_objetos"]:
        if change["ruta"] == "data/apendices/F_magnitudes.csv":
            key = change["despues"]["#"]
            check(catalog[key]["Atribución"] == "expresa", key + " ancla F expresa")
    for succession in a["sucesiones_propuestas"]:
        retired = succession["fila_retirada"]
        check(succession["fecha"] is None, retired + " no simula inscripción")
        for key in succession["filas_sustitutas"].split("; "):
            check(key in catalog and key != retired, retired + " sustituta " + key)
    disposition = a["cambios_disposiciones"][0]["despues"]
    correction = a["cambios_correcciones"][0]["despues"]
    check(disposition["revision_independiente"] is None, "C2612 no autoaprobada")
    check(disposition["contenido_nuevo"] == correction["contenido_corregido"], "delta residual/corrección exacto")
    check(disposition["sha256_nuevo"] == cell_hash(disposition["contenido_nuevo"]), "huella residual nueva")
    check(disposition["sha256_nuevo"] == correction["contenido_corregido_sha256"], "huella corrección nueva")
    check(disposition["evidencia_autor"] == a["evidencia_autor"], "evidencia autoral ligada")
    for key, sha in disposition["afirmaciones_soporte"].items():
        check(row_hash(catalog[key]) == sha, key + " apoyo residual exacto")
        check(catalog[key]["Atribución"] == "expresa", key + " apoyo residual directo")
    for path, metadata in evidence["fuentes"].items():
        check(digest(raw(path)) == metadata["sha256"], path + " fuente conservada")
    xml_path = next(path for path in evidence["fuentes"] if path.endswith(".xml"))
    xml = ET.fromstring(raw(xml_path))
    for key in ("F3", "P31"):
        text = " ".join("".join(xml.find(f'.//*[@id="{key}"]').itertext()).split())
        check(cell_hash(text) == evidence["pasajes"][key]["sha256"], key + " pasaje primario")
    for path, payload in reads.items():
        check(path.read_bytes() == payload, str(path) + " estable al final")
    failed = [item for item in checks if not item["resultado"]]
    print(json.dumps({"autor": "/root", "alcance": "cotejo mecánico; no dictamen científico",
                      "comprobaciones": len(checks), "fallos": failed},
                     ensure_ascii=False, sort_keys=True, indent=2))
    return bool(failed)


if __name__ == "__main__":
    raise SystemExit(main())

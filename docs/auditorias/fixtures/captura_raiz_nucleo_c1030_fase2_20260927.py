#!/usr/bin/env python3
"""Captura independiente de entradas, sin adjudicación automática ni escrituras."""
import csv
import hashlib
import io
import json
from datetime import datetime, timezone
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[3]


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def row_sha(row):
    return sha((json.dumps(row, ensure_ascii=False, sort_keys=True,
                           separators=(",", ":")) + "\n").encode())


def main():
    proposal_path = ROOT / "docs/auditorias/PROPUESTA_AUTOR_CONSUMIDORES_C1030_FASE2_2026-09-27.json"
    paths = [proposal_path, *sorted((ROOT / "data/afirmaciones").glob("*.csv"))]
    for source in ("S237", "S239"):
        matches = list((ROOT / "fuentes").glob(source + " *.xml"))
        assert len(matches) == 1, source
        paths.extend(matches)
    captures = {p: (p.read_bytes(), p.stat()) for p in paths}
    proposal = json.loads(captures[proposal_path][0])
    assert sha(captures[proposal_path][0]) == "7118316febd8575887fa98609996fafa4e3757a38c452b70f7ee97be6d354fc3"
    current = {}
    for p in paths:
        if p.parent != ROOT / "data/afirmaciones":
            continue
        for row in csv.DictReader(io.StringIO(captures[p][0].decode("utf-8-sig"))):
            assert row["#"] not in current
            current[row["#"]] = row
    checks = []

    def check(name, result):
        checks.append({"comprobacion": name, "resultado": bool(result)})

    records = proposal["afirmaciones_nuevas"] + proposal["correcciones_C"]
    for obj in records:
        row = obj["despues"]
        check(row["#"] + ": hash nuevo exacto", row_sha(row) == obj["sha256_despues_json_lf"])
        check(row["#"] + ": doce campos", len(row) == 12)
        if obj["antes"] is None:
            check(row["#"] + ": ID no existe en canon", row["#"] not in current)
        else:
            check(row["#"] + ": preimagen canónica íntegra", current.get(row["#"]) == obj["antes"])
    selections = {
        "S237": {"Introduction": [3, 4], "Organisms and Growth Conditions": [1],
                 "Genome Sequencing and Analysis, and Gene Calling and Annotation": [1],
                 "Overall Genomic Content": [1, 2, 3]},
        "S239": {"INTRODUCTION": [3, 4, 6, 7],
                 "Kinetoplastibacteria lack most essential bacterial cell division genes": [1, 2, 3, 4, 5, 6],
                 "Gene losses in Kinetoplastibacteria imply loss of autonomous division capacity": [1],
                 "FtsZ and ETP9 show cell cycle–dependent localization at the ESDS": [1, 2, 3, 4],
                 "Symbiotic cells with reduced ETP9 levels show a weak division phenotype": [1, 2, 3, 4, 5, 6],
                 "ETP9 knockdowns resulted in filamentous endosymbionts in distorted host cells": [1, 2, 3],
                 "ETP9 is a nucleus-encoded effector essential for endosymbiont division": [1, 2, 3, 4],
                 "Kinetoplastibacteria are in the gray zone between endosymbiont and organelle": [1, 2],
                 "Microbial strains and growth conditions": [1],
                 "Generation of specific gene knockdowns": [1], "Divisome gene analysis": [1]}}
    passages = []
    for source, wanted in selections.items():
        path = next(p for p in paths if p.name.startswith(source + " "))
        root = ET.fromstring(captures[path][0])
        for title, indexes in wanted.items():
            sections = [s for s in root.iter("sec") if s.findtext("title") == title]
            assert len(sections) == 1, title
            for index in indexes:
                paragraph = sections[0].findall("p")[index - 1]
                # Keep nested captions/table text: this is a raw XML paragraph locator,
                # not a claim that every descendant is narrative prose.
                text = "".join(paragraph.itertext())
                passages.append({"fuente": source, "apartado": title,
                                 "parrafo_directo_1based": index, "texto": text,
                                 "sha256_texto_utf8": sha(text.encode())})
        if source == "S237":
            tables = [t for t in root.iter("table-wrap") if t.findtext("label") == "Table 1"]
            assert len(tables) == 1
            text = " ".join(tables[0].itertext())
            passages.append({"fuente": source, "apartado": "Table 1 Comparative Genome Statistics",
                             "texto": text, "sha256_texto_utf8": sha(text.encode())})
    for p, (raw, identity) in captures.items():
        check(str(p.relative_to(ROOT)) + ": bytes e identidad finales", p.read_bytes() == raw and p.stat() == identity)
    for p, (_, identity) in captures.items():
        check(str(p.relative_to(ROOT)) + ": barrido final de identidad", p.stat() == identity)
    result = {"tipo": "CAPTURA_INDEPENDIENTE_NO_ADJUDICA_CIENCIA", "revisor": "/root",
              "fecha_captura_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
              "snapshot": {str(p.relative_to(ROOT)): sha(raw) for p, (raw, _) in captures.items()},
              "filas_propuestas": records, "pasajes_primarios": passages,
              "comprobaciones_mecanicas": checks, "fallos": sum(not x["resultado"] for x in checks),
              "limite": "La fixture captura identidades y transcripciones. No confunde coincidencia/hash con soporte científico ni firma consumidores o censo global."}
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

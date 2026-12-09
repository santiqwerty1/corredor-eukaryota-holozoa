"""Cotejo local de propuesta de acceso; no red, corpus escrito ni ciencia."""
import csv
import hashlib
import io
import json
import subprocess
import sys
import xml.etree.ElementTree as E
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
P = "docs/auditorias/PROPUESTA_AUTOR_ACCESO_S517_S563_2026-09-27.json"
V4 = "docs/auditorias/PROPUESTA_REPARACION_C1664_C1642_C1121_V4_2026-09-27.json"
V2 = "docs/auditorias/PROPUESTA_AUTOR_6_CELDAS_S240_S352_V2_2026-09-27.json"
I = "docs/auditorias/integracion_fuentes_s10_s352_s517_s563_2026-09-27.json"
A = "data/apendices/A_fuentes.csv"
X = "exports/acceso_fuentes.csv"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def rh(row):
    return sha((json.dumps(row, sort_keys=True, ensure_ascii=False,
                           separators=(",", ":")) + "\n").encode())


def main():
    start = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    raw = {p: (ROOT / p).read_bytes() for p in (P, V4, V2, I, A, X)}
    proposal = json.loads(raw[P])
    changes = {r["despues"]["clave"]: r for r in proposal["cambios"]}
    checks = []

    def ck(name, value):
        checks.append({"id": name, "pass": bool(value)})

    ck("propuesta_fija", sha(raw[P]) == "1e0e49844322d23d3fa7ad1749177fdf5d8a08d990c6c62012ceeaa16893fd4d")
    ck("solo_dos_fuentes", set(changes) == {"S517", "S563"} and len(proposal["cambios"]) == 2)
    live = list(csv.DictReader(io.StringIO(raw[X].decode("utf-8-sig"))))
    sources = list(csv.DictReader(io.StringIO(raw[A].decode("utf-8-sig"))))
    ck("527_fuentes_acceso_unicas", len(live) == len({r["clave"] for r in live}) == 527)
    old = {r["clave"]: r for r in live}
    a517 = next(r for r in sources if r["clave"] == "S517")
    a563 = next(r["fila"] for r in json.loads(raw[V2])["A_altas"] if r["fila"]["clave"] == "S563")
    ck("antes517_integro", changes["S517"]["antes"] == old["S517"])
    ck("alta563_no_preexistente", changes["S563"]["antes"] is None and "S563" not in old)
    ck("526_otras_no_son_delta", len(set(old) - set(changes)) == 526)
    metadata = {}
    artifacts = {}
    for key, change in changes.items():
        row = change["despues"]
        path = "fuentes/" + row["fichero"]
        artifact = (ROOT / path).read_bytes()
        artifacts[path] = {"sha256": sha(artifact), "bytes": len(artifact)}
        raw[path] = artifact
        ck(key + "_hash_archivo", sha(artifact) == row["sha256"])
        ck(key + "_fecha_actual_documental", row["obtenido_el"] == "2026-09-27")
        ck(key + "_impactos_solo_placeholders", row["afirmaciones_que_la_citan"] is None and row["de_las_cuales_fuente_unica"] is None)
        ai = next(r for r in json.loads(raw[I])["archivos"] if r["key"] == key)
        ck(key + "_integracion_mismos_bytes", ai["to"] == path and ai["sha"] == sha(artifact) and ai["bytes"] == len(artifact))
        if key == "S517":
            text = subprocess.check_output(["pdftotext", "-f", "1", "-l", "1", "-layout", str(ROOT / path), "-"], text=True)
            info = subprocess.check_output(["pdfinfo", str(ROOT / path)], text=True)
            normalized = " ".join(text.split())
            ck("517_titulo_pdf", "Independent origins of parasitism" in normalized and "in Animalia" in normalized)
            ck("517_autores_pdf", "Sara B. Weinstein" in normalized and "Armand M. Kuris" in normalized)
            ck("517_doi_y_anyo_pdf", "10.1098/rsbl.2016.0324" in normalized and "Biol. Lett. 12: 20160324" in normalized and "2016 Independent origins" in normalized)
            ck("517_cinco_paginas", any(line.split() == ["Pages:", "5"] for line in info.splitlines()))
            ck("517_marca_antigua_distinta", "on August 30, 2016" in normalized and "2016" in row["detalle"] and row["obtenido_el"] == "2026-09-27")
            ck("517_coincide_A", all(a517[k] == row[k] for k in ("clave", "año", "título")) and a517["DOI en forma https://doi.org/10.xxxx/... o URL resoluble si no hay DOI"] == "https://doi.org/" + row["doi"])
            prior = next(r for r in json.loads(raw[V4])["artefactos"] if r["clave"] == "S517")
            ck("517_procedencia_anterior", prior["url"] == row["url_pdf"] and prior["sha256"] == row["sha256"] and json.loads(raw[V4])["fecha_utc"].startswith("2026-09-27"))
            ck("517_no_afirma_editor_desbloqueado", row["acceso"] == "copia de autores" and "no nueva comprobación editorial" in row["identidad"] and change["antes"]["detalle"] == "HTTP 403; 2 alternativas sin éxito")
            metadata[key] = {"localizador": "PDF p.1, título/byline/cita/marca de descarga y pie; inspección visual de agente complementaria", "sha256_texto_extraido_p1": sha(text.encode()), "paginas": 5, "autores": ["Sara B. Weinstein", "Armand M. Kuris"], "doi": row["doi"], "anyo": "2016", "marca_descarga_historica": "2016-08-30", "limite": "No consulta nueva al editor ni comprobación universal de correcciones; fecha local no se obtiene de PDF metadata."}
        else:
            root = E.fromstring(artifact)
            front = root.find("front/article-meta")
            title = "".join(front.find("title-group/article-title").itertext())
            doi = front.find("article-id[@pub-id-type='doi']").text
            date = front.find("pub-date")
            authors = [" ".join((n.findtext("surname") + ", " + n.findtext("given-names")).split()) for n in front.findall("contrib-group/contrib/name")]
            license_text = " ".join("".join(front.find("permissions/license").itertext()).split())
            ck("563_titulo_doi", title == row["título"] and doi == row["doi"])
            ck("563_fecha_publicacion", [date.findtext(k) for k in ("day", "month", "year")] == ["25", "1", "2016"] and row["año"] == "2016")
            ck("563_autores14", len(authors) == 14 and front.find("contrib-group/contrib/name/surname").text == "Jackson" and authors[-1].startswith("Berriman"))
            ck("563_pmci_y_cuerpo", front.find("article-id[@pub-id-type='pmcid']").text == "PMC4728078" and root.find("body") is not None and root.find(".//ref-list") is not None)
            ck("563_licencia_nominal", "CC BY" in license_text and "creativecommons.org/licenses/by/4.0/" in license_text)
            ck("563_coincide_A_prospectiva", all(a563[k] == row[k] for k in ("clave", "año", "título")) and a563["DOI en forma https://doi.org/10.xxxx/... o URL resoluble si no hay DOI"] == "https://doi.org/" + row["doi"])
            ck("563_url_archivo_xml_no_pdf", row["url_pdf"] == "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4728078/fullTextXML" and path.endswith(".xml") and "JATS" in row["detalle"])
            ck("563_antecedente_fecha", json.loads(raw[V2])["fecha_fijacion_autor_utc"].startswith("2026-09-27") and row["sha256"] in raw[V2].decode())
            metadata[key] = {"localizador": "JATS front/article-meta: title-group, contrib-group, article-id, pub-date, permissions/license; body/ref-list presentes (no hay elemento back separado)", "sha256_article_meta_ET_unicode": sha(E.tostring(front, encoding="unicode").encode()), "autores": authors, "doi": doi, "fecha_publicacion": "2016-01-25", "licencia": license_text, "limite": "Metadatos de estado locales no demuestran ausencia universal de correcciones; no se reconsulta Europe PMC."}
    ck("entradas_releidas_estables", all((ROOT / p).read_bytes() == b for p, b in raw.items()))
    out = {"version": 1, "revisor": "/root/verificacion_fuentes_nuevas", "inicio_utc": start, "fin_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "propuesta_sha256": sha(raw[P]), "fixture_sha256": sha(Path(__file__).read_bytes()), "entradas_sha256": {p: sha(b) for p,b in raw.items()}, "artefactos": artifacts, "filas_despues_sha256_con_LF": {k: rh(r["despues"]) for k,r in changes.items()}, "A517_sha256_con_LF": rh(a517), "A563_prospectiva_sha256_con_LF": rh(a563), "identidades_locales": metadata, "comprobaciones": checks, "fallos": [c for c in checks if not c["pass"]], "ciencia_adjudicada": False, "integracion_ejecutada": False, "impactos_computados": False}
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return bool(out["fallos"])


if __name__ == "__main__":
    sys.exit(main())

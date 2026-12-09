#!/usr/bin/env python3
"""Emite delta autoral V2 y evidencia por stdout; no escribe ni firma canon."""
import copy
import csv
import hashlib
import io
import json
import re
import sys
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
import build_atomic_cell_claims as builder
import audit_semantics
import audit_full

UTC = sys.argv[1]
assert re.fullmatch(r"2026-09-27T\d\d:\d\d:\d\dZ", UTC)
DIR = "docs/auditorias/"
V1 = DIR + "PROPUESTA_AUTOR_PARTICION_C1581_B_2026-09-27.json"
E1 = DIR + "EVIDENCIA_AUTOR_PARTICION_C1581_B_2026-09-27.json"
EV = DIR + "EVIDENCIA_AUTOR_PARTICION_C1581_B_V2_2026-09-27.json"
OUT = DIR + "PROPUESTA_AUTOR_PARTICION_C1581_B_V2_2026-09-27.json"
REVIEW = DIR + "REVISION_INDEPENDIENTE_PARTICION_C1581_B_2026-09-27.md"
CSV_REVIEW = DIR + "dictamenes_independientes_particion_c1581_b_2026-09-27.csv"
TABLE = "data/tablas/12/table-54-12-10-1-repertorio-funcional-localizado.csv"
TARGETS = "data/auditoria/celdas_no_conformes_trazabilidad_v1.csv"
CORRECTIONS = "data/auditoria/correcciones_celdas_semanticas_v1.csv"
MAPPING = "data/auditoria/mapeo_celdas_afirmaciones.csv"
captured = {}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def rh(obj):
    return sha((json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode())


def th(text):
    return sha((text + "\n").encode())


def payload(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode()


def read(path):
    raw = (ROOT / path).read_bytes()
    if path in captured:
        assert captured[path] == raw, ("entrada cambió", path)
    captured[path] = raw
    return raw


def rows(path):
    return list(csv.DictReader(io.StringIO(read(path).decode("utf-8"))))


def delta(path, before, after, scope):
    return {"ruta": path, "antes_v1": before, "sha256_antes_v1": rh(before),
            "despues_v2": after, "sha256_despues_v2": rh(after), "alcance": scope,
            "revision_independiente": None}


assert sha(read(V1)) == "ba7c1615d7ca124c7c55f9893b79c1fb40de713df697d1a79e89edf434502c9f"
assert sha(read(E1)) == "26c9d2188b52418978d6d2a00bb140229f0de1b243bb4ac51a1ceeefc19210a0"
assert sha(read(REVIEW)) == "8e7e67c8ea466d7228ed8f1974da3d6bd82be60431236ace9d43369515e35bc1"
assert sha(read(CSV_REVIEW)) == "b057bbc72cdf3985528bdd26805c33bdc1c5dfe12c5fcf2cbf1e845890396ca1"
builder_sha = sha(read("scripts/build_atomic_cell_claims.py"))
assert builder_sha == "f0aca797c4fa2ae0f9deaa374ac55b3e45cb8326f9fa478e23a68132f1c71ba3"
read("scripts/audit_semantics.py")
read("scripts/audit_full.py")
v1, ev1 = json.loads(read(V1)), json.loads(read(E1))
base = json.loads(read(v1["base_inmutable"]["ruta"]))
adenda = json.loads(read(v1["adenda_inmutable"]["ruta"]))
for record in (v1["base_inmutable"], v1["adenda_inmutable"]):
    assert sha(read(record["ruta"])) == record["sha256"]
claim_paths = tuple(sorted((ROOT / "data/afirmaciones").glob("*.csv")))
live = {}
for path in claim_paths:
    for row in rows(path.relative_to(ROOT).as_posix()):
        assert row["#"] not in live
        live[row["#"]] = row
catalog = copy.deepcopy(live)
for changes, key in ((base["C_correcciones"], "despues"), (base["C_altas"], "fila"),
                     (adenda["C_reemplazos"], "despues"), (v1["C_reemplazos"], "despues"),
                     (v1["C_altas"], "fila")):
    for change in changes:
        catalog[change[key]["#"]] = copy.deepcopy(change[key])
catalog_before = copy.deepcopy(catalog)

target = next(r for r in rows(TARGETS) if r["claim_id"] == "C-2473")
assert (target["csv_path"], target["fila"], target["columna"]) == (TABLE, "7", "límite")
assert target["contenido"] == "no se extiende la ausencia a otros linajes"
assert target["contenido_sha256"] == "5d953365bec796acd75c9a9a7109b131e25566c776006e1c8e869bba6e1533bc"
assert th(target["contenido"]) == target["contenido_sha256"]
table_before = copy.deepcopy(v1["tabla54_fila7"]["despues"])
table_after = copy.deepcopy(table_before)
new_value = ("las posiciones textuales se acotan a los dos genomas analizados; "
             "no se extrapolan a otros linajes [C-2843; C-2844; C-2903; C-2904]")
table_after["límite"] = new_value
correction = {
    "csv_path": TABLE, "fila": "7", "columna": "límite", "claim_id": "C-2473",
    "contenido_previo_sha256": target["contenido_sha256"], "contenido_previo": target["contenido"],
    "contenido_corregido_sha256": th(new_value), "contenido_corregido": new_value,
    "autor_correccion": "/root/inspeccion_relojes",
    "evidencia_correccion": EV + "; delta autoral V2 tras PART-C2473-01; pendiente de revisión independiente",
}
existing_corrections = rows(CORRECTIONS)
assert not any(r["claim_id"] == "C-2473" for r in existing_corrections)
all_targets = [r for path in builder.TARGET_FILES for r in rows(path.relative_to(ROOT).as_posix())]
raw_corrections = builder._csv_bytes(builder.CORRECTION_HEADER, existing_corrections + [correction])
effective = builder._apply_corrections(all_targets, raw_corrections)
amended = next(r for r in effective if r["claim_id"] == "C-2473")
generated = builder._generated_claim(amended, table_after, catalog)
assert generated == builder._generated_claim(amended, table_after, catalog)
assert generated["Atribución"] == "sintesis(C-2843, C-2844, C-2903, C-2904)"
assert builder.GENERATED_MARKER in generated["Motivo"]
assert "C-1581" not in generated["Atribución"]
catalog["C-2473"] = generated

old2852 = copy.deepcopy(catalog["C-2852"])
new2852 = copy.deepcopy(old2852)
new2852["Fuente"] = "n/a"
new2852["Motivo"] += (" Contraste documental acotado de C-2847, C-2848 y C-2849, con sus huellas "
                       "fijadas en el expediente; la referencia a S352 describe la procedencia de "
                       "esas filas, no una atribución bibliográfica de esta glosa.")
catalog["C-2852"] = new2852
old2850 = copy.deepcopy(catalog["C-2850"])
new2850 = copy.deepcopy(old2850)
new2850["Objeto"] = "representación de Patched como componente presente en Monosiga brevicollis en Fig. 4"
catalog["C-2850"] = new2850
assert new2850["Afirmación"] == old2850["Afirmación"]
assert new2850["Atribución"] == "sintesis(C-2843, C-2845)"
assert new2850["Motivo"] == old2850["Motivo"]
glosa_before, glosa_after = [], []
audit_semantics.audit_glosa_source_contract(glosa_before, [old2852])
audit_semantics.audit_glosa_source_contract(glosa_after, list(catalog.values()))
assert len(glosa_before) == 1 and not glosa_after

c_deltas = [delta("data/afirmaciones/15.csv", catalog_before["C-2473"], generated,
                  "Fila exacta del constructor vivo con marker; corrección ligada al target histórico intacto."),
            delta("data/afirmaciones/15.csv", old2852, new2852,
                  "Fuente n/a y contexto documental trasladado a Motivo; proposición sin cambio."),
            delta("data/afirmaciones/15.csv", old2850, new2850,
                  "Sólo Objeto: describir la contraevidencia; Sujeto conserva único destino C2843 y C2845 sigue en Afirmación/Atribución.")]
map_before = next(x["despues"] for x in v1["mapeos_propuestos_no_operativos"] if x["despues"]["columna"] == "límite")
map_after = copy.deepcopy(map_before)
map_after.update({"contenido": new_value, "contenido_sha256": th(new_value)})
assert map_after["estado_revision"] == "PENDIENTE_REVISION_INDEPENDIENTE"
prose_before = v1["prosa_reemplazo"]["despues_objeto_propuesto"]
prose_after = copy.deepcopy(prose_before)
old_fragment = old2852["Afirmación"] + " [C-2852; " + old2852["Fuente"] + "; glosa]"
new_fragment = new2852["Afirmación"] + " [C-2852; n/a; glosa documental de C-2847, C-2848 y C-2849]"
assert prose_before["despues"].count(old_fragment) == 1
prose_after["despues"] = prose_before["despues"].replace(old_fragment, new_fragment)
prose_after["sha256_despues"] = th(prose_after["despues"])

changed_ids = sorted(k for k in catalog if catalog[k] != catalog_before[k])
assert changed_ids == ["C-2473", "C-2850", "C-2852"]
assert rh(live["C-2472"]) == v1["preservaciones"]["C2472"]
assert rh(catalog_before["C-2850"]) == v1["preservaciones"]["C2850"]
findings = []
ordered = sorted(catalog.values(), key=lambda r: int(r["#"][2:]))
with patch.object(audit_full, "load_claims", return_value=(ordered, catalog)):
    audit_full.audit_claims(None, findings)
af120 = [f.__dict__ for f in findings if f.code == "AF120" and f.key == "C-2850"]
assert not af120
preserved_dispositions = []
for obj in v1["disposiciones_nuevas_sin_firma"]:
    record = obj["registro"]
    assert all(rh(catalog[c]) == h for c, h in record["afirmaciones_soporte"].items())
    independent_path = DIR + "revision_independiente_disposicion_" + record["claim_id"].lower().replace("-", "") + "_particion_c1581_b_2026-09-27.json"
    independent_raw = read(independent_path)
    independent = json.loads(independent_raw)
    assert independent["disposicion_sha256"] == obj["sha256_sin_revision"]
    preserved_dispositions.append({"claim_id": record["claim_id"], "sha256_sin_revision": obj["sha256_sin_revision"],
        "sha256_registro": rh(record), "soportes_inalterados": record["afirmaciones_soporte"],
        "revision_existente_inalterada": {"ruta": independent_path, "sha256": sha(independent_raw)},
        "alcance": "Referencia a objeto exacto ajeno preservado; no nueva firma ni revisión del autor."})
primary_identity = []
for passage in ev1["pasajes_primarios_releidos"]:
    path = Path(passage["ruta_lectura"])
    assert sha(path.read_bytes()) == passage["sha256_artefacto"]
    primary_identity.append({"ruta": str(path), "sha256": passage["sha256_artefacto"],
                             "localizador": passage["localizador"], "sha256_pasaje": passage["sha256_pasaje_utf8_sin_LF"],
                             "lectura_primaria_registrada_en": E1, "nueva_lectura_cientifica": False})

evidence = {
    "tipo": "EVIDENCIA_AUTORAL_DELTA_NO_APROBATORIO", "fecha_utc": UTC, "autor": "/root/inspeccion_relojes",
    "v1_inmutable": {"ruta": V1, "sha256": sha(read(V1))},
    "dictamen_previo_preservado": [{"ruta": p, "sha256": sha(read(p))} for p in (REVIEW, CSV_REVIEW)],
    "constructor": {"ruta": "scripts/build_atomic_cell_claims.py", "sha256": builder_sha},
    "C2473_original_viva": live["C-2473"], "sha256_C2473_original_viva": rh(live["C-2473"]),
    "target_original": {"ruta": TARGETS, "fila": target, "sha256_fila": rh(target)},
    "correccion_prospectiva": {"ruta": CORRECTIONS, "fila": correction, "sha256_fila": rh(correction)},
    "target_efectivo_en_memoria": amended,
    "C2473_salida_exacta": generated, "sha256_C2473_salida_exacta": rh(generated),
    "C2473_campos_que_cambian_desde_v1": [k for k in generated if generated[k] != catalog_before["C-2473"][k]],
    "C_deltas": c_deltas,
    "glosa_errores_v1": glosa_before, "glosa_errores_overlay_v2": glosa_after,
    "AF120_C2850_overlay_v2": af120,
    "C_cambiadas_en_overlay": changed_ids,
    "soporte_primario_inalterado": primary_identity,
    "cuatro_sustitutas_inalteradas": {k: rh(catalog[k]) for k in ("C-2843", "C-2844", "C-2903", "C-2904")},
    "dominios_documentales_inalterados": {k: rh(catalog[k]) for k in ("C-2847", "C-2848", "C-2849")},
    "disposiciones_y_revisiones_inalteradas": preserved_dispositions,
    "entradas_capturadas_sha256": {k: sha(v) for k, v in sorted(captured.items())},
    "limites": ["Pruebas autorales y correspondencia de bytes; ninguna aprobación científica propia.",
                 "La revisión de V1 permanece NO_CONFORME; sólo otra revisión puede adjudicar V2.",
                 "AF120 se prueba sobre el Objeto propuesto de C2850 sin modificar la puerta; grafo y consumidores de retiradas requieren revisión técnica separada.",
                 "Matriz, censo y revisión global no adjudicados; mapeo sigue no operativo."]}
evidence_sha = sha(payload(evidence))
proposal = {
    "tipo": "PROPUESTA_AUTORAL_PARTICION_C1581_Y_REPARACION_B_DELTA", "version": 2,
    "autor": "/root/inspeccion_relojes", "fecha_utc": UTC,
    "estado": "PENDIENTE_REVISION_INDEPENDIENTE_NO_INTEGRADA",
    "v1_inmutable": {"ruta": V1, "sha256": sha(read(V1))},
    "evidencia_autor": {"ruta": EV, "sha256": evidence_sha},
    "orden_overlay": [v1["base_inmutable"]["ruta"], v1["adenda_inmutable"]["ruta"], V1, OUT],
    "instrucciones": ["V2 es delta sobre V1, no reemplazo de ciencia conforme ni autorización para integrar V1 íntegra.",
                      "Aplicar estos objetos sólo después de su nueva revisión independiente, conservando todas las versiones anteriores.",
                      "Materializar corrección C2473 ligada al target intacto; no editar el target histórico ni GENERATED_MARKER.",
                      "No hay altas nuevas ni cambios B/F/las cuatro sustitutas/C2839/historia/sucesión/R0267/G.",
                      "C2850 cambia sólo Objeto; conserva contraevidencia C2845 en Afirmación y Atribución, sin relajar AF120.",
                      "La fecha de sucesión sigue pendiente de UTC real de integración; no usar esta fecha de propuesta.",
                      "El mapeo pendiente no es operativo; requiere adjudicación independiente, no tolerancia nueva del validador."],
    "C_reemplazos_desde_v1": c_deltas,
    "correccion_celda_alta_prospectiva": {"ruta": CORRECTIONS, "sha256_archivo_previo": sha(read(CORRECTIONS)),
                                       "fila": correction, "sha256_fila": rh(correction), "revision_independiente": None},
    "tabla54_fila7_delta": delta(TABLE, table_before, table_after, "Sólo límite: C científicas propias explícitas."),
    "mapeo_limite_no_operativo": delta(MAPPING, map_before, map_after, "Nueva celda/huella y C2473 exacta; no heredar revisión anterior."),
    "prosa_delta": delta(prose_before["ruta"], prose_before, prose_after, "Sólo anotación documental de C2852; resto byte a byte."),
    "disposiciones_exactas_preservadas": preserved_dispositions,
    "objetos_v1_no_modificados": {k: rh(v) for k, v in v1.items() if k in (
        "historial_propuesto", "sucesion_prospectiva", "C_altas", "B_reparaciones", "B_altas",
        "B_C1581_preservadas", "B_otras_cuatro_anclas_con_nueva_huella_C", "R0267", "G_fuente", "integracion_material_g")},
    "C_v1_no_modificadas": {x["despues"]["#"]: x["sha256_despues"] for x in v1["C_reemplazos"]
                           if x["despues"]["#"] not in changed_ids},
    "mapeo_criterio_preservado": rh(next(x["despues"] for x in v1["mapeos_propuestos_no_operativos"]
                                       if x["despues"]["columna"] == "criterio de presencia/ausencia")),
    "consumidores_de_C2850_sin_cambio_de_bytes": {
        "C2851": rh(catalog["C-2851"]), "criterio_tabla54": th(table_after["criterio de presencia/ausencia"]),
        "R0267": rh(v1["R0267"]["despues"]), "G_fuente": rh(v1["G_fuente"]["despues"]),
        "alcance": "La proposición, Afirmación, Motivo y dependencias de C2850 no cambian; Objeto sí. Identificar nueva huella en reinspección sin trasladar firma del objeto previo."},
    "dictamen_autoral": "REPARACION_PROPUESTA_NO_APROBATORIA; requiere reinspección exacta y resolución independiente de condiciones operativas"}
assert tuple(sorted((ROOT / "data/afirmaciones").glob("*.csv"))) == claim_paths
for path, raw in captured.items():
    assert (ROOT / path).read_bytes() == raw, ("entrada caducada", path)
print(json.dumps({"evidencia": evidence, "propuesta": proposal,
                  "sha256_evidencia": evidence_sha, "sha256_propuesta": sha(payload(proposal))}, ensure_ascii=False))

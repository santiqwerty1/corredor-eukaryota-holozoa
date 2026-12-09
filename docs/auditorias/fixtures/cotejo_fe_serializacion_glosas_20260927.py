"""Cotejo aditivo de la fe: no modifica firma, canon ni dictámenes científicos."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
AUD = "docs/auditorias/"
FIXED = {
    AUD + "FE_ERRATAS_SERIALIZACION_REVISION_TRES_GLOSAS_2026-09-27.json": "2b2cfe9debc655e470077fa39f3a3d1ce20cdea55e75df5bb4012f7e77f5bcb0",
    AUD + "revision_independiente_tres_glosas_perkinsela_2026-09-27.json": "76459421e684f2fa9a98eb18fa3ce97ee7430510d80d124399c4d93be5a30e7c",
    AUD + "PROPUESTA_AUTOR_TRES_GLOSAS_PERKINSELA_2026-09-27.json": "7315db1c3e597af0052bb7c83872825ae54af6a73df0c3bfa66cee4afbc8f28f",
    AUD + "diagnostico_huellas_glosas_composicion_1617_2026-09-27.json": "560c86d68da1e4911aaab2eb4c80f2a87957961e86a7d7d36bc0e71ab0aad015",
    AUD + "cotejo_delta_composicion_1617_NC_HUELLAS_2026-09-27.json": "6fa57e24109e368031c10677a6b5555c8a6279c1ab36be6678e7099aefa0757a",
}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def rh(obj, lf):
    return sha(json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8") + (b"\n" if lf else b""))


def main():
    start = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    captured = {p: (ROOT / p).read_bytes() for p in FIXED}
    values = {p: json.loads(raw) for p, raw in captured.items()}
    checks = []
    def ck(key, ok):
        checks.append({"id": key, "pass": bool(ok)})
    for path, expected in FIXED.items():
        ck("huella_fija:" + path, sha(captured[path]) == expected)
    fe, original, proposal, diagnosis, previous = (values[p] for p in FIXED)
    ck("firma_original_anclada", fe["original"] == {"ruta": list(FIXED)[1], "sha256": FIXED[list(FIXED)[1]]})
    ck("mismo_revisor", fe["revisor"] == original["revisor"])
    ck("fecha_real_posterior_sin_reconstruir", original["fecha_revision_utc"] < fe["fecha_errata_utc"] <= start)
    ck("contrato_estricto_con_LF_sin_fallback", "Validar estrictamente CON LF" in fe["contrato_consumidor"] and "no autorizan fallback" in fe["contrato_consumidor"])
    ck("poblacion_exacta_tres_ID", len(fe["objetos"]) == 3 and {o["claim_id"] for o in fe["objetos"]} == {"C-2705", "C-2706", "C-2707"})
    recalculated = []
    for obj in fe["objetos"]:
        key = obj["claim_id"]
        r = next(o for o in original["objetos"] if o["claim_id"] == key)
        p = next(o for o in proposal["C_deltas"] if o["claim_id"] == key)
        d = next(o for o in diagnosis["objetos"] if o["claim_id"] == key)
        ck(key + ":fila_propuesta_y_firma_identicas", p["despues_propuesto"] == r["fila_adjudicada"])
        ck(key + ":hash_antes_propuesta_con_LF", rh(p["antes"], True) == p["sha256_antes"])
        out = {"claim_id": key}
        for name, object_key, historic in (("fila", "fila_adjudicada", "sha256_fila_sin_lf"), ("target", "target_historico", "sha256_target_sin_lf")):
            with_lf, without_lf = rh(r[object_key], True), rh(r[object_key], False)
            ck(key + ":" + name + ":dos_algoritmos_exactos", obj[name + "_sha256_con_lf"] == with_lf and obj[name + "_sha256_sin_lf"] == without_lf and with_lf != without_lf)
            ck(key + ":" + name + ":error_historico_desambiguado", r[historic] == with_lf == d[name + "_con_lf"] and without_lf == d[name + "_sin_lf"])
            out[name + "_con_lf"] = with_lf
            out[name + "_sin_lf"] = without_lf
        ck(key + ":hash_despues_propuesta_CON_LF", p["sha256_despues"] == out["fila_con_lf"])
        recalculated.append(out)
    ck("NC_anterior_preservada", previous["dictamen"] == "NO_CONFORME" and len(previous["fallos"]) == 3)
    for path, raw in captured.items():
        ck("relectura_igual:" + path, (ROOT / path).read_bytes() == raw)
    failures = [c for c in checks if not c["pass"]]
    result = {"version": 1, "revisor": "/root/verificacion_fuentes_nuevas", "inicio_utc": start, "fin_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "dictamen": "CONFORME_NOMENCLATURA_HASHES_CON_LF" if not failures else "NO_CONFORME", "independencia": "SIN_AUTORIA_DE_LA_FIRMA_ORIGINAL_NI_SU_FE_DE_ERRATAS", "entradas_sha256": FIXED, "fixture_sha256": sha(Path(__file__).read_bytes()), "objetos": recalculated, "comprobaciones": checks, "fallos": failures, "limites": ["Cierra sólo la nomenclatura de seis hashes, no reemite la ciencia ni los dictámenes nominales originales.", "El borrador 36ee9e anunciado por coordinación no fue leído ni usado; se conserva este antecedente de comunicación, no se inventa un archivo no capturado.", "Se exige JSON compacto Unicode ordenado con LF. La convención sin LF es contraste diagnóstico, nunca fallback.", "La aprobación de G corresponde al cotejo separado de raíz; este agente es autor de la adenda G y no la autoaprueba.", "No prueba materialización canónica, punto fijo ni make verify."]}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return bool(failures)


if __name__ == "__main__":
    raise SystemExit(main())

"""Adenda AUTORAL mecánica de G01; sólo lee y devuelve JSON en stdout."""
import csv
import hashlib
import io
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
from scripts import build_material_g_trace as builder


def sha(raw):return hashlib.sha256(raw).hexdigest()
def rh(row):return sha((json.dumps(row,sort_keys=True,ensure_ascii=False,separators=(",",":"))+"\n").encode())
def rows(raw):return list(csv.DictReader(io.StringIO(raw.decode(),newline="")))


def main(private_root):
    if not private_root.resolve().is_relative_to(Path("/tmp")):raise RuntimeError("Sólo copia privada /tmp")
    start=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    evidence_path="docs/auditorias/evidencia_revision_independiente_plan_final_2026-09-27.json"
    evidence_raw=(ROOT/evidence_path).read_bytes()
    if sha(evidence_raw)!="2d703b7278d8d90637d8e6079f58477de2ae1b0b57c688656d96afb58b1198e0":raise RuntimeError("Evidencia previa cambió")
    evidence=json.loads(evidence_raw)
    checks=[]
    def ck(label,value):
        checks.append({"id":label,"pass":bool(value)})
        if not value:raise RuntimeError(label)
    script="scripts/build_material_g_trace.py"
    ck("constructor_identico_al_rechazo",sha((ROOT/script).read_bytes())==evidence["entradas_sha256"][script])
    expected={r["ruta"]:r["sha256_despues"] for r in evidence["archivos"]}
    expected.update({p:h for p,h in evidence["entradas_sha256"].items() if p not in expected})
    # Fija todos los insumos que consume el constructor, no sólo la fila G.
    inputs=sorted({builder.SOURCE.as_posix(),builder.OUTPUT.as_posix()}|{p.relative_to(private_root).as_posix() for pattern in ("data/afirmaciones/*.csv","data/tablas/**/*.csv","docs/secciones/*.md") for p in private_root.glob(pattern)})
    snapshot={p:(private_root/p).read_bytes() for p in inputs}
    for p,raw in snapshot.items():ck("entrada_copia_exacta:"+p,sha(raw)==expected[p])
    old=snapshot[builder.OUTPUT.as_posix()]
    rebuilt=builder.build(private_root)
    oldrows,newrows=rows(old),rows(rebuilt)
    ck("misma_poblacion_G",len(oldrows)==len(newrows))
    differences=[(i,a,b) for i,(a,b) in enumerate(zip(oldrows,newrows),2) if a!=b]
    ck("una_fila_diferente",len(differences)==1)
    number,before,after=differences[0]
    ck("identidad_exacta_fila8",number==8 and before["material"]==after["material"]=="repertorio preanimal")
    ck("solo_destinos",{k for k in before if before[k]!=after[k]}=={"destinos_narrativos"})
    added="docs/secciones/001-00-0-convenciones-probatorias-y-taxonomicas.md"
    ck("adicion_exacta_seccion0",after["destinos_narrativos"].split("; ")==sorted(before["destinos_narrativos"].split("; ")+[added]))
    for p,raw in snapshot.items():ck("entrada_final_identica:"+p,(private_root/p).read_bytes()==raw)
    ck("reproduccion_hash_rechazo",sha(rebuilt)==evidence["validadores_en_copia_privada"]["G"]["sha256_generado"])
    operation={"ruta":builder.OUTPUT.as_posix(),"antes":before,"despues":after,"tipo":"fila","origen":"Adenda autoral mecánica NC-PLAN-G01; añadir después del plan1613, pendiente de revisión independiente","sha256_antes":rh(before),"sha256_despues":rh(after)}
    result={"version":1,"tipo":"ADENDA_AUTORAL_MECANICA_NC_PLAN_G01","autor":"/root/verificacion_fuentes_nuevas","inicio_utc":start,"fin_utc":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),"estado":"PENDIENTE_COTEJO_INDEPENDIENTE_NO_INTEGRADA","revision_independiente":None,"canon_escrito":False,"ciencia_adjudicada":False,"base_operaciones_sha256":evidence["operaciones_sha256"],"base_operaciones":1613,"operaciones":[operation],"operaciones_con_adenda":1614,"archivos_con_adenda":49,"antecedente_nc":{"ruta":evidence_path,"sha256":sha(evidence_raw)},"constructor":{"ruta":script,"sha256":sha((ROOT/script).read_bytes())},"fixture_sha256":sha(Path(__file__).read_bytes()),"copia_privada":str(private_root),"hash_archivo_G_antes_prospectivo":sha(old),"hash_archivo_G_despues_reconstruido":sha(rebuilt),"entrada_que_agrega_destino":added,"huellas_entradas_copia":{p:sha(raw) for p,raw in snapshot.items()},"comprobaciones_autorales":checks,"limites":["antes es fila prospectiva del plan1613, NO fila canónica viva anterior; aplicar únicamente tras sus operaciones, en el mismo lote coordinado.","No modifica el plan fijo ni el rechazo previo, no cambia ningún otro campo de G ni adjudica ciencia.","La reparación C2705/C2706/C2707, el código del remediador y el punto fijo global siguen fuera de este delta.","Esta adenda requiere cotejo ajeno; sus pruebas autorales no la autoaprueban."]}
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__=="__main__":main(Path(sys.argv[1]))

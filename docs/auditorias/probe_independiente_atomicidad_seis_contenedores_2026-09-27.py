"""Fija proyecciones exactas, no adjudica por algoritmo ni modifica canon.

La decisión de atomicidad se documenta nominalmente fuera del probe.
"""
import csv
import hashlib
import io
import json
import sys
import types
from datetime import datetime, timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
from residual_semantic_dispositions import row_hash, proposal_hash
def rows(path):return list(csv.DictReader(io.StringIO(path.read_text())))
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def load(name):return json.loads((ROOT/'docs/auditorias'/name).read_text())

def main():
    names=['PROPUESTA_AUTOR_6_CELDAS_S240_S352_V2_2026-09-27.json',
        'PROPUESTA_AUTOR_ADENDA_S240_S352_V2_2026-09-27.json',
        'PROPUESTA_AUTOR_PARTICION_C1581_B_2026-09-27.json',
        'PROPUESTA_AUTOR_PARTICION_C1581_B_V2_2026-09-27.json']
    expected=['96d36be9adeed056a5c5f6da54321101b2dc25e7ae1bc28cb9258dae0b3e8bfa',
        'cf00495ba91d037d07c2f8b8ac1b950d58d0c4441b28e05e73a4336333894c58',
        'ba7c1615d7ca124c7c55f9893b79c1fb40de713df697d1a79e89edf434502c9f',
        'a63d3847456e23d107a037e97bd7f25bdb9e4b09686cf59f1cc350b1dd2a6b23']
    hashes={n:sha(ROOT/'docs/auditorias'/n) for n in names}
    assert list(hashes.values())==expected
    base,ad,v1,v2=[load(n) for n in names]
    snapshot=ROOT/'docs/auditorias/snapshot_build_atomic_cell_claims_f0aca797_2026-09-27.txt'
    assert sha(snapshot)=='f0aca797c4fa2ae0f9deaa374ac55b3e45cb8326f9fa478e23a68132f1c71ba3'
    builder=types.ModuleType('f0_atomicity_six');builder.__file__=str(snapshot)
    sys.modules[builder.__name__]=builder;exec(compile(snapshot.read_text(),str(snapshot),'exec'),builder.__dict__)
    live={r['#']:r for p in sorted((ROOT/'data/afirmaciones').glob('*.csv')) for r in rows(p)}
    catalog=dict(live)
    for e in base['C_altas']:catalog[e['fila']['#']]=e['fila']
    for e in base['C_correcciones']+ad['C_reemplazos']+v1['C_reemplazos']:catalog[e['despues']['#']]=e['despues']
    for e in v1['C_altas']:catalog[e['fila']['#']]=e['fila']
    for e in v2['C_reemplazos_desde_v1']:catalog[e['despues_v2']['#']]=e['despues_v2']
    records={r['claim_id']:r for r in base['disposiciones_registro_propuestas']}
    r=ad['disposicion_C2474_reemplazo']['despues'];records[r['claim_id']]=r
    for e in v1['disposiciones_nuevas_sin_firma']:records[e['registro']['claim_id']]=e['registro']
    targets=[r for n in ['celdas_no_conformes_trazabilidad_v1.csv','celdas_no_conformes_trazabilidad_v2.csv'] for r in rows(ROOT/'data/auditoria'/n)]
    out={'revisor':'/root/revision_residuales/candidatos_editoriales',
       'fecha_utc':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
       'tipo':'CAPTURA_NOMINAL_PROYECCIONES_NO_REVISION_AUTOMATICA','propuestas':hashes,
       'snapshot':{'ruta':str(snapshot.relative_to(ROOT)),'sha256':sha(snapshot)},'objetos':[]}
    for key in ['C-2708','C-2709','C-2468','C-2469','C-2474','C-2475']:
        r=records[key]
        assert all(row_hash(catalog[k])==h for k,h in r['afirmaciones_soporte'].items())
        target=next(t for t in targets if t['claim_id']==key)
        target=dict(target,contenido=r['contenido_nuevo'],contenido_sha256=r['sha256_nuevo'],_disposicion_semantica=True)
        table=rows(ROOT/r['csv_path'])[int(r['fila'])-2]
        table=dict(table,**{r['columna']:r['contenido_nuevo']})
        projected=builder._generated_claim(target,table,catalog)
        out['objetos'].append({'claim_id':key,'localizador_celda':{k:r[k] for k in ['csv_path','fila','columna']},
           'fila_viva_original':live[key],'sha256_fila_viva':row_hash(live[key]),
           'proyeccion_propuesta':projected,'sha256_proyeccion':row_hash(projected),
           'disposicion_sha256_sin_revision':proposal_hash(r),'soportes':r['afirmaciones_soporte'],
           'soportes_huellas_exactas':True,'componentes':r['componentes'],'bn_historica':r['bn']})
    print(json.dumps(out,ensure_ascii=False,indent=2))

if __name__=='__main__':main()

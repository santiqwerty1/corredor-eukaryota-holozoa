#!/usr/bin/env python3
"""Cotejo de deltas V2 sobre snapshots autorales; no modifica canon."""
import csv
import hashlib
import io
import json
import sys
import types
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
import audit_full
import audit_semantics
import build_content_trace as trace
from residual_semantic_dispositions import row_hash, proposal_hash

def load(name):return json.loads((ROOT/'docs/auditorias'/name).read_text())
def rows(path):return list(csv.DictReader(io.StringIO(path.read_text())))
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    base=load('PROPUESTA_AUTOR_6_CELDAS_S240_S352_V2_2026-09-27.json')
    ad=load('PROPUESTA_AUTOR_ADENDA_S240_S352_V2_2026-09-27.json')
    v1=load('PROPUESTA_AUTOR_PARTICION_C1581_B_2026-09-27.json')
    v2=load('PROPUESTA_AUTOR_PARTICION_C1581_B_V2_2026-09-27.json')
    snapshot=ROOT/'docs/auditorias/snapshot_build_atomic_cell_claims_f0aca797_2026-09-27.txt'
    assert digest(snapshot)=='f0aca797c4fa2ae0f9deaa374ac55b3e45cb8326f9fa478e23a68132f1c71ba3'
    builder=types.ModuleType('snapshot_f0_partition_review');builder.__file__=str(snapshot)
    sys.modules[builder.__name__]=builder;exec(compile(snapshot.read_text(),str(snapshot),'exec'),builder.__dict__)
    catalog={r['#']:r for f in sorted((ROOT/'data/afirmaciones').glob('*.csv')) for r in rows(f)}
    for e in base['C_altas']:catalog[e['fila']['#']]=e['fila']
    for e in base['C_correcciones']+ad['C_reemplazos']+v1['C_reemplazos']:catalog[e['despues']['#']]=e['despues']
    for e in v1['C_altas']:catalog[e['fila']['#']]=e['fila']
    deltas=[]
    for e in v2['C_reemplazos_desde_v1']:
        before,after=e['antes_v1'],e['despues_v2'];key=after['#']
        assert catalog[key]==before and row_hash(before)==e['sha256_antes_v1']
        assert row_hash(after)==e['sha256_despues_v2'];catalog[key]=after
        deltas.append({'id':key,'sha256_antes':row_hash(before),'sha256_despues':row_hash(after),
                       'campos_cambiados':[k for k in before if before[k]!=after[k]],'fila_despues':after})
    targets=[r for n in ['celdas_no_conformes_trazabilidad_v1.csv','celdas_no_conformes_trazabilidad_v2.csv']
             for r in rows(ROOT/'data/auditoria'/n)]
    correction=v2['correccion_celda_alta_prospectiva']['fila']
    originals=rows(ROOT/'data/auditoria/correcciones_celdas_semanticas_v1.csv')
    stream=io.StringIO(newline='');writer=csv.DictWriter(stream,builder.CORRECTION_HEADER,quoting=csv.QUOTE_ALL,lineterminator='\n')
    writer.writeheader();writer.writerows(originals+[correction])
    effective=builder._apply_corrections(targets,stream.getvalue().encode())
    target=next(r for r in effective if r['claim_id']=='C-2473')
    table=v2['tabla54_fila7_delta']['despues_v2'];generated=builder._generated_claim(target,table,catalog)
    assert generated==catalog['C-2473'];assert builder.GENERATED_MARKER in generated['Motivo']
    assert builder._claim_refs(generated['Atribución'])==['C-2843','C-2844','C-2903','C-2904']
    errors=[];audit_semantics.audit_glosa_source_contract(errors,[catalog['C-2852']]);assert not errors
    f=[];ordered=sorted(catalog.values(),key=lambda r:int(r['#'][2:]))
    with patch.object(audit_full,'load_claims',return_value=(ordered,catalog)):
        audit_full.audit_claims(None,f)
    nominal=[x.__dict__ for x in f if x.key in {'C-2473','C-2850','C-2852'}]
    assert not nominal,nominal
    criterion=v1['mapeos_propuestos_no_operativos'][0]['despues']
    limit=v2['mapeo_limite_no_operativo']['despues_v2']
    pending=[criterion,limit];proposed=[]
    for e in pending:
        column=e['columna'];cell=trace.TableCell(e['csv_path'],int(e['fila']),column,e['contenido'],e['contenido'],trace.claim_refs(e['contenido']))
        refs=list(cell.own_refs)
        if column=='límite':refs.append('C-2473')
        # Son filas del expediente del revisor: no se escriben al manifiesto.
        after=dict(e,afirmaciones='; '.join(dict.fromkeys(refs)),
                   base_semantica='cita_en_celda+manifiesto_explicito' if column=='límite' else 'cita_en_celda',
                   estado_revision='REVISADA',
                   nota_adjudicacion='Cotejo independiente nominal: alcance de cuatro posiciones y contraevidencia preservada; véase ADDENDUM_INDEPENDIENTE_PARTICION_C1581_B_V2_2026-09-27.md. No aprobación global.')
        if column=='límite':
            # Nota mecánica exacta de f0, conservada para idempotencia. El
            # dictamen ajeno real está fuera del CSV generado, en el expediente.
            after['nota_adjudicacion']=('Corrección de autor posterior al dictamen independiente: la C '
                'atómica reproduce solo esta celda; pendiente rerevisión ajena.')
        with patch.object(trace,'claim_catalog',return_value=(catalog,None)):
            prior=trace.cell_manifest_errors([cell],{cell.manifest_key:e})
            updated=trace.cell_manifest_errors([cell],{cell.manifest_key:after})
        assert prior and not updated,(column,prior,updated)
        proposed.append({'objeto':column,'fila_pendiente':e,'sha256_pendiente':row_hash(e),
                         'errores_pendiente':prior,'fila_adjudicada':after,'sha256_adjudicada':row_hash(after),
                         'errores_adjudicada':updated})
    preserved=[]
    for entry in v1['disposiciones_nuevas_sin_firma']:
        r=entry['registro'];check=next(x for x in v2['disposiciones_exactas_preservadas'] if x['claim_id']==r['claim_id'])
        assert proposal_hash(r)==check['sha256_sin_revision']
        assert all(row_hash(catalog[k])==v for k,v in r['afirmaciones_soporte'].items())
        preserved.append({'claim_id':r['claim_id'],'sha256_sin_revision':proposal_hash(r),'soportes_iguales':True})
    ownprior=load('EVIDENCIA_INDEPENDIENTE_PARTICION_C1581_B_2026-09-27.json')
    sources={k:{'ruta':v['ruta_leida'],'sha256':digest(Path(v['ruta_leida'])),
                'igual_cotejo_primario_anterior':digest(Path(v['ruta_leida']))==v['sha256']}
             for k,v in ownprior['fuentes'].items()}
    assert all(x['igual_cotejo_primario_anterior'] for x in sources.values())
    print(json.dumps({'revisor':'/root/revision_residuales/candidatos_editoriales',
       'fecha_utc':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
       'propuesta_sha256':digest(ROOT/'docs/auditorias/PROPUESTA_AUTOR_PARTICION_C1581_B_V2_2026-09-27.json'),
       'snapshot_constructor':{'ruta':str(snapshot),'sha256':digest(snapshot)},
       'deltas_C':deltas,'C2473_generada_exacta':generated,'correccion_sha256':row_hash(correction),
       'auditor_glosa_V2':errors,'audit_claims_nominal_V2':nominal,'mapeos':proposed,
       'disposiciones_preservadas':preserved,'fuentes':sources,
       'limite':'Overlay y función pura del snapshot; no ejecución del builder completo ni canon modificado. Adjudicación propia de mapeos en expediente separado; no se cambian propuestas autorales pendientes.'},ensure_ascii=False,indent=2))

if __name__=='__main__':main()

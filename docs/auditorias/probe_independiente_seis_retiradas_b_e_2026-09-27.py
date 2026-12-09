"""Cotejo propio del delta documental; no escribe registros canónicos."""
import csv,hashlib,io,json,re,sys
import xml.etree.ElementTree as ET
from datetime import datetime,timezone
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'scripts'))
import build_content_trace as trace
import build_atomic_cell_claims as builder
import check_claim_successions as succession
import audit_semantics
from residual_semantic_dispositions import row_hash,proposal_hash
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def shab(b):return hashlib.sha256(b).hexdigest()
def rows(p):return list(csv.DictReader(io.StringIO(p.read_text())))
def load(n):return json.loads((ROOT/'docs/auditorias'/n).read_text())
def main():
    started=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    p=load('PROPUESTA_AUTOR_RETIRADA_SEIS_CONTENEDORES_2026-09-27.json')
    b=load('ADENDA_AUTOR_DOS_ANCLAS_B_RETIRADAS_2026-09-27.json');e=load('PROPUESTA_AUTOR_H83_H84_S240_2026-09-27.json')
    prior=load('EVIDENCIA_INDEPENDIENTE_ATOMICIDAD_SEIS_CONTENEDORES_2026-09-27.json')
    old={r['claim_id']:r for r in prior['objetos']}
    base=load('PROPUESTA_AUTOR_6_CELDAS_S240_S352_V2_2026-09-27.json')
    ad=load('PROPUESTA_AUTOR_ADENDA_S240_S352_V2_2026-09-27.json')
    v1=load('PROPUESTA_AUTOR_PARTICION_C1581_B_2026-09-27.json');v2=load('PROPUESTA_AUTOR_PARTICION_C1581_B_V2_2026-09-27.json')
    tracked=[*sorted((ROOT/'data/afirmaciones').glob('*.csv')),ROOT/'data/auditoria/sucesiones_afirmaciones.csv',ROOT/'data/auditoria/mapeo_celdas_afirmaciones.csv',ROOT/'data/apendices/B_entidades.csv',ROOT/'data/apendices/E_hipotesis.csv',ROOT/e['fuente']['ruta']]
    before={str(x.relative_to(ROOT)):sha(x) for x in tracked}
    live={r['#']:r for x in sorted((ROOT/'data/afirmaciones').glob('*.csv')) for r in rows(x)};cat=dict(live)
    for r in base['C_altas']:cat[r['fila']['#']]=r['fila']
    for r in base['C_correcciones']+ad['C_reemplazos']+v1['C_reemplazos']:cat[r['despues']['#']]=r['despues']
    for r in v1['C_altas']:cat[r['fila']['#']]=r['fila']
    for r in v2['C_reemplazos_desde_v1']:cat[r['despues_v2']['#']]=r['despues_v2']
    dispositions={r['claim_id']:r for r in base['disposiciones_registro_propuestas']}
    r=ad['disposicion_C2474_reemplazo']['despues'];dispositions[r['claim_id']]=r
    for r in v1['disposiciones_nuevas_sin_firma']:dispositions[r['registro']['claim_id']]=r['registro']
    out={'revisor':'/root/revision_residuales/candidatos_editoriales','fecha_utc':started,
        'rol':'REVISION_DOCUMENTAL_NOMINAL_NO_CIERRE_GLOBAL','huellas_antes':before,'retiradas':[],'mapeos':[],'B':[],'E':[]}
    targets={r['claim_id']:r for name in ['celdas_no_conformes_trazabilidad_v1.csv','celdas_no_conformes_trazabilidad_v2.csv'] for r in rows(ROOT/'data/auditoria'/name)}
    for r in p['registros']:
        key=r['claim_id'];record=r['despues_registro'];priorrow=old[key]
        assert live[key]==r['antes_canonico']==priorrow['fila_viva_original']
        assert row_hash(live[key])==r['sha256_antes_canonico']
        assert row_hash(record)==r['sha256_despues_registro']
        histories=[]
        for slot,expected in [('historial_original',live[key]),('historial_proyeccion_no_integrada',priorrow['proyeccion_propuesta'])]:
            h=r[slot];raw=h['contenido_csv_utf8'].encode();parsed=list(csv.DictReader(io.StringIO(raw.decode())))
            assert parsed==[expected] and shab(raw)==h['sha256_bytes'] and row_hash(expected)==h['sha256_fila']
            assert raw==builder._csv_bytes(builder.CLAIM_HEADER,[expected])
            histories.append({'tipo':slot,'ruta':h['ruta_destino'],'sha256_bytes':shab(raw),'sha256_fila':row_hash(expected),'existe_antes':(ROOT/h['ruta_destino']).exists(),'contenido_csv_utf8':h['contenido_csv_utf8']})
        d=dispositions[key];kept=r['celda_y_disposicion_inalteradas']
        assert proposal_hash(d)==kept['sha256_disposicion_sin_revision']==priorrow['disposicion_sha256_sin_revision']
        assert d['contenido_nuevo']==kept['contenido_nuevo']==r['mapeo_prospectivo']['despues']['contenido']
        assert all(row_hash(cat[c])==h for c,h in d['afirmaciones_soporte'].items())
        for c,source in kept['soportes'].items():assert source['fila']==cat[c] and row_hash(cat[c])==source['sha256_fila']
        rev=kept['revision_preexistente'];assert sha(ROOT/rev['ruta'])==rev['sha256']
        succession_row=r['sucesion_prospectiva'];assert succession_row['fecha']=='__UTC_REAL_DE_INTEGRACION__'
        refs=builder._claim_refs(d['contenido_nuevo']);assert succession_row['filas_sustitutas'].split('; ')==refs
        assert all(cat[c]['Atribución']=='expresa' for c in refs)
        cat[key]=record
        out['retiradas'].append({'claim_id':key,'fila':record,'sha256_fila':row_hash(record),'historias':histories,'sucesion':succession_row,'sha256_sucesion_placeholder':row_hash(succession_row),'disposicion_sha256':proposal_hash(d),'revision_previa_sha256':rev['sha256'],'soportes_inmutables':True})
    ledger=rows(ROOT/'data/auditoria/sucesiones_afirmaciones.csv')+[v1['sucesion_prospectiva']['fila']]+[r['sucesion_prospectiva'] for r in p['registros']]
    # Fecha sintáctica de prueba exclusivamente en memoria; no fecha de integración.
    testledger=[dict(r,fecha='2000-01-01T00:00:00Z') if r['fecha'].startswith('__') else r for r in ledger]
    inputs={succession.SUCCESSIONS:succession.Snapshot(succession._csv_bytes(succession.HEADER,testledger),()),Path('data/afirmaciones/fixture.csv'):succession.Snapshot(succession._csv_bytes(succession.CLAIM_HEADER,list(cat.values())),())}
    out['sucesiones_prueba_pura']=succession._validate_rows(inputs)
    errors=[];audit_semantics.audit_glosa_source_contract(errors,[cat[r['claim_id']] for r in p['registros']]);out['glosas_errores']=errors;assert not errors
    terminal={r['fila_retirada']:tuple(r['filas_sustitutas'].split('; ')) for r in ledger}
    for r in p['registros']:
        key=r['claim_id'];m=r['mapeo_prospectivo'];pending=m['despues'];assert row_hash(pending)==m['sha256_despues']
        mapping=dict(pending,estado_revision='REVISADA',nota_adjudicacion='Cotejo independiente nominal de retirada: todas las C propias de la celda son terminales expresas revisadas; se excluye el contenedor retirado. Véase REVISION_INDEPENDIENTE_SEIS_RETIRADAS_B_E_2026-09-27.md. No aprobación global ni sustitución de la revisión científica de la disposición.')
        cell=trace.TableCell(mapping['csv_path'],int(mapping['fila']),mapping['columna'],mapping['contenido'],mapping['contenido'],trace.claim_refs(mapping['contenido']))
        with patch.object(trace,'claim_catalog',return_value=(cat,None)):
            old_errors=trace.cell_manifest_errors([cell],{cell.manifest_key:pending})
            new_errors=trace.cell_manifest_errors([cell],{cell.manifest_key:mapping})
        assert old_errors and not new_errors
        t=dict(targets[key],contenido=mapping['contenido'],contenido_sha256=mapping['contenido_sha256'],_disposicion_semantica=True)
        builder._validate_retired_target(t,mapping,terminal,cat)
        out['mapeos'].append({'claim_id':key,'fila_pendiente':pending,'sha256_pendiente':row_hash(pending),'fila_adjudicada':mapping,'sha256_adjudicada':row_hash(mapping),'errores_pendiente':old_errors,'errores_adjudicada':new_errors,'soportes_sha256':dispositions[key]['afirmaciones_soporte']})
    ordered=sorted(cat.values(),key=lambda r:int(r['#'][2:]))
    for delta in b['B_deltas']:
        after=delta['despues_propuesto'];label=after['etiqueta preferida'];hits=[]
        pat=re.compile(r'(?<!\w)'+re.escape(label)+r'(?!\w)')
        for row in ordered:
            fields={k:v for k,v in row.items() if pat.search(v)}
            if fields:hits.append({'C':row['#'],'sha256_fila_C':row_hash(row),'campos':fields})
        assert hits==delta['todas_las_menciones_nominales']
        assert hits[0]['C']==after['# de la fila del registro donde aparece por primera vez']
        assert row_hash(after)==delta['sha256_despues']
        changes=[k for k in after if after[k]!=delta['antes_propuesto'][k]]
        assert changes==['# de la fila del registro donde aparece por primera vez']
        out['B'].append({'etiqueta':label,'fila':after,'sha256_fila':row_hash(after),'primera_mencion':hits[0],'campos_cambiados':changes})
    source=ROOT/e['fuente']['ruta'];assert sha(source)==e['fuente']['sha256'];tree=ET.parse(source).getroot();passages={}
    for k in ['Par15','Par16','Par17']:
        element=tree.find('.//p[@id="'+k+'"]');text=' '.join(' '.join(element.itertext()).split())
        passages[k]={'texto':text,'sha256_utf8_lf':shab((text+'\n').encode())}
    assert passages['Par16']['texto']==e['fuente']['texto_normalizado']
    assert passages['Par16']['sha256_utf8_lf']==e['fuente']['sha256_pasaje_normalizado_utf8_lf']
    out['S240_pasajes_releidos']=passages
    E=rows(ROOT/'data/apendices/E_hipotesis.csv');assert sha(ROOT/'data/apendices/E_hipotesis.csv')==e['E_viva_sha256']
    for r in e['filas']:
        h=r['despues'];c=r['soporte_C']['#'];assert row_hash(h)==r['sha256_fila'] and r['soporte_C']==cat[c] and row_hash(cat[c])==r['sha256_soporte_C']
        assert h['clave'] not in {x['clave'] for x in E}
        out['E'].append({'clave':h['clave'],'fila':h,'sha256_fila':row_hash(h),'C_soporte':c,'sha256_C_soporte':row_hash(cat[c])})
    retired={r['claim_id'] for r in p['registros']}
    out['dependencias_hacia_seis_retiradas']=[{'claim':r['#'],'refs':list(retired&set(builder._claim_refs(r['Atribución'])))} for r in cat.values() if retired&set(builder._claim_refs(r['Atribución']))]
    assert not out['dependencias_hacia_seis_retiradas']
    out['propuestas_sha256']={n:sha(ROOT/'docs/auditorias'/n) for n in ['PROPUESTA_AUTOR_RETIRADA_SEIS_CONTENEDORES_2026-09-27.json','ADENDA_AUTOR_DOS_ANCLAS_B_RETIRADAS_2026-09-27.json','PROPUESTA_AUTOR_H83_H84_S240_2026-09-27.json']}
    out['numero_C_overlay']=len(cat);out['huellas_despues']={str(x.relative_to(ROOT)):sha(x) for x in tracked};assert before==out['huellas_despues']
    out['canon_intacto']=True;out['fin_utc']=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ');print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=='__main__':main()

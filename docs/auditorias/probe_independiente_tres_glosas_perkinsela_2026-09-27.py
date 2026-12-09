"""Cotejo documental propio de tres glosas; no edita canon ni adjudica ciencia."""
import csv,hashlib,io,json,sys
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'scripts'))
import audit_semantics
import build_atomic_cell_claims as builder
import remediate_trace_residuals as rem
from residual_semantic_dispositions import row_hash
def rows(p):return list(csv.DictReader(io.StringIO(p.read_text())))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(n):return json.loads((ROOT/'docs/auditorias'/n).read_text())
def utc():return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def main():
    ppath=ROOT/'docs/auditorias/PROPUESTA_AUTOR_TRES_GLOSAS_PERKINSELA_2026-09-27.json';p=json.loads(ppath.read_text())
    assert sha(ppath)=='7315db1c3e597af0052bb7c83872825ae54af6a73df0c3bfa66cee4afbc8f28f'
    paths=[ppath,*builder.TARGET_FILES,builder.CLAIMS,ROOT/p['C_deltas'][0]['target_exact']['csv_path']]
    out={'revisor':'/root/revision_residuales/candidatos_editoriales','inicio_utc':utc(),'propuesta_sha256':sha(ppath),'huellas_antes':{str(x.relative_to(ROOT)):sha(x) for x in paths},'objetos':[],'consultas_propias':[]}
    claims={r['#']:r for f in sorted((ROOT/'data/afirmaciones').glob('*.csv')) for r in rows(f)}
    targets={r['claim_id']:r for f in builder.TARGET_FILES for r in rows(f)}
    base=load('PROPUESTA_AUTOR_6_CELDAS_S240_S352_V2_2026-09-27.json');cat=dict(claims)
    for r in base['C_altas']:cat[r['fila']['#']]=r['fila']
    for r in base['C_correcciones']:cat[r['despues']['#']]=r['despues']
    for n in ['PROPUESTA_AUTOR_ADENDA_S240_S352_V2_2026-09-27.json','PROPUESTA_AUTOR_PARTICION_C1581_B_2026-09-27.json']:
        for r in load(n)['C_reemplazos']:cat[r['despues']['#']]=r['despues']
    for d in p['C_deltas']:
        key=d['claim_id'];before=d['antes'];after=d['despues_propuesto'];t=d['target_exact'];table=rows(ROOT/t['csv_path'])[int(t['fila'])-2]
        assert claims[key]==before and row_hash(before)==d['sha256_antes']
        assert targets[key]==t and row_hash(t)==d['sha256_target']
        assert table[t['columna']]==t['contenido']==d['fila_tabla_prospectiva'][t['columna']]
        assert row_hash(after)==d['sha256_despues']
        changed=[k for k in after if after[k]!=before[k]];assert changed==d['campos_cambiados']
        assert after['Afirmación']==before['Afirmación'] and after['Sujeto']==before['Sujeto'] and after['Objeto']==before['Objeto']
        assert after['Atribución']=='glosa' and after['Fuerza']=='desconocida' and after['Resolución']=='información insuficiente'
        errors=[];audit_semantics.audit_glosa_source_contract(errors,[after]);assert not errors
        generated=builder._generated_claim(t,d['fila_tabla_prospectiva'],cat)
        assert all(c in generated['Atribución'] for c in ['C-2839','C-2840','C-2841','C-2842']) and generated['Fuerza']=='baja'
        out['objetos'].append({'claim_id':key,'fila_adjudicada':after,'sha256_fila':row_hash(after),'target_historico':t,'sha256_target':row_hash(t),'campos_cambiados':changed,'sha256_antes':row_hash(before),'generacion_legacy_prospectiva':generated,'sha256_legacy':row_hash(generated),'error_glosa_source':errors,'contenido_vivo_intacto':True})
    for r in p['expedientes_BN_ligados']:assert sha(ROOT/r['ruta'])==r['sha256']
    independent=rows(ROOT/'docs/auditorias/ejecuciones_revision_independiente_bn455_2026-09-27.csv')
    residuals={r['claim_id']:r for r in rows(rem.RESIDUALS)}
    snapshot_start=utc();texts,inventory,count=rem.source_snapshot();out['captura_fuentes']={'inicio':snapshot_start,'fin':utc(),'count':count,'sha256_inventario':inventory,'metodo':'Implementación literal vigente: leer bytes UTF-8 errors ignore, casefold y blancos. No extracción semántica de PDF ni lectura científica.'}
    assert count==455 and inventory=='3750d9fa24ff5e6ed83d6a0a1fa088498d669380579671c6bfb899d03986956f'
    for entry in p['BN_prospectivas_455']:
        a=entry['consulta_autoral'];ind=entry['ejecucion_independiente_nominal'];key=a['claim_id_residual']
        assert next(x for x in independent if x['clave_bn']==a['clave_bn'])==ind
        assert row_hash(ind)==entry['sha256_ejecucion_independiente']
        for suffix in ['viva_451','prospectiva_455']:assert row_hash(a['fila_bn_'+suffix])==a['sha256_fila_bn_'+suffix]
        live_bn=next(x for x in rows(ROOT/a['csv_bn']) if x['clave']==a['clave_bn']);assert live_bn==a['fila_bn_viva_451']
        query=rem.nominal_query(residuals[key]);components=rem.nominal_components(query)
        assert query==a['consulta_exacta']==ind['consulta_exacta'] and components==a['componentes_normalizados']
        start=utc();hits=[i for i,text in enumerate(texts) if all(component in text for component in components)];end=utc()
        assert hits==[]
        out['consultas_propias'].append({'BN':a['clave_bn'],'claim_id':key,'inicio_utc':start,'fin_utc':end,'consulta':query,'componentes':components,'coincidencias':len(hits),'sha256_inventario':inventory,'artefactos':count,'sha256_BN_antes':row_hash(live_bn),'sha256_BN_prospectiva':row_hash(a['fila_bn_prospectiva_455']),'sha256_ejecucion_ajena':row_hash(ind),'registro_fechas_modificado':False})
    assert 'BN-134' not in next(r['fila_adjudicada']['Fuente'] for r in out['objetos'] if r['claim_id']=='C-2706')
    out['huellas_despues']={str(x.relative_to(ROOT)):sha(x) for x in paths};out['entradas_intactas']=out['huellas_antes']==out['huellas_despues'];assert out['entradas_intactas']
    out['fin_utc']=utc();print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=='__main__':main()

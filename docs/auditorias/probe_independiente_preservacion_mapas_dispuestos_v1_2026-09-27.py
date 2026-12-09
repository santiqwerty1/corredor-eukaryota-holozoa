"""Revisión propia del helper de mapas: no crea firmas ni cambia corpus."""
import ast,copy,hashlib,json,random
from datetime import datetime,timezone
from pathlib import Path
from scripts import remediate_trace_residuals as rem
ROOT=rem.ROOT
def sha(raw):return hashlib.sha256(raw).hexdigest()
def rh(obj):return sha(json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode())
def main():
    out={'revisor':'/root/revision_residuales/candidatos_editoriales','inicio_utc':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'casos':[]}
    code=ROOT/'scripts/remediate_trace_residuals.py';tests=ROOT/'tests/test_remediate_trace_residuals.py'
    text=code.read_text();tree=ast.parse(text);node=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='_remediate_manifest')
    helper=ast.get_source_segment(text,node)
    block='''    lookup = {(row["csv_path"], row["fila"], row["columna"]): row for row in residuals}
    for row in manifest_rows:
        residual = lookup.get((row["csv_path"], row["fila"], row["columna"]))
        if residual is None:
            continue
        replacement = assigned[residual["claim_id"]]
        row["contenido"] = replacement
        row["contenido_sha256"] = digest_cell(replacement)
        row["nota_adjudicacion"] = (
            "Corrección de autor posterior al dictamen independiente: la C "
            "atómica reproduce solo esta celda; pendiente rerevisión ajena."
        )
'''
    prior=text.replace(helper+'\n\n\n','').replace('    _remediate_manifest(manifest_rows, residuals, assigned, dispositions)\n',block)
    out['sha256_antecedente_reconstruido_en_memoria']=sha(prior.encode());assert out['sha256_antecedente_reconstruido_en_memoria']=='85dfdc2db6e85ee2d4344321e4bfae7059a6f46a490a1d5b9f767e4a244d71c4'
    paths=[code,tests,ROOT/'data/auditoria/mapeo_celdas_afirmaciones.csv',ROOT/'data/auditoria/disposiciones_residuales_semanticas_v1.json',ROOT/'docs/auditorias/adjudicacion_independiente_mapeos_seis_retiradas_2026-09-27.json']
    out['huellas_antes']={str(p.relative_to(ROOT)):sha(p.read_bytes()) for p in paths}
    proposal=json.loads((ROOT/'docs/auditorias/PROPUESTA_AUTOR_RETIRADA_SEIS_CONTENEDORES_2026-09-27.json').read_text())
    maps=json.loads(paths[-1].read_text())['mapeos']
    # No representa una carga válida de firmas; ejercita precondiciones del
    # helper después de la puerta existente, cuyo código no cambia.
    def check(label,records,residual,assigned,dispositions,expected):
        before=copy.deepcopy(records)
        try:rem._remediate_manifest(records,[residual],assigned,dispositions);obs={'resultado':'ACEPTADO','campos_preservados':records==before,'filas_salida':records}
        except Exception as ex:obs={'resultado':'RECHAZADO','error':str(ex),'clase':type(ex).__name__}
        obs.update(caso=label,esperado=expected,expectativa_cumplida=obs['resultado']==expected);out['casos'].append(obs)
    for entry in maps:
        key=entry['claim_id'];mapping=entry['fila_adjudicada'];residual={k:mapping[k] for k in ['csv_path','fila','columna']};residual['claim_id']=key
        assigned={key:mapping['contenido']};dispositions={key:{'contenido_nuevo':mapping['contenido'],'NOTA':'Sentinela de helper; no firma ni disposición científica ficticia.'}}
        for state in ['REVISADA','PENDIENTE_REVISION_INDEPENDIENTE','NO_CONFORME']:
            check(key+':estado:'+state,[dict(mapping,estado_revision=state)],residual,assigned,dispositions,'ACEPTADO')
        for label,change in [('contenido',{'contenido':'anterior'}),('huella',{'contenido_sha256':'0'*64}),('ambos',{'contenido':'anterior','contenido_sha256':'0'*64})]:
            check(key+':incorrecto:'+label,[dict(mapping,**change)],residual,assigned,dispositions,'RECHAZADO')
        check(key+':mapa_ausente',[],residual,assigned,dispositions,'RECHAZADO')
        check(key+':mapa_identidad_vecina',[dict(mapping,fila=str(int(mapping['fila'])+1))],residual,assigned,dispositions,'RECHAZADO')
        check(key+':mapa_duplicado',[copy.deepcopy(mapping),copy.deepcopy(mapping)],residual,assigned,dispositions,'RECHAZADO')
        tmp=[copy.deepcopy(mapping)];rem._remediate_manifest(tmp,[residual],assigned,dispositions);once=copy.deepcopy(tmp);rem._remediate_manifest(tmp,[residual],assigned,dispositions);assert tmp==once
    # Oráculo de la rama previa sin disposiciones, no tests autorales.
    ns={'digest_cell':rem.digest_cell};exec('def previous(manifest_rows,residuals,assigned):\n'+block,ns)
    rng=random.Random(2472331);legacy=[]
    for i in range(200):
        residuals=[{'csv_path':'tabla.csv','fila':str(j+2),'columna':'dato','claim_id':f'C-{j+100:03d}'} for j in range(rng.randrange(1,9))]
        assigned={r['claim_id']:f'hueco-{i}-{j}' for j,r in enumerate(residuals)}
        records=[{**{k:r[k] for k in ['csv_path','fila','columna']},'contenido':'viejo','contenido_sha256':'old','nota_adjudicacion':f'nota-{i}', 'estado_revision':rng.choice(['REVISADA','NO_CONFORME']),'afirmaciones':f'C-{i+500}'} for r in residuals]
        records.append({'csv_path':'otro.csv','fila':'2','columna':'dato','contenido':'inmutable'})
        lhs=copy.deepcopy(records);rhs=copy.deepcopy(records);ns['previous'](lhs,residuals,assigned);rem._remediate_manifest(rhs,residuals,assigned,{})
        assert lhs==rhs;legacy.append(rh(lhs))
    out['oraculo_rama_sin_disposiciones']={'semilla':2472331,'casos':200,'iguales':True,'sha256_resultados':rh(legacy)}
    out['idempotencia_helper_sobre_seis_mapas']=True
    out['huellas_despues']={str(p.relative_to(ROOT)):sha(p.read_bytes()) for p in paths};out['entradas_intactas']=out['huellas_antes']==out['huellas_despues']
    out['fin_utc']=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ');print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=='__main__':main()

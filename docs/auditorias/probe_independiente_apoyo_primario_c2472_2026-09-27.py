"""Adversarios propios para reparación técnica nominal C2472, no ciencia."""
import ast,contextlib,copy,hashlib,importlib.util,io,json,tempfile
from datetime import datetime,timezone
from pathlib import Path
from unittest.mock import patch
from scripts import build_atomic_cell_claims as a
ROOT=a.ROOT
def sha(raw):return hashlib.sha256(raw).hexdigest()
def rh(obj):return sha(json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
def load_module(name,path):
    spec=importlib.util.spec_from_file_location(name,path);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
old=load_module('own_retirements',ROOT/'docs/auditorias/probe_independiente_builder_retiradas_2026-09-27.py')
plain=old.OriginalFixture
class Adapted(old.Fixture):
    def reset(self):
        super().reset()
        # Sólo ficción general: corrección ligada explícita, no usar identidad
        # falsa para entrar en la excepción científica ni mockear su guardia.
        self.correction('C-2472','viejo [C-029]')
old.Fixture=Adapted;old.v1.Fixture=Adapted;old.v2.v1.Fixture=Adapted

def main():
    start=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    proposal_path=ROOT/'docs/auditorias/PROPUESTA_AUTOR_APOYO_PRIMARIO_C2472_2026-09-27.json'
    review_path=ROOT/'docs/auditorias/revision_independiente_apoyo_primario_c2472_2026-09-27.json'
    p=json.loads(proposal_path.read_text());review=json.loads(review_path.read_text())
    assert sha(proposal_path.read_bytes())=='a9a15bf4b2d1d59d5590d0e45e3e234929a9de49952e332a1fd01a9946da8ba3'
    assert sha(review_path.read_bytes())=='80335b0fbf20970b8317a1865ed351c902da8163313135f1a3e8e895a01fe33f'
    target=p['target_historico'];expected=p['despues'];assert expected==review['fila_adjudicada']
    assert rh(expected)==review['sha256_fila_sin_lf'] and rh(target)==review['sha256_target_sin_lf']
    tracked=[ROOT/'scripts/build_atomic_cell_claims.py',ROOT/'tests/test_build_atomic_cell_claims.py',
        ROOT/'scripts/remediate_trace_residuals.py',ROOT/'scripts/residual_semantic_dispositions.py',
        *a.TARGET_FILES,a.CORRECTIONS,a.MANIFEST,a.SUCCESSIONS,*a._claim_files(),proposal_path,review_path]
    before={str(x.relative_to(ROOT)):sha(x.read_bytes()) for x in tracked}
    out={'revisor':'/root/revision_residuales/candidatos_editoriales','rol':'REVISION_TECNICA_NO_NUEVA_CIENCIA',
         'inicio_utc':start,'huellas_antes':before,'casos':[]}
    source=(ROOT/'scripts/build_atomic_cell_claims.py').read_text()
    node=next(x for x in ast.parse(source).body if isinstance(x,ast.FunctionDef) and x.name=='_primary_hedgehog_claim')
    fragment=ast.get_source_segment(source,node)
    oldbranch='''    elif target["claim_id"] == "C-2472":
        direct_source = [
            "S435 §Introduction; párrafo que comienza ‘Although close to 1000 genomes’"
        ]
        attribution = "expresa"
'''
    newbranch='''    elif target["claim_id"] == "C-2472":
        return _primary_hedgehog_claim(target, row)
'''
    reverted=source.replace('import json\n','').replace(fragment+'\n\n\n','').replace(newbranch,oldbranch)
    out['reversion_delta_exacta_sha256']=sha(reverted.encode())
    assert out['reversion_delta_exacta_sha256']=='d2cab0f00e523301130121e5842489c7fc2f0b3451d7734482f4677136ed6393'
    header,table=a._read(ROOT/target['csv_path']);row=table[int(target['fila'])-2]
    def observe(label,fn,expected_status='RECHAZADO'):
        try:value=fn();obs={'resultado':'ACEPTADO','salida':value}
        except Exception as ex:obs={'resultado':'RECHAZADO','error':str(ex),'clase':type(ex).__name__}
        obs.update(caso=label,esperado=expected_status,expectativa_cumplida=obs['resultado']==expected_status);out['casos'].append(obs);return obs
    for force in ['alta','media','baja','desconocida','VALOR_FICTICIO_INVALIDO']:
        value=observe('catalogo_fuerza_'+force,lambda force=force:a._generated_claim(target,row,{'C-1581':{'Fuerza':force},'C-2472':{'Fuerza':'desconocida'}}),'ACEPTADO')
        assert value['salida']==expected
    class Unreadable(dict):
        def __contains__(self,key):raise AssertionError('Lectura inesperada del catálogo')
        def __getitem__(self,key):raise AssertionError('Lectura inesperada del catálogo')
    assert observe('sin_lectura_catalogo',lambda:a._generated_claim(target,row,Unreadable()),'ACEPTADO')['salida']==expected
    for field in target:
        observe('target_mutado_'+field,lambda field=field:a._primary_hedgehog_claim(dict(target,**{field:target[field]+' alterado'}),row))
        observe('target_campo_omitido_'+field,lambda field=field:a._primary_hedgehog_claim({k:v for k,v in target.items() if k!=field},row))
    observe('target_clave_extra',lambda:a._primary_hedgehog_claim(dict(target,nota_nueva='sin adjudicar'),row))
    for label,changed in [('sujeto',dict(row,**{'familia o sistema':'Runx'})),('dimension',dict(row,magnitud='nueva')),
                         ('taxon_extra',dict(row,**{'taxón o sistema':'Capsaspora'})),('identidad_reordenada',{'Metazoa':'presente',**row})]:
        observe('fila_'+label,lambda changed=changed:a._generated_claim(target,changed,{}))
    def corrected(value,ids):
        t=dict(target,_contenido_previo='presente',contenido=value,contenido_sha256=a._digest(value))
        return a._generated_claim(t,dict(row,Metazoa=value),{k:{'Fuerza':'baja'} for k in ids})
    for label,value,refs,status in [
        ('propia','Ficción [C-032]',['C-032'],'ACEPTADO'),
        ('ausente','Ficción [C-999]',[],'RECHAZADO'),
        ('autocita','Ficción [C-2472]',['C-2472'],'RECHAZADO'),
        ('rango_inverso','Ficción [C-033–C-032]',['C-032','C-033'],'RECHAZADO'),
        ('rango','Ficción [C-032–C-033]',['C-032','C-033'],'ACEPTADO'),
        ('sin_C','Otro contenido',[],'RECHAZADO')]:
        observed=observe('correccion_'+label,lambda value=value,refs=refs:corrected(value,refs),status)
        if status=='ACEPTADO':assert observed['salida']['Fuerza']=='baja' and 'S435' not in observed['salida']['Fuente']
    # Flujo completo propio: 815 targets ficticios y el target exacto real.
    # C1581 retirada se simula con destino ficticio C032, sin afirmar validez científica.
    out['pipelines']=[]
    for mutation in [None,'valor_celda','sujeto','target_evidencia','correccion_positiva']:
        with tempfile.TemporaryDirectory(prefix='ind-C2472-pipeline-') as tmp:
            f=plain(Path(tmp));index=f.ids.index('C-2472');old_target=f.targets[index]
            f.targets[index]=dict(target)
            old.v1.csvfile(f.paths['TARGET_FILES'][0],a.TARGET_HEADER,f.targets[:574]);old.v1.csvfile(f.paths['TARGET_FILES'][1],a.TARGET_HEADER,f.targets[574:])
            old.v1.csvfile(f.root/target['csv_path'],header,table)
            old.v1.csvfile(f.support_path,a.CLAIM_HEADER,f.supports+[old.tombstone('C-1581',['C-032'])])
            f.paths['SUCCESSIONS']=f.root/'data/auditoria/sucesiones_afirmaciones.csv'
            old.v1.csvfile(f.paths['SUCCESSIONS'],a.successions.HEADER,[old.entry('C-1581',['C-032'])])
            m=dict(zip(a.MANIFEST_HEADER,[target['csv_path'],target['fila'],target['columna'],target['contenido_sha256'],target['contenido'],'C-2472','fixture','REVISADA','Ficción de pipeline, no dictamen real']))
            f.manifest[index]=m;old.v1.csvfile(f.paths['MANIFEST'],a.MANIFEST_HEADER,f.manifest)
            if mutation in ['valor_celda','sujeto']:
                copytable=copy.deepcopy(table);copytable[int(target['fila'])-2]['Metazoa' if mutation=='valor_celda' else 'familia o sistema']='mutación FICTICIA'
                old.v1.csvfile(f.root/target['csv_path'],header,copytable)
            elif mutation=='target_evidencia':
                f.targets[index]['evidencia_dictamen']+=' alterado';old.v1.csvfile(f.paths['TARGET_FILES'][0],a.TARGET_HEADER,f.targets[:574])
            elif mutation=='correccion_positiva':
                value='Mutación prohibida [C-032]';correction={k:target[k] for k in ['csv_path','fila','columna','claim_id']}
                correction.update(contenido_previo='presente',contenido_previo_sha256=target['contenido_sha256'],contenido_corregido=value,contenido_corregido_sha256=a._digest(value),autor_correccion='FICCIÓN',evidencia_correccion='NO revisión')
                old.v1.csvfile(f.paths['CORRECTIONS'],a.CORRECTION_HEADER,[correction])
                residual={k:'' for k in old.v1.rem.RESIDUAL_HEADER};residual.update({k:v for k,v in target.items() if k in residual});residual['contenido_anterior']='presente'
                old.v1.csvfile(f.residual_path,old.v1.rem.RESIDUAL_HEADER,[residual])
            try:
                with f.context():one=a.build();two=a.build()
                generated=next(r for r in old.v1.rows(one[0]) if r['#']=='C-2472');assert generated==expected and one==two
                f.paths['CLAIMS'].write_bytes(one[0]);f.paths['MANIFEST'].write_bytes(one[1])
                with f.context():three=a.build()
                obs={'resultado':'ACEPTADO','C2472_exacta':True,'ids':len(one[2]),'idempotente':one==three,'C2472_sha256':rh(generated)}
            except Exception as ex:obs={'resultado':'RECHAZADO','error':str(ex),'clase':type(ex).__name__}
            obs.update(mutacion=mutation,esperado='ACEPTADO' if mutation is None else 'RECHAZADO');obs['expectativa_cumplida']=obs['resultado']==obs['esperado'];out['pipelines'].append(obs)
    with contextlib.redirect_stdout(io.StringIO()) as capture:old.main()
    out['regresion_propia_retiradas_con_fixture_adaptado']=json.loads(capture.getvalue())
    baseline=old.v1.rows(a.CLAIMS.read_bytes());live1=a.build();live2=a.build();newrows=old.v1.rows(live1[0]);oldmap={r['#']:r for r in baseline}
    changes=[{'claim_id':r['#'],'campos':[k for k in r if r[k]!=oldmap[r['#']][k]],'sha256_antes':rh(oldmap[r['#']]),'sha256_despues':rh(r)} for r in newrows if r!=oldmap[r['#']]]
    out['vivo']={'dos_builds_identicos':live1==live2,'ids':len(live1[2]),'delta':changes,'mapa_intacto':live1[1]==a.MANIFEST.read_bytes(),'claims_sha256':sha(live1[0])}
    assert len(changes)==1 and changes[0]['claim_id']=='C-2472' and changes[0]['campos']==['Fuente','Motivo']
    out['huellas_despues']={str(x.relative_to(ROOT)):sha(x.read_bytes()) for x in tracked};out['entradas_intactas']=before==out['huellas_despues']
    out['fin_utc']=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ');print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=='__main__':main()

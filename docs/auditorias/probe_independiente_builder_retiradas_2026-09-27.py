"""Revisión independiente d2: fixtures propias temporales, nunca ciencia ni canon.

Reutiliza sólo la ficción propia de 816 targets, no fixtures o tests del autor.
Las inscripciones ficticias son entradas negativas/positivas de pruebas técnicas,
no fechas ni dictámenes históricos reales.
"""
from __future__ import annotations
import contextlib
import copy
import importlib.util
import io
import json
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

from scripts import build_atomic_cell_claims as atomic

ROOT = atomic.ROOT
def load(name, path):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
v1=load('independent_old_v1',ROOT/'docs/auditorias/probe_independiente_dependencias_celda_explicita_2026-09-27.py')
v2=load('independent_old_v2',ROOT/'docs/auditorias/probe_independiente_dependencias_celda_explicita_v2_2026-09-27.py')
OriginalFixture=v1.Fixture

def tombstone(key, refs, marker=False):
    row=v1.record(key, 'desconocida')
    row.update({'Afirmación':'Registro FICTICIO retirado; sustitutas '+', '.join(refs),
        'Sujeto':'registro '+key,'Predicado':'tiene_estado*','Objeto':'retirada documental',
        'Atribución':'glosa','Fuente':'n/a','Vigencia':'superada',
        'Motivo':'FICCIÓN sin preservación histórica ni revisión científica'+(' '+atomic.GENERATED_MARKER if marker else '')})
    return row
def entry(key, refs):
    return dict(zip(atomic.successions.HEADER,[key,'; '.join(refs),'FICCIÓN técnica, no evidencia','2026-09-27T16:00:00Z']))

class Fixture(OriginalFixture):
    def reset(self):
        super().reset()
        self.paths['SUCCESSIONS']=self.root/'data/auditoria/sucesiones_afirmaciones.csv'
        v1.csvfile(self.paths['SUCCESSIONS'],atomic.successions.HEADER,[])
    def mapping(self, key, value, refs):
        target=next(x for x in self.targets if x['claim_id']==key)
        data=v1.rows(self.paths['MANIFEST'].read_bytes())
        found=next(r for r in data if all(r[k]==target[k] for k in ['csv_path','fila','columna']))
        found.update(contenido=value,contenido_sha256=atomic._digest(value),afirmaciones='; '.join(refs),
            estado_revision='NO_CONFORME',base_semantica='FICTICIA sin revisión',
            nota_adjudicacion='No promover ni atribuir al revisor esta ficción')
        v1.csvfile(self.paths['MANIFEST'],atomic.MANIFEST_HEADER,data)
        return found
    def retire(self,key='C-1996',marker=False):
        with self.context(): payload=atomic.build()
        row=tombstone(key,['C-032','C-033'],marker)
        data=v1.rows(payload[0]);data=[row if r['#']==key else r for r in data]
        v1.csvfile(self.paths['CLAIMS'],atomic.CLAIM_HEADER,data)
        v1.csvfile(self.paths['SUCCESSIONS'],atomic.successions.HEADER,[entry(key,['C-032','C-033'])])
        value='FICCIÓN nueva [C-032; C-033]'
        self.correction(key,value);m=self.mapping(key,value,['C-032','C-033'])
        return row,m

v1.Fixture=Fixture
v2.v1.Fixture=Fixture

def replace_rows(path,header,fn):
    rows=v1.rows(path.read_bytes());fn(rows);v1.csvfile(path,header,rows)

def run_case(name,setup,expect='RECHAZADO',key='C-1996'):
    with tempfile.TemporaryDirectory(prefix='ind-builder-retired-') as tmp:
        f=Fixture(Path(tmp));retired,mapping=f.retire(key,marker=name=='marker_preservado')
        history={str(p.name):v1.sha(p.read_bytes()) for p in f.paths['TARGET_FILES']}
        wrapper=setup(f) if setup else None
        try:
            with wrapper if hasattr(wrapper, '__enter__') else contextlib.nullcontext(): result=f.run(key)
            obs={'resultado':'ACEPTADO','count':result['count'],'fila_preservada':result['claim']==retired,
                 'mapa_preservado':result['manifest']==mapping,'claim':result['claim']}
        except Exception as error: obs={'resultado':'RECHAZADO','error':str(error),'clase':type(error).__name__}
        obs.update(caso=name,esperado=expect,expectativa_cumplida=obs['resultado']==expect,
            historia_intacta=history=={str(p.name):v1.sha(p.read_bytes()) for p in f.paths['TARGET_FILES']})
        return obs

def main():
    tracked=[ROOT/'scripts/build_atomic_cell_claims.py',ROOT/'tests/test_build_atomic_cell_claims.py',
        ROOT/'scripts/check_claim_successions.py',*atomic.TARGET_FILES,atomic.CORRECTIONS,
        atomic.MANIFEST,atomic.SUCCESSIONS,*atomic._claim_files()]
    out={'rol':'REVISION_TECNICA_INDEPENDIENTE_NO_CIENCIA','revisor':'/root/revision_residuales/candidatos_editoriales',
        'utc_inicio':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'huellas_antes':{str(p.relative_to(ROOT)):v1.sha(p.read_bytes()) for p in tracked},'casos':[]}
    def add(name,fn=None,expect='RECHAZADO',key='C-1996'):out['casos'].append(run_case(name,fn,expect,key))
    add('preservacion_sin_promocion',expect='ACEPTADO');add('marker_preservado',expect='ACEPTADO')
    add('registro_omitido',lambda f:v1.csvfile(f.paths['SUCCESSIONS'],atomic.successions.HEADER,[]))
    add('registro_ausente',lambda f:f.paths['SUCCESSIONS'].unlink())
    add('fila_retirada_ausente',lambda f:replace_rows(f.paths['CLAIMS'],atomic.CLAIM_HEADER,lambda rows:rows.__setitem__(slice(None),[r for r in rows if r['#']!='C-1996'])))
    add('sin_correccion',lambda f:v1.csvfile(f.paths['CORRECTIONS'],atomic.CORRECTION_HEADER,[]))
    add('hash_original_falso',lambda f:replace_rows(f.paths['CORRECTIONS'],atomic.CORRECTION_HEADER,lambda rows:rows[0].update(contenido_previo_sha256='0'*64)))
    add('mapa_original_no_fallback',lambda f:f.mapping('C-1996',f.targets[0]['contenido'],['C-032','C-033']))
    for label,refs in [('terminal_omitido',['C-032']),('ref_retirada',['C-032','C-033','C-1996']),
        ('ref_desconocida',['C-032','C-033','C-999']),('duplicado',['C-032','C-033','C-033']),
        ('rango',['C-032–C-033'])]:
        add('mapa_'+label,lambda f,refs=refs:f.mapping('C-1996','FICCIÓN nueva [C-032; C-033]',refs))
    add('identidad_mapa_duplicada',lambda f:replace_rows(f.paths['MANIFEST'],atomic.MANIFEST_HEADER,lambda rows:rows.append(dict(rows[0],estado_revision='REVISADA'))))
    def cell(f,value,refs):f.correction('C-1996',value);f.mapping('C-1996',value,refs)
    add('celda_terminal_omitido',lambda f:cell(f,'FICCIÓN [C-032]',['C-032','C-033']))
    add('celda_rango_inverso',lambda f:cell(f,'FICCIÓN [C-033–C-032]',['C-032','C-033']))
    add('celda_ref_retirada',lambda f:cell(f,'FICCIÓN [C-032; C-033; C-1996]',['C-032','C-033','C-1996']))
    add('celda_desconocida',lambda f:cell(f,'FICCIÓN [C-032; C-033; C-999]',['C-032','C-033','C-999']))
    add('celda_soporte_extra_explicito_existente',lambda f:cell(f,'FICCIÓN [C-032; C-033; C-028]',['C-032','C-033','C-028']),'ACEPTADO')
    def residual(f,key='C-1996'):
        t=next(r for r in f.targets if r['claim_id']==key);r={k:'' for k in v1.rem.RESIDUAL_HEADER}
        r.update({k:v for k,v in t.items() if k in r});r['contenido_anterior']='sin localizar FICTICIO';r['contenido_sha256']=atomic._digest(r['contenido_anterior'])
        v1.csvfile(f.residual_path,v1.rem.RESIDUAL_HEADER,[r])
    add('residual_retirado_sin_disposicion',residual)
    for key in ['C-2472','C-2489']:
        add('positivo_historico_no_corregible_'+key,lambda f,key=key:residual(f,key),key=key)
    def chain(f,cycle=False):
        records=v1.rows(f.support_path.read_bytes());records.append(tombstone('C-099',['C-1996'] if cycle else ['C-032']))
        v1.csvfile(f.support_path,atomic.CLAIM_HEADER,records)
        records=v1.rows(f.paths['CLAIMS'].read_bytes());records=[tombstone('C-1996',['C-099','C-033']) if r['#']=='C-1996' else r for r in records]
        v1.csvfile(f.paths['CLAIMS'],atomic.CLAIM_HEADER,records)
        v1.csvfile(f.paths['SUCCESSIONS'],atomic.successions.HEADER,[entry('C-1996',['C-099','C-033']),entry('C-099',['C-1996'] if cycle else ['C-032'])])
    add('cadena_terminales_sin_aplanar',chain,'ACEPTADO');add('ciclo',lambda f:chain(f,True))
    add('sucesor_ausente',lambda f:replace_rows(f.support_path,atomic.CLAIM_HEADER,lambda rows:rows.__setitem__(slice(None),[r for r in rows if r['#']!='C-033'])))
    add('premisa_retirada_en_correccion_otra_C',lambda f:f.correction('C-2009','FICCIÓN explícita [C-1996]'),key='C-1996')
    def mutator(f,kind):
        original=atomic._generated_claim;done=False
        def wrapper(*args,**kwargs):
            nonlocal done
            result=original(*args,**kwargs)
            if not done:
                done=True;p=f.paths['SUCCESSIONS'];raw=p.read_bytes()
                if kind=='registry_ABA':p.write_bytes(raw+b'\n');p.write_bytes(raw)
                elif kind=='nested_uppercase':v1.csvfile(f.root/'data/afirmaciones/nested/new.CSV',atomic.CLAIM_HEADER,[v1.record('C-777')])
                elif kind=='nested_symlink':(f.root/'data/afirmaciones/link').symlink_to(f.root,target_is_directory=True)
            return result
        return patch.object(atomic,'_generated_claim',side_effect=wrapper)
    for kind in ['registry_ABA','nested_uppercase','nested_symlink']:add(kind,lambda f,kind=kind:mutator(f,kind))
    with tempfile.TemporaryDirectory(prefix='ind-retired-idempotence-') as tmp:
        f=Fixture(Path(tmp));f.retire();before=v2.inspect_state(f.root)
        with f.context():first=atomic.build();second=atomic.build()
        out['determinismo']=first==second;out['sin_escrituras_fixture']=before==v2.inspect_state(f.root)
        f.paths['CLAIMS'].write_bytes(first[0]);f.paths['MANIFEST'].write_bytes(first[1])
        with f.context():third=atomic.build()
        out['idempotencia_materializacion_tmp']=first==third
    # Regresión del probe propio V1, con única adaptación de fixture: registro vacío.
    with contextlib.redirect_stdout(io.StringIO()) as capture:v1.main()
    out['regresion_propia_V1']=json.loads(capture.getvalue())
    out['intercalaciones_previas']=[v2.scenario(action,phase) for phase in ['antes_catalogo','durante_generacion']
       for action in ['alta_no_citada','baja_no_citada','renombre_misma_cantidad','reemplazo_bytes_identicos','ABA_bytes_semanticos']]
    # Reproducción nominal pura del bloqueo prospectivo C2472. No se modifica el catálogo vivo.
    targets=[r for p in atomic.TARGET_FILES for r in atomic._read(p)[1]]
    t=next(r for r in targets if r['claim_id']=='C-2472')
    table=atomic._read(ROOT/t['csv_path'])[1][int(t['fila'])-2]
    catalog,_=atomic._claim_catalog({p:p.read_bytes() for p in atomic._claim_files()})
    full=atomic._generated_claim(t,table,catalog)
    try:atomic._generated_claim(t,table,{k:v for k,v in catalog.items() if k!='C-1581'});blocked=None
    except Exception as error:blocked={'clase':type(error).__name__,'error':str(error)}
    variants=[]
    for force in ['baja','desconocida']:
        changed=copy.deepcopy(catalog);changed['C-1581']['Fuerza']=force
        variants.append({'fuerza_C1581_ficticia':force,'C2472':atomic._generated_claim(t,table,changed)})
    out['bloqueo_C2472']={'target':t,'fila_generada_antes':full,'sin_C1581':blocked,'herencia_fuerza':variants,
        'naturaleza':'Reproducción técnica prospectiva, no edición ni dictamen científico de S435'}
    one=atomic.build();two=atomic.build()
    out['vivo']={'identico':one==two,'ids':len(one[2]),'claims_sha256':v1.sha(one[0]),'manifest_sha256':v1.sha(one[1])}
    out['huellas_despues']={str(p.relative_to(ROOT)):v1.sha(p.read_bytes()) for p in tracked}
    out['canon_historia_codigo_intactos']=out['huellas_antes']==out['huellas_despues']
    out['utc_fin']=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    print(json.dumps(out,ensure_ascii=False,indent=2))

if __name__=='__main__':main()

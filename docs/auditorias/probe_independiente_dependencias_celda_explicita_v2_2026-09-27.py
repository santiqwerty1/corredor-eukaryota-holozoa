"""Reinspección técnica independiente; V1 no se modifica.

Genera únicamente fixtures temporales. Ejecuta los 21 escenarios V1 sobre la
versión viva y agrega intercalaciones propias, sin alterar código del autor.
"""
from __future__ import annotations
import importlib.util
import json
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

from scripts import build_atomic_cell_claims as atomic

ROOT=atomic.ROOT
V1=ROOT/'docs/auditorias/probe_independiente_dependencias_celda_explicita_2026-09-27.py'
spec=importlib.util.spec_from_file_location('fixture_independiente_v1',V1)
v1=importlib.util.module_from_spec(spec)
spec.loader.exec_module(v1)

def inspect_state(root):
    return {str(p.relative_to(root)):v1.sha(p.read_bytes()) for p in root.rglob('*') if p.is_file() and not p.is_symlink()}

def scenario(action,phase):
    result={'accion':action,'fase':phase,'esperado':'RECHAZADO','catalogo_consumido':[]}
    with tempfile.TemporaryDirectory(prefix='revision-celda-v2-') as directory:
        f=v1.Fixture(Path(directory));f.correction('C-2606','dato FICTICIO nuevo [C-032]')
        spare=f.root/'data/afirmaciones/01.csv'
        v1.csvfile(spare,atomic.CLAIM_HEADER,[v1.record('C-041')])
        history={str(p.name):v1.sha(p.read_bytes()) for p in f.paths['TARGET_FILES']}
        orig_support=f.support_path.read_bytes()
        def mutate():
            if action=='alta_no_citada':
                v1.csvfile(spare.with_name('02.csv'),atomic.CLAIM_HEADER,[v1.record('C-042')])
            elif action=='alta_C_duplicada':
                v1.csvfile(spare.with_name('02.csv'),atomic.CLAIM_HEADER,[v1.record('C-032')])
            elif action=='baja_no_citada':spare.unlink()
            elif action=='baja_soporte':f.support_path.unlink()
            elif action=='renombre_misma_cantidad':spare.rename(spare.with_name('02.csv'))
            elif action=='reemplazo_bytes_identicos':
                other=f.root/'replacement.tmp';other.write_bytes(orig_support);other.replace(f.support_path)
            elif action=='symlink_archivo':
                other=f.root/'same-bytes.csv';f.support_path.rename(other);f.support_path.symlink_to(other)
            elif action=='symlink_directorio':
                parent=f.support_path.parent;other=f.root/'catalog-moved';parent.rename(other);parent.symlink_to(other,target_is_directory=True)
            elif action in ('bytes_semanticos','ABA_bytes_semanticos'):
                data=v1.rows(f.support_path.read_bytes());next(x for x in data if x['#']=='C-032')['Fuerza']='desconocida'
                v1.csvfile(f.support_path,atomic.CLAIM_HEADER,data)
            elif action=='intercambio_archivos_mismos_nombres':
                spare_bytes=spare.read_bytes();spare.write_bytes(orig_support);f.support_path.write_bytes(spare_bytes)
            else:raise AssertionError(action)
        def restore():
            if action=='ABA_bytes_semanticos':f.support_path.write_bytes(orig_support)
        hook='_claim_catalog' if phase=='antes_catalogo' else '_generated_claim'
        original=getattr(atomic,hook);done=False
        def interleave(*args,**kwargs):
            nonlocal done
            if done:return original(*args,**kwargs)
            done=True
            if phase=='antes_catalogo':
                mutate()
                try:
                    value=original(*args,**kwargs)
                    result['catalogo_consumido'].append(value[0]['C-032']['Fuerza'])
                    return value
                finally:restore()
            value=original(*args,**kwargs)
            mutate();restore()
            return value
        try:
            with patch.object(atomic,hook,side_effect=interleave):value=f.run()
            result.update(resultado='ACEPTADO',salida=value)
        except Exception as error:result.update(resultado='RECHAZADO',clase=type(error).__name__,error=str(error))
        result['historia_intacta']=history=={str(p.name):v1.sha(p.read_bytes()) for p in f.paths['TARGET_FILES']}
        result['expectativa_cumplida']=result['resultado']==result['esperado']
        if action=='ABA_bytes_semanticos' and phase=='antes_catalogo':
            result['captura_usada_sin_estado_intermedio']=result['catalogo_consumido']==['baja']
    return result

def main():
    tracked=[ROOT/'scripts/build_atomic_cell_claims.py',ROOT/'tests/test_build_atomic_cell_claims.py',V1,
      ROOT/'docs/auditorias/evidencia_independiente_dependencias_celda_explicita_v1_2026-09-27.json',
      ROOT/'docs/auditorias/REVISION_INDEPENDIENTE_DEPENDENCIAS_CELDA_EXPLICITA_V1_2026-09-27.md',
      *atomic.TARGET_FILES,atomic.CORRECTIONS,atomic.MANIFEST,
      *sorted((ROOT/'data/afirmaciones').glob('*.csv'))]
    out={'rol':'REINSPECCION_TECNICA_INDEPENDIENTE_NO_ADJUDICACION_CIENTIFICA',
      'revisor':'/root/revision_residuales/candidatos_editoriales',
      'utc_inicio':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
      'huellas_antes':{str(p.relative_to(ROOT)):v1.sha(p.read_bytes()) for p in tracked},
      'regresion_probe_V1':json.loads(subprocess.check_output([sys.executable,str(V1)],text=True)),
      'adversarios_nuevos':[]}
    actions=['alta_no_citada','alta_C_duplicada','baja_no_citada','baja_soporte','renombre_misma_cantidad',
      'reemplazo_bytes_identicos','symlink_archivo','symlink_directorio','bytes_semanticos',
      'ABA_bytes_semanticos','intercambio_archivos_mismos_nombres']
    for phase in ['antes_catalogo','durante_generacion']:
        for action in actions:out['adversarios_nuevos'].append(scenario(action,phase))
    out['faltantes_ramas_directas']=[]
    for key in ['C-2009','C-2029','C-2472','C-2489']:
        with tempfile.TemporaryDirectory(prefix='revision-celda-v2-missing-') as directory:
            f=v1.Fixture(Path(directory));f.correction(key,'dato FICTICIO [C-999]')
            try:f.run(key);res={'resultado':'ACEPTADO'}
            except Exception as error:res={'resultado':'RECHAZADO','clase':type(error).__name__,'error':str(error)}
            out['faltantes_ramas_directas'].append({'claim_id_ficticio':key,**res})
    # Residual positivo real como condición de control, sin firma inventada.
    out['positivos_residuales_no_corregibles']=[]
    for key in ['C-2472','C-2489']:
        with tempfile.TemporaryDirectory(prefix='revision-celda-v2-positive-') as directory:
            f=v1.Fixture(Path(directory));f.correction(key,'dato FICTICIO [C-032]')
            t=next(x for x in f.targets if x['claim_id']==key)
            residual={k:'' for k in v1.rem.RESIDUAL_HEADER};residual.update({k:v for k,v in t.items() if k in residual})
            residual['contenido_anterior']='dato positivo FICTICIO';residual['contenido_sha256']=atomic._digest(residual['contenido_anterior'])
            v1.csvfile(f.residual_path,v1.rem.RESIDUAL_HEADER,[residual])
            try:f.run(key);res={'resultado':'ACEPTADO'}
            except Exception as error:res={'resultado':'RECHAZADO','clase':type(error).__name__,'error':str(error)}
            out['positivos_residuales_no_corregibles'].append({'claim_id_ficticio':key,**res})
    with tempfile.TemporaryDirectory(prefix='revision-celda-v2-idempotence-') as directory:
        f=v1.Fixture(Path(directory));f.correction('C-2606','dato FICTICIO [C-032]')
        before=inspect_state(f.root)
        with f.context():payload1=atomic.build();payload2=atomic.build()
        out['determinismo_sin_escritura']=payload1==payload2
        out['fixture_intacta_dos_builds']=before==inspect_state(f.root)
        # Materialización sólo del output temporal, para comprobar el punto fijo.
        f.paths['CLAIMS'].write_bytes(payload1[0]);f.paths['MANIFEST'].write_bytes(payload1[1])
        with f.context():payload3=atomic.build()
        out['idempotencia_despues_materializacion_tmp']=payload1==payload3
    out['huellas_despues']={str(p.relative_to(ROOT)):v1.sha(p.read_bytes()) for p in tracked}
    out['v1_codigo_tests_historia_canon_intactos']=out['huellas_antes']==out['huellas_despues']
    out['utc_fin']=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    print(json.dumps(out,ensure_ascii=False,indent=2))

if __name__=='__main__':main()

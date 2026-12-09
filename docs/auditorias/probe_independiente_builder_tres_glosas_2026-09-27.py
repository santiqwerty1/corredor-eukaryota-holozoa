"""Revisión técnica propia del helper nominal de tres glosas, no ciencia.

Sólo escribe fixtures explícitas en TemporaryDirectory. No registra fechas BN,
firmas científicas, fuentes ni ningún objeto canónico.
"""
import ast
import contextlib
import copy
import hashlib
import importlib.util
import io
import json
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from scripts import build_atomic_cell_claims as a

ROOT = a.ROOT
def sha(raw): return hashlib.sha256(raw).hexdigest()
def raw_json(obj): return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
def rh(obj): return sha(raw_json(obj) + b'\n')
def utc(): return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

old = load('independent_retired_regression', ROOT / 'docs/auditorias/probe_independiente_builder_retiradas_2026-09-27.py')
class Fiction(old.Fixture):
    def reset(self):
        super().reset()
        # La ficción general usa la rama de correcciones propias; nunca simula
        # una identidad nominal para obtener una fila científica o documental.
        for key in ['C-2472', 'C-2705', 'C-2706', 'C-2707']:
            self.correction(key, 'viejo [C-029]')
old.Fixture = Fiction
old.v1.Fixture = Fiction
old.v2.v1.Fixture = Fiction

def main():
    proposal_path = ROOT / 'docs/auditorias/PROPUESTA_AUTOR_TRES_GLOSAS_PERKINSELA_2026-09-27.json'
    review_path = ROOT / 'docs/auditorias/revision_independiente_tres_glosas_perkinsela_2026-09-27.json'
    proposal = json.loads(proposal_path.read_text())
    review = json.loads(review_path.read_text())
    assert sha(proposal_path.read_bytes()) == '7315db1c3e597af0052bb7c83872825ae54af6a73df0c3bfa66cee4afbc8f28f'
    assert sha(review_path.read_bytes()) == '76459421e684f2fa9a98eb18fa3ce97ee7430510d80d124399c4d93be5a30e7c'
    deltas = proposal['C_deltas']
    targets = {d['claim_id']: d['target_exact'] for d in deltas}
    expected = {d['claim_id']: d['despues_propuesto'] for d in deltas}
    tablepath = ROOT / deltas[0]['target_exact']['csv_path']
    header, live_table = a._read(tablepath)
    tracked = [ROOT / 'scripts/build_atomic_cell_claims.py', ROOT / 'tests/test_build_atomic_cell_claims.py',
               ROOT / 'scripts/remediate_trace_residuals.py', ROOT / 'scripts/residual_semantic_dispositions.py',
               *a.TARGET_FILES, a.CORRECTIONS, a.MANIFEST, a.SUCCESSIONS, *a._claim_files(),
               proposal_path, review_path, tablepath]
    out = {'revisor': '/root/revision_residuales/candidatos_editoriales', 'inicio_utc': utc(),
           'rol': 'REVISION_TECNICA_LIMITADA_NO_CIENCIA_NI_BUSQUEDAS_BN',
           'huellas_antes': {str(p.relative_to(ROOT)): sha(p.read_bytes()) for p in tracked},
           'casos': [], 'pipelines': [], 'serializacion_errata_revisor': []}
    assert out['huellas_antes']['scripts/build_atomic_cell_claims.py'] == '84d60b0fbbe3882bb5159510fa2b6eba37c5760f700a791d83044dbb52cb255c'
    assert out['huellas_antes']['tests/test_build_atomic_cell_claims.py'] == '32046f8226b81e815a0d3fa429c751d3f8fd40b8cdaa78a231ef06b75832c19d'
    source = (ROOT / 'scripts/build_atomic_cell_claims.py').read_text()
    node = next(n for n in ast.parse(source).body if isinstance(n, ast.FunctionDef) and n.name == '_perkinsela_documentary_claim')
    fragment = ast.get_source_segment(source, node)
    branch = '''    elif target["claim_id"] in {"C-2705", "C-2706", "C-2707"}:
        return _perkinsela_documentary_claim(target, row)
'''
    assert source.count(branch) == 1
    reverted = source.replace(fragment + '\n\n\n', '').replace(branch, '')
    out['reversion_delta_sha256'] = sha(reverted.encode())
    assert out['reversion_delta_sha256'] == '760892c34f00ff582223fcf08e48a6cf46adf2dbd2a3cb65f9da6aa459bbe066'
    def observe(label, fn, status='RECHAZADO'):
        try:
            val = fn()
            result = {'resultado': 'ACEPTADO', 'salida': val}
        except Exception as ex:
            result = {'resultado': 'RECHAZADO', 'clase': type(ex).__name__, 'error': str(ex)}
        result.update(caso=label, esperado=status, expectativa_cumplida=result['resultado'] == status)
        out['casos'].append(result)
        return result
    class Unreadable(dict):
        def __contains__(self, key): raise AssertionError('Consulta inesperada al catálogo')
        def __getitem__(self, key): raise AssertionError('Consulta inesperada al catálogo')
    for d in deltas:
        key = d['claim_id']; target = d['target_exact']; row = d['fila_tabla_prospectiva']
        reviewed = next(r for r in review['objetos'] if r['claim_id'] == key)
        assert reviewed['fila_adjudicada'] == expected[key] and reviewed['target_historico'] == target
        assert rh(target) == d['sha256_target'] == reviewed['sha256_target_sin_lf']
        assert rh(expected[key]) == d['sha256_despues'] == reviewed['sha256_fila_sin_lf']
        out['serializacion_errata_revisor'].append({'claim_id': key,
            'fila_sha256_con_lf': rh(expected[key]), 'fila_sha256_sin_lf': sha(raw_json(expected[key])),
            'target_sha256_con_lf': rh(target), 'target_sha256_sin_lf': sha(raw_json(target)),
            'errata': 'Las claves del operativo anterior dicen sin_lf pero contienen hashes con LF; no se altera el original.'})
        for name, variant in [('viva', live_table[int(target['fila']) - 2]), ('prospectiva', row),
             ('sin_bibliografia', {k: v for k, v in row.items() if k != 'filas'}),
             ('bibliografia_ajena', dict(row, filas='C-9999; BN-999; S999, sin evidencia'))]:
            got = observe(key + '_' + name, lambda variant=variant: a._generated_claim(target, variant, Unreadable()), 'ACEPTADO')
            assert got['salida'] == expected[key]
        for field in target:
            observe(key + '_target_mutado_' + field, lambda field=field: a._perkinsela_documentary_claim(dict(target, **{field: target[field] + ' alterado'}), row))
            observe(key + '_target_omitido_' + field, lambda field=field: a._perkinsela_documentary_claim({k: v for k, v in target.items() if k != field}, row))
        observe(key + '_target_extra', lambda: a._perkinsela_documentary_claim(dict(target, otro='sin revisar'), row))
        for label, changed in [('valor', dict(row, **{target['columna']: 'dato distinto'})),
            ('valor_omitido', {k: v for k, v in row.items() if k != target['columna']}),
            ('identidad', dict(row, **{next(iter(row)): 'Otra asociación'})),
            ('taxon_extra', dict(row, **{'taxón o sistema': 'Otro taxón'})),
            ('dimension_extra', dict(row, magnitud='Otra dimensión')),
            ('primera_columna', {'nueva identidad': 'Otra asociación', **row})]:
            observe(key + '_fila_' + label, lambda changed=changed: a._generated_claim(target, changed, {}))
        got = observe(key + '_orden_claves_target', lambda: a._generated_claim(dict(reversed(list(target.items()))), row, {}), 'ACEPTADO')
        assert got['salida'] == expected[key]
        contaminated = a._generated_claim(target, row, {}); contaminated['Fuerza'] = 'alta ficticia'
        assert observe(key + '_retorno_no_compartido', lambda: a._generated_claim(target, row, {}), 'ACEPTADO')['salida'] == expected[key]
        def corrected(value, refs):
            t = dict(target, _contenido_previo=target['contenido'], contenido=value, contenido_sha256=a._digest(value))
            return a._generated_claim(t, dict(row, **{target['columna']: value}), {r: {'Fuerza': 'baja'} for r in refs})
        for label, value, refs, status in [
            ('propia', 'Ficción [C-032]', ['C-032'], 'ACEPTADO'),
            ('propia_y_BN', 'Ficción [C-032; BN-010]', ['C-032'], 'ACEPTADO'),
            ('rango', 'Ficción [C-032–C-033]', ['C-032', 'C-033'], 'ACEPTADO'),
            ('ausente', 'Ficción [C-999]', [], 'RECHAZADO'),
            ('autocita', 'Ficción [' + key + ']', [key], 'RECHAZADO'),
            ('rango_inverso', 'Ficción [C-033–C-032]', ['C-032', 'C-033'], 'RECHAZADO'),
            ('sin_C', 'Ficción sin C', [], 'RECHAZADO')]:
            got = observe(key + '_correccion_' + label, lambda value=value, refs=refs: corrected(value, refs), status)
            if status == 'ACEPTADO':
                assert got['salida']['Atribución'].startswith('sintesis(') and got['salida']['Fuerza'] == 'baja'
                assert 'C-2839' not in got['salida']['Atribución'] and 'BN-111' not in got['salida']['Fuente']
                if label == 'propia_y_BN': assert 'BN-010' in got['salida']['Fuente']
    # Flujo real del constructor con 813 targets ficticios y las tres identidades
    # documentales exactas. La tabla prospectiva está sólo en /tmp.
    scenarios = [(None, None), ('metadata', None)] + [
        (kind, key) for kind in ['valor', 'target_anotacion', 'residual_sin_revision'] for key in targets]
    scenarios += [('correccion_propia', 'C-2706'), ('correccion_ausente', 'C-2706')]
    for kind, key in scenarios:
        with tempfile.TemporaryDirectory(prefix='ind-three-glosas-pipeline-') as tmp:
            f = Fiction(Path(tmp))
            f.corrected = {k: v for k, v in f.corrected.items() if k not in targets}
            old.v1.csvfile(f.paths['CORRECTIONS'], a.CORRECTION_HEADER, list(f.corrected.values()))
            for nominal, target in targets.items():
                index = f.ids.index(nominal); f.targets[index] = dict(target)
                f.manifest[index] = dict(zip(a.MANIFEST_HEADER, [target['csv_path'], target['fila'], target['columna'],
                    target['contenido_sha256'], target['contenido'], nominal, 'FICTICIA', 'NO_CONFORME', 'No constituye revisión real']))
            temp_table = copy.deepcopy(live_table)
            temp_table[5] = dict(deltas[0]['fila_tabla_prospectiva'])
            if kind == 'valor': temp_table[5][targets[key]['columna']] += ' alterado'
            elif kind == 'target_anotacion': f.targets[f.ids.index(key)]['evidencia_dictamen'] += ' alterado'
            elif kind == 'metadata': temp_table[5]['filas'] = 'C-9999; BN-999; fuentes ajenas'
            elif kind in ['residual_sin_revision', 'correccion_propia', 'correccion_ausente']:
                t = targets[key]; value = 'Ficción [C-999]' if kind == 'correccion_ausente' else 'Ficción [C-032]'
                correction = {k: t[k] for k in ['csv_path', 'fila', 'columna', 'claim_id']}
                correction.update(contenido_previo=t['contenido'], contenido_previo_sha256=t['contenido_sha256'],
                    contenido_corregido=value, contenido_corregido_sha256=a._digest(value),
                    autor_correccion='FICCIÓN', evidencia_correccion='Sin dictamen científico')
                old.v1.csvfile(f.paths['CORRECTIONS'], a.CORRECTION_HEADER, [*f.corrected.values(), correction])
                temp_table[5][t['columna']] = value
                if kind == 'residual_sin_revision':
                    residual = {k: '' for k in old.v1.rem.RESIDUAL_HEADER}
                    residual.update({k: v for k, v in t.items() if k in residual})
                    residual['contenido_anterior'] = t['contenido']
                    old.v1.csvfile(f.residual_path, old.v1.rem.RESIDUAL_HEADER, [residual])
            old.v1.csvfile(f.paths['TARGET_FILES'][0], a.TARGET_HEADER, f.targets[:574])
            old.v1.csvfile(f.paths['TARGET_FILES'][1], a.TARGET_HEADER, f.targets[574:])
            old.v1.csvfile(f.paths['MANIFEST'], a.MANIFEST_HEADER, f.manifest)
            old.v1.csvfile(f.root / deltas[0]['target_exact']['csv_path'], header, temp_table)
            history = {str(p.name): sha(p.read_bytes()) for p in f.paths['TARGET_FILES']}
            try:
                with f.context(): one = a.build(); two = a.build()
                assert one == two
                produced = {r['#']: r for r in old.v1.rows(one[0])}
                for nominal in targets:
                    if kind == 'correccion_propia' and nominal == key:
                        assert produced[nominal]['Atribución'] == 'sintesis(C-032)'
                    else: assert produced[nominal] == expected[nominal]
                f.paths['CLAIMS'].write_bytes(one[0]); f.paths['MANIFEST'].write_bytes(one[1])
                with f.context(): three = a.build()
                result = {'resultado': 'ACEPTADO', 'ids': len(one[2]), 'idempotente_tras_materializar': one == three,
                          'payload_sha256': sha(one[0]), 'mapa_sha256': sha(one[1])}
            except Exception as ex:
                result = {'resultado': 'RECHAZADO', 'clase': type(ex).__name__, 'error': str(ex)}
            status = 'ACEPTADO' if kind in [None, 'metadata', 'correccion_propia'] else 'RECHAZADO'
            result.update(caso=kind, claim_id=key, esperado=status, expectativa_cumplida=result['resultado'] == status,
                          historia_intacta=history == {str(p.name): sha(p.read_bytes()) for p in f.paths['TARGET_FILES']})
            out['pipelines'].append(result)
    with contextlib.redirect_stdout(io.StringIO()) as captured: old.main()
    out['regresion_propia_retiradas_dependencias_carreras'] = json.loads(captured.getvalue())
    oldrows = {r['#']: r for r in old.v1.rows(a.CLAIMS.read_bytes())}
    first = a.build(); second = a.build()
    generated = old.v1.rows(first[0])
    changes = [{'claim_id': r['#'], 'campos': [k for k in r if r[k] != oldrows[r['#']][k]],
                'sha256_antes_con_lf': rh(oldrows[r['#']]), 'sha256_despues_con_lf': rh(r)}
               for r in generated if r != oldrows[r['#']]]
    assert {c['claim_id'] for c in changes} == {'C-2472', *targets}
    for r in generated:
        if r['#'] in targets: assert r == expected[r['#']]
    out['vivo'] = {'dos_builds_identicos': first == second, 'ids': len(first[2]), 'delta': changes,
                   'mapa_intacto': first[1] == a.MANIFEST.read_bytes(), 'payload_sha256': sha(first[0])}
    out['huellas_despues'] = {str(p.relative_to(ROOT)): sha(p.read_bytes()) for p in tracked}
    out['canon_codigo_historia_intactos'] = out['huellas_antes'] == out['huellas_despues']
    out['fin_utc'] = utc()
    print(json.dumps(out, ensure_ascii=False, indent=2))

if __name__ == '__main__': main()

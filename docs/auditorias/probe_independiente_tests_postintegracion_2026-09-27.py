"""Mutantes en memoria de las aserciones posintegración; no muta el corpus.

Los mocks aíslan QUÉ rechazan los tests, no simulan aprobación científica ni
sirven para afirmar que un dato corrupto atraviese el pipeline productivo.
"""
import ast
import copy
import hashlib
import importlib.util
import io
import json
from contextlib import ExitStack
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

from scripts import build_atomic_cell_claims as a

ROOT = a.ROOT
def sha(raw): return hashlib.sha256(raw).hexdigest()
def utc(): return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def parse(raw):
    import csv
    return list(csv.DictReader(io.StringIO(raw.decode())))

def main():
    path = ROOT / 'tests/test_build_atomic_cell_claims.py'
    delta_path = ROOT / 'docs/auditorias/fixtures/delta_tests_32046_a_5fb4_20260927.patch'
    source = path.read_text(); delta = delta_path.read_text()
    assert sha(source.encode()) == '5fb4c802e6aa5fe2643878eb5921391efed2c626863421931b2309da1cd99717'
    assert sha(delta.encode()) == 'b271a376ff7e7c165c332cc17ca5349470dcf554e5fbf72349dd2ce7334d2c3c'
    # Inversión del parche autoral observado, no reconstrucción por memoria.
    before = source; chunks = []; chunk = None
    for line in delta.splitlines():
        if line.startswith('@@'):
            if chunk is not None: chunks.append(chunk)
            chunk = []
        elif line.startswith('***'): continue
        elif chunk is not None: chunk.append(line)
    if chunk is not None: chunks.append(chunk)
    for lines in chunks:
        if not any(x.startswith(('+', '-')) for x in lines): continue
        new = '\n'.join(x[1:] for x in lines if x.startswith((' ', '+'))) + '\n'
        old = '\n'.join(x[1:] for x in lines if x.startswith((' ', '-'))) + '\n'
        assert before.count(new) == 1, new[:100]
        before = before.replace(new, old, 1)
    assert sha(before.encode()) == '32046f8226b81e815a0d3fa429c751d3f8fd40b8cdaa78a231ef06b75832c19d'
    def methods(src):
        tree = ast.parse(src)
        return {c.name + '.' + n.name: ast.get_source_segment(src, n)
                for c in tree.body if isinstance(c, ast.ClassDef)
                for n in c.body if isinstance(n, ast.FunctionDef)}
    previous_methods = methods(before); current_methods = methods(source)
    assert previous_methods.keys() == current_methods.keys()
    changed = [name for name in current_methods if current_methods[name] != previous_methods[name]]
    assert set(changed) == {'AtomicCellClaimTests.test_live_targets_are_one_to_one_and_literal',
                            'AtomicCellClaimTests.test_semantic_corrections_preserve_original_review_evidence'}
    spec = importlib.util.spec_from_file_location('reviewed_author_tests', path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    tracked = [path, delta_path, ROOT / 'scripts/build_atomic_cell_claims.py',
        ROOT / 'scripts/remediate_trace_residuals.py', *a.TARGET_FILES, a.CORRECTIONS,
        a.CLAIMS, a.MANIFEST, a.SUCCESSIONS]
    out = {'revisor': '/root/revision_residuales/candidatos_editoriales', 'inicio_utc': utc(),
        'alcance': 'DELTA_TESTS_NO_CIENCIA_NI_VERIFICACION_GLOBAL',
        'reversion_exacta_sha256': sha(before.encode()), 'metodos_cambiados': changed,
        'huellas_antes': {str(p.relative_to(ROOT)): sha(p.read_bytes()) for p in tracked},
        'casos_live': [], 'casos_correcciones': []}
    real_one = a.build(); real_two = a.build()
    assert real_one == real_two and real_one[0] == a.CLAIMS.read_bytes() and real_one[1] == a.MANIFEST.read_bytes()
    originals = [row for p in a.TARGET_FILES for row in a._read(p)[1]]
    effective = a._apply_corrections(originals)
    claims = parse(real_one[0]); manifests = parse(real_one[1]); successions = a._read(a.SUCCESSIONS)[1]
    retired = set(real_one[2]) & {r['fila_retirada'] for r in successions}
    out['vivo'] = {'ids': len(real_one[2]), 'retiradas': sorted(retired),
                  'activas': len(real_one[2]) - len(retired), 'dos_builds_identicos': True,
                  'C_y_mapa_iguales_canon': True, 'claims_sha256': sha(real_one[0]), 'mapa_sha256': sha(real_one[1])}
    original_tables = {str(p): a._read(p)[1] for p in a.TARGET_FILES}
    class MemoryPath:
        def __init__(self, name, raw): self.name, self.raw = name, raw
        def __str__(self): return self.name
        def read_bytes(self): return self.raw
    def state():
        return {'claims': copy.deepcopy(claims), 'canonical': copy.deepcopy(claims),
                'maps': copy.deepcopy(manifests), 'canonical_maps': copy.deepcopy(manifests),
                'successions': copy.deepcopy(successions), 'ids': list(real_one[2]),
                'effective': copy.deepcopy(effective), 'originals': copy.deepcopy(original_tables)}
    def row(s, key): return next(r for r in s['claims'] if r['#'] == key)
    def canon(s, key): return next(r for r in s['canonical'] if r['#'] == key)
    def target(s, key): return next(r for r in s['effective'] if r['claim_id'] == key)
    def mapping(s, key, canonical=False):
        t = target(s, key)
        return next(r for r in s['canonical_maps' if canonical else 'maps']
                    if all(r[k] == t[k] for k in ['csv_path', 'fila', 'columna']))
    def both_claim(s, key, field, value): row(s, key)[field] = value; canon(s, key)[field] = value
    def both_map(s, key, field, value): mapping(s, key)[field] = value; mapping(s, key, True)[field] = value
    def execute(method, setup, label, expect, group):
        s = state()
        if setup: setup(s)
        claims_path = MemoryPath('CLAIMS', a._csv_bytes(a.CLAIM_HEADER, s['canonical']))
        maps_path = MemoryPath('MANIFEST', a._csv_bytes(a.MANIFEST_HEADER, s['canonical_maps']))
        data = {**s['originals'], 'CLAIMS': s['canonical'], 'MANIFEST': s['canonical_maps'], str(a.SUCCESSIONS): s['successions']}
        try:
            with ExitStack() as stack:
                stack.enter_context(patch.object(a, 'CLAIMS', claims_path))
                stack.enter_context(patch.object(a, 'MANIFEST', maps_path))
                stack.enter_context(patch.object(a, '_read', side_effect=lambda p: ([], copy.deepcopy(data[str(p)]))))
                stack.enter_context(patch.object(a, '_apply_corrections', return_value=s['effective']))
                stack.enter_context(patch.object(a, 'build', return_value=(a._csv_bytes(a.CLAIM_HEADER, s['claims']), a._csv_bytes(a.MANIFEST_HEADER, s['maps']), s['ids'])))
                getattr(mod.AtomicCellClaimTests(method), method)()
            result = {'resultado': 'ACEPTADO'}
        except Exception as ex:
            result = {'resultado': 'RECHAZADO', 'clase': type(ex).__name__, 'error': str(ex)[:1400]}
        result.update(caso=label, esperado=expect, expectativa_cumplida=result['resultado'] == expect)
        out[group].append(result)
    def live(label, setup=None, expect='RECHAZADO'):
        execute('test_live_targets_are_one_to_one_and_literal', setup, label, expect, 'casos_live')
    def corrections(label, setup=None, expect='RECHAZADO'):
        execute('test_semantic_corrections_preserve_original_review_evidence', setup, label, expect, 'casos_correcciones')
    live('baseline_integrado', expect='ACEPTADO')
    live('payload_C_drift', lambda s: row(s, 'C-1996').update(Motivo='alteración ficticia'))
    live('payload_mapa_drift', lambda s: mapping(s, 'C-1996').update(nota_adjudicacion='alteración ficticia'))
    live('816_ids_duplicado', lambda s: s['ids'].__setitem__(0, s['ids'][1]))
    live('815_ids', lambda s: s['ids'].pop())
    live('retirada_adicional', lambda s: s['successions'].append({'fila_retirada': 'C-1996', 'filas_sustitutas': 'C-032'}))
    for key in ['C-1996', 'C-2705', 'C-2813']:
        for field in ['Afirmación', 'Objeto']:
            live(key + '_literal_activa_omitido_' + field, lambda s, key=key, field=field: both_claim(s, key, field, 'omisión ficticia'))
        live(key + '_mapa_sin_ancla', lambda s, key=key: both_map(s, key, 'afirmaciones', 'C-032'))
    for key in sorted(retired):
        for field in ['Atribución', 'Predicado', 'Vigencia']:
            live(key + '_terna_' + field, lambda s, key=key, field=field: both_claim(s, key, field, 'valor ficticio'))
        live(key + '_autosoporte', lambda s, key=key: both_map(s, key, 'afirmaciones', mapping(s, key)['afirmaciones'] + '; ' + key))
        live(key + '_sin_sucesores', lambda s, key=key: both_map(s, key, 'afirmaciones', 'C-032'))
        live(key + '_sin_sucesion', lambda s, key=key: s['successions'].__setitem__(slice(None), [r for r in s['successions'] if r['fila_retirada'] != key]))
    live('retirada_sin_nombres_en_fila', lambda s: (both_claim(s, 'C-2708', 'Afirmación', 'Registro ficticio'), both_claim(s, 'C-2708', 'Objeto', 'Registro ficticio')))
    live('retirada_soporte_otra_retirada', lambda s: both_map(s, 'C-2708', 'afirmaciones', mapping(s, 'C-2708')['afirmaciones'] + '; C-2468'))
    for key in ['C-1996', 'C-2708']:
        live(key + '_mapa_pendiente', lambda s, key=key: both_map(s, key, 'estado_revision', 'PENDIENTE'))
        live(key + '_fuente_vacia', lambda s, key=key: both_claim(s, key, 'Fuente', ''))
    live('limite_no_fija_nota_firmada_fuera_canon_actual', lambda s: both_map(s, 'C-2708', 'nota_adjudicacion', 'alteración ficticia consistente'), 'ACEPTADO')
    corrections('baseline_40', expect='ACEPTADO')
    added = {f'C-{n}' for n in range(2595, 2613)} | {'C-2708', 'C-2709', 'C-2468', 'C-2469', 'C-2474', 'C-2475', 'C-2473'}
    original_by_id = {r['claim_id']: r for r in originals}
    for key in sorted(added):
        corrections(key + '_historia_previa', lambda s, key=key: target(s, key).update(_contenido_previo='alteración ficticia'))
        corrections(key + '_metadato_original', lambda s, key=key: target(s, key).update(evidencia_dictamen='alteración ficticia'))
        corrections(key + '_hash_nuevo_incorrecto', lambda s, key=key: target(s, key).update(contenido_sha256='0' * 64))
    corrections('nueva_correccion_eliminada', lambda s: target(s, 'C-2595').update(contenido_sha256=original_by_id['C-2595']['contenido_sha256']))
    previous = set(r['claim_id'] for r in effective if r['contenido_sha256'] != original_by_id[r['claim_id']]['contenido_sha256']) - added
    for key in sorted(previous):
        corrections(key + '_literal_previo_modificado', lambda s, key=key: target(s, key).update(contenido='alteración ficticia', contenido_sha256=a._digest('alteración ficticia')))
    def consistent_new_literal(s): target(s, 'C-2595').update(contenido='literal ficticio diferente', contenido_sha256=a._digest('literal ficticio diferente'))
    corrections('limite_nuevo_literal_hash_coherente_no_fijado_expediente', consistent_new_literal, 'ACEPTADO')
    out['limites_adjudicacion'] = [
        'Los mutantes aíslan las aserciones de dos tests; aceptar un mutante aquí no demuestra bypass del constructor, firmas o validadores.',
        'Las 25 nuevas correcciones se fijan por conjunto de IDs y preservación del target/hash coherente, no por literal nuevo anclado a expediente independiente.',
        'La igualdad byte a byte es contra canon actual, no un hash externo de su revisión científica; las notas adjudicadas se verifican en contratos separados.',
        'No se modificaron canónicos ni validadores y no se adjudicó ninguna proposición científica.'
    ]
    out['huellas_despues'] = {str(p.relative_to(ROOT)): sha(p.read_bytes()) for p in tracked}
    out['entradas_intactas'] = out['huellas_antes'] == out['huellas_despues']
    out['fin_utc'] = utc()
    print(json.dumps(out, ensure_ascii=False, indent=2))

if __name__ == '__main__': main()

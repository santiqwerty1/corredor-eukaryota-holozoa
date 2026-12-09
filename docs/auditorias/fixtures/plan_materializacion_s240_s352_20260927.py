"""Plan autoral de operaciones exactas, sin escritura canónica ni aprobación.

La fecha de cada sucesión se deja en None: el evaluador del integrador debe
sustituirla por la UTC real al aplicar el lote, no por la hora de esta propuesta.
La salida no incluye otros lotes ni regenera ciencia desde contenedoras.
"""
from __future__ import annotations
import argparse
import copy
import csv
import hashlib
import io
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DIR = 'docs/auditorias/'
EXPECTED = {
    'PROPUESTA_AUTOR_6_CELDAS_S240_S352_V2_2026-09-27.json': '96d36be9adeed056a5c5f6da54321101b2dc25e7ae1bc28cb9258dae0b3e8bfa',
    'PROPUESTA_AUTOR_ADENDA_S240_S352_V2_2026-09-27.json': 'cf00495ba91d037d07c2f8b8ac1b950d58d0c4441b28e05e73a4336333894c58',
    'PROPUESTA_AUTOR_PARTICION_C1581_B_2026-09-27.json': 'ba7c1615d7ca124c7c55f9893b79c1fb40de713df697d1a79e89edf434502c9f',
    'PROPUESTA_AUTOR_PARTICION_C1581_B_V2_2026-09-27.json': 'a63d3847456e23d107a037e97bd7f25bdb9e4b09686cf59f1cc350b1dd2a6b23',
    'PROPUESTA_AUTOR_RETIRADA_SEIS_CONTENEDORES_2026-09-27.json': 'b34d7dde98169a62450fad563004d5712ea7e8355ccd2d0dec6821a37995f00d',
    'ADENDA_AUTOR_DOS_ANCLAS_B_RETIRADAS_2026-09-27.json': 'e771234a51d9f38644781668999471d6dcab9f88dd53bd09c7ab13aae00636c3',
    'adjudicacion_independiente_mapeos_particion_c1581_v2_2026-09-27.json': 'b1cc1c32748321b7ffe6ed70a9ef0ed47966a16d2ca10acba4d2e26ba20e5ef1',
    'PROPUESTA_AUTOR_H83_H84_S240_2026-09-27.json': 'a29a7f0b7d897f3355e725dee2906699a2c6088069254c084ca4d5af036aa265',
}
MAPPING = 'data/auditoria/mapeo_celdas_afirmaciones.csv'
REGISTRY = 'data/auditoria/disposiciones_residuales_semanticas_v1.json'
CORRECTIONS = 'data/auditoria/correcciones_celdas_semanticas_v1.csv'
SUCCESSIONS = 'data/auditoria/sucesiones_afirmaciones.csv'
captured = {}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def rh(row):
    return sha((json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(',', ':'))+'\n').encode())


def read(path):
    raw = (ROOT / path).read_bytes()
    assert path not in captured or captured[path] == raw, ('entrada cambió', path)
    captured[path] = raw
    return raw


def rows(path):
    return list(csv.DictReader(io.StringIO(read(path).decode('utf-8-sig'))))


def load(name):
    raw = read(DIR + name)
    if name in EXPECTED:
        assert sha(raw) == EXPECTED[name], name
    return json.loads(raw)


def op(path, before, after, source, kind='fila'):
    def object_hash(value):
        return None if value is None else sha(value.encode()) if isinstance(value, str) else rh(value)
    return {'ruta': path, 'antes': before, 'despues': after, 'origen': source, 'tipo': kind,
            'sha256_antes': object_hash(before), 'sha256_despues': object_hash(after)}


def row_delta(obj):
    assert rh(obj['antes']) == obj['sha256_antes']
    assert rh(obj['despues']) == obj['sha256_despues']
    return op(obj['ruta'], obj['antes'], obj['despues'], 'delta nominal fijado en propuesta')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--adjudicacion-seis', required=True, help='JSON ajeno con mapeos adjudicados exactos')
    parser.add_argument('--sha-adjudicacion-seis', required=True)
    parser.add_argument('--revision-dos-anclas', required=True, help='Artefacto ajeno de los dos deltas B')
    parser.add_argument('--sha-revision-dos-anclas', required=True)
    parser.add_argument('--revision-hipotesis', required=True)
    parser.add_argument('--sha-revision-hipotesis', required=True)
    args = parser.parse_args()
    names = list(EXPECTED)
    base, adenda, part, part2, six, two_b, maps2 = [load(name) for name in names[:7]]
    hypotheses = load(names[7])
    for path, expected in ((args.adjudicacion_seis, args.sha_adjudicacion_seis),
                           (args.revision_dos_anclas, args.sha_revision_dos_anclas),
                           (args.revision_hipotesis, args.sha_revision_hipotesis)):
        assert sha(read(path)) == expected
    maps6 = json.loads(read(args.adjudicacion_seis))
    assert maps6['propuesta_sha256'] == EXPECTED[names[4]]
    assert maps6['dictamen'] == 'CONFORME_LIMITADO_MAPEOS_NOMINALES'
    assert maps6['revisor'] == '/root/revision_residuales/candidatos_editoriales'
    assert {m['claim_id'] for m in maps6['mapeos']} == {'C-2708', 'C-2709', 'C-2468', 'C-2469', 'C-2474', 'C-2475'}
    nominal_path = DIR + 'dictamenes_independientes_seis_retiradas_b_e_2026-09-27.csv'
    assert sha(read(nominal_path)) == 'c1284bf0246845a55865c9dc945e025d6105d2f70e1be4df415f549264828df6'
    nominal_rows = rows(nominal_path)
    assert len(nominal_rows) == len({r['objeto'] for r in nominal_rows})
    nominal = {r['objeto']: r for r in nominal_rows}
    operations = []
    # Componer únicamente las filas finales. Nunca generar/canonizar la versión
    # compuesta intermedia para luego retirarla.
    claims, claim_originals, claim_routes = {}, {}, {}
    new_ids = {o['fila']['#'] for o in base['C_altas'] + part['C_altas']}
    for sequence, before_key, after_key in (
        (base['C_correcciones'], 'antes', 'despues'),
        (base['C_altas'], None, 'fila'),
        (adenda['C_reemplazos'], 'antes', 'despues'),
        (part['C_reemplazos'], 'antes', 'despues'),
        (part['C_altas'], None, 'fila'),
        (part2['C_reemplazos_desde_v1'], 'antes_v1', 'despues_v2'),
    ):
        for obj in sequence:
            after = copy.deepcopy(obj[after_key]); key = after['#']
            if before_key and key in claims:
                assert claims[key] == obj[before_key], ('cadena C distinta', key)
            elif before_key and key not in new_ids:
                claim_originals.setdefault(key, obj[before_key])
            claims[key], claim_routes[key] = after, obj['ruta']
    for obj in six['registros']:
        key = obj['claim_id']
        assert key not in claims
        claims[key], claim_originals[key], claim_routes[key] = obj['despues_registro'], obj['antes_canonico'], obj['ruta_C']
    assert new_ids == {f'C-{n}' for n in range(2839, 2879)} | {'C-2903', 'C-2904'}
    assert all(claim_routes[key] == 'data/afirmaciones/15.csv' for key in new_ids)
    for key in sorted(claims, key=lambda x: int(x[2:])):
        operations.append(op(claim_routes[key], None if key in new_ids else claim_originals[key], claims[key], 'C final por overlay de propuestas fijadas'))
    assert not {'C-2472', 'C-1664'} & set(claims)

    # Apéndices B/F/A. Las dos anclas adicionales cambian sólo la referencia de
    # primera aparición después de retirar las proyecciones contenedoras.
    b_rows = {}
    for obj in base['B_altas'] + adenda['B_altas_adicionales'] + part['B_altas']:
        row = obj['fila']; label = row['etiqueta preferida']
        assert label not in b_rows and rh(row) == obj['sha256_fila']
        b_rows[label] = copy.deepcopy(row)
    for obj in part['B_reparaciones']:
        label = obj['etiqueta']
        assert b_rows[label] == obj['antes']['fila']
        assert rh(obj['fila_despues']) == obj['sha256_fila_despues']
        b_rows[label] = obj['fila_despues']
    for obj in two_b['B_deltas']:
        label = obj['antes_propuesto']['etiqueta preferida']
        assert b_rows[label] == obj['antes_propuesto']
        assert rh(obj['despues_propuesto']) == obj['sha256_despues']
        adjudicated = nominal['B:' + label]
        assert adjudicated['sha256'] == obj['sha256_despues']
        assert adjudicated['dictamen'] == 'CONFORME_EDITORIAL_LIMITADO'
        b_rows[label] = obj['despues_propuesto']
    operations.extend(row_delta(obj) for obj in base['B_correcciones'] + base['F_correcciones'])
    operations.extend(op('data/apendices/B_entidades.csv', None, row, 'alta B final; anclas reparadas y revisión ajena separada') for row in b_rows.values())
    for obj in base['F_altas'] + base['A_altas']:
        assert rh(obj['fila']) == obj['sha256_fila']
        operations.append(op(obj['ruta'], None, obj['fila'], 'alta fijada en propuesta base'))
    assert sha(read(hypotheses['fuente']['ruta'])) == hypotheses['fuente']['sha256']
    for obj in hypotheses['filas']:
        assert rh(obj['despues']) == obj['sha256_fila']
        assert claims[obj['soporte_C']['#']] == obj['soporte_C']
        adjudicated = nominal['E:' + obj['despues']['clave']]
        assert adjudicated['sha256'] == obj['sha256_fila']
        assert adjudicated['dictamen'] == 'CONFORME_LIMITADO_PASAJE'
        operations.append(op(obj['ruta'], None, obj['despues'], 'H83/H84, registro fiel de C2841/C2842; revisión independiente adjunta'))

    # Tres filas de tabla, cuyos contenidos científicos no se cambian aquí.
    table_rows = {}
    table_originals = {}
    for cell in base['celdas']:
        ident = (cell['csv_path'], int(cell['fila']))
        if ident not in table_rows:
            original = rows(ident[0])[ident[1]-2]
            table_rows[ident] = copy.deepcopy(original); table_originals[ident] = original
        assert table_rows[ident][cell['columna']] == cell['contenido_actual']
        table_rows[ident][cell['columna']] = cell['nuevo_contenido']
    for change in base['metadatos_tablas']:
        ident = (change['ruta'], int(change['fila']))
        assert table_rows[ident][change['columna']] == change['antes']
        table_rows[ident][change['columna']] = change['despues']
    hh = (part['tabla54_fila7']['ruta'], 7)
    assert table_originals[hh] == part['tabla54_fila7']['antes']
    assert part2['tabla54_fila7_delta']['antes_v1'] == part['tabla54_fila7']['despues']
    table_rows[hh] = part2['tabla54_fila7_delta']['despues_v2']
    for ident, after in sorted(table_rows.items()):
        operations.append(op(ident[0], table_originals[ident], after, f'fila {ident[1]} de tabla; seis celdas y metadatos/límite fijados'))

    # Elegir el último objeto de prosa, no aplicar párrafos intermedios que
    # contienen la representación antigua C1581/C2852.
    prose = copy.deepcopy(base['prosa_cambios'])
    for obj in adenda['prosa_reemplazos_de_objeto']:
        assert prose[obj['indice_base']] == obj['antes']
        prose[obj['indice_base']] = obj['despues']
    assert prose[2] == part['prosa_reemplazo']['antes_objeto_propuesto']
    prose[2] = part['prosa_reemplazo']['despues_objeto_propuesto']
    assert prose[2] == part2['prosa_delta']['antes_v1']
    prose[2] = part2['prosa_delta']['despues_v2']
    for obj in prose:
        operations.append(op(obj['ruta'], obj['antes'], obj['despues'], 'prosa/definiciones finales de propuestas revisadas', 'texto'))

    # Disposiciones exactas y sus firmas ajenas; sólo cambia el enlace vacío a
    # revisión por la referencia al artefacto ya existente de ese mismo hash.
    records = {r['claim_id']: copy.deepcopy(r) for r in base['disposiciones_registro_propuestas']}
    records['C-2474'] = copy.deepcopy(adenda['disposicion_C2474_reemplazo']['despues'])
    for obj in part['disposiciones_nuevas_sin_firma']:
        records[obj['registro']['claim_id']] = copy.deepcopy(obj['registro'])
    corrected_rows = {r['claim_id']: copy.deepcopy(r) for r in base['correcciones_celdas_semanticas_propuestas']}
    for item in six['registros']:
        key = item['claim_id']; record = records[key]
        reference = item['celda_y_disposicion_inalteradas']['revision_preexistente']
        assert sha(read(reference['ruta'])) == reference['sha256']
        independent = json.loads(read(reference['ruta']))
        unsigned = {k:v for k,v in record.items() if k != 'revision_independiente'}
        assert rh(unsigned) == independent['disposicion_sha256']
        assert independent['dictamen'] == 'CONFORME'
        assert independent['revisor'] != record['autor']
        record['revision_independiente'] = {k: reference[k] for k in ('ruta', 'sha256')}
        for cid, digest in record['afirmaciones_soporte'].items():
            assert cid in claims and rh(claims[cid]) == digest
        operations.append(op(REGISTRY, None, record, 'disposición exacta + referencia al dictamen ajeno del mismo hash', 'disposicion'))
        correction = corrected_rows[key]
        # El expediente actualizado declara explícitamente su evidencia autoral.
        # No se conserva un enlace obsoleto al expediente anterior.
        correction['evidencia_correccion'] = record['evidencia_autor']['ruta']
        assert correction['contenido_corregido'] == record['contenido_nuevo']
        assert correction['contenido_previo'] == record['contenido_previo']
        operations.append(op(CORRECTIONS, None, correction, 'corrección fijada; enlace mecánico a evidencia_autor de disposición final'))
    c2473 = part2['correccion_celda_alta_prospectiva']
    assert rh(c2473['fila']) == c2473['sha256_fila']
    operations.append(op(CORRECTIONS, None, c2473['fila'], 'corrección C2473 V2 exacta'))

    # Trece archivos: original C1581, seis originales y seis proyecciones no
    # integradas. No se suprime ni reescribe ningún historial existente.
    histories = [part['historial_propuesto']]
    successions = [part['sucesion_prospectiva']['fila']]
    for item in six['registros']:
        histories.extend([item['historial_original'], item['historial_proyeccion_no_integrada']])
        successions.append(item['sucesion_prospectiva'])
    for obj in histories:
        assert sha(obj['contenido_csv_utf8'].encode()) == obj['sha256_bytes']
        operations.append(op(obj['ruta_destino'], None, obj['contenido_csv_utf8'], 'historial completo; distinguir original canónico/proyección no integrada', 'archivo'))
    for row in successions:
        after = copy.deepcopy(row)
        assert after['fecha'] == '__UTC_REAL_DE_INTEGRACION__'
        after['fecha'] = None
        operations.append(op(SUCCESSIONS, None, after, 'fecha None debe recibir UTC real de aplicación, no de propuesta', 'sucesion'))

    # Los dos mapas C1581 y los seis mapas de retirada provienen del revisor.
    for item in maps2['mapeos'] + maps6['mapeos']:
        after = item['fila_adjudicada']
        assert rh(after) == item['sha256_adjudicada']
        matches = [row for row in rows(MAPPING) if all(row[k] == after[k] for k in ('csv_path', 'fila', 'columna'))]
        assert len(matches) == 1
        operations.append(op(MAPPING, matches[0], after, 'adjudicación independiente exacta de mapa; no promoción autoral'))
    for name in ('R0267', 'G_fuente'):
        operations.append(row_delta(part[name]))
    g = part['integracion_material_g']
    assert rh(g['proyeccion_despues']) == g['sha256_proyeccion']
    operations.append(op(g['ruta'], g['antes'], g['proyeccion_despues'], 'proyección estructural G ligada al mismo lote; comprobar con build_material_g_trace tras aplicar'))

    # Precondiciones del estado vivo, sin escribir. Un cambio ajeno no se pisa.
    missing_histories = set()
    for operation in operations:
        path, before, after, kind = (operation[k] for k in ('ruta', 'antes', 'despues', 'tipo'))
        if kind == 'fila':
            current = rows(path)
            header = next(csv.reader(io.StringIO(read(path).decode('utf-8-sig'))))
            assert list(after) == header, ('columnas de fila distintas', path)
            if before is not None:
                assert current.count(before) == 1 or current.count(after) == 1, ('fila anterior no resuelve', path, before)
            else:
                assert current.count(after) <= 1
        elif kind == 'texto':
            current = read(path).decode()
            assert current.count(before) == 1 or current.count(after) == 1, ('texto no único', path)
        elif kind == 'archivo' and (ROOT/path).exists():
            assert read(path).decode() == after, ('historial ya existe con otros bytes', path)
        elif kind == 'archivo':
            missing_histories.add(path)
        elif kind == 'sucesion':
            assert not any(r['fila_retirada'] == after['fila_retirada'] for r in rows(path)), ('sucesión ya presente', path)
        elif kind == 'disposicion':
            registry = json.loads(read(path))
            assert not any(r['claim_id'] == after['claim_id'] for r in registry['disposiciones']), ('disposición ya presente', after['claim_id'])
    assert len({(o['ruta'], o['despues']['#']) for o in operations if o['tipo']=='fila' and o['ruta'].startswith('data/afirmaciones/')}) == len(claims)
    assert all((ROOT/path).read_bytes() == raw for path,raw in captured.items())
    assert all(not (ROOT/path).exists() for path in missing_histories)
    plan = {
        'tipo': 'PLAN_AUTORAL_MATERIALIZACION_S240_S352_SIN_ESCRITURA', 'version': 1,
        'autor': '/root/inspeccion_relojes', 'operaciones': operations,
        'artefactos_fijados': {DIR+n: EXPECTED[n] for n in EXPECTED},
        'revisiones_adicionales': {args.adjudicacion_seis: args.sha_adjudicacion_seis,
                                 args.revision_dos_anclas: args.sha_revision_dos_anclas,
                                 args.revision_hipotesis: args.sha_revision_hipotesis},
        'inputs_sha256': {path:sha(raw) for path,raw in sorted(captured.items())},
        'destinos_historicos_ausentes': sorted(missing_histories),
        'contrato_huellas_operaciones': 'Objetos: SHA256 de JSON UTF-8, claves ordenadas, separadores compactos, ensure_ascii=False y LF final; texto/archivo: bytes UTF-8 exactos; ausencia: null. El hash de sucesión corresponde a fecha=null prospectiva y debe recalcularse tras asignar UTC real.',
        'reservas': {'C_altas': sorted(new_ids,key=lambda x:int(x[2:])), 'S_alta': ['S563'],
                    'H_altas': ['H83', 'H84'],
                    'no_tocados': ['S10', 'C-1664', 'C-2472', 'C-2879–C-2902', 'C-2905–C-2910']},
        'instrucciones_integrador': ['Fusionar las42altas en15.csv en orden numérico junto con reservas del otro lote; no renumerar ni cambiar el orden relativo de filas existentes.',
            'Revalidar antes exactos y hashes inmediatamente antes de aplicar; para sucesiones sustituir None por parámetro UTC real del acto. Nunca reutilizar fecha de propuesta.',
            'No interpretar CONFORME de una disposición como aprobación de censo/global. Conservar estados y firmas ajenas; no crear ninguna propia.',
            'Regenerar derivados después del lote completo. La fila G propuesta es estructural y debe coincidir con la construcción real posterior.',
            'Las correcciones de celdas apuntan mecánicamente a evidencia_autor del expediente final; los valores, autores y rechazos no cambian.',
            'No aplicar parcialmente antes de respetar historia/sucesiones/mapas/ciencia en un mismo plan; no materializar proyecciones no atómicas como C activas.'],
        'pendientes_explicitados': ['La revisión técnica del constructor y su arreglo C2472 es ajena a este plan; sus hallazgos no se soslayan.',
                                  'La integración total requiere lotes raíz reservados, revisión/censo global, regeneración y make verify determinista/idempotente/aislado; este plan no los certifica.'],
        'aprobacion_cientifica_nueva': False, 'canon_escrito': False,
    }
    print(json.dumps(plan,ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()

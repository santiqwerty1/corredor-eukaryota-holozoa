"""Propuesta documental por stdout; no escribe canon ni adjudica ciencia."""
from __future__ import annotations
import copy
import csv
import hashlib
import io
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'scripts'))
from scripts import check_claim_successions as succession
from scripts import audit_semantics
from scripts import residual_semantic_dispositions as dispositions

DIR = 'docs/auditorias/'
BASE = DIR + 'PROPUESTA_AUTOR_6_CELDAS_S240_S352_V2_2026-09-27.json'
ADENDA = DIR + 'PROPUESTA_AUTOR_ADENDA_S240_S352_V2_2026-09-27.json'
PART = DIR + 'PROPUESTA_AUTOR_PARTICION_C1581_B_2026-09-27.json'
PART2 = DIR + 'PROPUESTA_AUTOR_PARTICION_C1581_B_V2_2026-09-27.json'
REVIEW = DIR + 'EVIDENCIA_INDEPENDIENTE_ATOMICIDAD_SEIS_CONTENEDORES_2026-09-27.json'
OUT = DIR + 'PROPUESTA_AUTOR_RETIRADA_SEIS_CONTENEDORES_2026-09-27.json'
EVIDENCE = DIR + 'EVIDENCIA_AUTOR_RETIRADA_SEIS_CONTENEDORES_2026-09-27.json'
MAPPING = 'data/auditoria/mapeo_celdas_afirmaciones.csv'
KEYS = ('C-2708', 'C-2709', 'C-2468', 'C-2469', 'C-2474', 'C-2475')
captured = {}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def rh(row):
    return dispositions.row_hash(row)


def payload(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode()


def read(path):
    raw = (ROOT / path).read_bytes()
    assert path not in captured or captured[path] == raw
    captured[path] = raw
    return raw


def rows(path):
    return list(csv.DictReader(io.StringIO(read(path).decode('utf-8-sig'))))


def csv_payload(header, records):
    return succession._csv_bytes(header, records)


def history(path, row, kind):
    raw = csv_payload(succession.CLAIM_HEADER, [row])
    return {'ruta_destino': path, 'contenido_csv_utf8': raw.decode(),
            'sha256_bytes': sha(raw), 'sha256_fila': rh(row), 'clase': kind,
            'materializado': False}


def main():
    utc = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    review = json.loads(read(REVIEW))
    assert sha(read(REVIEW)) == '9fc8b7fb928fb863af68bf0773404dd991367d52833d1add2c99ce25bf549f4e'
    for name, digest in review['propuestas'].items():
        assert sha(read(DIR + name)) == digest
    base, adenda, part, part2 = [json.loads(read(path)) for path in (BASE, ADENDA, PART, PART2)]
    live = {}
    for path in sorted((ROOT / 'data/afirmaciones').glob('*.csv')):
        for row in rows(str(path.relative_to(ROOT))):
            assert row['#'] not in live
            live[row['#']] = row
    catalog = copy.deepcopy(live)
    for changes, field in ((base['C_correcciones'], 'despues'), (base['C_altas'], 'fila'),
                           (adenda['C_reemplazos'], 'despues'), (part['C_reemplazos'], 'despues'),
                           (part['C_altas'], 'fila'), (part2['C_reemplazos_desde_v1'], 'despues_v2')):
        for change in changes:
            catalog[change[field]['#']] = copy.deepcopy(change[field])
    proposed_records = {x['claim_id']: x for x in base['disposiciones_registro_propuestas']}
    proposed_records['C-2474'] = adenda['disposicion_C2474_reemplazo']['despues']
    for obj in part['disposiciones_nuevas_sin_firma']:
        proposed_records[obj['registro']['claim_id']] = obj['registro']
    originals = {obj['claim_id']: obj for obj in review['objetos']}
    maps = rows(MAPPING)
    records, tests = [], []
    for key in KEYS:
        obj = originals[key]
        assert obj['fila_viva_original'] == live[key]
        assert rh(live[key]) == obj['sha256_fila_viva']
        assert rh(obj['proyeccion_propuesta']) == obj['sha256_proyeccion']
        disposition = proposed_records[key]
        assert dispositions.proposal_hash(disposition) == obj['disposicion_sha256_sin_revision']
        refs = list(disposition['afirmaciones_soporte'])
        assert set(refs) == set(re.findall(r'\bC-\d+\b', disposition['contenido_nuevo']))
        assert set(refs).isdisjoint(KEYS)
        assert all(catalog[ref]['Atribución'] == 'expresa' and rh(catalog[ref]) == digest
                   for ref, digest in disposition['afirmaciones_soporte'].items())
        history_original = history(f'data/auditoria/historial_afirmaciones/{key}_2026-09-27.csv',
                                   live[key], 'ORIGINAL_CANONICO_ANTES_DE_RETIRADA')
        history_projection = history(f'data/auditoria/historial_afirmaciones/{key}_proyeccion_no_integrada_2026-09-27.csv',
                                     obj['proyeccion_propuesta'], 'PROYECCION_PROPUESTA_NO_INTEGRADA_RECHAZADA_POR_ATOMICIDAD')
        refs_text = '; '.join(refs)
        after = {
            '#': key,
            'Afirmación': f'La clave {key} queda retirada como contenedor científico y se conserva como registro documental; sus proposiciones se registran separadamente en {refs_text}.',
            'Sujeto': f'registro {key}', 'Predicado': 'tiene_estado*',
            'Objeto': f'retirado como contenedor; sustitutas {refs_text}',
            'Atribución': 'glosa', 'Fuente': 'n/a', 'Aceptación': 'no evaluado',
            'Fuerza': 'desconocida',
            'Motivo': (f'tiene_estado* relaciona una fila con su estado documental; ejemplo: {key}, retirada como contenedor. '
                       f'El original canónico íntegro, que todavía describía un hueco de consulta, se conserva en {history_original["ruta_destino"]}, '
                       f'con huella de fila {history_original["sha256_fila"]}. La proyección compuesta propuesta se conserva por separado en '
                       f'{history_projection["ruta_destino"]}; nunca se presenta como ciencia previamente integrada. '
                       f'Se preservan todos los componentes y límites de la celda mediante las sustitutas expresas; la consulta {disposition["bn"]} '
                       'y el rechazo histórico no se borran ni se reinterpretan como ausencia científica. '
                       'Esta fila no aporta evidencia, fuerza ni una conclusión científica adicional. Resuelta califica sólo el registro documental de la retirada.'),
            'Resolución': 'resuelta', 'Vigencia': 'superada',
        }
        assert list(after) == succession.CLAIM_HEADER
        catalog[key] = after
        linked_succession = {
            'fila_retirada': key, 'filas_sustitutas': refs_text,
            'motivo': (f'Retirada documental del contenedor cuya proyección científica compuesta fue declarada no atómica; '
                       f'original canónico íntegro en {history_original["ruta_destino"]} (fila SHA-256 {rh(live[key])}); '
                       f'proyección nunca integrada en {history_projection["ruta_destino"]}. '
                       'Las proposiciones expresas y las disposiciones revisadas se conservan sin cambio; no se reutiliza el ID para una de las mitades.'),
            'fecha': '__UTC_REAL_DE_INTEGRACION__',
        }
        location = obj['localizador_celda']
        old_maps = [r for r in maps if all(r[field] == location[field] for field in ('csv_path', 'fila', 'columna'))]
        assert len(old_maps) == 1
        old_map = old_maps[0]
        new_map = copy.deepcopy(old_map)
        new_map.update({'contenido': disposition['contenido_nuevo'], 'contenido_sha256': disposition['sha256_nuevo'],
                        'afirmaciones': refs_text, 'base_semantica': 'cita_en_celda',
                        'estado_revision': 'PENDIENTE_REVISION_INDEPENDIENTE',
                        'nota_adjudicacion': 'Propuesta autoral de mapeo directo a todas las C expresas inline; excluye la clave retirada. Requiere cotejo nominal independiente, sin heredar la revisión del contenido anterior.'})
        if key in {'C-2708', 'C-2468'}:
            review_name = f'revision_independiente_disposicion_{key.lower().replace("-", "")}_particion_c1581_b_2026-09-27.json'
        elif key == 'C-2474':
            review_name = 'revision_independiente_disposicion_c2474_adenda_s240_s352_v2_2026-09-27.json'
        else:
            review_name = f'revision_independiente_disposicion_{key.lower().replace("-", "")}_s240_s352_v2_2026-09-27.json'
        review_path = DIR + review_name
        disposition_review = json.loads(read(review_path))
        assert disposition_review['disposicion_sha256'] == dispositions.proposal_hash(disposition)
        assert disposition_review['dictamen'] == 'CONFORME'
        records.append({
            'claim_id': key, 'ruta_C': 'data/afirmaciones/15.csv', 'antes_canonico': live[key],
            'sha256_antes_canonico': rh(live[key]), 'despues_registro': after, 'sha256_despues_registro': rh(after),
            'historial_original': history_original, 'historial_proyeccion_no_integrada': history_projection,
            'sucesion_prospectiva': linked_succession,
            'mapeo_prospectivo': {'ruta': MAPPING, 'antes': old_map, 'sha256_antes': rh(old_map),
                                  'despues': new_map, 'sha256_despues': rh(new_map), 'revision_independiente': None},
            'celda_y_disposicion_inalteradas': {'localizador': location, 'contenido_nuevo': disposition['contenido_nuevo'],
                'sha256_contenido_nuevo': disposition['sha256_nuevo'], 'componentes': disposition['componentes'],
                'limites_pendientes': disposition['limites_pendientes'],
                'sha256_disposicion_sin_revision': dispositions.proposal_hash(disposition),
                'sha256_objeto_disposicion_propuesto': rh(disposition),
                'soportes': {ref: {'fila': catalog[ref], 'sha256_fila': rh(catalog[ref])} for ref in refs},
                'revision_preexistente': {'ruta': review_path, 'sha256': sha(read(review_path)),
                    'alcance': 'Referencia a revisión exacta ajena preservada, no aprobación de esta retirada ni del mapa nuevo.'}},
            'dictamen_previo_atomicidad': {'ruta': REVIEW, 'sha256': sha(read(REVIEW)),
                                          'dictamen': obj['dictamen_atomicidad'], 'razon': obj['razon']},
            'revision_independiente_nueva': None,
        })
        assert list(csv.DictReader(io.StringIO(history_original['contenido_csv_utf8']))) == [live[key]]
        assert list(csv.DictReader(io.StringIO(history_projection['contenido_csv_utf8']))) == [obj['proyeccion_propuesta']]
        tests.append({'claim_id': key, 'original_csv_roundtrip': True, 'proyeccion_csv_roundtrip': True,
                      'soportes_y_disposicion_inalterados': True, 'todas_C_inline_en_mapa_sin_retirada': True})
    existing_successions = rows('data/auditoria/sucesiones_afirmaciones.csv')
    all_successions = existing_successions + [part['sucesion_prospectiva']['fila']] + [r['sucesion_prospectiva'] for r in records]
    # La hora siguiente sólo permite ensayar un overlay en memoria: no se
    # propone como fecha de integración ni reemplaza los placeholders duraderos.
    trial_successions = copy.deepcopy(all_successions)
    for row in trial_successions:
        if row['fecha'] == '__UTC_REAL_DE_INTEGRACION__':
            row['fecha'] = utc
    trial_inputs = {
        succession.SUCCESSIONS: succession.Snapshot(csv_payload(succession.HEADER, trial_successions), ()),
        Path('data/afirmaciones/overlay.csv'): succession.Snapshot(csv_payload(succession.CLAIM_HEADER, list(catalog.values())), ()),
    }
    succession_result = succession._validate_rows(trial_inputs)
    glosa_findings = []
    audit_semantics.audit_glosa_source_contract(glosa_findings, [r['despues_registro'] for r in records])
    assert not glosa_findings
    dependencies_to_retired = []
    for row in catalog.values():
        if row['#'] in KEYS:
            continue
        refs = set(re.findall(r'\bC-\d+\b', row['Atribución']))
        if refs & set(KEYS):
            dependencies_to_retired.append({'claim_id': row['#'], 'retiradas': sorted(refs & set(KEYS))})
    assert not dependencies_to_retired
    consumers = []
    for directory in ('data/apendices', 'data/tablas', 'docs/secciones'):
        for path in sorted((ROOT / directory).rglob('*')):
            if path.is_file() and path.suffix in {'.csv', '.md'}:
                raw = read(str(path.relative_to(ROOT)))
                for number, line in enumerate(raw.decode('utf-8-sig').splitlines(), 1):
                    found = sorted(set(re.findall(r'\bC-\d+\b', line)) & set(KEYS))
                    if found:
                        consumers.append({'ruta': str(path.relative_to(ROOT)), 'linea': number,
                                          'ids': found, 'texto': line, 'sha256_linea_utf8_lf': sha((line+'\n').encode())})
    evidence = {
        'tipo': 'EVIDENCIA_AUTORAL_DOCUMENTAL_NO_APROBATORIA', 'fecha_utc': utc,
        'autor': '/root/inspeccion_relojes', 'retiradas_propuestas': KEYS,
        'dictamen_ajeno_atomicidad': {'ruta': REVIEW, 'sha256': sha(read(REVIEW))},
        'propuestas_inmutables': {path: sha(read(path)) for path in (BASE, ADENDA, PART, PART2)},
        'ensayos_autorales': tests, 'sucesiones_overlay_en_memoria': {'resultado': succession_result,
            'hora_ficticia_para_sintaxis': utc, 'inscrita_en_canon': False,
            'limite': 'Ensayo documental, no prueba de fecha de transición, original materializado ni ciencia.'},
        'glosas_errores_en_seis_registros': glosa_findings,
        'dependencias_explicitas_en_Atribucion_hacia_seis_retiradas': dependencies_to_retired,
        'menciones_literales_en_apendices_tablas_prosa_vivos': consumers,
        'alcance_busqueda_consumidores': 'IDs explícitos exactos; no promete detectar referencias indirectas o rangos. Targets/residuales/BN/auditorías históricas se preservan, no se eliminan por una coincidencia.',
        'entradas_sha256': {path: sha(raw) for path, raw in sorted(captured.items())},
        'limites': ['No se invocó build global ni se cambiaron sus guardas; d2 tiene revisión técnica separada y una integración completa aún requiere resolver sus incidencias.',
                    'No hubo lecturas primarias nuevas ni cambios en la ciencia; las firmas exactas de soportes/disposiciones no se trasladan a registros o mapas nuevos.',
                    'Los originales y proyecciones se proponen completos, pero no están todavía materializados en historial; las sucesiones conservan placeholder hasta UTC real de integración.',
                    'No se aprueba este paquete, ningún censo, control global o make verify.']}
    proposal = {
        'tipo': 'PROPUESTA_DOCUMENTAL_RETIRADA_SEIS_CONTENEDORES', 'version': 1,
        'autor': '/root/inspeccion_relojes', 'fecha_utc': utc, 'estado': 'PENDIENTE_REVISION_INDEPENDIENTE_NO_INTEGRADA',
        'rama': 'codex/cierre-plan-pendiente', 'evidencia_autor': {'ruta': EVIDENCE, 'sha256': sha(payload(evidence))},
        'orden_overlay': [BASE, ADENDA, PART, PART2, OUT], 'registros': records,
        'instrucciones': ['Mantener intactas las cuatro propuestas antecedentes y todas sus revisiones, incluidas las NC. Esta propuesta sólo sustituye las seis proyecciones contenedoras por registros documentales.',
            'Materializar exactamente original canónico e historia de proyección separados antes de inscribir retiradas. El archivo proyección_no_integrada nunca debe rotularse como canon previo.',
            'No modificar los816targets,410residuales,408BNhistóricas, contenido de las seis celdas, componentes, C expresas, F/B, fuentes ni disposiciones revisadas.',
            'El manifiesto nuevo debe ser adjudicado por un revisor independiente con filas exactas; su estado pendiente no es operativo ni puede promoverlo el autor.',
            'Las sucesiones se anexarán con UTC real de aplicación, sin reescribir entradas previas ni reutilizar IDs; validar previamente ausencia de colisiones y presencia de todos los soportes.',
            'El builder debe conservar las seis glosas completas y no usarlas para dependencias ni Fuerza. No generar nunca la proyección compuesta para incorporarla al registro científico.',
            'Regenerar derivados sólo después de revisar/integrar el delta. La presente comprobación de integridad no sustituye la revisión científica ni técnica ajena.'],
        'consumidores_a_regenerar_no_aprobados': ['registro_afir CSV/Markdown/exports', 'trazabilidad/mapeos derivados', 'censo y matrices que fijan huellas C', 'recuentos y manifest.json'],
        'dictamen_autoral': 'Propuesta y comprobaciones propias; pendiente revisión independiente nominal de historia, seis registros, sucesiones y seis mapas. Sin cierre científico/global.'}
    assert all((ROOT / path).read_bytes() == raw for path, raw in captured.items())
    print(json.dumps({'evidencia': evidence, 'propuesta': proposal,
                      'sha256_evidencia': sha(payload(evidence)), 'sha256_propuesta': sha(payload(proposal))}, ensure_ascii=False))


if __name__ == '__main__':
    main()

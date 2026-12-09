#!/usr/bin/env python3
"""Inspección independiente sin escrituras canónicas; imprime evidencia JSON."""
import csv
import hashlib
import io
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
import audit_semantics as semantics
import audit_full
import build_atomic_cell_claims as builder
import residual_semantic_dispositions as dispositions

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def rh(value):
    return dispositions.row_hash(value)

def norm(value):
    return ' '.join(value.split())

def read_json(name):
    return json.loads((ROOT / 'docs/auditorias' / name).read_text())

def rows(path):
    return list(csv.DictReader(io.StringIO(path.read_text(encoding='utf-8-sig'))))

def main():
    proposal_name = 'PROPUESTA_AUTOR_PARTICION_C1581_B_2026-09-27.json'
    p = read_json(proposal_name)
    base = read_json('PROPUESTA_AUTOR_6_CELDAS_S240_S352_V2_2026-09-27.json')
    adenda = read_json('PROPUESTA_AUTOR_ADENDA_S240_S352_V2_2026-09-27.json')
    catalog = {r['#']: r for f in sorted((ROOT / 'data/afirmaciones').glob('*.csv')) for r in rows(f)}
    live = dict(catalog)
    for e in base['C_altas']:
        catalog[e['fila']['#']] = e['fila']
    for e in base['C_correcciones'] + adenda['C_reemplazos']:
        catalog[e['despues']['#']] = e['despues']
    objects = []
    for e in p['C_reemplazos']:
        cid = e['despues']['#']
        objects.append({'objeto': cid, 'antes_calculado': rh(e['antes']), 'antes_declarado': e['sha256_antes'],
                        'antes_coincide_overlay': catalog[cid] == e['antes'],
                        'despues_calculado': rh(e['despues']), 'despues_declarado': e['sha256_despues'],
                        'fila_despues': e['despues']})
        catalog[cid] = e['despues']
    for e in p['C_altas']:
        objects.append({'objeto': e['fila']['#'], 'despues_calculado': rh(e['fila']),
                        'despues_declarado': e['sha256_fila'], 'fila_despues': e['fila']})
        catalog[e['fila']['#']] = e['fila']
    history = p['historial_propuesto']
    parsed = list(csv.DictReader(io.StringIO(history['contenido_csv_utf8'])))
    history_check = {'sha256_bytes_calculado': sha(history['contenido_csv_utf8'].encode()),
                     'sha256_bytes_declarado': history['sha256_bytes'],
                     'fila_igual_original_vivo': parsed == [live['C-1581']],
                     'sha256_fila': rh(parsed[0]), 'destino_existe': (ROOT / history['ruta_destino']).exists()}
    glosa_errors = []
    semantics.audit_glosa_source_contract(glosa_errors, [catalog[c] for c in ['C-1581', 'C-2851', 'C-2852']])
    target = next(r for f in builder.TARGET_FILES for r in rows(f) if r['claim_id'] == 'C-2473')
    correction_present = [r for r in rows(builder.CORRECTIONS) if r['claim_id'] == 'C-2473']
    table = p['tabla54_fila7']['despues']
    hypothetical = dict(target, _contenido_previo=target['contenido'],
                        _contenido_previo_sha256=target['contenido_sha256'],
                        contenido=table[target['columna']],
                        contenido_sha256=dispositions.cell_hash(table[target['columna']]))
    generated = builder._generated_claim(hypothetical, table, catalog)
    generated_check = {'target_original': target, 'correcciones_vivas': correction_present,
                       'valor_celda_cambio': target['contenido'] != hypothetical['contenido'],
                       'refs_propias_nuevo_valor': builder._claim_refs(hypothetical['contenido']),
                       'resultado_hipotetico_sin_escribir': generated,
                       'campos_distintos_fila_propuesta': [k for k in generated if generated[k] != catalog['C-2473'][k]],
                       'marca_generada_en_propuesta': builder.GENERATED_MARKER in catalog['C-2473']['Motivo'],
                       'alcance': 'Invocación pura; no se materializa corrección ni se ejecuta build sobre un canon modificado.'}
    projected_dispositions = {}
    for wrapped in p['disposiciones_nuevas_sin_firma']:
        record = wrapped['registro']; cid = record['claim_id']
        t = next(r for f in builder.TARGET_FILES for r in rows(f) if r['claim_id'] == cid)
        t = dict(t, contenido=record['contenido_nuevo'], contenido_sha256=record['sha256_nuevo'],
                 _disposicion_semantica=True)
        live_table = rows(ROOT / record['csv_path'])[int(record['fila'])-2]
        amended_table = dict(live_table, **{record['columna']:record['contenido_nuevo']})
        projected_dispositions[cid] = builder._generated_claim(t, amended_table, catalog)
        catalog[cid] = projected_dispositions[cid]
    ordered = sorted(catalog.values(), key=lambda r: int(r['#'].split('-')[1]))
    findings = []
    with patch.object(audit_full, 'load_claims', return_value=(ordered, catalog)):
        audit_full.audit_claims(None, findings)
    related = [x.__dict__ for x in findings if x.code in {'AF120', 'AF121', 'AF131'} and x.key in
               {'C-2473','C-2468','C-2708','C-2850'}]
    bs = []
    for e in p['B_reparaciones']:
        row = e['fila_despues']; label = row['etiqueta preferida']
        hits = [r['#'] for r in ordered if re.search(r'(?<!\w)' + re.escape(label) + r'(?!\w)',
                    ' '.join(v for k, v in r.items() if k not in {'#','Fuente'}))]
        bs.append({'etiqueta': label, 'fila': row, 'sha256_calculado': rh(row),
                   'sha256_declarado': e['sha256_fila_despues'], 'primeras_menciones_literales': hits[:5]})
    # Fuentes leídas por el revisor; extracción nueva, no copia del dictamen autoral.
    paths = {'S240': ROOT / 'fuentes/S240 [2017] Genome sequencing reveals metabolic and cellular interdependence in an.xml',
             'S352': ROOT / 'fuentes/S352 [2013] The Capsaspora genome reveals a complex unicellular prehistory of anim.xml',
             'S352_PDF': ROOT / 'fuentes/S352 [2013] The Capsaspora genome reveals a complex unicellular prehistory of anim.pdf',
             'S352_SI': Path('/tmp/S352-supplement-preparacion-v2-20260927.pdf'),
             'S563': Path('/tmp/S240-ref25-Jackson2016-preparacion-v2-20260927.xml')}
    trees = {k: ET.parse(v).getroot() for k, v in paths.items() if v.suffix == '.xml'}
    passages = {}
    def passage(key, source, locator, text):
        value = norm(text)
        passages[key] = {'fuente': source, 'localizador': locator, 'texto_normalizado': value,
                         'sha256_pasaje': sha(value.encode())}
    for key in ['Par7','Par10']:
        passage('S240_'+key, 'S240', key, ''.join(trees['S240'].find('.//p[@id="'+key+'"]').itertext()))
    passage('S240_Table1', 'S240', 'Table 1, completa y notas', ''.join(trees['S240'].find('.//table-wrap[@id="Tab1"]').itertext()))
    for section in trees['S352'].iter('sec'):
        title = norm(''.join(section.find('title').itertext())) if section.find('title') is not None else ''
        if title == 'Gene repertoire of Capsaspora':
            passage('S352_GeneRepertoire_p4','S352',title+', párrafo hijo directo 4',''.join(section.findall('p')[3].itertext()))
        if title == 'Gene family analysis':
            passage('S352_Methods','S352','Methods, '+title,''.join(section.itertext()))
    for key in ['sec2.1','sec4.2','sec4.4']:
        passage('S563_'+key,'S563',key,''.join(trees['S563'].find('.//sec[@id="'+key+'"]').itertext()))
    for n in [95,96]:
        output = subprocess.check_output(['pdftotext','-f',str(n),'-l',str(n),'-layout',str(paths['S352_SI']),'-'],text=True)
        passage('S352_SI_p'+str(n),'S352_SI','página física e impresa '+str(n),output)
    output = subprocess.check_output(['pdftotext','-f','6','-l','6','-layout',str(paths['S352_PDF']),'-'],text=True)
    passage('S352_PDF_p6','S352_PDF','Fig. 4 y leyenda; página física e impresa 6',output)
    ds = []
    for wrapped in p['disposiciones_nuevas_sin_firma']:
        record = wrapped['registro']
        ds.append({'claim_id':record['claim_id'], 'sha256_sin_revision':dispositions.proposal_hash(record),
                   'declarado':wrapped['sha256_sin_revision'], 'record':record,
                   'soportes_exactos':{k:rh(catalog[k]) == v for k,v in record['afirmaciones_soporte'].items()}})
    unchanged = []
    for r in base['disposiciones_registro_propuestas']:
        if r['claim_id'] in {'C-2709','C-2469','C-2475'}:
            unchanged.append({'claim_id':r['claim_id'], 'sha256_sin_revision':dispositions.proposal_hash(r),
                              'soportes_exactos':{k:rh(catalog[k]) == v for k,v in r['afirmaciones_soporte'].items()},
                              'depende_de_glosas_2851_2852':bool(set(r['afirmaciones_soporte']) & {'C-2851','C-2852'})})
    a = adenda['disposicion_C2474_reemplazo']; r = a['despues']
    unchanged.append({'claim_id':r['claim_id'], 'sha256_sin_revision':dispositions.proposal_hash(r),
                      'soportes_exactos':{k:rh(catalog[k]) == v for k,v in r['afirmaciones_soporte'].items()},
                      'depende_de_glosas_2851_2852':bool(set(r['afirmaciones_soporte']) & {'C-2851','C-2852'})})
    consumers = []
    for key in ['tabla54_fila7','R0267','G_fuente']:
        e = p[key]
        consumers.append({'objeto':key,'ruta':e['ruta'],'fila_despues':e['despues'],
                          'sha256_calculado':rh(e['despues']),'sha256_declarado':e['sha256_despues']})
    for e in p['mapeos_propuestos_no_operativos']:
        consumers.append({'objeto':'mapeo:'+e['despues']['columna'],'ruta':e['ruta'],
                          'fila_despues':e['despues'],'sha256_calculado':rh(e['despues']),
                          'sha256_declarado':e['sha256_despues']})
    expanded_consumers = []
    for folder in ['data/afirmaciones','data/apendices','data/tablas']:
        for path in sorted((ROOT/folder).rglob('*.csv')):
            for number,row in enumerate(rows(path),2):
                matches = {k:[c for c in builder._claim_refs(v) if c in {'C-1581','C-2851','C-2852'}]
                           for k,v in row.items() if v}
                matches = {k:v for k,v in matches.items() if v}
                if matches:
                    expanded_consumers.append({'ruta':str(path.relative_to(ROOT)), 'fila':number,
                                               'coincidencias':matches,'sha256_fila':rh(row)})
    tracked = [proposal_name, 'EVIDENCIA_AUTOR_PARTICION_C1581_B_2026-09-27.json', 'INFORME_AUTOR_PARTICION_C1581_B_2026-09-27.md']
    result = {'revisor':'/root/revision_residuales/candidatos_editoriales','fecha_ejecucion_utc':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
              'archivos_fijos':{f:sha((ROOT/'docs/auditorias'/f).read_bytes()) for f in tracked},
              'scripts':{f:sha((ROOT/'scripts'/f).read_bytes()) for f in ['build_atomic_cell_claims.py','audit_semantics.py','audit_full.py','residual_semantic_dispositions.py']},
              'objetos':objects,'historial':history_check,'glosa_errors':glosa_errors,'C2473_generacion':generated_check,
              'audit_full_overlay':related,'atómicas_disposiciones_proyectadas':projected_dispositions,
              'B':bs,'pasajes':passages,'consumidores_propuestos':consumers,
              'censo_referencias_expandidas_vivas':expanded_consumers,
              'imagen_fig4_reinspeccionada':{'ruta':'/tmp/S352-fig4-review-20260927.png',
                                           'sha256':sha(Path('/tmp/S352-fig4-review-20260927.png').read_bytes())},
              'fuentes':{k:{'ruta_leida':str(v),'sha256':sha(v.read_bytes())} for k,v in paths.items()},
              'disposiciones_nuevas':ds,'otras_disposiciones':unchanged,
              'C2472_intacta':rh(live['C-2472']) == p['preservaciones']['C2472'],
              'C2850_preservada':rh(catalog['C-2850']) == p['preservaciones']['C2850'],
              'tombstone_reconocido_por_audit_full':audit_full.is_auditable_tombstone(catalog['C-1581'])}
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__ == '__main__':
    main()

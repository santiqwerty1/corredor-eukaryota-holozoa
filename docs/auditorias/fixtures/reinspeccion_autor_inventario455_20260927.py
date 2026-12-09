"""Ejecución autoral prospectiva; no integra BN ni firma revisión científica.

Deriva del experimento de inventario451, pero primero ejecuta build() real y
coteja las BN prospectivas con las vivas. Es un experimento de este checkout,
no una nueva puerta de producción. Los únicos archivos que puede generar son
evidencias NUEVAS en el directorio de salida explícito (por defecto /tmp).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import stat
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path('/home/santi/code/corredor-eukaryota-holozoa')
sys.path.insert(0, str(ROOT))
from scripts import remediate_trace_residuals as m

EXPECTED_SCRIPT = '85dfdc2db6e85ee2d4344321e4bfae7059a6f46a490a1d5b9f767e4a244d71c4'
EXPECTED_CENSUS = '8a33be0a189a42fe8a6c4b14ae5e36aa8df9da89aa312c045c6fd99de3c3f355'
EXPECTED_SOURCES = '3750d9fa24ff5e6ed83d6a0a1fa088498d669380579671c6bfb899d03986956f'
PREVIOUS_SOURCES = '62fe8db317f35c6679f79343610a8ebd1e1069944c66769b477742860e2791bc'
INTEGRATION = ROOT / 'docs/auditorias/integracion_fuentes_s10_s352_s517_s563_2026-09-27.json'
PREVIOUS_EVIDENCE = ROOT / 'docs/auditorias/evidencia_reinspeccion_autor_bn_v3_2026-09-27_inventario451.csv'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def fingerprint(row):
    return sha((json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(',', ':')) + '\n').encode())


def utc():
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def identity(path):
    value = path.lstat()
    assert stat.S_ISREG(value.st_mode), str(path)
    return (value.st_dev, value.st_ino, value.st_mode, value.st_size,
            value.st_mtime_ns, value.st_ctime_ns)


def snapshot(paths):
    result = {}
    for path in paths:
        before = identity(path)
        payload = path.read_bytes()
        assert identity(path) == before
        result[str(path.relative_to(ROOT))] = {'sha256': sha(payload), 'identidad': before}
    return result


def canonical_paths():
    return sorted({path for directory in ('data', 'docs/secciones', 'scripts')
                   for path in (ROOT / directory).rglob('*')
                   if path.is_file() and '__pycache__' not in path.parts})


def source_paths():
    return sorted(path for path in (ROOT / 'fuentes').iterdir() if path.is_file())


def inventory(records):
    return sha(('\n'.join('\0'.join((Path(path).name, value['sha256'],
                                     str(value['identidad'][3])))
                          for path, value in records.items()) + '\n').encode())


def parse(raw):
    reader = csv.DictReader(io.StringIO(raw.decode('utf-8-sig')))
    return reader.fieldnames, list(reader)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    assert args.output_dir.is_dir()
    destination = args.output_dir / 'evidencia_autor_bn_prospectivas_inventario455_2026-09-27.json'
    csv_destination = args.output_dir / 'ejecuciones_autor_bn_prospectivas_inventario455_2026-09-27.csv'
    assert not destination.exists() and not csv_destination.exists()
    start = utc()
    canonical_before = snapshot(canonical_paths())
    sources_before = snapshot(source_paths())
    assert len(sources_before) == 455 and inventory(sources_before) == EXPECTED_SOURCES
    assert sha((ROOT / 'scripts/remediate_trace_residuals.py').read_bytes()) == EXPECTED_SCRIPT
    assert sha(m.RESIDUALS.read_bytes()) == EXPECTED_CENSUS
    integration_raw = INTEGRATION.read_bytes()
    integration = json.loads(integration_raw)
    added = {entry['to'] for entry in integration['archivos']}
    assert len(added) == 4
    assert all(sources_before[entry['to']]['sha256'] == entry['sha'] for entry in integration['archivos'])
    old_sources = {key: value for key, value in sources_before.items() if key not in added}
    assert len(old_sources) == 451 and inventory(old_sources) == PREVIOUS_SOURCES
    previous_raw = PREVIOUS_EVIDENCE.read_bytes()
    previous = {row['clave_bn']: row for row in parse(previous_raw)[1]}
    assert len(previous) == 408
    bn_before = {}
    for path in sorted((ROOT / 'data/busquedas_negativas').glob('*.csv')):
        for row in m.read_csv(path)[1]:
            assert row['clave'] not in bn_before
            bn_before[row['clave']] = (path, row)
    assert len(bn_before) == 494
    print(json.dumps({'fase': 'build_real', 'inicio_utc': utc()}), flush=True)
    build_start = utc()
    build_error = None
    try:
        payloads, probes = m.build()
    except RuntimeError as error:
        payloads, probes = {}, {}
        build_error = str(error)
    build_end = utc()
    print(json.dumps({'fase': 'build_terminado', 'fin_utc': build_end, 'error': build_error}), flush=True)
    bn_prospective = {}
    for path, payload in payloads.items():
        if path.parent == ROOT / 'data/busquedas_negativas':
            for row in parse(payload)[1]:
                assert row['clave'] not in bn_prospective
                bn_prospective[row['clave']] = (path, row)
    residuals = m.read_csv(m.RESIDUALS)[1]
    assert len(residuals) == 410
    texts, digest, count = m.source_snapshot()
    assert digest == EXPECTED_SOURCES and count == 455
    index = m.ExactCooccurrenceIndex(texts)
    output, positives, changed = [], [], []
    for offset, residual in enumerate(residuals):
        query_start = utc()
        query = m.nominal_query(residual)
        components = m.nominal_components(query)
        assert len(components) == 3
        matching = [number for number, text in enumerate(texts)
                    if all(component in text for component in components)]
        hits = index.count(components)
        assert hits == len(matching), (residual['claim_id'], hits, matching)
        observed = utc()
        hit_paths = [str(path.relative_to(ROOT)) for number, path in enumerate(source_paths())
                     if number in matching]
        base = {'claim_id_residual': residual['claim_id'], 'consulta_exacta': query,
                'componentes_normalizados': components, 'inicio_consulta_utc': query_start,
                'fecha_ejecucion': observed, 'coincidencias_literal_directo': len(matching),
                'coincidencias_cache': hits, 'artefactos_coincidentes': hit_paths}
        if residual['claim_id'] in m.POSITIVE_CLAIMS:
            positives.append(base)
            if not hits:
                changed.append(base)
            continue
        bn = f'BN-{m.START_BN + offset:03d}'
        path, row = bn_before[bn]
        assert fingerprint(row) == previous[bn]['huella_fila_bn_sha256'], bn
        old_text = ' '.join(row.values())
        assert query in old_text and PREVIOUS_SOURCES in old_text and '(451 artefactos)' in old_text
        if hits:
            changed.append({'clave_bn': bn, **base})
        projected = bn_prospective.get(bn)
        if projected:
            projected_path, new_row = projected
            assert projected_path == path and list(row) == list(new_row)
            new_text = ' '.join(new_row.values())
            assert query in new_text and digest in new_text and '(455 artefactos)' in new_text
            assert m.GENERATED_MARKER in new_text
            assert probes[bn] == (query, hits)
            # El único delta esperado es la descripción del universo consultado.
            expected = {key: value.replace(PREVIOUS_SOURCES, digest).replace('(451 artefactos)', '(455 artefactos)')
                        for key, value in row.items()}
            assert new_row == expected, bn
        else:
            new_row = None
        output.append({'clave_bn': bn, **base, 'csv_bn': str(path.relative_to(ROOT)),
                       'csv_celda': residual['csv_path'], 'fila_celda': residual['fila'],
                       'columna_celda': residual['columna'], 'fila_bn_viva_451': row,
                       'sha256_fila_bn_viva_451': fingerprint(row),
                       'fila_bn_prospectiva_455': new_row,
                       'sha256_fila_bn_prospectiva_455': fingerprint(new_row) if new_row else None,
                       'integrada_en_canon': False})
        if (offset + 1) % 50 == 0:
            print(json.dumps({'consultas_completadas': offset + 1, 'utc': observed}), flush=True)
    assert len(output) == 408 and len(positives) == 2
    assert {row['claim_id_residual'] for row in positives} == m.POSITIVE_CLAIMS
    assert {row['clave_bn'] for row in output}.isdisjoint({'BN-557', 'BN-558'})
    sources_after = snapshot(source_paths())
    assert sources_after == sources_before and inventory(sources_after) == EXPECTED_SOURCES
    canonical_after = snapshot(canonical_paths())
    assert canonical_after == canonical_before
    assert INTEGRATION.read_bytes() == integration_raw and PREVIOUS_EVIDENCE.read_bytes() == previous_raw
    # Segunda pasada de identidades detecta cambios posteriores a la lectura de
    # un archivo temprano; no promete bloqueo transaccional contra un escritor.
    assert snapshot(canonical_paths()) == canonical_before
    assert {str(path.relative_to(ROOT)): identity(path) for path in source_paths()} == {
        path: value['identidad'] for path, value in sources_before.items()}
    finished = utc()
    evidence = {
        'version': 1, 'autor_ejecutor': '/root/inspeccion_relojes (autor; no revisión independiente)',
        'inicio_utc': start, 'fin_utc': finished,
        'estado': 'RESULTADOS_LITERALES_REPRODUCIDOS_PROSPECTIVAMENTE' if not changed and not build_error else 'BLOQUEADO_CAMBIO_O_ERROR',
        'aprobacion_cientifica': False, 'integracion_bn': False,
        'build_real': {'inicio_utc': build_start, 'fin_utc': build_end, 'error': build_error,
                       'sha256_script': EXPECTED_SCRIPT, 'probes': len(probes)},
        'fixture_sha256': sha(Path(__file__).read_bytes()),
        'sha256_censo_residual': EXPECTED_CENSUS,
        'integracion_fuentes': {'ruta': str(INTEGRATION.relative_to(ROOT)), 'sha256': sha(integration_raw)},
        'evidencia_bn451': {'ruta': str(PREVIOUS_EVIDENCE.relative_to(ROOT)), 'sha256': sha(previous_raw)},
        'inventario_antes_y_despues': {'artefactos': count, 'sha256': digest, 'snapshot': sources_before},
        'inputs_antes_y_despues': canonical_before,
        'payloads_build_no_integrados': [{'ruta': str(path.relative_to(ROOT)), 'sha256_antes': sha(path.read_bytes()),
                                          'sha256_prospectivo': sha(payload), 'bytes': len(payload),
                                          'diferente': path.read_bytes() != payload}
                                         for path, payload in sorted(payloads.items())],
        'consultas_bn': output, 'positivos_literales': positives, 'cambios_resultado': changed,
        'limites': [
            'Las horas registran esta ejecución real; las filas455 son payloads prospectivos de build(), no filas canónicas ni ejecuciones anteriores.',
            'Se preservan las408 consultas históricas y sus410 residuales; no se adjudican correcciones semánticas ni se amplía POSITIVE_CLAIMS.',
            'Comparación literal de bytes decodificados UTF-8 con errores ignorados, casefold y blancos: NO extracción PDF/OCR, revisión del contenido científico ni búsqueda semántica.',
            'La caché coincide con all(component in text) para cada consulta; cero no demuestra ausencia de dato o fenómeno.',
            'Snapshot de bytes/identidad/membresía al inicio y final, incluida segunda pasada; no es bloqueo transaccional ni permiso para integrar un estado posterior cambiado.',
            'No se escribió canon, fuentes, fechas, disposiciones, firmas ni revisiones; no representa cierre de controles o segunda revisión.',
        ],
    }
    # Salidas derivadas del experimento, exclusivas y fuera del corpus científico.
    with destination.open('x', encoding='utf-8') as handle:
        json.dump(evidence, handle, ensure_ascii=False, indent=2)
        handle.write('\n')
    fields = ['clave_bn', 'huella_fila_bn_sha256', 'huella_fila_bn_anterior_sha256',
              'clase_fecha', 'fecha_ejecucion', 'revisor_ejecutor', 'claim_id_residual',
              'csv_bn', 'consulta_exacta', 'coincidencias_artefactos', 'artefactos_censados',
              'huella_inventario_fuentes_sha256', 'integrada_en_canon', 'metodo']
    with csv_destination.open('x', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, quoting=csv.QUOTE_ALL, lineterminator='\n')
        writer.writeheader()
        for row in output:
            writer.writerow({'clave_bn': row['clave_bn'], 'huella_fila_bn_sha256': row['sha256_fila_bn_prospectiva_455'],
                'huella_fila_bn_anterior_sha256': row['sha256_fila_bn_viva_451'], 'clase_fecha': 'REINSPECCION',
                'fecha_ejecucion': row['fecha_ejecucion'], 'revisor_ejecutor': evidence['autor_ejecutor'],
                'claim_id_residual': row['claim_id_residual'], 'csv_bn': row['csv_bn'],
                'consulta_exacta': row['consulta_exacta'], 'coincidencias_artefactos': row['coincidencias_literal_directo'],
                'artefactos_censados': count, 'huella_inventario_fuentes_sha256': digest,
                'integrada_en_canon': 'false', 'metodo': 'Payload prospectivo build(); consulta literal directa y caché coincidentes; no ausencia científica ni revisión independiente.'})
    print(json.dumps({'estado': evidence['estado'], 'inicio_utc': start, 'fin_utc': finished,
                      'json': str(destination), 'json_sha256': sha(destination.read_bytes()),
                      'csv': str(csv_destination), 'csv_sha256': sha(csv_destination.read_bytes()),
                      'bn': len(output), 'positivos': positives, 'cambios': changed}, ensure_ascii=False), flush=True)
    return 1 if changed or build_error else 0


if __name__ == '__main__':
    raise SystemExit(main())

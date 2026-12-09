"""Diagnóstico/propuesta autoral: una inscripción operativa por versión BN455.

NO escribe canon. Conserva el snapshot completo observado y prueba sólo en /tmp
la selección explícita de la ejecución independiente posterior ya documentada.
Requiere otra revisión independiente antes de aplicar cualquier retirada.
"""
import csv
import hashlib
import io
import json
import tempfile
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

from scripts import audit_chronology as chronology

ROOT = Path(__file__).resolve().parents[3]
ARCHIVE = 'docs/auditorias/historial_fechas_bn_2881_antes_reparacion_2026-09-27.csv'
AUTHOR = 'docs/auditorias/ejecuciones_autor_bn_prospectivas_inventario455_2026-09-27.csv'
REVIEW = 'docs/auditorias/ejecuciones_revision_independiente_bn455_2026-09-27.csv'
def sha(raw): return hashlib.sha256(raw).hexdigest()
def rows(raw): return list(csv.DictReader(io.StringIO(raw.decode('utf-8'))))
def rh(row): return sha((json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(',', ':')) + '\n').encode())
def utc(): return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def main():
    start = utc(); original = (ROOT / chronology.SEARCH_DATES).read_bytes()
    assert sha(original) == 'ce3d5777ad85dcc134ffb4f67b1edb9dec030b5c61b832dca75e34cce52b15b3'
    assert (ROOT / ARCHIVE).read_bytes() == original
    before = rows(original); lines = original.splitlines(keepends=True)
    assert len(before) == 2881 and len(lines) == 2882
    assert list(before[0]) == chronology.SEARCH_HEADER
    raw_author = (ROOT / AUTHOR).read_bytes(); raw_review = (ROOT / REVIEW).read_bytes()
    assert sha(raw_author) == 'dc73e98141377beec010cf50724238ae1ac43853af1986ddc8487ccffa3d0696'
    assert sha(raw_review) == '9cfbdb2c0deb82789710c1d49063678a36151dfcf21b3c92276a31819da402ae'
    author_rows, review_rows = rows(raw_author), rows(raw_review)
    assert len(author_rows) == len(review_rows) == 408
    observed = chronology.load_search_dates(ROOT)
    assert len(observed.errors) == 408 and not observed.rows
    assert all('metadato temporal duplicado para objeto y huella' in s for s in observed.errors)
    groups = defaultdict(list)
    for index, row in enumerate(before, 2): groups[(row['clave_bn'], row['huella_fila_bn_sha256'])].append((index, row))
    duplicates = {k: v for k, v in groups.items() if len(v) > 1}
    assert len(duplicates) == 408 and all(len(v) == 2 for v in duplicates.values())
    chosen = before[:2065] + before[2473:]
    candidate = b''.join(lines[:2066] + lines[2474:])
    assert rows(candidate) == chosen and len(chosen) == 2473
    bn_files = {}; checks = []
    for index, (author, review, removed, retained) in enumerate(zip(author_rows, review_rows, before[2065:2473], before[2473:]), 2):
        key = removed['clave_bn']; fingerprint = removed['huella_fila_bn_sha256']
        assert (retained['clave_bn'], retained['huella_fila_bn_sha256']) == (key, fingerprint)
        assert author['clave_bn'] == review['clave_bn'] == key
        assert author['huella_fila_bn_sha256'] == review['sha256_fila_prospectiva455'] == fingerprint
        assert author['claim_id_residual'] == review['claim_id']
        assert author['consulta_exacta'] == review['consulta_exacta']
        assert author['artefactos_censados'] == review['artefactos_censados'] == '455'
        assert author['huella_inventario_fuentes_sha256'] == review['inventario_sha256']
        assert author['coincidencias_artefactos'] == review['coincidencias'] == '0'
        assert removed['clase_fecha'] == retained['clase_fecha'] == 'REINSPECCION'
        assert removed['fecha_ejecucion'] == author['fecha_ejecucion']
        assert retained['fecha_ejecucion'] == review['fin_consulta_utc']
        assert chronology.parse_date(removed['fecha_ejecucion']) < chronology.parse_date(retained['fecha_ejecucion'])
        assert chronology.parse_date(review['inicio_consulta_utc']) <= chronology.parse_date(retained['fecha_ejecucion'])
        for reg, evidence, raw in [(removed, AUTHOR, raw_author), (retained, REVIEW, raw_review)]:
            assert reg['evidencia_local'] == evidence and reg['huella_evidencia_sha256'] == sha(raw)
            assert f'fila CSV {index}; clave_bn={key}; claim_id=' in reg['localizador_evidencia']
        if author['csv_bn'] not in bn_files:
            bn_files[author['csv_bn']] = {r['clave']: r for r in rows((ROOT / author['csv_bn']).read_bytes())}
        assert rh(bn_files[author['csv_bn']][key]) == fingerprint
        checks.append({'clave_bn': key, 'huella_bn': fingerprint, 'fila_evidencias_csv': index,
                       'registro_retirar_fila_csv': 2065 + index, 'registro_conservar_fila_csv': 2473 + index,
                       'retirar_fila_sha256_con_lf': rh(removed), 'conservar_fila_sha256_con_lf': rh(retained)})
    trial = {}
    with tempfile.TemporaryDirectory(prefix='autor-cronologia-unica-') as temporary:
        root = Path(temporary)
        for name in sorted({r['evidencia_local'] for r in before}):
            dest = root / name; dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes((ROOT / name).read_bytes())
        registry = root / chronology.SEARCH_DATES; registry.parent.mkdir(parents=True, exist_ok=True)
        registry.write_bytes(candidate)
        loaded = chronology.load_search_dates(root)
        assert not loaded.errors and len(loaded.rows) == 2473
        trial['candidato'] = {'errores': loaded.errors, 'identidades': len(loaded.rows)}
        # Restaurar cualquier duplicado sigue bloqueando; no se toca el validador.
        registry.write_bytes(candidate + lines[2066])
        rejected = chronology.load_search_dates(root)
        assert len(rejected.errors) == 1 and not rejected.rows
        trial['duplicado_reintroducido'] = {'errores': rejected.errors, 'identidades': len(rejected.rows)}
        registry.write_bytes(candidate)
        stale_evidence = root / REVIEW; stale_evidence.write_bytes(raw_review + b'\n')
        rejected = chronology.load_search_dates(root)
        assert len(rejected.errors) == 408 and not rejected.rows
        trial['evidencia_independiente_alterada'] = {'cantidad_errores': len(rejected.errors), 'primero': rejected.errors[0], 'identidades': len(rejected.rows)}
    assert (ROOT / chronology.SEARCH_DATES).read_bytes() == original
    assert (ROOT / ARCHIVE).read_bytes() == original
    print(json.dumps({'tipo': 'ENSAYO_AUTORAL_NO_REVISION_INDEPENDIENTE', 'autor': '/root/revision_residuales/candidatos_editoriales',
        'inicio_utc': start, 'fin_utc': utc(), 'registro_vivo_sha256': sha(original),
        'registro_vivo_filas': len(before), 'duplicados': len(duplicates),
        'errores_vivos': {'cantidad': len(observed.errors), 'primero': observed.errors[0], 'ultimo': observed.errors[-1]},
        'snapshot': {'ruta': ARCHIVE, 'sha256': sha(original), 'bytes': len(original)},
        'candidato': {'filas': len(chosen), 'bytes': len(candidate), 'sha256': sha(candidate),
                      'prefijo_2065_y_cabecera_sha256': sha(b''.join(lines[:2066])),
                      'filas_eliminadas_solo_operativo': 408, 'conservadas_anteriores': 2065, 'conservadas_BN455_independientes': 408},
        'eleccion': 'Las ejecuciones independientes posteriores de la misma versión se eligen explícitamente como única referencia operativa. No es preferencia automática dictada por el contrato ni prueba científica.',
        'pares_cotejados': {'cantidad': len(checks), 'sha256_json_compacto_con_lf': rh(checks), 'primero': checks[0], 'ultimo': checks[-1]},
        'ensayos_temporales': trial, 'canon_y_archivo_intactos': True,
        'cronologia_script_sha256': sha((ROOT / 'scripts/audit_chronology.py').read_bytes()),
        'contrato_sha256': sha((ROOT / 'docs/auditorias/CONTRATO_CRONOLOGIA_CIERRE.md').read_bytes())}, ensure_ascii=False, indent=2))

if __name__ == '__main__': main()

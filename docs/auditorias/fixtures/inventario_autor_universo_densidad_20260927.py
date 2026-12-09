"""Read-only author inventory, not a density/grammar/science approval consumer.

Emits deterministic JSON shards on stdout; never writes canonical data/reviews.
Every template character and every CSV field remains in the population.
"""
from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import io
import json
import re
import stat
import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ORDER = 'docs/order.txt'
INDEX = 'data/table_index.json'
SEGMENTER = 'scripts/build_content_trace.py'
RENDERER = 'scripts/corpus_io.py'
PROMPT = 'docs/C01-PROMPT-INVESTIGACION.md'
CONTRACT = 'docs/auditorias/PROPUESTA_CONTRATO_CENSO_ORACIONES_DENSIDAD_2026-09-27.md'
PLACEHOLDER = re.compile(r'<!-- TABLE:([a-z0-9-]+) -->')


def payload(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')) + '\n'


def sha(raw): return hashlib.sha256(raw).hexdigest()
def object_sha(value): return sha(payload(value).encode())


class Snapshot:
    def __init__(self, root):
        self.root = root.resolve(strict=True)
        self.raw = {}; self.identities = {}

    def path(self, relative):
        p = Path(relative)
        assert not p.is_absolute() and p.as_posix() == relative and '..' not in p.parts
        result = self.root
        for part in p.parts:
            result /= part
            assert not result.is_symlink(), relative
        assert result.resolve(strict=True).is_relative_to(self.root), relative
        return result

    def identity(self, relative):
        s = self.path(relative).stat()
        assert stat.S_ISREG(s.st_mode), relative
        return s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns

    def read(self, relative):
        if relative not in self.raw:
            a = self.identity(relative); raw = self.path(relative).read_bytes()
            assert a == self.identity(relative), relative
            self.raw[relative] = raw; self.identities[relative] = a
        return self.raw[relative]

    def verify(self):
        for p, raw in self.raw.items():
            assert self.identity(p) == self.identities[p], p
            assert self.path(p).read_bytes() == raw, p
            assert self.identity(p) == self.identities[p], p
        for p in self.raw: assert self.identity(p) == self.identities[p], p


def module_from_bytes(snap, path, name):
    mod = types.ModuleType(name); mod.__file__ = str(snap.root / path)
    sys.modules[name] = mod
    try: exec(compile(snap.read(path), path, 'exec'), mod.__dict__)
    finally: del sys.modules[name]
    return mod


class TextCapture:
    def __init__(self, text): self.text = text
    def read_text(self, **kwargs): return self.text


def lines_inventory(relative, text, file_order):
    units = []; offset = byte_offset = 0; fence = None
    for number, raw in enumerate(text.splitlines(keepends=True), 1):
        stripped = raw.strip(); kind = 'texto_no_clasificado_semanticamente'
        found = re.match(r'^(`{3,}|~{3,})(.*)$', stripped)
        if fence:
            if found and found[1][0] == fence[0] and len(found[1]) >= len(fence) and not found[2].strip():
                kind = 'cierre_bloque_codigo'; fence = None
            else: kind = 'contenido_bloque_codigo'
        elif found:
            kind = 'apertura_bloque_codigo'; fence = found[1]
        elif not stripped: kind = 'espacio_estructural'
        elif PLACEHOLDER.fullmatch(stripped): kind = 'placeholder_tabla'
        elif re.match(r'^#{1,6}\s', stripped): kind = 'encabezado'
        elif re.match(r'^(?:[-+*]|\d+[.)])\s', stripped): kind = 'elemento_lista'
        elif re.fullmatch(r'(?:-{3,}|\*{3,}|_{3,})', stripped): kind = 'separador'
        elif stripped.startswith('>'): kind = 'bloque_citado'
        elif stripped.startswith('|'): kind = 'tabla_inline_no_csv'
        elif stripped.startswith('<!--'): kind = 'comentario'
        elif stripped.startswith('<'): kind = 'html_no_clasificado'
        flags = []
        if re.match(r'^\*\*[^*]+\*\*', stripped): flags.append('prefijo_negrita')
        if re.match(r'^(?:Figura|Fig\.|Tabla|Fuente|Fuentes|Nota|Glosa|Ficha)\b', stripped): flags.append('rotulo_lexico_no_adjudicado')
        unit = {'id': f'{file_order:02d}:L{number}', 'ruta': relative, 'orden_archivo': file_order,
                'linea': number, 'localizador': f'L{number}', 'inicio_unicode_archivo': offset,
                'fin_unicode_archivo': offset + len(raw), 'inicio_byte_utf8': byte_offset,
                'fin_byte_utf8': byte_offset + len(raw.encode()), 'literal': raw,
                'sha256_literal_bytes': sha(raw.encode()), 'tipo_observado': kind,
                'marcas_formales_no_dictamen': flags}
        units.append(unit); offset += len(raw); byte_offset += len(raw.encode())
    assert ''.join(x['literal'] for x in units) == text
    assert offset == len(text) and byte_offset == len(text.encode())
    return units, fence


def build(root):
    snap = Snapshot(root)
    initial_members = sorted(p.relative_to(root).as_posix() for p in (root / 'docs/secciones').glob('*.md'))
    order_raw = snap.read(ORDER); order = [x.strip() for x in order_raw.decode().splitlines() if x.strip()]
    assert len(order) == len(set(order)) and set(order) == set(initial_members), 'order/membresía divergente'
    index = json.loads(snap.read(INDEX)); entries = index['tables']
    entry_map = {e['id']: e for e in entries}
    assert len(entry_map) == len(entries)
    csv_paths = [e['csv_path'] for e in entries]
    assert len(set(csv_paths)) == len(csv_paths), 'Alias CSV requiere análisis nominal'
    snap.read(PROMPT); snap.read(CONTRACT)
    script_relative = Path(__file__).resolve().relative_to(root).as_posix()
    snap.read(script_relative)
    parser = module_from_bytes(snap, SEGMENTER, '_inventory_segmenter')
    renderer = module_from_bytes(snap, RENDERER, '_inventory_renderer')
    texts = {p: snap.read(p).decode('utf-8') for p in order}
    table_values = {}; tables = []; all_categories = collections.Counter()
    for entry in entries:
        path = entry['csv_path']; raw = snap.read(path)
        reader = csv.reader(io.StringIO(raw.decode('utf-8'), newline=''))
        rows = []; previous = 0
        for number, cells in enumerate(reader):
            rows.append({'fila_csv_incluida_cabecera': number + 1, 'linea_fisica_inicio': previous + 1,
                         'linea_fisica_fin': reader.line_num, 'sha256_valores': object_sha(cells), 'valores': cells})
            previous = reader.line_num
        assert rows and all(len(r['valores']) == len(rows[0]['valores']) for r in rows), path
        table_values[path] = [r['valores'] for r in rows]
        tables.append({'id_tabla': entry['id'], 'ruta': path, 'sha256_bytes': sha(raw),
                       'bytes': len(raw), 'categoria_indice_observada': entry['category'],
                       'politica_readable_observada': entry['readable_policy'], 'entrada_indice': entry,
                       'filas_datos': len(rows) - 1, 'columnas': len(rows[0]['valores']),
                       'celdas_incluidas_cabeceras': sum(len(r['valores']) for r in rows), 'filas': rows})
        all_categories[entry['category']] += 1
    # Render from the same captured inputs, not live reopens with old hashes.
    renderer.load_index = lambda: json.loads(snap.raw[INDEX])
    renderer.read_csv = lambda path: (table_values[path.relative_to(root).as_posix()][0],
                                      table_values[path.relative_to(root).as_posix()][1:])
    renderer.section_template_paths = lambda: [TextCapture(texts[p]) for p in order]
    templates = []; occurrences = []; blocks = []; baseline_no_c = []
    baseline_ambiguous = []; baseline_count = collections.Counter(); type_counts = collections.Counter()
    for n, path in enumerate(order):
        text = texts[path]; units, unclosed = lines_inventory(path, text, n)
        templates.append({'ruta': path, 'orden': n, 'sha256_bytes': sha(snap.raw[path]),
                          'bytes': len(snap.raw[path]), 'caracteres_unicode': len(text),
                          'fence_abierto_al_final': unclosed, 'unidades_linea': units})
        type_counts.update(u['tipo_observado'] for u in units)
        for occurrence, match in enumerate(PLACEHOLDER.finditer(text)):
            entry = entry_map[match[1]]
            projections = {}
            for mode in ['readable', 'full']:
                projected = renderer.render_placeholder(entry, mode)
                projections[mode] = {'sha256_texto': sha(projected.encode()), 'caracteres': len(projected),
                                     'es_tabla_csv_proyectada': mode == 'full' or entry['readable_policy'] == 'inline'}
                if not projections[mode]['es_tabla_csv_proyectada']:
                    projections[mode]['literal_texto_sintetico'] = projected
            occurrences.append({'id_ocurrencia': f'{n:02d}:TABLE:{occurrence}', 'id_tabla': match[1],
                                'ruta_plantilla': path, 'orden_plantilla': n, 'linea': text.count('\n', 0, match.start()) + 1,
                                'inicio_unicode_archivo': match.start(), 'fin_unicode_archivo': match.end(),
                                'literal': match[0], 'csv_path': entry['csv_path'], 'proyecciones': projections})
        for ordinal, (first, last, kind, block) in enumerate(parser.narrative_blocks(TextCapture(text))):
            is_scientific = bool(parser.SCIENTIFIC_TEMPLATES.fullmatch(Path(path).name))
            skip_prefix = any(block.startswith(prefix) for prefix in parser.EDITORIAL_PREFIXES)
            spans = parser.sentence_spans(block) if kind == 'prosa' else [(0, len(block))]
            diagnostics = parser.sentence_boundary_diagnostics(block) if kind == 'prosa' else []
            pieces = []
            for sentence_number, (a, b) in enumerate(spans, 1):
                piece = block[a:b]; refs = parser.claim_refs(piece)
                skip_unit = parser.editorial_sentence(piece) if kind == 'prosa' else parser.editorial_edge(piece)
                included_current = is_scientific and not skip_prefix and not skip_unit
                item = {'ordinal': sentence_number, 'inicio_unicode_bloque_normalizado': a,
                        'fin_unicode_bloque_normalizado': b, 'literal': piece,
                        'C_lexicas_propias_no_aval': list(refs), 'incluido_filtro_traza_actual': included_current,
                        'editorial_sentence_o_edge_actual': bool(skip_unit)}
                pieces.append(item)
                if included_current:
                    baseline_count[kind] += 1
                    if not refs:
                        baseline_no_c.append({'ruta': path, 'localizador': f'L{first}' if first == last else f'L{first}-L{last}',
                                              'ordinal_oracion': sentence_number, 'tipo': kind,
                                              'literal': piece, 'sha256_texto_lf': sha((piece+'\n').encode()),
                                              'bloque_ambiguo': bool(diagnostics)})
            data = {'id_bloque': f'{n:02d}:B{ordinal}', 'ruta': path, 'orden_archivo': n,
                    'linea_inicio': first, 'linea_fin': last, 'tipo_parser': kind,
                    'literal_normalizado': block, 'sha256_texto_lf': sha((block+'\n').encode()),
                    'base_offsets': 'UNICODE_BLOQUE_NORMALIZADO_NO_ARCHIVO', 'spans_provisionales': pieces,
                    'diagnosticos_fronteras_no_adjudicados': diagnostics,
                    'filtro_nombre_plantilla_actual': is_scientific, 'filtro_prefijo_actual': skip_prefix}
            blocks.append(data)
            if is_scientific and diagnostics: baseline_ambiguous.append(data['id_bloque'])
    observed_ids = [o['id_tabla'] for o in occurrences]
    assert collections.Counter(observed_ids) == collections.Counter(entry_map.keys()), 'Placeholder omitido o duplicado'
    reports = []
    for mode, path in [('readable', 'docs/informe.md'), ('full', 'docs/informe_completo_autocontenido.md')]:
        expected = renderer.render_report(mode).encode(); actual = snap.read(path)
        reports.append({'ruta': path, 'modo': mode, 'sha256_bytes_observados': sha(actual),
                        'sha256_bytes_regenerados_en_memoria': sha(expected), 'bytes_observados': len(actual),
                        'bytes_regenerados': len(expected), 'coincide_con_proyeccion_actual': actual == expected,
                        'no_es_nuevo_universo_canónico': True})
    again = sorted(p.relative_to(root).as_posix() for p in (root / 'docs/secciones').glob('*.md'))
    assert initial_members == again
    snap.verify()
    prompt_lines = snap.raw[PROMPT].decode().splitlines()
    result = {'tipo': 'INVENTARIO_AUTORAL_NO_DICTAMEN', 'version': 1,
              'autor': '/root/revision_residuales/candidatos_editoriales',
              'archivos': [{'ruta':p,'bytes':len(b),'sha256':sha(b)} for p,b in sorted(snap.raw.items())],
              'orden': order, 'membresia_templates': initial_members,
              'literal_densidad': [{'linea':i,'literal':line} for i,line in enumerate(prompt_lines,1) if line.startswith('**Regla de densidad.**')],
              'cuentas': {'plantillas':len(order),'tablas_csv':len(tables),'ocurrencias_placeholder':len(occurrences),
                         'categorias_tablas':dict(all_categories),'tipos_linea':dict(type_counts),
                         'filas_csv_datos':sum(t['filas_datos'] for t in tables),
                         'celdas_csv_con_cabeceras':sum(t['celdas_incluidas_cabeceras'] for t in tables),
                         'bloques_parser_sin_filtros':len(blocks),
                         'bloques_ambiguos_parser_sin_filtros':sum(bool(b['diagnosticos_fronteras_no_adjudicados']) for b in blocks),
                         'bloques_ambiguos_filtro_actual':len(baseline_ambiguous),
                         'fronteras_ambiguas_filtro_actual':sum(len(b['diagnosticos_fronteras_no_adjudicados']) for b in blocks if b['id_bloque'] in baseline_ambiguous),
                         'segmentos_filtro_actual':dict(baseline_count),'segmentos_sin_C_filtro_actual':len(baseline_no_c)},
              'ocurrencias_tabla':occurrences,'cotejo_informes_derivados':reports,
              'bloques_ambiguos_filtro_actual':baseline_ambiguous,'segmentos_sin_C_filtro_actual':baseline_no_c,
              'plantillas':templates,'tablas':tables,'bloques_parser':blocks}
    return result


def shards(result):
    outputs = {}
    # Compact literal rows avoid duplicating every cell as a second prose corpus.
    # Cell identity is table ID, CSV row (header=1), column index (1-based).
    families = [('plantillas', result.pop('plantillas')), ('tablas', result.pop('tablas')),
                ('bloques_parser', result.pop('bloques_parser'))]
    for family, values in families:
        pieces = []
        if family == 'plantillas':
            pieces = values
        elif family == 'tablas':
            for table in values:
                for start in range(0,len(table['filas']),100):
                    pieces.append({**table,'filas':table['filas'][start:start+100],
                                   'intervalo_filas_incluidas':[start+1,min(start+100,len(table['filas']))]})
        else: pieces = values
        batch = []; size = 0; number = 0
        for piece in pieces:
            estimate = len(payload(piece))
            if batch and size+estimate > 140000:
                outputs[f'{family}_{number:03d}.json'] = {'familia':family,'parte':number,'elementos':batch}
                batch=[]; size=0; number+=1
            batch.append(piece); size += estimate
        if batch: outputs[f'{family}_{number:03d}.json'] = {'familia':family,'parte':number,'elementos':batch}
    result['partes'] = [{'ruta_relativa':n,'sha256_bytes':sha(payload(v).encode())} for n,v in outputs.items()]
    outputs['indice.json'] = result
    return outputs


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--root',type=Path,default=ROOT)
    ap.add_argument('--part'); ap.add_argument('--expected-index-sha256'); args=ap.parse_args()
    outputs=shards(build(args.root.resolve()))
    if args.expected_index_sha256:
        assert sha(payload(outputs['indice.json']).encode()) == args.expected_index_sha256, 'Inputs changed between shards'
    if args.part: print(payload(outputs[args.part]),end='')
    else: print(payload({'partes':list(outputs),'huellas':{p:sha(payload(v).encode()) for p,v in outputs.items()}}),end='')


if __name__=='__main__': main()

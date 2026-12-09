"""Independent root adversaries: fictional reviews; writes only temporary cases."""
import copy
import hashlib
import json
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

from scripts import reviewed_sentence_spans as mod

ROOT = Path(__file__).resolve().parents[3]
SOURCE = 'docs/secciones/ficticia.md'
REGISTRY = 'docs/auditorias/registro_ficticio.json'
NOTE = mod.EVIDENCE_DIR + '/contexto_ficticio.txt'
REVIEW = mod.EVIDENCE_DIR + '/revision_ficticia.json'
TEXT = 'Se comparó B. floridanus. [C-001] Otro resultado. [C-002]\n'
HORIZON = '2026-09-27T12:00:00Z'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def utc():
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def make_case(root, code):
    def put(name, data):
        dest = root / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
    put(mod.SEGMENTER, code)
    put(SOURCE, TEXT.encode())
    inventory = mod.capture_inventory(root, [SOURCE])
    block = inventory['bloques'][0]
    assert len(block['fronteras']) == 1
    split = block['texto'].index('Otro resultado.')
    first_end = len(block['texto'][:split].rstrip())
    selected = [
        {'inicio': 0, 'fin': first_end, 'texto': block['texto'][:first_end]},
        {'inicio': split, 'fin': len(block['texto']), 'texto': block['texto'][split:]},
    ]
    proposal = {
        'version': 1, 'inventario_sha256': mod.fingerprint(inventory),
        'bloque': block, 'autor_texto': 'AUTOR FICTICIO RAIZ',
        'autor_propuesta': 'PROPONENTE FICTICIO RAIZ',
        'fecha_version_utc': '2026-09-27T10:00:00Z',
        'elecciones': [{'id_frontera': block['fronteras'][0]['id_frontera'],
                       'alternativa': 'abreviatura',
                       'motivo': 'Caso ficticio: inicial de género, no revisión real.'}],
        'spans_elegidos': selected,
    }
    note = 'EVIDENCIA FICTICIA. La inicial pertenece al nombre del taxón.\n'
    put(NOTE, note.encode())
    review = {
        'version': 1, 'tipo': 'REVISION_FRONTERAS',
        'propuesta_sha256': mod.fingerprint(proposal),
        'revisor': 'REVISOR FICTICIO RAIZ', 'independencia': True,
        'lectura_contextual': True, 'fecha_revision_utc': '2026-09-27T11:00:00Z',
        'dictamen': 'CONFORME_FRONTERAS', 'motivo': 'Ficción nominal para probar el contrato.',
        'evidencias': [{'ruta': NOTE, 'sha256': sha(note.encode()),
                       'inicio': 0, 'fin': len(note)-1, 'fragmento': note[:-1]}],
        'limite': mod.LIMIT,
    }
    registry = {'version': 1, 'inventario_sha256': mod.fingerprint(inventory),
                'entradas': [{'propuesta': proposal, 'revision': {'ruta': REVIEW, 'sha256': ''}}]}
    def flush():
        review['propuesta_sha256'] = mod.fingerprint(proposal)
        payload = mod.canonical_bytes(review)
        put(REVIEW, payload)
        registry['entradas'][0]['revision']['sha256'] = sha(payload)
        put(REGISTRY, mod.canonical_bytes(registry))
    flush()
    return proposal, review, registry, flush


def main():
    start = utc()
    code_path = ROOT / 'scripts/reviewed_sentence_spans.py'
    code = code_path.read_bytes()
    segmenter = (ROOT / mod.SEGMENTER).read_bytes()
    results = []
    cases = ['baseline', 'prose_during_last_read', 'prose_ABA_during_last_read',
             'code_during_last_read', 'missing_text_author', 'missing_proposal_author',
             'missing_reviewer', 'missing_reason']
    for case in cases:
        with tempfile.TemporaryDirectory(prefix='independent-root-frontier-') as tmp:
            root = Path(tmp)
            proposal, review, registry, flush = make_case(root, segmenter)
            if case == 'missing_text_author': proposal['autor_texto'] = 'PENDIENTE'
            if case == 'missing_proposal_author': proposal['autor_propuesta'] = 'n/a'
            if case == 'missing_reviewer': review['revisor'] = 'desconocido'
            if case == 'missing_reason': review['motivo'] = 'pendiente'
            flush()
            original_read = Path.read_bytes
            count = [0]
            mutated = [False]
            def adversarial_read(path):
                result = original_read(path)
                if path == root / NOTE:
                    count[0] += 1
                    if count[0] == 2 and 'during_last_read' in case:
                        target = root / (mod.SEGMENTER if case.startswith('code_') else SOURCE)
                        before = original_read(target)
                        target.write_bytes(before + b'\nCAMBIO DURANTE ULTIMA RELECTURA\n')
                        if 'ABA' in case: target.write_bytes(before)
                        mutated[0] = True
                return result
            try:
                with patch.object(Path, 'read_bytes', adversarial_read):
                    out = mod.consume_reviews(root, [SOURCE], REGISTRY, as_of_utc=HORIZON)
                accepted, error, size = True, None, len(out)
            except mod.SpanReviewError as exc:
                accepted, error, size = False, str(exc), 0
            results.append({'caso': case, 'aceptado': accepted,
                            'debe_aceptar': case == 'baseline',
                            'conforme_esperado': accepted == (case == 'baseline'),
                            'bloques_devueltos': size, 'error': error,
                            'mutacion_ejecutada': mutated[0], 'lecturas_nota': count[0]})
    assert code_path.read_bytes() == code
    assert (ROOT / mod.SEGMENTER).read_bytes() == segmenter
    print(json.dumps({'tipo': 'REVISION_TECNICA_INDEPENDIENTE_FICCIONES_NO_CIENCIA',
                      'revisor': '/root', 'inicio_utc': start, 'fin_utc': utc(),
                      'codigo_sha256': sha(code), 'segmentador_sha256': sha(segmenter),
                      'casos': results, 'canon_intacto': True}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()

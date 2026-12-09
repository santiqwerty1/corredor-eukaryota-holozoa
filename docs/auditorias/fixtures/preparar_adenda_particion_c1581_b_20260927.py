#!/usr/bin/env python3
"""Propuesta autoral: lee el corpus y emite JSON a stdout; nunca escribe canon."""
import copy
import csv
import hashlib
import io
import json
import pathlib
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[3]
UTC = sys.argv[1]
assert re.fullmatch(r'2026-09-27T\d\d:\d\d:\d\dZ', UTC)
P = 'docs/auditorias/'
BASE = P + 'PROPUESTA_AUTOR_6_CELDAS_S240_S352_V2_2026-09-27.json'
ADD = P + 'PROPUESTA_AUTOR_ADENDA_S240_S352_V2_2026-09-27.json'
EVID = P + 'EVIDENCIA_AUTOR_PARTICION_C1581_B_2026-09-27.json'
PROP = P + 'PROPUESTA_AUTOR_PARTICION_C1581_B_2026-09-27.json'
HIST = 'data/auditoria/historial_afirmaciones/C-1581_2026-09-27.csv'

def sha(data):
    return hashlib.sha256(data).hexdigest()

def rh(value):
    return sha((json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')) + '\n').encode())

def th(value):
    return sha((value + '\n').encode())

def payload(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()

def read(path):
    return (ROOT / path).read_bytes()

def rows(path):
    return list(csv.DictReader(io.StringIO(read(path).decode('utf-8-sig'))))

def packed(path, row):
    return {'ruta': path, 'fila': row, 'sha256_fila': rh(row)}

def changed(path, before, after, note):
    return {'ruta': path, 'antes': before, 'sha256_antes': rh(before), 'despues': after,
            'sha256_despues': rh(after), 'alcance': note, 'revision_independiente': None}

base = json.loads(read(BASE))
add = json.loads(read(ADD))
assert sha(read(BASE)) == '96d36be9adeed056a5c5f6da54321101b2dc25e7ae1bc28cb9258dae0b3e8bfa'
assert sha(read(ADD)) == 'cf00495ba91d037d07c2f8b8ac1b950d58d0c4441b28e05e73a4336333894c58'
live = {}
locations = {}
for path in sorted((ROOT / 'data/afirmaciones').glob('*.csv')):
    rel = path.relative_to(ROOT).as_posix()
    for row in rows(rel):
        assert row['#'] not in live
        live[row['#']] = row
        locations[row['#']] = rel
prospective = copy.deepcopy(live)
for item in base['C_correcciones']:
    prospective[item['despues']['#']] = copy.deepcopy(item['despues'])
for item in base['C_altas']:
    prospective[item['fila']['#']] = copy.deepcopy(item['fila'])
for item in add['C_reemplazos']:
    prospective[item['despues']['#']] = copy.deepcopy(item['despues'])
original = live['C-1581']
assert rh(original) == '9bdb1a21bbf293aed15a0e5a71b4bc62ac893567a672da0f7a356d3fd3f0ce16'
assert 'C-2903' not in live and 'C-2904' not in live
old_lines = read('data/afirmaciones/12.csv').splitlines(keepends=True)
original_line = next(line for line in old_lines if line.startswith(b'"C-1581",'))
history_bytes = old_lines[0] + original_line
assert list(csv.DictReader(io.StringIO(history_bytes.decode())))[0] == original

# Reextraer pasajes primarios leídos, sin confundir identidades editoriales.
s352 = next((ROOT / 'fuentes').glob('S352*.xml'))
s563 = pathlib.Path('/tmp/S240-ref25-Jackson2016-preparacion-v2-20260927.xml')
assert sha(s563.read_bytes()) == 'bef0178c91ff7ad19da896857bb861fc1dc2bf60ce02da5a99b7febc2df29094'
primary = []
for source, path, plan in [
    ('S352', s352, [('Gene repertoire of Capsaspora', [4]), ('Gene family analysis', [1])]),
    ('S563', s563, [('DNA Preparation and Sequencing', [1]), ('Genome Assembly', [1])]),
]:
    tree = ET.parse(path).getroot()
    for title, numbers in plan:
        sections = [s for s in tree.iter('sec') if s.find('title') is not None and ''.join(s.find('title').itertext()) == title]
        assert len(sections) == 1
        for n in numbers:
            text = ' '.join(''.join(sections[0].findall('p')[n-1].itertext()).split())
            primary.append({'fuente': source, 'ruta_lectura': str(path), 'sha256_artefacto': sha(path.read_bytes()),
                            'localizador': title + ', párrafo directo ' + str(n), 'pasaje': text,
                            'sha256_pasaje_utf8_sin_LF': sha(text.encode()), 'normalizacion': 'itertext, espacios unificados, sin LF final'})
tree = ET.parse(s352).getroot()
fig = next(f for f in tree.iter('fig') if f.get('id') == 'f4')
caption = ' '.join(''.join(fig.find('caption').itertext()).split())
primary.append({'fuente':'S352','ruta_lectura':str(s352),'sha256_artefacto':sha(s352.read_bytes()),'localizador':'Fig. 4, leyenda completa','pasaje':caption,'sha256_pasaje_utf8_sin_LF':sha(caption.encode())})
si = pathlib.Path('/tmp/S352-supplement-preparacion-v2-20260927.pdf')
si_text = subprocess.check_output(['pdftotext','-f','95','-l','96','-layout',str(si),'-']).decode()
primary.append({'fuente':'S352','ruta_lectura':str(si),'sha256_artefacto':sha(si.read_bytes()),'localizador':'Supplementary Information, Note 5, Other signal transduction systems, páginas físicas e impresas 95–96','pasaje':si_text,'sha256_pasaje_utf8_sin_LF':sha(si_text.encode()),'normalizacion':'salida completa pdftotext -layout, conserva saltos y LF'})

subs = ['C-2843','C-2844','C-2903','C-2904']
c_changes = []
new1581 = dict(original)
new1581.update({
    'Afirmación':'La formulación compuesta original de C-1581 queda retirada del registro científico activo y sustituida por C-2843, C-2844, C-2903 y C-2904.',
    'Sujeto':'registro C-1581', 'Predicado':'tiene_estado*',
    'Objeto':'retirado por no atomicidad; sustitutas C-2843, C-2844, C-2903 y C-2904',
    'Atribución':'glosa','Fuente':'n/a; historial íntegro en ' + HIST + '; fila JSON SHA-256 ' + rh(original),
    'Aceptación':'no evaluado','Fuerza':'desconocida',
    'Motivo':'tiene_estado* relaciona aquí una fila del registro con su estado documental; ejemplo: C-1581, retirada y descompuesta. Se conservan en el historial todos los campos originales, incluidos el sujeto «receptores y ligandos de Hedgehog en Capsaspora y Monosiga» y el objeto «comparación genómica de Suga et al. 2013». No se reutiliza el ID para una quinta proposición científica. Las cuatro posiciones se conservan por organismo y objeto; C-2850 mantiene la contraevidencia contextual, y C-2851 documenta su enlace con el historial.',
    'Resolución':'resuelta','Vigencia':'superada'})
c_changes.append(changed('data/afirmaciones/12.csv', original, new1581, 'Retirada autorizada; resuelta sólo la operación documental, no la ciencia ni su revisión.'))
prospective['C-1581'] = new1581

for cid in ['C-2843','C-2844']:
    before = copy.deepcopy(prospective[cid]); after = dict(before)
    after['Motivo'] += ' El alcance es el genoma de Monosiga analizado y las familias que el estudio pudo anotar; no se extrapola a otros linajes ni constituye un ensayo de función.'
    c_changes.append(changed('data/afirmaciones/15.csv',before,after,'Sólo Motivo: explicitar el límite de la posición conservada.'))
    prospective[cid] = after

new_claims = []
for cid, obj in [('C-2903','receptores'),('C-2904','ligandos')]:
    row = dict(prospective['C-2843' if obj == 'receptores' else 'C-2844'])
    row.update({'#':cid,
        'Afirmación':'El párrafo general de Suga et al. atribuye a Capsaspora owczarzaki la falta de ' + obj + ' del sistema Hedgehog.',
        'Sujeto':'posición textual de Suga et al. sobre ' + obj + ' Hedgehog de Capsaspora owczarzaki',
        'Fuente':'S352 Results, §Gene repertoire of Capsaspora, cuarto párrafo; fragmento original: «Both Capsaspora and M. brevicollis lack receptors and ligands»; el párrafo enumera «Hedgehog»; Methods, §Gene family analysis, «we inferred»',
        'Fuerza':'media',
        'Motivo':'Se conserva una sola posición textual: ' + obj + ' de Capsaspora en el genoma analizado y las familias que el estudio pudo anotar. El método infiere presencia/ausencia por homología; no se extrapola a otros linajes ni se afirma ausencia funcional universal. ' + ('Los componentes nominales Patched y Smoothened se registran por separado en C-2855 y C-2856.' if obj == 'receptores' else 'La falta de identificación de Hh se registra por separado en C-2853; no se deduce esta posición a partir de una ausencia de receptores.'),
        'Resolución':'parcialmente resuelta'})
    prospective[cid] = row
    new_claims.append(packed('data/afirmaciones/15.csv',row))

before = copy.deepcopy(prospective['C-2851']); after = dict(before)
after.update({'Afirmación':'La contraevidencia contextual al componente sobre receptores de Monosiga de la formulación original de C-1581 queda enlazada a su sustituta C-2843 mediante C-2850.',
    'Sujeto':'componente sobre receptores de Monosiga de la formulación original de C-1581', 'Predicado':'tiene_estado*',
    'Objeto':'contraevidencia preservada por C-2850 sobre la sustituta C-2843','Atribución':'glosa',
    'Fuente':'n/a; cotejo documental del original íntegro en ' + HIST + ' (fila SHA-256 ' + rh(original) + ') y de C-2843, C-2845 y C-2850',
    'Fuerza':'desconocida','Motivo':'tiene_estado* expresa aquí un estado documental del enlace. La relación científica cuestionado_por permanece en C-2850, entre la posición textual C-2843 y Patched C-2845; esta glosa no crea otra refutación ni usa la glosa activa C-1581 como premisa científica. La formulación original y la propuesta previa de esta fila se preservan íntegras en sus respectivos historiales/expedientes.','Resolución':'resuelta','Vigencia':'vigente'})
c_changes.append(changed('data/afirmaciones/15.csv',before,after,'Documento de migración del enlace; C2850 no se modifica.'))
prospective['C-2851'] = after
before = copy.deepcopy(prospective['C-2852']); after = dict(before)
after['Motivo'] = after['Motivo'].replace('C-1581 sólo atribuye', 'La formulación original de C-1581 conservada íntegra en ' + HIST + ' sólo atribuye').replace('esta fila no constituye contraevidencia a C-1581 ni la aprueba.', 'esta fila no constituye contraevidencia a esa formulación ni la aprueba; C-1581 activa es ahora una glosa de sucesión.')
c_changes.append(changed('data/afirmaciones/15.csv',before,after,'Sólo Motivo: distinguir versión histórica de glosa activa; proposición documental intacta.'))
prospective['C-2852'] = after

before = copy.deepcopy(prospective['C-2839']); after = dict(before)
after['Motivo'] = before['Motivo'].replace('cierre de huecos y depuración bacteriana.', 'cierre de huecos con Gapfiller e Image, depuración bacteriana, corrección de errores de bases con ICORN y partición de scaffolds con REAPR.')
c_changes.append(changed('data/afirmaciones/15.csv',before,after,'Sólo Motivo; métodos explícitamente empleados en S563, sin cambio de cifra, modalidad o causalidad.'))
prospective['C-2839'] = after

before = copy.deepcopy(live['C-2473']); after = dict(before)
new_limit = 'las posiciones textuales se acotan a los dos genomas analizados; no se extrapolan a otros linajes'
after.update({'Afirmación':'Para familia o sistema «Hedgehog», el campo «límite» tiene el valor literal «' + new_limit + '».',
    'Objeto':'límite: ' + new_limit,
    'Atribución':'sintesis(' + ', '.join(subs) + ')','Fuente':'n/a; dependencias canónicas propuestas ' + ', '.join(subs),
    'Fuerza':'media','Motivo':'Resumen del alcance documental compartido por las cuatro posiciones textuales, no una negativa universal ni una premisa tomada de la glosa C-1581. Se distingue la atribución publicada de la contraevidencia nominal C-2850 y de la cuestión funcional no resuelta. Celda de tabla54, fila7, límite.','Resolución':'parcialmente resuelta'})
c_changes.append(changed('data/afirmaciones/15.csv',before,after,'Reanclar la síntesis a cuatro posiciones científicas, nunca a C1581 glosa.'))
prospective['C-2473'] = after

# Reparación nominal B: cuatro filas conservan bytes, cambian pruebas de ancla;
# HMMER cambia el valor de primera aparición.
b_repairs = []
for item in add['B_altas_adicionales']:
    label = item['fila']['etiqueta preferida']
    if label not in ['Gapfiller','Image','ICORN','REAPR','HMMER']:
        continue
    before = copy.deepcopy(item)
    row = copy.deepcopy(item['fila'])
    cid = 'C-2865' if label == 'HMMER' else 'C-2839'
    row['# de la fila del registro donde aparece por primera vez'] = cid
    fields = {k:v for k,v in prospective[cid].items() if label in v}
    assert fields
    b_repairs.append({'etiqueta':label,'antes':before,'fila_despues':row,'sha256_fila_despues':rh(row),
        'tipo_ancla':'MENCION_LITERAL_C','evidencia_ancla':{'id':cid,'sha256_fila_C':rh(prospective[cid]),'campos':fields},
        'revision_independiente':None})
b_new = []
for item in new_claims:
    cid = item['fila']['#']
    b_new.append(packed('data/apendices/B_entidades.csv',{
        'etiqueta preferida':item['fila']['Sujeto'],'tipo':'hipótesis o posición publicada',
        'sinónimos y grafías alternativas':'n/a','marcas (⚠, ≈, †, [F], [H]) como atributos de la fila':'[H]',
        '# de la fila del registro donde aparece por primera vez':cid}))
b_preserved = [packed('data/apendices/B_entidades.csv',r) for r in rows('data/apendices/B_entidades.csv') if r['# de la fila del registro donde aparece por primera vez']=='C-1581']
assert len(b_preserved)==2
for item in b_preserved:
    assert item['fila']['etiqueta preferida'] in new1581['Motivo']
    item['alcance']='Ancla literal conservada en Motivo de glosa C1581, como etiqueta del original retirado; no prueba científica vigente.'

b_anchors_refreshed=[]
for item in add['B_altas_adicionales']:
    label=item['fila']['etiqueta preferida']
    if label not in ['Illumina HiSeq','SGA','Velvet','SSPACE']:
        continue
    b_anchors_refreshed.append({'fila_B_inalterada':item['fila'],'sha256_fila_B':rh(item['fila']),
        'ancla_C':'C-2839','sha256_fila_C_nueva':rh(prospective['C-2839']),
        'motivo':'La fila B y el término no cambian; la evidencia anterior fija la versión previa de C2839. Se identifica la nueva huella, sin transferir su firma.'})
first_mentions=[]
for label,expected in [(x,'C-2839') for x in ['Illumina HiSeq','SGA','Velvet','SSPACE','Gapfiller','Image','ICORN','REAPR']]+[('HMMER','C-2865')]:
    pattern=re.compile(r'(?<!\w)'+re.escape(label)+r'(?!\w)')
    hits=[cid for cid in sorted(prospective,key=lambda x:int(x[2:])) if any(pattern.search(v) for v in prospective[cid].values())]
    assert hits and hits[0]==expected,(label,hits[:5])
    first_mentions.append({'termino':label,'primera_C':hits[0],'sha256_fila_C':rh(prospective[hits[0]]),'otras_C':hits[1:],'metodo':'coincidencia nominal delimitada sensible a mayúsculas, seguida de cotejo de campo literal; no búsqueda en F como sustituto'})

table_path='data/tablas/12/table-54-12-10-1-repertorio-funcional-localizado.csv'
table_before=next(r for r in rows(table_path) if r['familia o sistema']=='Hedgehog')
table_after=copy.deepcopy(table_before)
for d in base['disposiciones_registro_propuestas']:
    if d['claim_id'] in ['C-2468','C-2469']:
        table_after[d['columna']]=d['contenido_nuevo']
table_after['criterio de presencia/ausencia']='Posiciones textuales separadas por organismo y objeto [C-2843; C-2844; C-2903; C-2904]; contraevidencia contextual de Patched preservada [C-2850].'
table_after['límite']=new_limit
table_after['#']='; '.join(['C-2472','C-2473']+[f'C-{i}' for i in range(2843,2860)]+['C-2903','C-2904'])
table_delta=changed(table_path,table_before,table_after,'Vista prospectiva; C2468 requiere revisión nueva; C2469 mantiene su texto/soportes previos. Otros choanoflagelados y otros holozoos unicelulares, BN331/332, y Metazoa/C2472 intactos. No integrar antes de revisión de las disposiciones.')

map_changes=[]
mapping_path='data/auditoria/mapeo_celdas_afirmaciones.csv'
for old in rows(mapping_path):
    if old['csv_path']==table_path and old['fila']=='7' and old['columna'] in ['criterio de presencia/ausencia','límite']:
        assert th(old['contenido'])==old['contenido_sha256']
        new=copy.deepcopy(old); col=old['columna']; new['contenido']=table_after[col]
        # CellEvidence.content_sha256 fija raw_content + LF, sin normalizar.
        new['contenido_sha256']=th(new['contenido'])
        new['afirmaciones']='; '.join(subs+['C-2850']) if col=='criterio de presencia/ausencia' else 'C-2473'
        new['base_semantica']='propuesta_cotejo_nominal_sucesion_C1581'
        new['estado_revision']='PENDIENTE_REVISION_INDEPENDIENTE'
        new['nota_adjudicacion']='Propuesta autoral no operativa; el revisor debe adjudicar el mapeo exacto. No heredar REVISADA del contenido anterior.'
        map_changes.append(changed(mapping_path,old,new,'No válido operacionalmente hasta adjudicación independiente; no se cambia el contrato del validador.'))

# Narrativa completa del bloque: reemplaza propuesta previa, no archivos vivos.
old_prose=next(x['despues'] for x in add['prosa_reemplazos_de_objeto'] if x['indice_base']==2)
parts=[new1581['Afirmación']+' [C-1581; glosa de registro; original íntegro en '+HIST+']']
for cid in ['C-2843','C-2844','C-2903','C-2904']+[f'C-{i}' for i in range(2845,2860)]:
    row=prospective[cid]
    parts.append(row['Afirmación']+' ['+cid+'; '+row['Fuente']+'; '+row['Atribución']+']')
prose_after=copy.deepcopy(old_prose); prose_after['despues']='\n\n'.join(parts)
prose_after['sha256_despues']=th(prose_after['despues'])
prose_after['alcance']='Partición autorizada; cuatro posiciones y contraevidencia conservadas. No firma de ciencia, glosas o componentes por arrastre.'
prose_delta={'antes_objeto_propuesto':old_prose,'despues_objeto_propuesto':prose_after,'sha256_objeto_antes':rh(old_prose),'sha256_objeto_despues':rh(prose_after),'revision_independiente':None}

# Consumidores estructurales: retirar C1581 como premisa y mantener estados pendientes.
scientific=[f'C-{i}' for i in range(2843,2851)]+[f'C-{i}' for i in range(2853,2879)]+['C-2903','C-2904']
req_path='data/auditoria/requisitos_disposiciones.csv'
req_before=next(r for r in rows(req_path) if r['id_requisito']=='R-0267')
req_after=copy.deepcopy(req_before)
req_after['afirmaciones_exactas']='; '.join(dict.fromkeys([c.strip() for c in req_before['afirmaciones_exactas'].split(';') if c.strip()!='C-1581']+scientific))
req_after['accion']='Pendiente de control y revisión independiente nominal; C1581 es glosa de sucesión, no soporte científico. Se declaran sustitutas y componentes del lote, sin cierre automático ni aprobación de filas ajenas.'
g_path='data/apendices/G_material_no_encajado.csv'
g_before=next(r for r in rows(g_path) if r['material']=='repertorio preanimal')
g_after=copy.deepcopy(g_before)
g_after['#']='C-1559–C-1580; C-1582–C-1605; C-2843–C-2850; C-2853–C-2878; C-2903; C-2904'
g_after['fuente y localizador']='S127; S134; S147; C-1559–C-1580; C-1582–C-1605; S352 Results, §Gene repertoire of Capsaspora, cuarto párrafo; Fig. 4 y Supplementary Information, Note 5, §§Seven transmembrane receptors and G protein signaling y Other signal transduction systems, pp.94–96; C-2843–C-2850; C-2853–C-2878; C-2903; C-2904'
gtrace_path='data/auditoria/integracion_material_g.csv'
gtrace_before=next(r for r in rows(gtrace_path) if r['fila_g']=='8')
stream=io.StringIO(newline=''); w=csv.DictWriter(stream,fieldnames=list(g_after),quoting=csv.QUOTE_ALL,lineterminator='\n');w.writerow(g_after)
gtrace_after=copy.deepcopy(gtrace_before)
gtrace_after['sha256_fila_g']=sha(stream.getvalue().encode())
gtrace_after['afirmaciones_declaradas']='; '.join([f'C-{i}' for i in range(1559,1606) if i!=1581]+scientific)

def contains_c1581(text):
    if re.search(r'\bC-1581\b',text): return True
    return any(int(a)<=1581<=int(b) for a,b in re.findall(r'\bC-(\d+)\s*[–-]\s*C-(\d+)\b',text))

consumer_inventory=[]
for directory,pattern in [('data','*.csv'),('docs/secciones','*.md'),('exports','*.csv')]:
    for path in sorted((ROOT/directory).rglob(pattern)):
        raw=path.read_text(encoding='utf-8-sig')
        if not contains_c1581(raw): continue
        rel=path.relative_to(ROOT).as_posix()
        hits=[{'linea_fisica':i,'texto':t} for i,t in enumerate(raw.splitlines(),1) if contains_c1581(t)]
        if '/entradas_congeladas_' in rel or '/procedencia_afirmaciones_' in rel or '/celdas_no_conformes_' in rel or '/residuales_trazabilidad_' in rel:
            action='HISTORICO_PRESERVAR; no reescribir firmas/consulta previa'
        elif 'claims-' in path.name or rel.startswith('exports/'):
            action='DERIVADO_REGENERAR_TRAS_INTEGRACION_REVISADA; no sustituir firmas'
        else: action='CONSUMIDOR_ACTIVO_COTEJADO; delta nominal o preservación explícita en propuesta'
        consumer_inventory.append({'ruta':rel,'sha256_archivo':sha(path.read_bytes()),'coincidencias':hits,'disposicion':action})
consumer_json=[]
for path in sorted((ROOT/'data/auditoria').glob('*.json')):
    raw=path.read_text(encoding='utf-8')
    if contains_c1581(raw):
        consumer_json.append({'ruta':path.relative_to(ROOT).as_posix(),'sha256_archivo':sha(path.read_bytes()),'disposicion':'CONGELACION_O_REGISTRO_DATADO; inspeccionar vigencia al integrar, preservar versión y firmas previas; no reescritura por sustitución textual'})

evidence={'tipo':'EVIDENCIA_AUTORAL_NO_APROBATORIA','autor':'/root/inspeccion_relojes','fecha_utc':UTC,
    'autorizacion':'Partición de C1581 autorizada por usuario y comunicada por raíz; reserva C2903/C2904 confirmada. No es autorización para autoaprobar ciencia.',
    'contrato':{'ruta':P+'PROTOCOLO_SUCESIONES_AFIRMACIONES.md','sha256':sha(read(P+'PROTOCOLO_SUCESIONES_AFIRMACIONES.md'))},
    'base':{'ruta':BASE,'sha256':sha(read(BASE))},'adenda_previa':{'ruta':ADD,'sha256':sha(read(ADD))},
    'dictamenes_previos_preservados':[{'ruta':P+name,'sha256':sha(read(P+name))} for name in ['REVISION_INDEPENDIENTE_PROPUESTA_S240_S352_V2_2026-09-27.md','dictamenes_independientes_propuesta_s240_s352_v2_2026-09-27.csv','ADDENDUM_INDEPENDIENTE_ADENDA_S240_S352_V2_2026-09-27.md','dictamenes_independientes_adenda_s240_s352_v2_2026-09-27.csv']],
    'original':packed('data/afirmaciones/12.csv',original),
    'historial_propuesto':{'ruta_destino':HIST,'contenido_csv_utf8':history_bytes.decode(),'sha256_bytes':sha(history_bytes),'sha256_fila':rh(original),'materializado':False},
    'pasajes_primarios_releidos':primary,
    'visual':{'ruta':'/tmp/S352-fig4-review-20260927.png','sha256':sha(pathlib.Path('/tmp/S352-fig4-review-20260927.png').read_bytes()),'observacion':'Fig4 p6: Patched/Dispatched y Hedge/Hog grises con contorno punteado; lectura con leyenda, no función demostrada.'},
    'particion':[{'sustituta':cid,'organismo':'Monosiga brevicollis' if cid in ['C-2843','C-2844'] else 'Capsaspora owczarzaki','objeto':'receptores' if cid in ['C-2843','C-2903'] else 'ligandos','sha256_fila':rh(prospective[cid])} for cid in subs],
    'filas_cambiadas':c_changes,'C_altas':new_claims,'B_cinco':b_repairs,'B_altas':b_new,'B_C1581_preservadas':b_preserved,
    'B_otras_cuatro_anclas_con_nueva_huella_C':b_anchors_refreshed,'primeras_menciones_metodos':first_mentions,
    'C2472_expresamente_preservada':packed(locations['C-2472'],live['C-2472']),
    'C2850_preservada':packed('data/afirmaciones/15.csv',prospective['C-2850']),
    'consumidores_inventariados':consumer_inventory,'registros_json_con_clave':consumer_json,
    'observaciones':['Inventario de coincidencias es diagnóstico, no verificación científica automática.','No se cambian BN331/332 ni se equiparan dominios con ligando o vía funcional.','C1581 es soporte sólo del registro histórico, no premisa científica de la matriz.','Métodos S563 se nombran por uso real; no se agrega cifra ni causalidad.'],
    'dictamen_autor':'PROPUESTA_PARA_REVISION_INDEPENDIENTE; sin firma ni cierre','canon_modificado':False}
evidence_sha=sha(payload(evidence))
dispositions=[]
for cid in ['C-2708','C-2468']:
    d=copy.deepcopy(next(d for d in base['disposiciones_registro_propuestas'] if d['claim_id']==cid))
    d['fecha_utc']=UTC;d['revision_independiente']=None
    for support in d['afirmaciones_soporte']:
        d['afirmaciones_soporte'][support]=rh(prospective[support])
    d['evidencia_autor']={'ruta':EVID,'sha256':evidence_sha}
    dispositions.append({'registro':d,'sha256_registro':rh(d),'sha256_sin_revision':rh({k:v for k,v in d.items() if k!='revision_independiente'}),'motivo_nueva_revision':'C2839 cambió Motivo' if cid=='C-2708' else 'C2843/C2844 explicitan límites y C1581 cambia de representación; la firma previa no se hereda'})

proposal={'tipo':'PROPUESTA_AUTORAL_PARTICION_C1581_Y_REPARACION_B','version':1,'autor':'/root/inspeccion_relojes','fecha_utc':UTC,
    'estado':'PENDIENTE_REVISION_INDEPENDIENTE_NO_INTEGRADA','rama':'codex/cierre-plan-pendiente',
    'evidencia_autor':{'ruta':EVID,'sha256':evidence_sha},'base_inmutable':{'ruta':BASE,'sha256':sha(read(BASE))},'adenda_inmutable':{'ruta':ADD,'sha256':sha(read(ADD))},
    'instrucciones':['Aplicar sólo después del dictamen independiente y precondiciones de hash. No ejecutar renumber.','Preservar todos los expedientes previos y la fila original íntegra antes de la sustitución activa.','Altas nuevas en data/afirmaciones/15.csv; C2903/C2904 después de las reservas C2879–2902, sin reinterpretar otros IDs.','Las propuestas C previas que no figuran como delta se mantienen byte a byte.','Fecha de sucesión pendiente de UTC real de integración; nunca copiar fecha de esta propuesta como fecha de transición aplicada.','Los dos mapeos propuestos son deliberadamente no operativos hasta adjudicación ajena; no cambiar el contrato del validador.','C2708 y C2468 requieren nuevos expedientes independientes; no pegar revisiones antiguas a nuevos hashes.'],
    'historial_propuesto':evidence['historial_propuesto'],
    'sucesion_prospectiva':{'ruta':'data/auditoria/sucesiones_afirmaciones.csv','sha256_archivo_previo':sha(read('data/auditoria/sucesiones_afirmaciones.csv')),
        'fila':{'fila_retirada':'C-1581','filas_sustitutas':'; '.join(subs),'motivo':'Partición autorizada de cuatro posiciones sobre receptores/ligandos por organismo; original íntegro en '+HIST+'; fila SHA-256 '+rh(original)+'. C1581 activa es glosa/tiene_estado*/superada. Contraevidencia contextual preservada en C2850 y enlace histórico C2851.','fecha':'__UTC_REAL_DE_INTEGRACION__'},
        'no_inscribir_antes_de_materializar':True},
    'C_reemplazos':c_changes,'C_altas':new_claims,'B_reparaciones':b_repairs,'B_altas':b_new,'B_C1581_preservadas':b_preserved,'B_otras_cuatro_anclas_con_nueva_huella_C':b_anchors_refreshed,
    'tabla54_fila7':table_delta,'mapeos_propuestos_no_operativos':map_changes,'prosa_reemplazo':prose_delta,
    'R0267':changed(req_path,req_before,req_after,'Sólo alcance nominal; conserva CONTROL_DEFINIDO y los cuatro PENDIENTE.'),
    'G_fuente':changed(g_path,g_before,g_after,'Reanclar repertorio a C científicas nuevas; C1581 no sostiene contenido científico.'),
    'integracion_material_g':{'ruta':gtrace_path,'antes':gtrace_before,'sha256_antes':rh(gtrace_before),'proyeccion_despues':gtrace_after,'sha256_proyeccion':rh(gtrace_after),'instruccion':'Regenerar con build_material_g_trace sólo tras integrar G/tablas/prosa/C revisadas. INTEGRADO_Y_TRAZADO es estado estructural, no dictamen científico; no materializar esta proyección aislada.'},
    'disposiciones_nuevas_sin_firma':dispositions,
    'derivados_a_regenerar':['claims-12.csv','claims-15.csv','exports/afirmaciones.csv','docs/informe_completo_autocontenido.md','data/auditoria/integracion_material_g.csv','traza de contenido','matrices que consumen huellas del corpus','manifest.json'],
    'preservaciones':{'C2472':rh(live['C-2472']),'C2850':rh(prospective['C-2850']),'C2469_disposicion_texto':next(d['sha256_nuevo'] for d in base['disposiciones_registro_propuestas'] if d['claim_id']=='C-2469'),'C2853_C2859':'sin cambios','BN329_BN330':'historia de consulta intacta; no prueba biológica','BN331_BN332':'celdas no modificadas'},
    'dictamen_autoral_no_aprobatorio':'La propuesta conserva cuatro posiciones y sus límites, reancla consumidores y corrige cinco anclas B. La compatibilidad editorial y científica debe resolverla el revisor. Ninguna C, control manual, censo o cierre global queda aprobado por este archivo.',
    'comprobaciones_autorales':{'sustitutas_distintas':len(set(subs))==4,'combinaciones_organismo_objeto':4,'historial_integro':list(csv.DictReader(io.StringIO(history_bytes.decode())))[0]==original,'C2472_no_modificada':all(x['despues']['#']!='C-2472' for x in c_changes),'altas_solo_2903_2904':[r['fila']['#'] for r in new_claims],'revisiones_disposiciones_nulas':all(d['registro']['revision_independiente'] is None for d in dispositions),'canones_escritos':False}}
for row in [x['despues'] for x in c_changes]+[x['fila'] for x in new_claims]:
    assert list(row)==list(original),('orden de columnas',row['#'])
    for ref in re.findall(r'\bC-\d+\b',row['Atribución']):
        assert ref in prospective,('premisa ausente',row['#'],ref)
assert all(prospective[c]['Atribución']=='expresa' and '«' in prospective[c]['Fuente'] and 'no se extrapola' in prospective[c]['Motivo'] for c in subs)
assert all(table_before[c]==table_after[c] for c in ['otros choanoflagelados','otros holozoos unicelulares','Metazoa'])
assert 'C-1581' not in req_after['afirmaciones_exactas']
assert not contains_c1581(g_after['#']) and not contains_c1581(g_after['fuente y localizador'])
assert all(x['despues']['Atribución']!='sintesis(C-1581)' for x in c_changes)
print(json.dumps({'evidencia':evidence,'propuesta':proposal,'sha256_evidencia':evidence_sha,'sha256_propuesta':sha(payload(proposal))},ensure_ascii=False))

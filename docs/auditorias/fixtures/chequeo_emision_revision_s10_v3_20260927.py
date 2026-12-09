"""Sólo ligaduras de evidencia independiente S10V3; no consumer/censo real."""
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
P = ROOT / 'docs/auditorias/PROPUESTA_AUTOR_S10_C028_C036_V3_2026-09-27.json'
p = json.loads(P.read_bytes())
def sha(b): return hashlib.sha256(b).hexdigest()
def canonical(x): return sha((json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':'))+'\n').encode())
checks = []
def check(kind, key, condition): checks.append({'tipo':kind,'id':key,'pass':bool(condition)})
before = {k:sha((ROOT/k).read_bytes()) for k in p['huellas_base']}
before.update({k:sha((ROOT/k).read_bytes()) for k in p['fuentes']})
before[str(P.relative_to(ROOT))] = sha(P.read_bytes())
xmlname = next(k for k in p['fuentes'] if k.endswith('.xml'))
xml = ET.parse(ROOT/xmlname).getroot()
temp = next(k for k in p['fuentes'] if k.startswith('/tmp/'))
si = p['destino_suplemento']
passages = {}
for key in p['pasajes']:
    if key.startswith('supl_pdf_'):
        page = key.rsplit('_',1)[1]
        raw = subprocess.run(['pdftotext','-layout','-f',page,'-l',page,temp,'-'],check=True,capture_output=True).stdout.decode()
    else: raw = ''.join(xml.find(f'.//*[@id="{key}"]').itertext())
    normalized = ' '.join(raw.split())
    passages[p['pasajes'][key]['sha256']] = normalized
raw = subprocess.run(['pdftotext','-layout','-f','42','-l','42',temp,'-'],check=True,capture_output=True).stdout.decode()
normalized = ' '.join(raw.split())
passages[sha((normalized+'\n').encode())] = normalized
expected_ids = {'C-2595','C-2596','C-2599','C-2602','C-2608','C-2609','C-2611'}
files = sorted((ROOT/'docs/auditorias').glob('revision_disposicion_s10_v3_C*_2026-09-27.json'))
reviews = {}
fields = {'version','claim_id','disposicion_sha256','revisor','fecha_utc','dictamen','independencia','cobertura','pasajes','limitaciones'}
for file in files:
    r = json.loads(file.read_bytes())
    key = r['claim_id']; reviews[key] = {'ruta':str(file.relative_to(ROOT)),'sha256':sha(file.read_bytes())}
    d = next(d for d in p['disposiciones_propuestas'] if d['claim_id']==key)
    check('schema',key,set(r)==fields and type(r['version']) is int and r['version']==1)
    check('firma_exacta',key,r['disposicion_sha256']==canonical({k:v for k,v in d.items() if k!='revision_independiente'}))
    check('UTC_posterior_autor',key,datetime.strptime(r['fecha_utc'],'%Y-%m-%dT%H:%M:%SZ')>=datetime.strptime(d['fecha_utc'],'%Y-%m-%dT%H:%M:%SZ'))
    check('identidad_y_alcance',key,r['revisor']=='/root/verificacion_fuentes_nuevas' and r['revisor']!=d['autor'] and r['independencia']=='REVISION_INDEPENDIENTE_SIN_PARTICIPACION_EN_CORRECCION' and r['dictamen']=='CONFORME' and bool(r['limitaciones']))
    check('componentes_exactos',key,set(r['cobertura'])==set(d['componentes']))
    used = set()
    for component, indexes in r['cobertura'].items():
        check('cobertura_no_vacia',key+':'+component,bool(indexes) and all(type(n)is int and 0<=n<len(r['pasajes']) for n in indexes))
        used.update(indexes)
    check('pasajes_usados',key,used==set(range(len(r['pasajes']))))
    check('artefactos_exactos',key,{x['artefacto'] for x in r['pasajes']}==set(d['artefactos_soporte']))
    for n,item in enumerate(r['pasajes']):
        identity = key+':'+str(n)
        check('artefacto_sha',identity,item['sha256_artefacto']==d['artefactos_soporte'][item['artefacto']])
        actual_path = Path(temp) if item['artefacto']==si else ROOT/item['artefacto']
        check('artefacto_real_sha',identity,sha(actual_path.read_bytes())==item['sha256_artefacto'])
        normalized = passages.get(item['sha256_pasaje'],'')
        check('pasaje_sha_y_control',identity,bool(normalized) and sha((normalized+'\n').encode())==item['sha256_pasaje'] and item['fragmento_control'] in normalized and len(item['fragmento_control'].split())<=25)
check('siete_firmas_sin_C2612','poblacion',set(reviews)==expected_ids)
after = {k:sha((ROOT/k).read_bytes()) for k in before}
check('entradas_estables','snapshot',before==after)
print(json.dumps({'utc':datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z'),'rol':'CHEQUEO_MECANICO_DE_EMISION_NO_APROBACION_CIENTIFICA','n_checks':len(checks),'fallos':[x for x in checks if not x['pass']],'checks':checks,'firmas':reviews,'antes':before,'despues':after,'consumer_real':False,'suplemento_futuro_existe':(ROOT/si).exists()},ensure_ascii=False,separators=(',',':')))

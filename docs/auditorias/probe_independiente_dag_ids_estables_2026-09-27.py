#!/usr/bin/env python3
"""Adversarios ajenos al autor. Sólo fixtures temporales y salida JSON."""
import contextlib
import csv
import hashlib
import io
import json
import random
import subprocess
import sys
import tempfile
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
import claim_dependency_graph as graph
import audit_full
import validate

FILES = ['scripts/claim_dependency_graph.py','scripts/validate.py','scripts/audit_full.py',
         'tests/test_claim_dependency_graph.py','tests/test_audit_full.py']

def hashes():
    return {f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES}

def row(n, deps=(), **extra):
    r = dict(zip(audit_full.CLAIM_COLUMNS, [f'C-{n:03d}','Proposición ficticia','sujeto',
        'posee_rasgo','objeto','sintesis('+', '.join(f'C-{i:03d}' for i in deps)+')' if deps else 'expresa',
        'S01 Results p. 1','no evaluado','media','Objeto ficticio para probar integridad.',
        'resuelta','vigente']))
    r.update(extra)
    return r

def write_csv(path, header, values):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w',encoding='utf-8',newline='') as stream:
        writer=csv.writer(stream);writer.writerow(header);writer.writerows(values)

def consumers(records):
    """Consumidores reales; se aíslan únicamente catálogo/derivados no pertinentes."""
    with tempfile.TemporaryDirectory(prefix='revision-dag-ajena-') as name:
        root=Path(name); entries=[]
        claim_path=root/'data/afirmaciones/00.csv'
        write_csv(claim_path,audit_full.CLAIM_COLUMNS,[[r[k] for k in audit_full.CLAIM_COLUMNS] for r in records])
        entries.append(dict(id='claims-00',csv_path='data/afirmaciones/00.csv',category='claims',section='00',
                            column_count=12,row_count=len(records)))
        for letter in 'abcdef':
            header=['clave','tipo','título','DOI en forma URL'] if letter=='a' else ['clave']
            values=[['S01','investigación primaria','Fuente ficticia','https://example.invalid/doi']] if letter=='a' else []
            path=f'data/apendices/{letter}.csv';write_csv(root/path,header,values)
            entries.append(dict(id='appendix-'+letter,csv_path=path,category='appendix',section='00',
                                column_count=len(header),row_count=len(values)))
        index={'tables':entries}
        (root/'data/table_index.json').write_text(json.dumps(index),encoding='utf-8')
        template=root/'docs/secciones/template.md';template.parent.mkdir(parents=True)
        template.write_text('\n'.join('<!-- TABLE:'+e['id']+' -->' for e in entries),encoding='utf-8')
        for path in ['docs/informe.md','docs/informe_completo_autocontenido.md']:
            (root/path).write_text('',encoding='utf-8')
        (root/'manifest.json').write_text('{}\n',encoding='utf-8')
        control=root/'control.csv';write_csv(control,['control'],[])
        output=io.StringIO()
        with contextlib.ExitStack() as stack:
            for key,value in {
                'ROOT':root,'load_index':lambda:index,'refresh_index_metadata':lambda x:x,
                'section_template_paths':lambda:[template],'render_report':lambda mode:'',
                'build_manifest':lambda:{},'combined_export_payloads':lambda i:{},
                'control_csv_payload':lambda i:(control,['control'],[]),
            }.items():stack.enter_context(patch.object(validate,key,value))
            with contextlib.redirect_stdout(output):status=validate.main()
        findings=[]
        audit_full.audit_claims(audit_full.AuditContext(root),findings)
        return {'validate_status':status,'validate_stdout':output.getvalue(),
                'audit_full_findings':[asdict(f) for f in findings]}

def main():
    before=hashes(); result=[]
    def case(name,records,kind=None,code=None,valid=False,validate_expected=None):
        issues=graph.dependency_issues(records); c=consumers(records)
        if valid:
            assert not issues,(name,issues)
            assert c['validate_status']==0,(name,c)
            assert not c['audit_full_findings'],(name,c)
        else:
            if kind:assert kind in {i.kind for i in issues},(name,issues)
            if code:assert code in {f['code'] for f in c['audit_full_findings']},(name,c)
            if validate_expected is not None:assert c['validate_status']==validate_expected,(name,c)
        result.append({'caso':name,'filas':records,'issues':[asdict(x) for x in issues],**c,'resultado':'PASS'})
    case('DAG inverso de IDs',[row(1,[3]),row(2,[3]),row(3)],valid=True)
    case('diamante y premisa común',[row(1,[2,3]),row(2,[4]),row(3,[4]),row(4)],valid=True)
    case('ciclo largo y raíz ajena',[row(1),row(2,[4]),row(3,[2]),row(4,[3])],kind='cycle',code='AF133',validate_expected=1)
    case('autocita escondida en rango',[row(1),row(2, Atribución='sintesis(C-001–C-003)'),row(3)],kind='self',code='AF131',validate_expected=1)
    case('interior de rango ausente',[row(1,Atribución='sintesis(C-003–C-005)'),row(2),row(3),row(4,**{'#':'C-005'})],kind='missing',code='AF131',validate_expected=1)
    case('ciclo a través de interior de rango',[row(1,Atribución='sintesis(C-002–C-004)'),row(2),row(3,[1]),row(4)],kind='cycle',code='AF133',validate_expected=1)
    case('rango descendente',[row(1,Atribución='sintesis(C-003–C-002)'),row(2),row(3)],kind='syntax',code='AF130',validate_expected=1)
    case('solapamiento de rangos',[row(1,Atribución='sintesis(C-002–C-003, C-003)'),row(2),row(3)],kind='syntax',code='AF130',validate_expected=1)
    for text in ['sintesis(C-002 extra)','sintesis(C-002;C-003)','sintesis(C-002,,C-003)',
                 'sintesis(C-002) trailing','sintesis()','sintesis(C-002,C-002)']:
        case('sintaxis '+text,[row(1,Atribución=text),row(2),row(3)],kind='syntax',code='AF130',validate_expected=1)
    case('premisa retirada indirecta',[row(1,[2]),row(2,[3]),row(3,Atribución='glosa',Predicado='tiene_estado*',Vigencia='superada',Fuente='n/a')],kind='retired',code='AF134',validate_expected=1)
    case('retirada dentro de rango',[row(1,Atribución='sintesis(C-002–C-004)'),row(2),row(3,Atribución='glosa',Predicado='tiene_estado*',Vigencia='superada',Fuente='n/a'),row(4)],kind='retired',code='AF134',validate_expected=1)
    case('glosa documental no inferida desde Motivo',[row(1,Atribución='glosa',Fuente='n/a',Motivo='Mención documental de C-002'),row(2)],valid=True)
    case('glosa vigente no es tombstone por inferencia',[row(1,[2]),row(2,Atribución='glosa',Fuente='n/a')],valid=True)
    case('duplicado no elige versión favorable',[row(1),row(1,[2]),row(2)],kind='duplicate',code='AF102',validate_expected=1)
    case('clave no canónica conserva guardia secuencia',[row(1,**{'#':'C-0001'})],code='AF103',validate_expected=1)
    case('ciclo precedido por duplicado sigue cerrado',[row(1),row(1),row(2,[3]),row(3,[2])],kind='duplicate',code='AF102',validate_expected=1)
    # AF120/AF121 son otro contrato: no se autorizan destinos posteriores por DAG.
    case('AF120 dos IDs sigue fallando',[row(1),row(2,Predicado='cuestionado_por',Sujeto='C-001',Objeto='C-001')],code='AF120',validate_expected=0)
    case('AF120 cero IDs sigue fallando',[row(1),row(2,Predicado='cuestionado_por')],code='AF120',validate_expected=0)
    case('AF121 destino posterior sigue fallando',[row(1,Predicado='cuestionado_por',Objeto='C-002'),row(2)],code='AF121',validate_expected=0)
    case('AF121 autocita sigue fallando',[row(1,Predicado='cuestionado_por',Objeto='C-001')],code='AF121',validate_expected=0)
    case('AF121 destino ausente sigue fallando',[row(1,Predicado='cuestionado_por',Objeto='C-999')],code='AF121',validate_expected=1)
    case('contraafirmación anterior correcta',[row(1),row(2,Predicado='cuestionado_por',Objeto='C-001')],valid=True)
    # Fuente/atribución no se convierten en conformes por pasar el grafo.
    case('glosa bibliográfica conserva AF203',[row(1,Atribución='glosa',Fuente='S01 Results')],code='AF203',validate_expected=0)
    case('localizador ausente conserva AF202',[row(1,Fuente='S01')],code='AF202',validate_expected=0)
    # Oráculo propio: clausura transitiva booleana, distinto del DFS y del
    # oráculo autoral de eliminación topológica; semilla fija, sin reloj.
    rng=random.Random(731209); randomized=[]
    for n in range(2,15):
        for repetition in range(60):
            matrix=[[i!=j and rng.random()<0.17 for j in range(n)] for i in range(n)]
            closure=[r[:] for r in matrix]
            for k in range(n):
                for i in range(n):
                    if closure[i][k]:
                        for j in range(n):closure[i][j]=closure[i][j] or closure[k][j]
            expected=any(closure[i][i] for i in range(n))
            records=[row(i+1,[j+1 for j in range(n) if matrix[i][j]]) for i in range(n)]
            found=graph.dependency_issues(records)
            assert bool(found)==expected,(n,repetition,found,expected)
            assert all(i.kind=='cycle' for i in found)
            shuffled=records[:];rng.shuffle(shuffled)
            assert found==graph.dependency_issues(shuffled),(n,repetition,'order')
            randomized.append({'n':n,'repeticion':repetition,'ciclico':expected})
    chain=[row(i,[i+1]) for i in range(1,7000)]+[row(7000)]
    assert not graph.dependency_issues(chain)
    chain[-1]['Atribución']='sintesis(C-001)'
    assert {x.kind for x in graph.dependency_issues(chain)}=={'cycle'}
    live=[r for f in sorted((ROOT/'data/afirmaciones').glob('*.csv')) for r in csv.DictReader(f.open())]
    live_issues=graph.dependency_issues(live)
    after=hashes();assert after==before,'archivos fijados cambiaron durante prueba'
    print(json.dumps({'revisor':'/root/revision_residuales/candidatos_editoriales',
      'fecha_utc':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
      'archivos_fijos':before,'archivos_finales':after,'casos_consumidores':result,
      'oraculo_propio':{'metodo':'clausura transitiva booleana','semilla':731209,'casos':randomized,'cantidad':len(randomized)},
      'cadena_7000':'PASS','ciclo_7000':'PASS','catalogo_vivo':{'filas':len(live),'incidencias':[asdict(x) for x in live_issues]},
      'limite':'Fixtures ficticias, no dictámenes científicos. Validate.main real con render/export/control aislados; audit_claims con índice y CSV temporales reales. Ningún canon ni firma modificado.'},ensure_ascii=False,indent=2))

if __name__=='__main__':main()

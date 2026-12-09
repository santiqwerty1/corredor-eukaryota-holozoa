#!/usr/bin/env python3
"""Ficciones propias, no evidencia científica ni cambios canónicos."""
import csv
import hashlib
import io
import json
import os
import random
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
import check_claim_successions as m

def claim(n,targets=()):
    c=dict.fromkeys(m.CLAIM_HEADER,'n/a')
    c.update({'#':f'C-{n:03d}','Afirmación':'Proposición ficticia','Objeto':'objeto',
              'Atribución':'expresa','Predicado':'posee_rasgo','Vigencia':'vigente'})
    if targets:c.update(Afirmación='Sustitutas '+', '.join(f'C-{i:03d}' for i in targets),
                        Atribución='glosa',Predicado='tiene_estado*',Vigencia='superada')
    return c

def succession(n=1,targets=(2,3)):
    return {'fila_retirada':f'C-{n:03d}','filas_sustitutas':'; '.join(f'C-{i:03d}' for i in targets),
            'motivo':'Ficción independiente sin respaldo científico','fecha':'2026-09-27T16:00:00Z'}

def csv_bytes(header,rows):
    s=io.StringIO(newline='');w=csv.DictWriter(s,header,quoting=csv.QUOTE_ALL,lineterminator='\n')
    w.writeheader();w.writerows(rows);return s.getvalue().encode()

def write(root,path,header,rows):
    f=root/path;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(csv_bytes(header,rows))

def setup(root,claims=None,registry=None):
    write(root,m.CLAIMS/'01.csv',m.CLAIM_HEADER,claims if claims is not None else [claim(1,(2,3)),claim(2),claim(3)])
    write(root,m.SUCCESSIONS,m.HEADER,registry if registry is not None else [succession()])
    write(root,m.CLAIMS/'unused.CSV',m.CLAIM_HEADER,[claim(90)])

def main():
    fixed={str(f):hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in
           ['scripts/check_claim_successions.py','tests/test_check_claim_successions.py']}
    results=[]
    def inspect(name,claims=None,registry=None,mutate=None,expected=True,expected_text=None):
        with tempfile.TemporaryDirectory(prefix='revision-sucesion-ajena-') as tmp:
            root=Path(tmp);setup(root,claims,registry)
            if mutate:mutate(root)
            try:value=m.validate(root);passed=True;error=None
            except m.SuccessionError as exc:passed=False;value=None;error=str(exc)
            assert passed==expected,(name,value,error)
            if expected_text:assert expected_text in (error or ''),(name,error)
            results.append({'caso':name,'aceptado':passed,'resultado':value,'error':error,'expectativa_cumplida':True})
    inspect('sucesión nominal válida')
    inspect('registro vacío sin retiradas',claims=[claim(1)],registry=[])
    inspect('retirada no inscrita',registry=[],expected=False,expected_text='sin inscripción')
    inspect('destino reservado pero ausente',claims=[claim(1,(2,3)),claim(2)],expected=False,expected_text='ausentes')
    inspect('retirada ausente',claims=[claim(2),claim(3)],expected=False,expected_text='Retirada ausente')
    inspect('retirada reutilizada como ciencia',claims=[claim(1),claim(2),claim(3)],expected=False,expected_text='reutilizado')
    bad=claim(1,(2,3));bad['Atribución']='sintesis(C-002)'
    inspect('retirada reutilizada como síntesis',claims=[bad,claim(2),claim(3)],expected=False,expected_text='reutilizado')
    inspect('registro duplicado',registry=[succession(),succession()],expected=False,expected_text='duplicada')
    inspect('autocita declarada',registry=[succession(1,(1,2))],expected=False,expected_text='Autocita')
    for text in ['C-002;C-003','C-002–C-003','C-002; C-002','C-0002','C-000','C-００２','C-002; C-003 ']:
        r=succession();r['filas_sustitutas']=text
        inspect('gramática destino '+text,registry=[r],expected=False)
    for text in ['C-0020 C-0030','XXC-002 XXC-003','C-002_extra C-003_extra']:
        c=claim(1,(2,3));c['Afirmación']=text;c['Motivo']='C-002; C-003'
        inspect('mención no explícita '+text,claims=[c,claim(2),claim(3)],expected=False,expected_text='no nombradas')
    for field,value in [('fecha','2026-02-29T00:00:00Z'),('fecha','__UTC_REAL_DE_INTEGRACION__'),('motivo',' ')]:
        r=succession();r[field]=value;inspect('campo inválido '+field+value,registry=[r],expected=False)
    r=succession();r['motivo']='archivo-inexistente.csv';r['fecha']='9999-12-31T23:59:59Z'
    inspect('fecha futura e historia no probadas: no promete autenticidad',registry=[r])
    chain=[claim(1,(2,3)),claim(2,(4,)),claim(3,(4,)),claim(4)]
    rs=[succession(),succession(2,(4,)),succession(3,(4,))]
    inspect('diamante conserva intermedios',claims=chain,registry=rs)
    inspect('intermedio sin inscripción',claims=chain,registry=rs[:1],expected=False,expected_text='sin inscripción')
    inspect('ciclo distante',claims=chain[:-1]+[claim(4,(2,))],registry=rs+[succession(4,(2,))],expected=False,expected_text='Ciclo')
    inspect('duplicado en CSV anidado ajeno',mutate=lambda root:write(root,m.CLAIMS/'sub/EXTRA.CSV',m.CLAIM_HEADER,[claim(2)]),expected=False,expected_text='duplicado')
    inspect('cabecera de CSV no usado',mutate=lambda root:write(root,m.CLAIMS/'unused.CSV',['bad'],[{'bad':'x'}]),expected=False,expected_text='Cabecera')
    def nonregular(root):os.mkfifo(root/m.CLAIMS/'pipe.csv')
    inspect('FIFO no abierto',mutate=nonregular,expected=False,expected_text='no regular')
    def symlink(root):
        d=root/'data/afirmaciones';new=root/'original';d.rename(new);d.symlink_to(new,target_is_directory=True)
    inspect('symlink del catálogo',mutate=symlink,expected=False,expected_text='Symlink')
    # Distintos puntos de interposición, siempre en fixture propia y sin
    # modificar el verificador. Rutas y membresía reales, no valores simulados.
    def race(name,stage,action):
        with tempfile.TemporaryDirectory(prefix='revision-sucesion-race-') as tmp:
            root=Path(tmp);setup(root);fired=False;counts={}
            original_parse=m._validate_rows;original_snap=m._snapshot
            def parse(inputs):
                nonlocal fired
                out=original_parse(inputs)
                if stage=='after_parse' and not fired:action(root);fired=True
                return out
            def snap(r,path):
                nonlocal fired
                counts[path]=counts.get(path,0)+1
                if stage=='before_capture' and path==m.SUCCESSIONS and not fired:action(root);fired=True
                out=original_snap(r,path)
                if stage=='after_reread' and path==m.CLAIMS/'unused.CSV' and counts[path]==2 and not fired:action(root);fired=True
                return out
            with patch.object(m,'_validate_rows',parse),patch.object(m,'_snapshot',snap):
                try:value=m.validate(root);error=None
                except m.SuccessionError as exc:value=None;error=str(exc)
            assert fired and error,(name,fired,value,error)
            results.append({'caso':'concurrencia '+name,'etapa':stage,'error':error,'expectativa_cumplida':True})
    def add(root):write(root,m.CLAIMS/'late.csv',m.CLAIM_HEADER,[claim(91)])
    def delete(root):(root/m.CLAIMS/'unused.CSV').unlink()
    def rename(root):(root/m.CLAIMS/'unused.CSV').rename(root/m.CLAIMS/'renamed.csv')
    def replace(root):
        path=root/m.CLAIMS/'unused.CSV';new=root/'new';new.write_bytes(path.read_bytes());new.replace(path)
    def aba(root):
        path=root/m.CLAIMS/'unused.CSV';raw=path.read_bytes();path.write_bytes(raw+b'\n');path.write_bytes(raw)
    def bytes_change(root):
        path=root/m.SUCCESSIONS;path.write_bytes(path.read_bytes()+b'\n')
    for stage in ['before_capture','after_parse','after_reread']:
        for label,action in [('alta',add),('baja',delete),('renombre',rename)]:race(label,stage,action)
    for action in [replace,aba,bytes_change]:race(action.__name__,'after_parse',action)
    race('entrada ya releída cambia después','after_reread',bytes_change)
    # Oráculo acíclico independiente sobre sucesiones, no hereda prueba DAG.
    rng=random.Random(8809);oracle=[]
    for sample in range(120):
        n=7;matrix=[[i!=j and rng.random()<0.18 for j in range(n)] for i in range(n)]
        closure=[x[:] for x in matrix]
        for k in range(n):
            for i in range(n):
                for j in range(n):closure[i][j]=closure[i][j] or (closure[i][k] and closure[k][j])
        cyclic=any(closure[i][i] for i in range(n))
        cs=[];rs=[]
        for i in range(n):
            targets=[j+1 for j in range(n) if matrix[i][j]];cs.append(claim(i+1,targets))
            if targets:rs.append(succession(i+1,targets))
        with tempfile.TemporaryDirectory(prefix='revision-sucesion-grafo-') as tmp:
            root=Path(tmp);setup(root,cs,rs)
            try:m.validate(root);failed=False
            except m.SuccessionError as exc:failed=True;assert 'Ciclo' in str(exc)
        assert failed==cyclic,(sample,failed,cyclic)
        oracle.append({'caso':sample,'ciclico':cyclic})
    with tempfile.TemporaryDirectory(prefix='revision-sucesion-cli-') as tmp:
        root=Path(tmp);setup(root)
        before={str(p.relative_to(root)):p.read_bytes() for p in root.rglob('*.csv')}
        outs=[]
        for seed in ['1','117','909']:
            r=subprocess.run([sys.executable,'-B',str(ROOT/'scripts/check_claim_successions.py'),'--root',str(root)],
                             cwd='/tmp',env={**os.environ,'PYTHONHASHSEED':seed},capture_output=True,text=True)
            assert r.returncode==0,r.stdout;outs.append(r.stdout)
        assert len(set(outs))==1
        assert before=={str(p.relative_to(root)):p.read_bytes() for p in root.rglob('*.csv')}
    after={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in fixed};assert fixed==after
    print(json.dumps({'revisor':'/root/revision_residuales/candidatos_editoriales',
       'fecha_utc':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
       'archivos_fijos':fixed,'archivos_finales':after,'casos':results,'oraculo':oracle,
       'cli_tres_semillas_igual_y_no_escritura':True,
       'limite':'No se verifica conservación de original ni fecha real ni ciencia; el caso futuro/historia ausente explicita ese límite declarado. No garantía transaccional después de retornar.'},ensure_ascii=False,indent=2))

if __name__=='__main__':main()

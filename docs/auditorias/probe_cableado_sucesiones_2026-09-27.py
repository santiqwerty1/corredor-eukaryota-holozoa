#!/usr/bin/env python3
"""Ejercita Makefile exacto en ficción aislada; no ejecuta puerta del canon."""
import csv
import hashlib
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
import check_claim_successions as succession
import check_isolated_verify as isolation

def payload(header,rows):
    s=io.StringIO(newline='');w=csv.DictWriter(s,header,quoting=csv.QUOTE_ALL,lineterminator='\n')
    w.writeheader();w.writerows(rows);return s.getvalue().encode()

def main():
    result=[]
    expected=['reconstruct_audit_inputs.py','sync_claim_key_map.py','check_preserved_rows.py']
    with tempfile.TemporaryDirectory(prefix='revision-cableado-sucesiones-') as name:
        root=Path(name)/'fixture';root.mkdir();(root/'.git').mkdir();(root/'scripts').mkdir()
        make=(ROOT/'Makefile').read_bytes();(root/'Makefile').write_bytes(make)
        for script in set(re.findall(r'scripts/([\w]+\.py)',make.decode())):
            target=root/'scripts'/script
            if script=='check_claim_successions.py':shutil.copy2(ROOT/'scripts'/script,target)
            else:
                # Marcadores intencionales en fixture, no suplantación de una
                # comprobación real del corpus. Tras el checker, corta con 6.
                target.write_text("from pathlib import Path\nimport sys\np=Path('.execution')\nwith p.open('a') as h:h.write(Path(__file__).name+'\\n')\nsys.exit(6 if Path(__file__).name=='build_material_g_trace.py' else 0)\n")
        rows=[]
        for n in [1,2]:
            r=dict.fromkeys(succession.CLAIM_HEADER,'n/a');r.update({'#':f'C-{n:03d}',
              'Afirmación':'Sustitutas C-002 y C-003' if n==1 else 'Proposición ficticia',
              'Atribución':'glosa' if n==1 else 'expresa','Predicado':'tiene_estado*' if n==1 else 'posee_rasgo',
              'Vigencia':'superada' if n==1 else 'vigente'});rows.append(r)
        for directory in ['data/afirmaciones','data/auditoria']:(root/directory).mkdir(parents=True)
        (root/'data/afirmaciones/01.csv').write_bytes(payload(succession.CLAIM_HEADER,rows))
        registry=[dict(fila_retirada='C-001',filas_sustitutas='C-002; C-003',motivo='Ficción técnica sin ciencia',fecha='2026-09-27T16:00:00Z')]
        (root/succession.SUCCESSIONS).write_bytes(payload(succession.HEADER,registry))
        destination=Path(name)/'copy';isolation.copy_workspace(root,destination)
        assert isolation.workspace_digest(root)==isolation.workspace_digest(destination)
        assert (destination/'scripts/check_claim_successions.py').read_bytes()==(ROOT/'scripts/check_claim_successions.py').read_bytes()
        child=subprocess.run(['make','verify-core'],cwd=destination,env=isolation.verify_environment(destination,'7'),capture_output=True,text=True)
        executed=(destination/'.execution').read_text().splitlines()
        assert child.returncode!=0 and executed==expected,(child,executed)
        assert 'Sustitutas ausentes' in child.stdout
        assert not (root/'.execution').exists()
        result.append({'caso':'checker inválido corta consumidores en copia','status':child.returncode,'stdout':child.stdout,'stderr':child.stderr,'scripts_marcadores':executed})
        # Positivo de cableado, no make verde: habilitar destino permite llegar
        # al siguiente marcador, que intencionalmente sale con 6.
        rows.append(dict(rows[1],**{'#':'C-003'}));(root/'data/afirmaciones/01.csv').write_bytes(payload(succession.CLAIM_HEADER,rows))
        destination=Path(name)/'copy-valid';isolation.copy_workspace(root,destination)
        child=subprocess.run(['make','verify-core'],cwd=destination,env=isolation.verify_environment(destination,'777'),capture_output=True,text=True)
        executed=(destination/'.execution').read_text().splitlines()
        assert executed==expected+['build_material_g_trace.py'],(child,executed)
        assert child.returncode!=0 and 'INTEGRIDAD_DOCUMENTAL_VALIDA' in child.stdout
        result.append({'caso':'checker válido habilita siguiente consumidor ficticio','status':child.returncode,'stdout':child.stdout,'stderr':child.stderr,'scripts_marcadores':executed})
    print(json.dumps({'revisor':'/root/revision_residuales/candidatos_editoriales',
       'fecha_utc':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
       'archivos':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ['Makefile','scripts/check_claim_successions.py','scripts/check_isolated_verify.py']},
       'resultados':result,'limite':'Dos fixtures propias; copia real del helper de aislamiento y Makefile exacto. Predecesores y consumidor posterior son marcadores. No ejecución ni conformidad de make verify del repositorio.'},ensure_ascii=False,indent=2))

if __name__=='__main__':main()

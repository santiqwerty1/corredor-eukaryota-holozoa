"""Reinspección propia de cardinalidad; V1 inmutable, no canon."""
import contextlib,copy,csv,hashlib,importlib.util,io,json,tempfile
from datetime import datetime,timezone
from pathlib import Path
from unittest.mock import patch
from scripts import remediate_trace_residuals as rem
ROOT=rem.ROOT
def sha(raw):return hashlib.sha256(raw).hexdigest()
def load_v1():
    p=ROOT/'docs/auditorias/probe_independiente_preservacion_mapas_dispuestos_v1_2026-09-27.py'
    spec=importlib.util.spec_from_file_location('own_map_v1',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def main():
    source=(ROOT/'scripts/remediate_trace_residuals.py').read_text()
    lines=['    disposed_matches = {key: 0 for key in dispositions}\n','            disposed_matches[claim_id] += 1\n',
        '    invalid = {key: count for key, count in disposed_matches.items() if count != 1}\n    if invalid:\n        raise RuntimeError(f"Cada disposición exige exactamente una fila de mapa: {invalid}")\n']
    removed=source
    for line in lines:assert removed.count(line)==1;removed=removed.replace(line,'')
    assert sha(removed.encode())=='6b266f63aa4c275e120fee4d4fe5571ded5fe531b83b96bf8082cc2f945601b2'
    with contextlib.redirect_stdout(io.StringIO()) as capture:load_v1().main()
    repeated=json.loads(capture.getvalue());assert all(r['expectativa_cumplida'] for r in repeated['casos'])
    out={'revisor':'/root/revision_residuales/candidatos_editoriales','fecha_utc':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
         'delta_inverso_sha256':sha(removed.encode()),'repeticion_V1':repeated,'adversarios_adicionales':[]}
    maps=json.loads((ROOT/'docs/auditorias/adjudicacion_independiente_mapeos_seis_retiradas_2026-09-27.json').read_text())['mapeos']
    records=[x['fila_adjudicada'] for x in maps]
    residuals=[dict({k:x[k] for k in ['csv_path','fila','columna']},claim_id=m['claim_id']) for m,x in zip(maps,records)]
    assigned={m['claim_id']:r['contenido'] for m,r in zip(maps,records)}
    sentinels={k:{'nota':'Helper posterior a validación; no firma ficticia'} for k in assigned}
    def case(label,rows,rs,ss,accepted):
        try:rem._remediate_manifest(rows,rs,assigned,ss);obs={'resultado':'ACEPTADO'}
        except Exception as error:obs={'resultado':'RECHAZADO','clase':type(error).__name__,'error':str(error)}
        obs.update(caso=label,esperado='ACEPTADO' if accepted else 'RECHAZADO');obs['expectativa_cumplida']=obs['resultado']==obs['esperado'];out['adversarios_adicionales'].append(obs)
    case('disposicion_extra_desconocida',copy.deepcopy(records),residuals,{**sentinels,'C-9999':{}},False)
    case('residual_dispuesto_omitido',copy.deepcopy(records),residuals[:-1],sentinels,False)
    case('dos_residuales_dispuestos_misma_identidad',copy.deepcopy(records),[dict(residuals[0],claim_id=residuals[1]['claim_id']),*residuals[1:]],sentinels,False)
    case('seis_unicos_orden_inverso',copy.deepcopy(records[::-1]),residuals,sentinels,True)
    for i,key in enumerate(assigned):
        case('falta_en_seis_'+key,copy.deepcopy(records[:i]+records[i+1:]),residuals,sentinels,False)
        case('duplicada_en_seis_'+key,copy.deepcopy(records+[records[i]]),residuals,sentinels,False)
    # Pipeline CSV propio: serialización, lectura, transformación real,
    # materialización temporal y segundo ciclo. No firma ni build global.
    with tempfile.TemporaryDirectory(prefix='ind-map-v2-pipeline-') as d:
        p=Path(d)/'manifest.csv';header=list(records[0]);p.write_bytes(rem.csv_bytes(header,records))
        first=p.read_bytes();_,read=rem.read_csv(p);rem._remediate_manifest(read,residuals,assigned,sentinels)
        second=rem.csv_bytes(header,read);p.write_bytes(second)
        _,read=rem.read_csv(p);rem._remediate_manifest(read,residuals,assigned,sentinels);third=rem.csv_bytes(header,read)
        out['pipeline_CSV_temporal']={'mapeos':6,'sha256_inicial':sha(first),'sha256_segunda':sha(second),'sha256_tercera':sha(third),'punto_fijo':first==second==third}
    # Orden de consumo real: fallo de la puerta previa nunca llega al helper.
    # No sustituye los adversarios propios del loader ni finge revisión válida.
    reached=[]
    with patch.object(rem,'semantic_dispositions',side_effect=RuntimeError('SENTINELA: disposición rechazada antes de mapear')),patch.object(rem,'_remediate_manifest',side_effect=lambda *a,**k:reached.append(True)):
        try:rem.build();out['puerta_previa']={'rechazo_propagado':False}
        except RuntimeError as error:out['puerta_previa']={'rechazo_propagado':'SENTINELA' in str(error),'error':str(error),'helper_ejecutado':bool(reached)}
    assert out['puerta_previa']['rechazo_propagado'] and not reached
    assert all(x['expectativa_cumplida'] for x in out['adversarios_adicionales'])
    out['fin_utc']=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ');print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=='__main__':main()

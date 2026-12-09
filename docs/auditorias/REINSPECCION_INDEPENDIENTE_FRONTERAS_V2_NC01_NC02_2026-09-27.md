# Reinspección independiente de NC-FRON-01 y NC-FRON-02 sobre V2

Revisor `/root`, sin autoría del módulo ni de sus correcciones. Se cotejó la modificación respecto de la V1 preservada: V2 `scripts/reviewed_sentence_spans.py`, SHA-256 `66db11c8fcb359ca5e162ebec2d31a9b99d750e735677f7f00ac29282854f574`; tests `e03fbcefaea5f35f42a6928da386c76abf25dbc32a8ff0b7d0eb5106daa6abf7`. Este dictamen está limitado a las dos no conformidades que reproduje en V1; no es aprobación técnica integral del módulo.

## Ejecución propia y resultado

Volví a ejecutar mi fixture `fixtures/revision_raiz_fronteras_v1_20260927.py` sin usar la factoría autoral. Ejecución real de 18:54:37Z: ocho casos; el válido se acepta y los siete adversarios se rechazan. Evidencia íntegra `EVIDENCIA_INDEPENDIENTE_FRONTERAS_V2_REINSPECCION_2026-09-27.json`, SHA-256 `3d19897a3d93a7eb4a4528ce9fec86089a452160d376164ecf0a468f93eaf4d6`. Las tres mutaciones de entradas se produjeron efectivamente durante la última relectura, incluida la restauración ABA; no se simula su ocurrencia a partir del resultado.

La corrida separada de `python3 -m unittest tests.test_reviewed_sentence_spans tests.test_content_trace_sentence_boundaries -q` terminó con código 0: 74 tests en 6.553 segundos. Es ejecución propia de tests del autor y del segmentador, no 74 revisiones lingüísticas ni otra fixture independiente.

## Dictamen acotado

- **NC-FRON-01 corregida en V2** para los tres escenarios reproducidos: modificación tardía de prosa, ABA de prosa y cambio de código después de su relectura. El nuevo barrido final de identidades detecta esas modificaciones. No promete una transacción del filesystem ni impide cambios posteriores al último cotejo; sigue siendo necesario el aislamiento de la verificación final.
- **NC-FRON-02 corregida en V2** para los marcadores explícitos de identidad o motivo ausentes/pendientes de mis cuatro casos. La normalización y rechazo acotado no prueban identidad real, independencia ni lectura de fuentes; el expediente nominal sigue siendo necesario.

Los resultados no sustituyen la revisión integral independiente encomendada a `/root/verificacion_fuentes_nuevas`. Durante esa revisión se ha comunicado otra reproducción relativa a la separación de una cita pospuesta respecto de su oración. Queda fuera de estas dos NC y debe recibir su propio dictamen y corrección antes de integrar el consumidor. No se aplica el módulo al corpus, no se dan por adjudicados los 226 bloques ambiguos y no se cierra densidad, ciencia ni `make verify`. Se conservan sin modificación los resultados no conformes de V1.

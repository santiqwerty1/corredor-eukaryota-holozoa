# Entrega autoral V2: reparaciones propuestas de NC-FRON-01/02

Autor `/root/revision_residuales/candidatos_editoriales`. Fotografía y corrida real: 2026-09-27T18:52:22Z–18:52:29Z. No constituye revisión independiente, no firma bloques reales y no integra el componente en el segmentador o Makefile.

## Objetos fijos

- Módulo `scripts/reviewed_sentence_spans.py`: SHA256 `66db11c8fcb359ca5e162ebec2d31a9b99d750e735677f7f00ac29282854f574`.
- Tests `tests/test_reviewed_sentence_spans.py`: SHA256 `e03fbcefaea5f35f42a6928da386c76abf25dbc32a8ff0b7d0eb5106daa6abf7`.
- Contrato nuevo `CONTRATO_AUTOR_CONSUMIDOR_FRONTERAS_V2_2026-09-27.md`: SHA256 `c6a9cfeb6618d554de0aba683ee85ee1258288c7e0394c9b4e3aa87959cf0fb5`.

La evidencia estructurada completa está en `EVIDENCIA_AUTOR_CONSUMIDOR_FRONTERAS_V2_2026-09-27.json`: hashes antes/después, comandos, UTC observadas, duración, salida y los ocho casos de la fixture ajena reejecutados por el autor. No se traslada su etiqueta original de revisor a una nueva revisión de raíz: la envoltura declara expresamente `REEJECUCION_AUTORAL_DE_FIXTURE_AJENA`.

## V1 preservada, sin reconstrucción retroactiva

Antes de editar se copiaron mediante `apply_patch` los bytes íntegros de V1 a:

- `fixtures/reviewed_sentence_spans_v1_fc640bc_20260927.py`: `fc640bcbd7a2a5be20d82320203cbf0a7ce13f6d39457437191a5f105f5b7444`.
- `fixtures/test_reviewed_sentence_spans_v1_b23fbdd_20260927.py`: `b23fbdd623b4951c831406bb524734571b595626d24e0f7134c09303ee5ccc4f`.
- `fixtures/contrato_consumidor_fronteras_v1_0c991b1_20260927.md`: `0c991b157cfa9f32fe0e790757273b482e94f3ea15876a544e74cef0850e85a9`.

Sus huellas coinciden con la entrega congelada; los archivos de entrega/contrato/evidencia V1 originales tampoco se reescriben. La revisión ajena `REVISION_INDEPENDIENTE_FRONTERAS_V1_NC_2026-09-27.md`, su evidencia `86a7b090…` y fixture `11df3e02680512fbd7e2f78d53e597f40fa0a0003fe68be61bc1af186ff47217` permanecen intactas. V1 conserva sus siete bypass y el fallo autoral del test: los resultados posteriores no los borran.

## Delta técnico

**NC-FRON-01.** `_Inputs.verify` conserva su relectura exacta de bytes/stat y añade, después de todas las lecturas, un segundo barrido de identidad/stat sobre todas las entradas. Así se rechaza la modificación de una entrada ya releída durante la lectura de una nota posterior, incluida ABA y sustitución idéntica por otro inode. El barrido final también es secuencial: no promete transacciones ni sustituye aislamiento para escrituras después de las últimas observaciones.

**NC-FRON-02.** `_nominal` rechaza exactamente `pendiente`, `n/a` y `desconocido`, con normalización NFKC/casefold/espacios, en las tres identidades y ambos motivos (proponente/revisor). Se conserva el rechazo de blancos. La lista es una guarda negativa acotada, no autenticación positiva: no prueba quién escribió, si leyó, ni si el motivo es verdadero o suficiente. No rechaza por simple aparición de esas palabras dentro de una explicación; se conserva expresamente esa separación respecto de una ontología semántica.

**Fallo autoral separado.** Sólo se corrigen los offsets del fixture `test_diagnostic_cannot_point_at_a_different_cut`: `[0,16)`/`[17,23)` pasan a `[0,17)`/`[18,23)`. Ahora el fixture no omite el punto 16, llega al rechazo por corte asociado a otro punto y mantiene la misma expectativa. No se debilita la guarda de cobertura.

No cambia el esquema de los expedientes, composición de spans, elecciones, hash completo de contexto/segmentador, reglas de evidencia, independencia, cronología o población. La ruta del docstring apunta al contrato V2. Segmentador y pruebas preexistentes permanecen respectivamente en `f6f808cf1102901616ca8e77984f4c4e5db11493d902169b0e35ca334f1f3854` y `9d1a9545f7f2bd39e436de7c9d451eec4fc3551a65f65a354c015d43f5264296`.

## Corridas autorales reales

`python3 -m unittest tests.test_reviewed_sentence_spans tests.test_content_trace_sentence_boundaries`: 74 tests, cero fallos/errores, 6.843 segundos; inicio 18:52:22Z, fin 18:52:29Z. Son 28 métodos nuevos y 46 preexistentes; el número no cuenta cada subcaso como test independiente. Una corrida preliminar de estos mismos métodos también pasó en 6.542 segundos, sin sustituir la corrida registrada.

Las nuevas regresiones ejercen 12 intercalaciones durante la segunda lectura de la nota: prosa, código, registro o expediente ya releídos × edición, ABA o reemplazo idéntico. Comprueban que la mutación ocurrió y que se rechaza por el barrido final. Otras 20 variantes prueban los cinco campos nominales × cuatro grafías de los tres marcadores, incluyendo NFKC. Un positivo adicional limita el alcance de esa guarda: una explicación completa que contiene `pendiente` no se autentica ni se descarta mecánicamente por ese token.

La fixture ajena original se reejecutó sin cambios a las 18:52:29Z: acepta su único caso válido y rechaza sus siete bypass previos. Las tres mutaciones se observaron realmente durante la segunda lectura de la nota. Las cuatro identidades/motivos ausentes se rechazan aunque las huellas ficticias sean coherentes. Los expedientes son ficción de pruebas; esto no adjudica ninguno del corpus.

## Pendientes

V2 queda fija para reinspección independiente. No se declara cerrada la NC por propia autoridad, ni probado todo el contrato por estas corridas. Persisten el censo completo de densidad, su alcance integral y ontología, las adjudicaciones reales de fronteras y la integración posterior revisada. **Frontera ≠ densidad ≠ ciencia.** No se ejecutó ni se declara aprobado `make verify` completo desde este componente.

# Consumidor de fronteras V2: revisión ampliada independiente

Dictamen del componente completo: **NO_CONFORME**, por **NC-FRON-03**. Los arreglos de NC-FRON-01/02 sí rechazan los contraejemplos previos y las ampliaciones indicadas abajo; ese resultado limitado no aprueba el módulo entero.

Revisor `/root/verificacion_fuentes_nuevas`. Leí el módulo completo, sus tests completos, el contrato V2 y la revisión independiente V1. No redacté este consumidor, su contrato ni sus tests. Sí fui autor de cambios anteriores del segmentador `build_content_trace.py`; esta revisión no es una nueva certificación independiente de ese código ni de la corrección universal de sus diagnósticos. El objeto independiente es cómo el nuevo consumidor valida y compone las decisiones nominales, incluida su interacción observable con los candidatos existentes.

## Versiones y alcance fijo

- Consumidor `scripts/reviewed_sentence_spans.py`: `66db11c8fcb359ca5e162ebec2d31a9b99d750e735677f7f00ac29282854f574`.
- Segmentador: `f6f808cf1102901616ca8e77984f4c4e5db11493d902169b0e35ca334f1f3854`.
- Tests autorales: `e03fbcefaea5f35f42a6928da386c76abf25dbc32a8ff0b7d0eb5106daa6abf7`.
- Contrato V2: `c6a9cfeb6618d554de0aba683ee85ee1258288c7e0394c9b4e3aa87959cf0fb5`.

La corrida propia definitiva fue `2026-09-27T19:01:56Z`–`19:01:59Z`: **99 casos, 96 PASS y 3 FAIL**. Todos usan expedientes expresamente ficticios en `/tmp`; no se consume ni produce una adjudicación viva. Construí propuestas, revisiones y spans esperados en una fixture propia, sin usar la factoría de los tests autorales ni `_compose` para generar su resultado esperado. La captura de inventario sí usa la API bajo prueba para obtener el catálogo que exige su contrato. Las cuatro entradas anteriores se releyeron y permanecieron idénticas.

## NC-FRON-03: integridad de la cita no garantiza su pertenencia a la oración

Severidad P1 para la integración de fronteras: se emiten spans declarados conformes a una propuesta que separa una cita pospuesta de la oración a la que pertenece. No se afirma que el consumidor apruebe con ello ciencia ni densidad; todavía está aislado.

Texto exacto del primer caso:

```text
Se analizaron spp. [C-001] Otro resultado. [C-002]
```

Con la alternativa `corte` de `AMBIGUA_ABREVIATURA_TERMINAL`, un expediente ficticio completo y sus huellas correctas, `consume_reviews` devuelve sin error:

| Span Unicode | Texto |
|---|---|
| `[0,18)` | `Se analizaron spp.` |
| `[19,26)` | `[C-001]` |
| `[27,50)` | `Otro resultado. [C-002]` |

La cita C-001 **no se presta en esta reproducción a la tercera oración**. El fallo concreto es distinto: queda como unidad independiente, separada del enunciado previo. Que el grupo `[C-001]` esté íntegro y contenido en exactamente un span no acredita que ese span sea el de su oración. La condición de `_compose`, líneas 304–307, sólo comprueba la primera propiedad.

Lo mismo ocurre cambiando únicamente la cita pospuesta por `[S10 p. 3]` o `[BN-114]`. En los tres casos el corte nominal aceptado produce una unidad formada sólo por la cita; las salidas completas, offsets y directorios temporales están en la evidencia. No se trata de un expediente obsoleto, una cita mal cerrada, offsets en bytes ni una identidad propia disfrazada: se reataron correctamente las huellas ficticias y el resto del contrato se satisface.

El candidato que expone el problema procede del diagnóstico vigente: su alternativa de corte termina tras `spp.` antes de la cita. Eso no autoriza al nuevo consumidor a convertir esa alternativa en una composición válida sin preservar la asociación que ya exige el contrato de citas pospuestas de NC-DEN02. Es una insuficiencia de la compatibilidad entre catálogo y consumidor, no una adjudicación semántica de `spp.` en el corpus.

Reparación mínima propuesta, sin implementarla aquí: agregar una guarda explícita de pertenencia de los grupos pospuestos a la unidad previa y rechazar las composiciones incompatibles con ella. No basta con «grupo íntegro». No trasladar silenciosamente cortes firmados, inventar spans distintos de la propuesta ni escoger automáticamente entre `corte` y `abreviatura`; si se modifica el catálogo o la composición contractual, debe ligarse la nueva versión y someterse la propuesta exacta a revisión. Las citas precedentes, las pospuestas, los cierres, enlaces y grupos contiguos necesitan pruebas diferenciadas; una regla que concatene toda unidad de sólo-cita sin distinguir su posición sería otra inferencia encubierta.

## Cobertura técnica que sí pasa

Las 96 expectativas satisfechas incluyen ocho positivos: corte/fusión Unicode, cuatro composiciones distintas de dos fronteras, ausencia de diagnóstico sin emitir aprobación y un pasaje de evidencia con offsets Unicode interiores. Los negativos prueban población y orden de bloques, elecciones omitidas/repetidas, esquema cerrado, spans incompletos/solapados/falseados, conservación de cortes no ambiguos, independencia normalizada NFKC y espacios, fechas imposibles/futuras, tipos booleanos/números incompatibles, revisión no ligada, pasajes falsos/ausentes/duplicados, contexto vecino modificado conservando la línea, rutas y aliases, JSON duplicado/no finito/no UTF-8, prosa/código/notas/revisiones obsoletos y doce carreras de relectura.

Las doce carreras son cuatro roles ya releídos (prosa, código, ledger y revisión) por tres mutaciones (edición, ABA y sustitución idéntica por otro inode), ejecutadas durante la segunda lectura de la última nota. La fixture comprueba que la mutación efectivamente ocurrió. Las doce se rechazan por el barrido final; no se promete una transacción ni protección contra escrituras posteriores a las últimas observaciones. Quince casos adicionales rechazan los tres marcadores nominales ausentes en las cinco posiciones pertinentes, incluso NFKC.

Reejecuté sin cambios la fixture original de raíz: sus ocho expectativas pasan, incluidas las siete que V1 aceptaba indebidamente. La envoltura preserva su campo original de autor/revisor y declara quién ejecutó esta nueva corrida; no rebautiza su autoría. También ejecuté `python3 -m unittest tests.test_reviewed_sentence_spans tests.test_content_trace_sentence_boundaries`: **74 tests, 6.538 s, OK**. Esa suite no incluye el nuevo defecto y no sustituye los tres rechazos pendientes.

## Prueba durable y preservación

- Fixture propia definitiva: `fixtures/revision_ampliada_independiente_fronteras_v2_20260927.py`, SHA `740e7381c4e51273a245dfacc7f348acc5e5eca46647bb6dee3fee4242d0d498`.
- Evidencia definitiva: `EVIDENCIA_AMPLIADA_INDEPENDIENTE_FRONTERAS_V2_2026-09-27.json`, SHA `c1968d9dbd175a65294451d0deb2bd540aff785f61ce3f2154eebcd4e4f70d70`.
- Reejecución de la fixture ajena, con alcance y autoría conservados: `REEJECUCION_INDEPENDIENTE_FIXTURE_RAIZ_FRONTERAS_V2_2026-09-27.json`, SHA `04b503ca9a7a8e29148fb5741ebfed699d6b2aa9fff56b5ea4c3686fa1b809f2`.
- Snapshot del consumidor inspeccionado: `fixtures/consumidor_fronteras_v2_66db11c_20260927.py`, con la misma SHA `66db11c8…f574` del módulo vivo.

La fixture y evidencia `_INICIAL` permanecen intactas: allí hubo 95 PASS y cuatro fallos. Uno era un error propio de la prueba, que añadió `CAMBIO` como código ejecutable y obtuvo `NameError`, en lugar de un comentario Python válido para probar obsolescencia. Se conservó esa corrida (evidencia SHA `9b7d9434a8a56bef92cdff9074b65467ee0ca36a51dad34de6d22725458d8e20`), se corrigió sólo esa entrada ficticia y se repitieron los 99 casos. No se confundió la excepción bloqueante de aquel caso con un bypass del consumidor ni se ocultaron los tres bypass reales.

No modifiqué implementación, corpus, matrices, firmas, criterios científicos ni archivos ajenos. V1 y su NO_CONFORME permanecen históricos; V2 conserva este nuevo NO_CONFORME. No se adjudican las fronteras vivas, el alcance completo de prosa, densidad, el censo C/S, R0393 ni `make verify`.

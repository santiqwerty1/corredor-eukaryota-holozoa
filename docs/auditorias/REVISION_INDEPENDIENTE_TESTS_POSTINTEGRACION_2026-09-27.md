# Revisión independiente del delta de tests posintegración

Dictamen **CONFORME TÉCNICO LIMITADO: adaptación sin rebaja de las exigencias anteriores aplicables**, a **2026-09-27T18:17:21Z**. Revisor `/root/revision_residuales/candidatos_editoriales`, no autor del delta. Esta revisión no adjudica ciencia, ni autentica por sí sola toda la materialización, ni cierra `make verify`.

## Bytes y alcance

Objeto: `tests/test_build_atomic_cell_claims.py`, SHA `5fb4c802e6aa5fe2643878eb5921391efed2c626863421931b2309da1cd99717`. Base anterior `32046f8226b81e815a0d3fa429c751d3f8fd40b8cdaa78a231ef06b75832c19d`. Parche autoral preservado `fixtures/delta_tests_32046_a_5fb4_20260927.patch`, SHA `b271a376ff7e7c165c332cc17ca5349470dcf554e5fbf72349dd2ce7334d2c3c`.

Se invirtió ese parche observado en memoria y el resultado reproduce exactamente el SHA de la base; no se construyó un snapshot histórico supuesto. El inventario AST de métodos antes/después es idéntico y sólo cambian:

- `AtomicCellClaimTests.test_live_targets_are_one_to_one_and_literal`.
- `AtomicCellClaimTests.test_semantic_corrections_preserve_original_review_evidence`.

Producción intacta: constructor `84d60b0fbbe3882bb5159510fa2b6eba37c5760f700a791d83044dbb52cb255c`; remediador `87ec861f175946c51bea6f3cde9b9cf9e3ddf3ede5dfe0aaed57df612dd2f037`. No se alteró canon, validadores, firmas o tests por parte del revisor.

## Exigencias conservadas y nuevas

Las **807 activas** conservan el literal entre comillas en Afirmación, el contenido en Objeto y su ancla C en el mapa. Las **816** conservan unicidad/cuenta, Fuente no vacía y estado revisado. Se añade igualdad byte a byte de los payloads C/mapa con el canon actual.

La excepción a representar el contenido positivo retirado se limita al conjunto exacto de nueve IDs: C2468, C2469, C2474, C2475, C2598, C2601, C2612, C2708 y C2709. Para ellas se exige fila canónica completa, terna `glosa`/`tiene_estado*`/`superada`, sucesoras nombradas en la fila y presentes en el mapa, sin autocontenedor ni otra retirada como apoyo, y preservación de la fila del mapa. Esto reemplaza la exigencia incompatible de resucitar literalmente la proposición retirada, no permite omitirla para cualquier otra C.

Las **40 correcciones** se comprueban como los 15 IDs previos y 25 nuevos expresamente enumerados. Las aserciones de contenido de las 14 correcciones antiguas de criterio, y de contenido/huellas anteriores y nuevas de C2783, permanecen intactas. Para las 25 nuevas se comprueban el valor/hash rechazados, todos los campos originales salvo contenido/hash que legítimamente cambian, y la coherencia del hash del nuevo literal. No se equipara esa coherencia con revisión científica del literal.

## Adversarios propios y ejecuciones

Probe nuevo `probe_independiente_tests_postintegracion_2026-09-27.py`, SHA `6672809a85b3661a1dd5fa1a4f31b09031c4425dcbfd4fc874a6388f6dc5ef75`. Ejecución **18:15:51–18:16:37Z**. Evidencia completa: `EVIDENCIA_INDEPENDIENTE_TESTS_POSTINTEGRACION_2026-09-27.json`; CSV nominal `dictamenes_independientes_tests_postintegracion_2026-09-27.csv`.

Los mutantes viven en memoria y aíslan las aserciones de los dos tests. Se parchean entradas y retorno del builder únicamente dentro del harness de prueba; **no son ensayos de aceptación del pipeline productivo ni expedientes científicos ficticios**.

**169 escenarios, todos con resultado esperado**: 76 para filas/mapas y 93 para correcciones. Se rechazan los 165 escenarios previstos como inválidos; dos baselines y dos controles de límite son aceptados. Cobertura nominal:

- Drift de bytes en C/mapa, cuenta/duplicación de IDs, retirada extra y falta de sucesión.
- Pérdida del literal de Afirmación/Objeto o ancla en tres activas representativas (C1996, C2705 y C2813); la lectura del bucle confirma la misma regla para las 807.
- Para **cada una de las nueve retiradas**, alteración de cada componente de la terna, autocita, falta de sucesoras en mapa y ausencia de inscripción. Además, retirada sin nombres en su fila, apoyo a otra retirada, fuente vacía y mapa pendiente.
- Para **cada una de las 25 correcciones nuevas**, alteración del valor histórico, de la evidencia original del target y del hash nuevo; todos rechazados. Supresión de una corrección también rechazada.
- Para **cada una de las 15 previas**, un literal nuevo alterado con hash recalculado sigue siendo rechazado.

Como contraste real sin mocks, dos builds posteriores a integración son byteidénticos con **816 targets, 9 retiradas y 807 activas**; los payloads son exactamente los canónicos. C SHA `d64bd5a856f027ba9a877ce73ab687e44182ae2690e63e20a18d1134818c46f3`; mapa `6e94c6bec1c9432b858eea1fee797a9a3e69b1960ff0423d0938f88814e3237b`. No se materializó nada desde este probe. Entradas, historia y código mantienen sus huellas antes/después.

Comprobación suplementaria ejecutada por este revisor: `python3 -m unittest tests.test_build_atomic_cell_claims tests.test_residual_semantic_dispositions tests.test_remediate_trace_residuals`: **93 tests, 15.435 s, exit 0**. No se toma la ejecución autoral como propia.

## Límites probados, no escondidos

Dos controles intencionalmente aceptados delimitan la garantía:

1. Alterar una nota del mapa tanto en el payload simulado como en su canon simulado mantiene la igualdad interna. Este test no autentica esa nota contra un expediente externo.
2. Sustituir el nuevo literal de C2595 en el retorno simulado de `_apply_corrections` y recalcular su hash satisface el test de correcciones. Los 25 IDs nuevos se fijan por membresía exacta y preservación del target/hash, **no por literal nuevo anclado individualmente a su expediente firmado**.

No son regresiones de los 15 controles antiguos ni evidencia de que las modificaciones pasen el constructor real, el contrato de disposiciones o la revisión nominal. Tampoco se presentan como nueva conformidad científica. Para esa garantía siguen siendo imprescindibles los expedientes nominales exactos y sus consumidores independientes. La frase «40 correcciones exactas» debe leerse como conjunto nominal y condiciones mecánicas anteriores, no como autenticación científica autónoma.

Este delta es una adaptación acotada y más estricta en igualdad de salidas/estado, sin cambio de validadores ni eliminación de pruebas. Quedan fuera la adjudicación global de los controles manuales, la validez de todas las fuentes/afirmaciones y el cierre determinista, idempotente y aislado de `make verify`.

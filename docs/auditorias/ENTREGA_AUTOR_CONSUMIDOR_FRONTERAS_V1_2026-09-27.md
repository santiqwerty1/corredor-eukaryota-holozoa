# Entrega autoral aislada de adjudicaciones de fronteras V1

Autor: `/root/revision_residuales/candidatos_editoriales`. Fotografía observada: 2026-09-27T18:46:48Z. Rama: `codex/cierre-plan-pendiente`.

Estado: **entregado para revisión ajena, no aprobado ni integrado**. La ejecución final no es verde: 71 pruebas, un fallo de fixture descrito abajo. Se conserva esta versión para la reproducción independiente de una posible ventana de concurrencia advertida por raíz. No se ha firmado ninguno de los 226 bloques reales ni cambiado prosa, datos, Makefile, segmentador o sus pruebas preexistentes.

## Archivos y API

- `scripts/reviewed_sentence_spans.py`: SHA256 `fc640bcbd7a2a5be20d82320203cbf0a7ce13f6d39457437191a5f105f5b7444`.
- `tests/test_reviewed_sentence_spans.py`: SHA256 `b23fbdd623b4951c831406bb524734571b595626d24e0f7134c09303ee5ccc4f`.
- `CONTRATO_AUTOR_CONSUMIDOR_FRONTERAS_V1_2026-09-27.md`: SHA256 `0c991b157cfa9f32fe0e790757273b482e94f3ea15876a544e74cef0850e85a9`.

El contrato se escribió primero y detalla los esquemas cerrados. `capture_inventory(root, paths)` captura todos los bloques reconocidos como prosa dentro de las rutas ordenadas aportadas por el llamador. `consume_reviews(root, paths, registry_path, as_of_utc=...)` exige adjudicación completa de sus fronteras ambiguas y devuelve sólo los spans nominalmente elegidos de esos bloques. No devuelve aprobación de los bloques sin diagnóstico ni calcula herencia de C, densidad o apoyo científico.

El inventario liga bytes del segmentador y de archivos completos, orden, localizador, ordinal, texto normalizado y contexto. Las alternativas y decisiones conservan offsets Unicode explícitos. La composición mantiene los cortes no ambiguos, impide omisiones/solapamientos y conserva los grupos de cita íntegros sin adjudicar su pertinencia. La propuesta distingue autor del texto y autor de las elecciones; el revisor debe diferir de ambos, declarar independencia y lectura contextual, y ligar una revisión separada a la propuesta exacta. Fechas UTC válidas y ordenadas, notas locales exactas, esquema cerrado y referencias confinadas constituyen condiciones necesarias, no autenticación de lectura o identidad.

Se leyeron completos el contrato del censo de densidad, el segmentador vigente y sus pruebas de fronteras. Los SHA del segmentador y pruebas preexistentes se mantuvieron respectivamente `f6f808cf1102901616ca8e77984f4c4e5db11493d902169b0e35ca334f1f3854` y `9d1a9545f7f2bd39e436de7c9d451eec4fc3551a65f65a354c015d43f5264296` entre lectura inicial y fotografía final. Ello no afirma que sean idénticos a HEAD: son objetos del trabajo previo de raíz.

## Pruebas autorales y fallos preservados

Todos los expedientes de prueba son explícitamente ficticios, dentro de directorios temporales, con autores/revisores/fechas de fixture. No acreditan lecturas reales. Las pruebas cubren Unicode, cada elección y población exacta, orden, falta y duplicación, variantes no admitidas, esquema/tipos/JSON, evidencia ausente o adulterada, circularidad/rutas/alias, independencia, cronología, contexto/código movido, citas sin préstamo y relecturas con edición, sustitución idéntica o ABA.

Dos corridas anteriores pasaron 69 pruebas (4.725 y 4.981 segundos). **No certifican la versión final**, que añade dos tests y una guarda para asociar cada corte a su punto. La corrida final de 25 pruebas nuevas + 46 existentes terminó con 70 correctas y un fallo en 5.231 segundos. `test_diagnostic_cannot_point_at_a_different_cut` usa `[0,16)` y `[17,23)` para `Modelo B. este D. dato.`; omite el punto de índice 16 y obtiene correctamente `Texto omitido entre spans` antes del mensaje esperado. La reparación pendiente del fixture es usar `[0,17)` y `[18,23)`, no relajar cobertura ni cambiar el consumidor para admitir texto omitido. No se corrigió después de congelar esta entrega.

Los resultados y el fallo completos se conservan en `EVIDENCIA_AUTOR_CONSUMIDOR_FRONTERAS_V1_2026-09-27.json`. La hora de captura es real y posterior; no se inventaron horas de inicio/fin de esas corridas.

Raíz señaló una posible ventana en `_Inputs.verify`: los archivos se releen secuencialmente sin barrido final de identidades después de la última lectura. Mutar una entrada ya releída mientras se lee la última nota podría producir una salida obsoleta. Este informe **no adjudica ni corrige** esa observación: conserva los bytes para adversario y dictamen independientes. Las pruebas autorales de mutación antes de comenzar la relectura no demuestran inmunidad frente a esa intercalación.

## Límites y pendientes irrenunciables

La exhaustividad de `paths` y de las clases de prosa que reconoce `narrative_blocks` pertenece al futuro censo íntegro. Este consumidor no comprueba todavía la ontología general ni unidades que el parser actual excluya. La ausencia de disparadores nunca es aquí una firma positiva. Un hash no hace verdadera una nota, ni el booleano de independencia demuestra identidades; requieren revisión ajena real. El horizonte UTC debe proceder del llamador y no se rellena automáticamente.

Pendientes: resolver el fixture fallido y cualquier defecto reproducido por revisión independiente; revisar el módulo exacto con otro agente; diseñar posteriormente su integración sin eludir ambigüedades; ejecutar el censo completo de densidad y sus revisiones sustantivas. **Frontera ≠ densidad ≠ ciencia.** Ningún control global ni `make verify` se declara cerrado desde esta entrega.

# Revisión independiente del inventario completo para densidad

Dictamen: **CONFORME_COBERTURA_LITERAL_LIMITADA** de la fotografía `d723fe70ed78cf1b212028c07243f8f5903206b7eee0c55ed13d56002cf5fbd1`, no conformidad científica ni censo de densidad terminado. Revisor `/root`, distinto del autor `/root/revision_residuales/candidatos_editoriales`.

Leí íntegros la propuesta de universo, su generador de 282 líneas y el contrato previo; contrasté el mandato original de densidad de §16. El universo propuesto distingue correctamente cobertura de bytes, unidades lingüísticas, contenido tabular y proyecciones. No limita el censo a las 226 ambigüedades o los 44 segmentos sin C ni convierte tipos estructurales en exenciones automáticas.

## Cotejo propio

La fixture propia `fixtures/cotejo_raiz_universo_densidad_20260927.py`, SHA-256 `0fdbcb46ee4f25e23ac79c284dc8c66eef9bff7bb085f56107048a8bc2736a75`, **no llama al generador autoral** para reconstruir las unidades ni sus textos esperados. Lee orden/índice, los 74 archivos del inventario y las entradas canónicas; decodifica de nuevo los CSV y recompone plantillas y proyecciones con una implementación propia del formato leído.

Ejecución real `2026-09-27T19:13:48Z–19:13:49Z`: 114.094 comprobaciones mecánicas, cero fallos; 206 archivos capturados. Esa cifra no representa revisiones semánticas. Se verificó:

- Membresía exacta de 26 plantillas y 97 CSV, incluidos los CSV presentes en los cuatro directorios canónicos: ninguno falta del índice ni sobra en él.
- Reconstrucción literal de las 4.771 líneas/400.273 bytes y sus offsets Unicode/UTF-8 diferenciados, sin pérdida de encabezados, listas, código, glosas o espacios.
- Filas completas y campos individuales: 7.238 filas de datos, 65.085 valores contando cabeceras; shards contiguos, sin huecos o duplicaciones.
- Las 97 ocurrencias de placeholders, sus destinos y ambas proyecciones exactas; 26 textos sintéticos readable conservados.
- Reproducción independiente de los dos hashes de informes proyectados y del desfase observado de 3.039 bytes en cada informe. No se escribieron derivados ni se los usó para justificar su fuente.
- Huellas de las partes/entradas, relectura final de bytes e identidad y barrido final de identidades. No se promete inmunidad después de esas observaciones ni una transacción del filesystem.

Evidencia íntegra: `COTEJO_INDEPENDIENTE_UNIVERSO_DENSIDAD_2026-09-27.json`, SHA-256 `7aeb5954794f67e945412d9133cd19c339c4c0fa896100a2a1b4706554a4253e`.

## Qué no queda adjudicado

El dictamen demuestra cobertura literal de esta fotografía, no que las etiquetas formales, 1.915 bloques o 2.286 spans provisionales sean la segmentación lingüística final. Las líneas son unidades de cobertura, no oraciones. El inventario no es un ledger de `NO_APLICA`, y su lectura mecánica no certifica las 65.085 celdas como revisadas científicamente.

La futura puerta debe consumir disposiciones nominales sobre toda la población pertinente, con las siete categorías originales; conservar las unidades pendientes; fijar contexto/citas propias; y exigir revisión independiente de fronteras y densidad. Una C o DOI existente no prueba el soporte. La evidencia de cada afirmación científica y sus segundas revisiones sigue teniendo su propio circuito.

Las tablas renderizadas son proyecciones de las celdas canónicas, no nuevos registros que vuelvan a contarse. Los textos nuevos del renderer sí se inventarían como tales. Las partes meramente estructurales pueden recibir una decisión de aplicabilidad fundada en su contenido real; no se les asigna desde aquí una exención masiva por ruta, tipo o ausencia de palabras disparadoras.

La admisión honesta de `sin localizar` permanece vigente: esta revisión no la convierte en pasaje recuperado ni adelanta el trabajo aplazado de mejorar todos los localizadores. Tampoco cambia R0393/R0394, el estado del registro C/S, controles manuales o `make verify`. Cualquier edición posterior requiere nueva fotografía explícita o vinculación nominal a la versión revisada; no renovación silenciosa de hashes.

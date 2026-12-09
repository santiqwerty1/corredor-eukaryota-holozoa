# Universo autoral para el futuro censo de densidad R-0393/R-0394

Autor: `/root/revision_residuales/candidatos_editoriales`. **Inventario y propuesta, no dictámenes.** Cotejo observado a 2026-09-27T19:06:23Z–19:06:26Z. No se aprueban fronteras, densidad, ciencia, controles ni el cierre global. No se modifica prosa, canon, revisiones reales, segmentador, Makefile o renderer.

## Mandato y separación de objetos

El literal original, `docs/C01-PROMPT-INVESTIGACION.md:281`, exige localizador en toda oración de prosa con fecha, cifra, taxón atribuido a un autor, parentesco, carácter diagnóstico, mecanismo propuesto o atribución de hipótesis; de faltar, exige conservar la oración, anteponer `[SIN FUENTE]` y explicar en la misma línea su inclusión. Una C identificada no equivale por sí sola a localizador ni a apoyo primario leído. Una marca honesta de falta de localización tampoco equivale a un pasaje recuperado.

Este inventario conserva el universo de texto antes de decidir aplicabilidad. No clasifica una oración como exenta por carecer de números, regex, C o palabras disparadoras. **Las unidades estructurales se distinguen, no se declaran automáticamente `NO_APLICA`.** Fronteras, densidad y apoyo científico deberán tener objetos/revisiones separados, con segunda lectura independiente de la versión final.

## Fuente autoritativa y cobertura literal

La fuente del entregable es el grafo formado por `docs/order.txt`, sus 26 destinos, `data/table_index.json` y los 97 CSV que resuelven sus placeholders. La membresía de `docs/secciones/*.md` coincide exactamente con los 26 destinos de order en esta fotografía. Se encontraron 97 placeholders, uno por tabla indexada, sin duplicados ni tablas indexadas ausentes. Se fijaron 132 entradas: estas fuentes, los dos informes derivados, prompt/contrato y código empleado.

Se leyeron íntegros los bytes de las 26 plantillas y todos los CSV para inventariarlos; esto **no es una lectura/adjudicación científica completa** de sus afirmaciones. El catálogo de líneas preserva cada carácter de cada plantilla, incluidos espacios y finales de línea. La concatenación de las unidades reproduce byte a byte cada archivo. Encabezados, listas, preámbulo y apéndices no desaparecen por los filtros del segmentador.

El inventario está en `inventario_autor_universo_densidad_2026-09-27/indice.json`, SHA256 `d723fe70ed78cf1b212028c07243f8f5903206b7eee0c55ed13d56002cf5fbd1`. El índice liga los SHA de las otras 73 partes. Total: 74 archivos JSON y 9.468.085 bytes. Se fraccionó para conservar todos los literales sin convertir los informes duplicados en otro corpus. Ninguna parte es un ledger de aprobación.

### Tres capas sin duplicar unidades

1. **Plantillas canónicas:** `plantillas_*.json`. Cada línea conserva ruta, orden, localizador, literal completo, hash, offsets Unicode sobre archivo y offsets UTF-8 separados. Las líneas son una partición de cobertura, **no una afirmación de que cada línea sea una oración**. Su tipo describe forma observable: encabezado, lista, código, placeholder, etc. Las glosas, pies/leyendas o rótulos que se escriben como texto ordinario permanecen en ese texto; las marcas formales no deciden su contenido científico.
2. **Tablas canónicas:** `tablas_*.json`. Cada CSV se conserva por filas y valores de todos sus campos, incluidas cabeceras, columnas de identidad, metadatos y campos con `n/a`. Identidad de celda: tabla, número de fila CSV incluida cabecera (1), índice de columna (1-based). Se guardan localizadores de líneas físicas CSV, hash de fila y archivo. `valores[j-1]` es el literal decodificado del campo j; **no** se lo presenta como un offset del CSV escapado. Los shards de una tabla tienen intervalos disjuntos y completos de filas. No se excluyen columnas por regex ni se cuenta el mismo campo de nuevo al verlo renderizado.
3. **Proyecciones/diagnósticos:** `bloques_parser_*.json` y campos del índice. Los bloques normalizados y sus spans son vistas provisionales de las plantillas, no nuevas unidades que se sumen a sus líneas. Los offsets se etiquetan expresamente como Unicode del bloque normalizado, sin inventar un mapa reversible al archivo. Cada ocurrencia de placeholder remite al único CSV fuente y a sus proyecciones full/readable. El texto sintético de enlaces del readable se conserva literalmente como texto generado propio, no como fuente científica. Las copias completas de registros y celdas en los informes no se vuelven a censar como afirmaciones independientes.

Si una celda contiene prosa que requiere densidad, deberá tratarse nominalmente en su celda canónica y marcar sus apariciones como proyecciones; tampoco se la excluye simplemente por estar dentro de una tabla. Las cabeceras, figuras/diagramas y textos estructurales requieren decisión expresa de aplicabilidad cuando corresponda. La sintaxis de las tablas generadas y los separadores de concatenación proceden del renderer versionado y no generan afirmaciones científicas por sí mismos; esa constatación estructural no adjudica el contenido textual que transportan.

## Cuentas de la fotografía

| Objeto observado | Cuenta |
| --- | ---: |
| Plantillas / líneas / bytes | 26 / 4.771 / 400.273 |
| Encabezados | 316 |
| Elementos de lista | 67 |
| Líneas de texto sin clasificación semántica | 1.805 |
| Contenido dentro de bloques de código | 88 |
| Aperturas / cierres de código | 22 / 22 |
| Espacios estructurales / separadores | 2.321 / 33 |
| Placeholders / CSV únicos | 97 / 97 |
| Tablas summary / node / claims / negative / appendix | 47 / 17 / 16 / 9 / 8 |
| Filas de datos CSV | 7.238 |
| Campos CSV, incluidas cabeceras | 65.085 |
| Textos sintéticos de enlaces readable | 26 |
| Bloques del parser, sin filtros editoriales ni de archivo | 1.915 |
| Bloques prosa / arista del parser | 1.827 / 88 |
| Spans provisionales del parser, sin filtros | 2.286 |
| Bloques ambiguos / fronteras candidatas | 226 / 235 |
| Segmentos del filtro de traza actual, prosa / arista | 2.130 / 83 |
| Segmentos de ese filtro sin C propia | 44 |

Los 226 bloques/235 fronteras son candidatos no adjudicados. Los 44 segmentos sin C están enumerados con literal, ruta, localizador, ordinal, hash y presencia de ambigüedad en `segmentos_sin_C_filtro_actual` del índice. **No se declaran 44 fallos científicos:** incluyen, por ejemplo, rótulos de fichas y cortes provisionales en nombres abreviados. Tampoco son el universo completo de densidad: una oración con C puede incumplir el mandato de localizador o apoyo, y el parser anterior omite encabezados u otras formas.

La medición preliminar tuvo 2.115 segmentos de prosa filtrada; antes de esta fotografía se añadieron las 15 glosas de §0 comunicadas por raíz. La fotografía final liga los bytes nuevos y da 2.130, mientras 226/235 y 44 permanecen iguales. No se han atribuido ambas cuentas a un mismo estado ni actualizado retrospectivamente una firma.

## Derivados desfasados, no nuevas fuentes

Los informes se leyeron y hashearon, y se regeneraron **sólo en memoria** desde las mismas capturas de datos y código. Ambos difieren del estado observado: la proyección actual añade 3.039 bytes respecto del informe guardado, coherente con el cambio reciente de §0 informado por raíz; el hecho probado aquí es la desigualdad exacta de bytes y hashes, no una aprobación de ese delta.

- `docs/informe.md`: observado 1.368.679 bytes, SHA `3de202eac0e9b676c52d9d3a7536179e11b9639a0d31cf662762be059a3dc2df`; proyección 1.371.718 bytes, SHA `79c5252cbfedc2226ad5fa8113232ff4102c32b18535375b229418535821eda3`.
- `docs/informe_completo_autocontenido.md`: observado 3.663.722 bytes, SHA `d4c638a09a12a21538042ceaf09688779f450fbfff36b53df3fe7ca9234178ef`; proyección 3.666.761 bytes, SHA `55ecfd784bad01df2c58f024e19c10fe9a9282298c3d49ff0df9debc79fe43de`.

La regeneración futura seguirá pendiente del integrador. No se cambia el canon para hacer coincidir un derivado obsoleto ni se usa ese derivado para autojustificar datos.

## Contrato propuesto para el consumidor posterior, no implementado aquí

Primero deberá fijar el universo completo desde orden/índice/archivos, sus membresías y bytes, y rechazar cualquier población omitida, duplicada, editada o mezclada. Las categorías formales del inventario no son exenciones. Cada unidad candidata debe recibir una disposición nominal: prosa adjudicable, contenido estructural con motivo, proyección de una unidad canónica identificada, o pendiente. Las unidades pendientes no se eliminan para obtener cero fallos.

La segmentación nominal debe ligar texto, contexto, código y todos los candidatos, con elección revisada en cada frontera ambigua. El consumidor de fronteras separado sigue en revisión; su resultado no autoriza a suponer que los tipos que el parser omite ya fueron cubiertos. Para bloques normalizados se necesita mapa reversible si se pretende emitir offsets de archivo; hasta tenerlo sólo son válidas sus coordenadas de bloque etiquetadas.

El ledger de densidad deberá incluir exactamente cada oración final del universo fijado, identificando sus unidades fuente y contexto. Debe conservar una decisión leída sobre las siete categorías, y exigir motivo nominal para `NO_APLICA` en vez de inferirlo por ausencia de disparadores. Para las categorías aplicables deberá ligar la cita/localizador de la propia oración y sus C/S/versiones, sin préstamo desde otra oración o desde una copia de la tabla. Debe distinguir localizador declarado, `sin localizar` honesto y `[SIN FUENTE]` con explicación en la misma línea; la admisión legítima de imprecisión no equivale a pasaje recuperado ni se revoca para forzar una cifra de pendientes menor.

Si se adjudica apoyo científico, el expediente debe contener la lectura primaria exacta de cada componente y sus límites; el código no la deduce de que exista una fuente o de un DOI. Autores, revisores, independencia, UTC reales ordenadas, hashes y evidencias no circulares serán condiciones necesarias. Las declaraciones no autentican por sí mismas una lectura. Una segunda revisión independiente del censo final no puede sustituirse por otra ejecución del consumidor. Ninguna conformidad anterior se hereda recalculando huellas tras una edición.

La salida del futuro consumidor sólo podría alimentar R-0393/R-0394 junto a esas revisiones y a las puertas ya existentes. El inventario aquí entregado **no cambia el estado de esos controles**, no permite aprobar todo un archivo por una etiqueta editorial y no reduce el censo a los 226/44 casos conocidos.

## Reproducibilidad autoral y límites

El generador read-only `fixtures/inventario_autor_universo_densidad_20260927.py`, SHA `58a3805dc2224d11bc636fb659688ecae6dce38e9df9bca68029ccc10864d5ae`, sólo emite JSON por stdout. La materialización se hizo mediante `apply_patch`. Cada extracción exigió la misma huella completa del índice; después se reconstruyó dos veces todo el conjunto y se compararon exactamente los 74 archivos. Se cotejaron además por separado concatenación de cada plantilla, continuidad de offsets, filas/campos de cada CSV y unicidad de placeholders. Capturas de bytes/stat y barrido final comprobaron quietud observada, no una transacción ni inmunidad después del chequeo.

Una primera corrida de preparación falló porque `Counter(entry_map)` contaba los valores del diccionario en vez de sus claves; se corrigió a `Counter(entry_map.keys())` antes de fijar la fotografía. No se modificó ningún dato para superar ese error del script. Las comprobaciones son autorales; sus asserts y el generador no se instalan como nueva puerta de producción ni como motor de aprobación.

La evidencia final está en `EVIDENCIA_AUTOR_UNIVERSO_DENSIDAD_2026-09-27.json`. Pendientes: revisión independiente de la exhaustividad de este inventario/contrato, diseño revisado del consumidor de densidad, decisiones reales de aplicabilidad y fronteras, evaluación de localizadores/apoyo, segunda revisión, regeneración e integración/verificación aislada. Cero firmas o aprobaciones reales fueron emitidas desde este lote.

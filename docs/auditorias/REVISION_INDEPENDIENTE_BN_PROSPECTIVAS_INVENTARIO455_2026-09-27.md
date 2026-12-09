# Revisión independiente de ejecución literal e integridad BN455

Revisor ejecutor: `/root/verificacion_fuentes_nuevas`. Informe emitido a
`2026-09-27T17:32:03Z`, en `codex/cierre-plan-pendiente`.
Independencia: `REVISION_INDEPENDIENTE_SIN_PARTICIPACION_EN_EJECUCION_AUTORAL`.
Se revisa la ejecución de `/root/inspeccion_relojes`, no la ciencia de las C.

## Dictamen y evidencia propia

**CONFORME_EJECUCION_LITERAL_E_INTEGRIDAD**, limitado al snapshot y las
operaciones que se enumeran aquí. La nueva ejecución real transcurrió entre
`2026-09-27T17:25:48Z` y `2026-09-27T17:30:43Z`: las 408 consultas negativas
conservan cero coincidencias literales; C2472 conserva tres y C2489 cinco.
Las 5.009 comprobaciones nominales resultaron conformes; se inspeccionaron sus
clases y resultados, no sólo el código de salida. Ningún payload fue aplicado.

- Fixture independiente: `fixtures/revision_independiente_bn455_20260927.py`,
  SHA-256 `ddf48ebe719282901993c3aceb483cb99ebd8f7079bc849762040585e3c089db`.
- Evidencia propia: `evidencia_revision_independiente_bn455_2026-09-27.json`,
  SHA-256 `51e03c9ca65ba6a07d6e16295c4e901e57c8ceead9ac96433a50555e85514eea`.
- Fechas propias de las 408 negativas:
  `ejecuciones_revision_independiente_bn455_2026-09-27.csv`,
  SHA-256 `9cfbdb2c0deb82789710c1d49063678a36151dfcf21b3c92276a31819da402ae`.

El JSON incluye las 410 consultas, sus tres componentes, todos los archivos
coincidentes, tiempos de inicio/fin por consulta, filas prospectivas ligadas
por hash, 194 entradas canónicas/de código y 455 archivos de fuentes. Las
copias duraderas se crearon con `apply_patch` y se cotejaron byte a byte con
las salidas originales de la ejecución en `/tmp`; ambas comparaciones fueron
idénticas. Se preservan sin reescribir los expedientes autorales y anteriores.

## Método efectivamente repetido

Primero ejecuté `remediate_trace_residuals.build()` real, exclusivamente en
memoria, entre `17:25:51Z` y `17:27:30Z`. Produjo 30 payloads y 408 probes.
Cada payload coincide con el autoral por ruta, bytes y hashes antes/después;
sólo siete CSV de `data/busquedas_negativas/` difieren del estado capturado.

Después construí las 410 consultas por un camino propio: identidad de la
primera columna de la fila de tabla, nombre del campo y valor histórico del
censo residual. No llamé a `nominal_query`, `nominal_components` ni al índice
en caché para efectuar la comparación directa. Decodifiqué de nuevo los bytes
de cada uno de los 455 archivos como UTF-8, ignorando errores, apliqué
`casefold` y normalización de blancos y busqué la coocurrencia de las tres
cadenas completas en cada archivo. Ningún comando contenido en CSV se ejecuta.

Las 410 consultas y sus componentes coinciden exactamente con la evidencia
autoral, y cada lista de archivos coincide con el resultado directo y de
caché registrado por el autor. Las negativas propias se ejecutaron desde
`17:28:12Z` hasta `17:30:41Z`. Las dos positivas están fechadas y enumeradas
individualmente en el JSON: C2472 a `17:29:15Z` (S130, S352, S435) y C2489 a
`17:29:21Z` (S133, S209, S352, S435, S441), todos artefactos XML. No se amplió
el conjunto histórico de positivos.

## Preservación y delta nominal

El inventario de 455 artefactos tiene SHA-256
`3750d9fa24ff5e6ed83d6a0a1fa088498d669380579671c6bfb899d03986956f`.
Al excluir únicamente las cuatro altas declaradas —suplementos S352 y S10,
copia de autores S517 y XML S563— se recuperan los 451 nombres, bytes y tamaños
anteriores con SHA-256
`62fe8db317f35c6679f79343610a8ebd1e1069944c66769b477742860e2791bc`.
Cada alta coincide con sus bytes y SHA declarados; no hay sustitución encubierta
de un archivo anterior dentro del alcance de esta fórmula de inventario.

Para cada una de las 408 filas BN se cotejaron la fila viva451, la prospectiva455
del build independiente y ambas filas del expediente autoral. La diferencia
permitida y observada es únicamente `451→455` en la descripción del universo
y la sustitución del hash del inventario. Consulta, resultado, ámbito y resto
de las celdas quedan idénticos. Los hashes de fila usan JSON de claves
ordenadas, Unicode, separadores compactos y un LF final. Las otras 23 salidas
del build son idénticas a los archivos capturados.

La captura inicial y final de `fuentes/`, `data/`, `docs/secciones/` y
`scripts/` coincide en bytes, membresía e identidad de archivo, con segunda
pasada de entradas y barrido final de identidad de fuentes. Respecto de la
captura autoral, la única entrada cambiada fue
`scripts/build_atomic_cell_claims.py`, aquí fijada en
`760892c34f00ff582223fcf08e48a6cf46adf2dbd2a3cb65f9da6aa459bbe066`.
El remediador usado sigue en
`85dfdc2db6e85ee2d4344321e4bfae7059a6f46a490a1d5b9f767e4a244d71c4`.
Esta constatación no aprueba el código del constructor ni su ciencia.

## Cronología y prospectividad

Los hashes del informe, JSON y CSV autorales coinciden con los tres objetos
asignados. Se validaron calendario, secuencia y ligadura nominal de sus 408
fechas: las consultas están después del build autoral y antes de su fin,
y esa ejecución precede a la nueva ejecución propia. El registro de integración
de las cuatro altas declara copia/comprobación anterior a ambas ejecuciones.
Es un cotejo documental de la cronología registrada, no una reconstrucción
independiente del reloj pasado ni una sustitución de aquellas fechas.

Las filas455 permanecían **prospectivas** durante la captura; los dos CSV de
fechas describen ejecuciones ya realizadas sobre ese universo y esas filas
futuras. No prueban una inscripción canónica anterior. El CSV propio no se ha
insertado en ningún registro cronológico. La quietud se liberó expresamente
después de finalizar la captura, para permitir al integrador continuar; toda
aplicación posterior deberá volver a cotejar entradas y hashes prospectivos.

## Límites que no se convierten en conformidad

La búsqueda utiliza bytes UTF-8 normalizados, **no extracción de texto PDF,
OCR, búsqueda semántica ni lectura científica**. Cero coocurrencias no significa
ausencia del dato o del fenómeno; tampoco invalida resultados positivos leídos
en un suplemento. Una coocurrencia positiva no sostiene por sí sola una C ni
rehabilita un valor rechazado. No se adjudica biología en este informe.

BN557/BN558, disposiciones científicas, revisiones semánticas y la integración
canónica posterior están fuera de alcance. Los snapshots no son un bloqueo
transaccional ni una garantía frente a cambios posteriores. No se firma censo,
segunda revisión ni control global, no se alteran validadores y no se declara
que `make verify` pase.

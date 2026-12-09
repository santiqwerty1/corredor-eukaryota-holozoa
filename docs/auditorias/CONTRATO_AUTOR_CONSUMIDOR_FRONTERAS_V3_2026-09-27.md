# Contrato autoral del consumidor de fronteras V3

Propuesto por `/root/revision_residuales/candidatos_editoriales`; sin integración, firmas reales ni conformidad propia. Implementación aislada en `scripts/reviewed_sentence_spans.py` y pruebas ficticias nuevas. No modifica el segmentador ni la matriz vigente. Esta V3 propone reparar NC-FRON-03, conservando las reparaciones previas y todos los snapshots/dictámenes V1/V2. No mueve elecciones firmadas ni considera conformes las propuestas que aíslen citas pospuestas.

## Alcance y API

`capture_inventory(root, paths)` recibe una lista ordenada, no vacía y sin duplicados de rutas locales Markdown proporcionada por el llamador. Captura bytes y extrae todos los bloques `prosa` que reconoce `narrative_blocks` del segmentador capturado, sin filtros de nombres de archivos, prefijos editoriales, C o disparadores de densidad. Fija archivos completos, orden, bloque, ruta/localizador, texto normalizado, contexto y código del segmentador.

`consume_reviews(root, paths, registry_path, *, as_of_utc)` reconstruye ese inventario desde entradas actuales y consume sólo adjudicaciones exactas de todos sus bloques ambiguos. Devuelve los spans de esos bloques adjudicados, no de los que carecen de diagnóstico. Cualquier error impide toda la salida. `as_of_utc` es un instante observado y aportado por el llamador; el módulo no inventa fechas ni consulta un reloj para completar expedientes.

La población de rutas es entrada explícita confiable del futuro censo, no la que decida el ledger. Este componente **no certifica** que la lista incluya toda la prosa del entregable ni que `narrative_blocks` reconozca todas sus clases. El futuro censo debe verificar esa exhaustividad y las unidades hoy excluidas de ese parser. Ausencia de diagnóstico no se transforma aquí en conformidad lingüística, de densidad ni científica.

## Huellas, contexto y offsets

JSON canónico: `json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')) + '\n'`, UTF-8 y SHA256. Texto de bloque: SHA256 de UTF8(texto+LF). Archivo/código/evidencia: SHA256 de bytes exactos, sin normalizar.

Base de coordenadas de los spans: `UNICODE_BLOQUE_NORMALIZADO`, índices Python de puntos de código, inicio incluido/fin excluido. No son bytes ni offsets del archivo. No se ofrece un mapa reversible de normalización inexistente. Las evidencias textuales usan offsets Unicode sobre su archivo UTF-8 exacto, con fragmento literal.

El contexto liga ruta, orden del archivo, hash de archivo completo, ordinal y localizador del bloque. Mover el bloque, editar sus vecinos, cambiar el orden de rutas o el código invalida el expediente. La captura de cada archivo se consume en memoria; se comprueban bytes e identidad/stat al final, y después de todas las relecturas se realiza un barrido final de identidad/stat sobre cada entrada. Así se detecta la mutación de una entrada ya releída durante la lectura de otra posterior. Ese barrido es secuencial, no una transacción ni un sustituto del aislamiento. Las rutas deben ser canónicas, confinadas, regulares y sin symlinks; tampoco se admiten alias por hardlink entre roles. Los datos de stat no se serializan. Hace falta aislamiento final: no se promete inmunidad a cambios posteriores al último chequeo.

## Esquemas cerrados

Todos los objetos JSON rechazan claves extra/faltantes, claves JSON repetidas, NaN/Infinity y tipos ambiguos como booleanos usados como offsets. El catálogo construido es una estructura exacta, no editable para omitir candidatos.

Inventario:

`{version:1, segmentador:{ruta,sha256}, archivos:[{ruta,sha256,orden}], bloques:[bloque]}`.

Cada `bloque` contiene exclusivamente `id_bloque, ruta, localizador, texto, sha256_texto_lf, sha256_contexto, base_offsets, spans_provisionales, fronteras`. Un span es `{inicio,fin,texto}`. Cada frontera contiene `id_frontera, razon, offset_punto, literal, alternativas`; alternativas es `{corte:[span,span], abreviatura:[span]}`. Se conservan exactamente todos los candidatos devueltos por el código capturado; diagnósticos incompatibles con este esquema o imposibles se rechazan, no se simplifican.

Ledger operativo:

`{version:1, inventario_sha256, entradas:[{propuesta,revision:{ruta,sha256}}]}`.

Cada propuesta:

`{version:1, inventario_sha256, bloque, autor_texto, autor_propuesta, fecha_version_utc, elecciones:[{id_frontera,alternativa,motivo}], spans_elegidos:[span]}`.

El bloque debe coincidir entero con el inventario actual; deben aparecer exactamente todas sus fronteras una sola vez y en orden. `alternativa` es únicamente `corte` o `abreviatura`. El motivo es declaración nominal no vacía, nunca calculada por proximidad léxica. Tanto motivos (de elección y de revisión) como identidades (autor del texto, proponente, revisor) rechazan exactamente los marcadores explícitos `pendiente`, `n/a` y `desconocido` tras normalización NFKC/casefold/espacios. No se rechazan por contener esas palabras dentro de una explicación, ni esta lista autentica las restantes identidades o motivos. Los spans elegidos deben coincidir exactamente con la composición de elecciones: cada decisión agrega o retira exclusivamente su corte; los cortes no ambiguos son inmutables. Los rangos alternativos pueden compartir contexto, pero cortes incompatibles o solapamientos/texto omitido bloquean. Cada grupo de cita nominal debe permanecer íntegro dentro de una sola oración; no se calcula ni hereda ninguna C. Además, cuando la cita es formalmente pospuesta a un signo terminal (también tras cierres o una cadena de grupos nominales/enlaces), el grupo debe permanecer en el mismo span que ese signo del tramo precedente. Si una elección produce una cita aislada o la coloca en otro span, se rechaza la propuesta; no se mueve el corte, se fusiona silenciosamente ni se elige la alternativa contraria. Las citas iniciales o inline no se reasignan por inferencia a otra proposición. Esta guarda formal tampoco prueba el apoyo científico ni la aplicabilidad de densidad.

Las entradas del ledger siguen asimismo el orden de bloques ambiguos del ámbito; no basta con que un conjunto desordenado contenga sus IDs.

Expediente de revisión independiente (archivo JSON separado):

`{version:1,tipo:'REVISION_FRONTERAS',propuesta_sha256,revisor,independencia:true,lectura_contextual:true,fecha_revision_utc,dictamen:'CONFORME_FRONTERAS',motivo,evidencias:[{ruta,sha256,inicio,fin,fragmento}],limite:'SOLO_FRONTERAS_NO_DENSIDAD_NO_CIENCIA'}`.

La huella liga toda la propuesta, incluidas alternativas, selección, texto, ambas autorías y fecha de versión. La identidad normalizada del revisor debe ser distinta tanto del autor del texto como del autor de la propuesta; las dos autorías pueden coincidir entre sí. Fechas sólo UTC con segundos/calendario válido: versión ≤ revisión ≤ `as_of_utc`. Dictamen negativo, ambigüedad pendiente o evidencia ausente bloquea; no se descarta al cargar el censo. Independencia y lectura son declaraciones cuya autenticidad requiere auditoría externa, no hechos demostrados por el consumidor.

## Evidencias y anticircularidad

Revisión y notas se confinan a `docs/auditorias/evidencias_fronteras/`. El ledger no puede residir ahí. Revisión es `.json`; notas contextuales son `.txt` o `.md` sin interpretación de enlaces. Cada nota se liga a bytes y a un fragmento Unicode exacto no vacío. Se prohíben ledger, archivos de entrada, código, el propio expediente y alias como evidencias. No se aceptan manifest, censo agregado o controles derivados por estar fuera del directorio de notas dedicado. Un archivo copiado o texto falso no se autentica por su hash: la lectura ajena sigue siendo imprescindible.

Este circuito valida declaraciones de fronteras, no aplica una ontología de densidad ni verifica C/S/pasajes científicos. No reemplaza los siete objetos exigidos por R0393, las revisiones de registro ni el censo completo. No firma automáticamente los bloques vivos, no altera prosa para evitarlos y no se conecta aún a `build_content_trace.py`, Makefile o datos reales.

# Revisión independiente de la reparación propuesta para NC-MAT-CHR01

Dictamen: **CONFORME_REPARACION_PROPUESTA_NC_MAT_CHR01**, limitado a la propuesta exacta y su candidato temporal. **No se aplicó al canon y la NC canónica no se declara cerrada antes de materializar y cotejar el resultado.**

Revisor `/root/verificacion_fuentes_nuevas`, sin autoría de la propuesta de selección ni de su implementación. Fui ejecutor de la serie independiente de consultas previa que se propone conservar: declaro ese antecedente y no presento esta revisión documental como nueva investigación independiente sobre mis propias consultas ni como aprobación científica. El autor de la selección es `/root/revision_residuales/candidatos_editoriales`.

Objeto fijo: `PROPUESTA_AUTOR_REPARACION_FECHAS_BN455_2026-09-27.json`, SHA256 `4d2bb496c0d4680212a58a235b64553ef4be40b0141a215afde0a551820479ff`; explicación autoral `PROPUESTA_REPARACION_CRONOLOGIA_BN455_2026-09-27.md`, SHA256 `e564e3ca69c6a19a972666198faeffddddadca7d6b42e76a31e854d08e0e061b`. Leí el contrato cronológico completo y la selección propuesta; cotejé nominalmente las **408 parejas completas**, no una muestra.

## Preservación y selección observadas

La ejecución propia ocurrió el **2026-09-27T18:37:34Z–18:37:58Z**. El archivo `historial_fechas_bn_2881_antes_reparacion_2026-09-27.csv` ya estaba materializado y era byteidéntico al registro canónico todavía no reparado: **2881 filas, 1.121.176 bytes, SHA256 `ce3d5777ad85dcc134ffb4f67b1edb9dec030b5c61b832dca75e34cce52b15b3`**. Coincide también con la captura independiente que produjo NC-MAT-CHR01. La presencia de ese archivo se comprobó antes del futuro cambio operativo; no se inventa una fecha histórica de creación ni se usa el archivo como prueba circular de ejecución.

Ambas series permanecen íntegras y recuperables:

- CSV autoral: `dc73e98141377beec010cf50724238ae1ac43853af1986ddc8487ccffa3d0696`; JSON de contexto: `59d3e858816917022a04630a5b870151ebc74b1de1d88306d4c83b9cdaed6b05`.
- CSV independiente: `9cfbdb2c0deb82789710c1d49063678a36151dfcf21b3c92276a31819da402ae`; JSON de contexto: `51e03c9ca65ba6a07d6e16295c4e901e57c8ceead9ac96433a50555e85514eea`.

Para cada pareja verifiqué las siete columnas, ocurrencia única de cada fila completa, posiciones CSV, misma clave BN/huella viva, C residual, consulta exacta, inventario455 y resultado léxico cero. La hora autoral coincide con su CSV y la conservada coincide exactamente con `fin_consulta_utc` del CSV independiente. Se mantiene `REINSPECCION`, ruta de prueba, SHA y localizador nominal. No hay hora de revisión, integración ni propuesta convertida en fecha de consulta.

La serie autoral retirada **sólo del registro operativo** termina entre 17:06:43 y 17:10:11Z; la independiente elegida termina entre 17:28:13 y 17:30:41Z. Se comprobó el orden de cada pareja, no sólo los extremos. La elección es una decisión documental explícita sobre estas 408 versiones, compatible con la unicidad exigida: **no existe ni se añade una política automática de preferir siempre la última fila, la fecha mayor o un revisor**. Tampoco se afirma que estas sean las últimas observaciones posibles de las BN; la propuesta reconoce otras observaciones posteriores fuera de esta selección.

Las 2065 inscripciones anteriores y su cabecera conservan los bytes cuyo SHA es `089cd9b1a227238a9574084d649a77070a41a72d48143133835623b391873b57`. El candidato propio se construyó manteniendo los bytes de las filas y retirando únicamente las 408 preimágenes completas fijadas; no mediante una deduplicación genérica ni una reserialización de campos. El resultado coincide con la selección de líneas físicas declarada, tras comprobar que las filas CSV no contienen saltos internos.

**Resultado exacto: 2473 filas, 957.266 bytes, SHA256 `8caa116a397914959d962796d02d2ebe74118c1db0ea50232316e32120843763`.** Son 2065 previas y 408 independientes intactas; las 408 autorales continúan conservadas en el historial de 2881 filas y sus pruebas originales.

## Prueba propia del consumidor y adversarios

Ejecuté nueve casos en una copia temporal, con las evidencias locales completas. No ejecuté el fixture autoral como sustituto de esta prueba. El consumidor vivo `scripts/audit_chronology.py`, SHA256 `7d977bae7c206eb61f20bae52035a133f31983fc05ae58c3f890f96b5ec7dba0`, y el contrato `e3307c9807f0ed8718b034af8092e2bf030c426f5ebb7012d16e4984797f73a9` permanecieron sin modificación.

| Caso propio | Resultado real |
|---|---|
| Registro previo de 2881 filas | 408 errores de duplicado; cero fechas utilizables |
| Candidato de 2473 filas | Cero errores; 2473 identidades; las 408 fechas consumidas son exactamente las elegidas |
| Reintroducir duplicado autoral primero o intermedio |Un error en cada caso; cero fechas utilizables |
| Repetir una fila independiente idéntica |Un error; cero fechas utilizables |
| Alterar bytes del CSV de evidencia independiente | 408 errores de huella; cero fechas utilizables |
| Alterar un SHA de ligadura |Un error; cero fechas utilizables |
| Sustituir una fecha por día imposible |Un error; cero fechas utilizables |
| Restaurar candidato y evidencia | Cero errores; 2473 identidades |

El guard conserva su rechazo íntegro ante una sola infracción. No se le atribuye una capacidad que no tiene: valida calendario, unicidad, ruta y hash, pero la igualdad semántica de una fecha o localizador con la fila del CSV de prueba exige el cotejo nominal efectuado aquí. Una fecha sintácticamente válida pero no acreditada no puede aceptarse por pasar sólo el formato.

## Evidencia y condiciones de integración

Evidencia independiente durable: `revision_independiente_reparacion_fechas_bn455_2026-09-27.json`, SHA256 **`d84691e849e54843445b5fd49675cab925dd1554d04381840a42e270a2c27e58`**. Contiene 408 pares nominales con sus hashes completos, fechas, posiciones y nueve experimentos; **4550 comprobaciones, cero fallos**. Fixture propia: `fixtures/revision_independiente_reparacion_fechas_bn455_20260927.py`, SHA256 `2a3984455bb36e389a663276704db8a7813ff3d14cff5748e7a6b9ed6cf41553`. La precomprobación de sintaxis del fixture detectó un paréntesis sobrante, corregido antes de ejecutar contra el corpus; no fue un fallo del registro ni emitió dictamen.

Todas las entradas releídas permanecieron iguales durante el ensayo, incluidos canon, archivo histórico y ambas series. Si cambia la preimagen `ce3d57…`, cualquier pareja, evidencia o contrato, esta conformidad no autoriza seleccionar por posición sobre la nueva versión. Deben conservarse los artefactos completos y aplicarse sólo el candidato exacto, seguido de cotejo canónico y regeneración de derivados. Las Q históricas y el informe NC previo permanecen intactos.

Este dictamen no aplica el cambio, no renueva revisiones científicas ni demuestra ausencia biológica a partir de cero léxico. No cierra búsquedas científicas, censos, controles globales ni `make verify`. La fecha real de esta revisión tampoco sustituye ninguna hora de consulta.

# Revisión técnica independiente: constructor de tres glosas

Dictamen a **2026-09-27T18:05:49Z**: **CONFORME TÉCNICO LIMITADO** para el delta exacto indicado. Revisor `/root/revision_residuales/candidatos_editoriales`, distinto del autor del código `/root`. Rama observada `codex/cierre-plan-pendiente`. No se editó canon, código, tests, fuentes, consultas BN, fechas de ejecución ni firmas previas.

## Objetos exactos y separación de alcances

- Constructor `scripts/build_atomic_cell_claims.py`: `84d60b0fbbe3882bb5159510fa2b6eba37c5760f700a791d83044dbb52cb255c`.
- Tests `tests/test_build_atomic_cell_claims.py`: `32046f8226b81e815a0d3fa429c751d3f8fd40b8cdaa78a231ef06b75832c19d`.
- Base técnica anterior: `760892c34f00ff582223fcf08e48a6cf46adf2dbd2a3cb65f9da6aa459bbe066`.
- Propuesta documental: `PROPUESTA_AUTOR_TRES_GLOSAS_PERKINSELA_2026-09-27.json`, `7315db1c3e597af0052bb7c83872825ae54af6a73df0c3bfa66cee4afbc8f28f`.
- Revisión documental previa: `revision_independiente_tres_glosas_perkinsela_2026-09-27.json`, `76459421e684f2fa9a98eb18fa3ce97ee7430510d80d124399c4d93be5a30e7c`. Sus filas y alcance permanecen íntegros; véase la fe de erratas de serialización más abajo.

Se cotejó por lectura el helper completo y su posición en `_generated_claim`. Retirar únicamente `_perkinsela_documentary_claim` y las dos líneas que lo invocan reproduce **exactamente** el SHA de la base 760892. No cambian el resto del constructor, los 816 targets ni las puertas de correcciones, disposiciones residuales, sucesiones y captura de inputs. La rama de dependencias explícitas conserva prioridad sobre las excepciones nominales.

Los doce campos devueltos para C2705/C2706/C2707 coinciden con los tres objetos documentales adjudicados. La guardia liga el target completo mediante JSON ordenado compacto Unicode **con LF**, además de identidad real de fila y valor exacto real de celda. No lee el catálogo para obtener fuerza ni soporte de otras columnas. No acredita por sí misma las consultas BN: fija constancias documentales con fuerza desconocida e información insuficiente, no una prueba científica de ausencia.

## Pruebas independientes y consumidores

Probe propio nuevo `probe_independiente_builder_tres_glosas_2026-09-27.py`, SHA `1f7d73d234a4063fc28e29875f8be419a9f8ba62aa3b122ca5cacd85d9038c23`. Ejecución real **18:04:59–18:05:15Z**. Evidencia íntegra en `EVIDENCIA_INDEPENDIENTE_BUILDER_TRES_GLOSAS_2026-09-27.json`; CSV de dictámenes `dictamenes_independientes_builder_tres_glosas_2026-09-27.csv`.

- **114 casos nominales propios**, sin expectativas incumplidas: igualdad completa bajo tabla viva/prospectiva y metadatos ajenos o ausentes; catálogo que lanza error si se consulta; mutación u omisión de cada campo del target; campo extra; valor o identidad de fila alterados; columna de identidad antepuesta, taxón/dimensión ajenos; orden de claves del target; independencia de objetos devueltos. Correcciones con apoyos propios, BN local y rango ascendente siguen su rama; dependencia ausente, autocita, rango invertido y cambio sin C propia se rechazan.
- **13 pipelines propios del constructor real**, con 813 targets ficticios y las tres identidades documentales exactas en `/tmp`. Cambiar valores o anotaciones del target bloquea. La metadata ajena no cambia la salida. Una corrección ficticia explícita de C2706 usa sólo C032; una C inexistente bloquea. Declarar cualquiera de las tres como residual y corregirla sin disposición revisada **bloquea antes del helper**. No se fabricaron expedientes positivos de revisión científica para atravesar esa puerta.
- En los tres pipelines aceptados, dos ejecuciones y una tercera después de materializar las salidas temporales resultan byteidénticas, con 816 IDs. El historial de targets permanece íntegro. El caso base y la variante de metadata ajena producen el mismo payload `ad9e95aff2e6b6986e8e16ad9839162e9cbbbd4bb239924615614781ad0ff24d`.
- Se repitieron **29 casos propios de retiradas**, **21 de dependencias** y **10 intercalaciones de catálogo** (altas, bajas, renombre, reemplazo con bytes idénticos y ABA antes de consumir catálogo/durante generación), sin regresiones. La ficción general se adapta con correcciones explícitas C029 para las cuatro excepciones nominales; no se parchea su guardia ni se simula identidad real.
- Como comprobación suplementaria, `python3 -m unittest tests.test_build_atomic_cell_claims tests.test_residual_semantic_dispositions tests.test_remediate_trace_residuals`: **93 tests, 13.321 s, exit 0**. Los tests del autor no sustituyen las pruebas propias ni la revisión de filas.

Dos builds sobre entradas vivas también son byteidénticos y devuelven **816 IDs**; el mapa es idéntico al canónico. Payload C SHA `5bd963e56c626ab30684f11a1f0e0048f7b0a3ad9b2f5fe3baf33910e98d7e0f`. Frente al canon todavía no integrado, sólo cambian Fuente/Motivo de C2472 (delta técnico previo) y Atribución/Fuente/Fuerza/Motivo/Resolución de C2705/C2706/C2707. Todos los archivos de entrada observados, código e historia conservan sus huellas entre inicio y fin.

## Fe de erratas propia, sin reescribir historia

En el operativo documental 764594, las claves `sha256_fila_sin_lf` y `sha256_target_sin_lf` fueron nombradas incorrectamente: sus seis valores se calcularon **con LF**. La propuesta, las filas adjudicadas y los valores numéricos coinciden; el error está en el nombre del campo, no en una sustitución de objetos.

Se conserva íntegro el expediente original y se añade `FE_ERRATAS_SERIALIZACION_REVISION_TRES_GLOSAS_2026-09-27.json`, que identifica los tres IDs y calcula ambos pares de hashes por objeto con convención explícita. El consumidor debe verificar estrictamente **con LF** los seis valores originales; los hashes sin LF son sólo aclaración diagnóstica y **no autorizan fallback ni aceptar ambas convenciones**. No se cambia la fecha de revisión nominal ni se hereda una revisión nueva por renombrar campos.

## Límites y pendientes

Las versiones provisionales 15f685 y tests4cd45 no se aprueban retrospectivamente. Sus fallos de serialización y de fixture se documentan como ejecuciones del autor en `ENTREGA_AUTOR_BUILDER_TRES_GLOSAS_2026-09-27.md`; este revisor ejecutó el candidato final 84d60/32046.

Este dictamen no confirma ciencia positiva, ausencia biológica, exhaustividad de búsqueda cronológica, cobertura total de fuentes, integración de todos los lotes, atomicidad de otros contenedores ni el censo global. No altera las conformidades científicas o NC históricas. No se repitieron búsquedas BN ni se registraron fechas nuevas en esta revisión técnica.

El ensayo conjunto autoral es evidencia separada, no se incorpora como ejecución independiente propia. Siguen pendientes la integración efectiva, su comprobación completa y la adaptación explícita de dos expectativas de tests para retiradas/correcciones posintegración. **No se declara `make verify` global, determinista, idempotente y aislado cerrado desde este lote.**

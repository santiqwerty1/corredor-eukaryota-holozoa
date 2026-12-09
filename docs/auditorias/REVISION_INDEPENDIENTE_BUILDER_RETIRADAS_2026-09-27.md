# Revisión independiente del constructor con retiradas

Revisor: `/root/revision_residuales/candidatos_editoriales`. Dictamen UTC **2026-09-27T17:08:27Z**.
Rama comprobada: `codex/cierre-plan-pendiente`. Revisión ajena a la autoría del constructor; no edité código, tests, canon, fuentes, propuestas ni dictámenes anteriores.

**Resultado: guardas de retirada conformes en el alcance probado; integración de la retirada C-1581 no conforme por el bloqueo nominal C-2472. No se autoriza integrar d2 como reparación completa de este lote.**

## Objeto fijado

- `scripts/build_atomic_cell_claims.py`: `d2cab0f00e523301130121e5842489c7fc2f0b3451d7734482f4677136ed6393`.
- Tests: `93b12c560d899a9f5ec8eaed484c3dbcf903f5868d29a7839b2bdc1646da9187`.
- Checker de sucesiones consumido: `e2ebc93da039cacca0ce23be4a444ae1e8c84abd3289119991cb1050593b8e80`.
- Antecedente exacto conservado: snapshot `f0aca797c4fa2ae0f9deaa374ac55b3e45cb8326f9fa478e23a68132f1c71ba3`.
- Informe autoral leído: `ENTREGA_AUTORAL_BUILDER_RETIRADAS_2026-09-27.md`, SHA `93ad38dd952bae4674d519f0a72d36162c8bfb358b7595393d94651cd556b1cd`.

Comparé el delta real y leí la generación y sus consumidores. `_generated_claim` permanece idéntica: SHA del segmento AST sin salto añadido `a500863ed706b2bcaceb0a7cfb4d6ae5c35d25feaa13351d9d9c6a85be39ccb2`. Que conserve bytes no prueba ausencia de interacciones nuevas.

## Prueba independiente

Probe propio `probe_independiente_builder_retiradas_2026-09-27.py`, SHA `448fd3300b1cef7b09d3c57b24525058c9259df435f3d48b94e9808abe10d78c`; ejecutado **17:07:39–17:07:53Z**. Reutiliza la ficción propia anterior de 816 targets, no el fixture del autor. Escribe únicamente datos ficticios en directorios temporales eliminados por su contexto.

Se observaron **29 escenarios nuevos**, **21 escenarios del probe propio V1** (adaptación exclusiva: CSV vacío de sucesiones) y **10 intercalaciones propias previas**. Los 29 resultados nuevos cumplieron su expectativa y las diez intercalaciones fueron rechazadas. El JSON adjunto conserva casos, resultados y excepciones, sin transformar rechazo en prueba científica.

Los positivos de estructura conservan una fila retirada completa, con y sin marker, y cada campo del mapa pendiente, sin promoción a REVISADA. Un caso de cadena conserva los eslabones documentales y usa terminales sólo para cotejar soporte. La comparación `fila_preservada=false` de ese caso compara contra el baseline anterior al cambio deliberado de sucesión a C099; no representa resurrección. El catálogo científico excluye retiradas.

Se rechazaron falta de inscripción/archivo/fila, corrección ausente o con hash histórico falso, fallback de mapa antiguo, terminales incompletos, referencias retiradas/desconocidas, referencias o identidades duplicadas, rangos inversos, ciclos y una corrección de otra C que usaba la retirada como premisa. La celda puede tener una C explícita existente adicional a las terminales: el contrato exige todas las terminales y el mismo conjunto celda/mapa, no exactitud científica de cada soporte adicional; esto sigue pendiente de adjudicación semántica.

La retirada residual sin disposición fue rechazada por el consumidor real de disposiciones antes de generar. Los dos ensayos sobre IDs positivos C2472/C2489 sin disposición también fueron rechazados por esa puerta inicial; **no alego haber probado una disposición positiva falsificada ni una excepción a POSITIVE_CLAIMS**. Ninguna firma ficticia fue insertada en registros reales.

Cambios de membresía, baja, renombre, reemplazo con bytes idénticos y ABA antes del catálogo o durante la generación fueron rechazados. También registro de sucesiones con ABA, alta de CSV anidado con extensión mayúscula y directorio symlink. El barrido final no es bloqueo transaccional ni promete estabilidad después de retornar.

Dos builds temporales produjeron lo mismo y no escribieron el fixture. Tras materializar exclusivamente sus dos outputs temporales, un tercer build mantuvo el punto fijo. Dos builds vivos de sólo lectura devolvieron **816 IDs**, payload C `e5fa927ad150cec64bb2d49d1d6d32180d2a02f13d97fb324833174a796aceac` y mapa `bb4d26cd4bb6074a8d5cae5a2918cf220dd3bcfc11dddfcd7cf2d8b779ab5dc3`. Huellas de código, targets históricos, correcciones, sucesiones, mapas y catálogo C: intactas.

Repetí además las **77 pruebas disponibles** de constructor/sucesiones: 4.978 s, exit 0. Son regresión suplementaria, no fundamento exclusivo del dictamen.

## NC nominal: interacción C2472 tras retirar C1581

Target histórico: `data/tablas/12/table-54-12-10-1-repertorio-funcional-localizado.csv`, **fila 7, Metazoa**, contenido `presente`, SHA `5ccdfa7edbe69aaeec74305710af19af3b4d915a86861c9281b8e4b47bc7b15e`, candidato histórico `C-1581`.

C-2472 canónica/proyectada, hash de objeto JSON ordenado compacto UTF-8: `d2261bd5078ed38cd7db4db8efa34855e3b0f28fa387872f2cd0e6e67afffc34`. Declara `Atribución=expresa`, fuente S435 Introduction, párrafo «Although close to 1000 genomes», Fuerza alta.

La generación calcula dependencias desde `afirmaciones_previas` antes de elegir fuente directa y después valida esas dependencias y hereda su fuerza. En una copia exclusivamente en memoria del catálogo, cambiar Fuerza de C1581 a baja o desconocida altera Fuerza de C2472, pese a conservar su atribución expresa y S435. Excluir C1581 —exactamente lo que hace d2 cuando se retira— produce **`C-2472: dependencia inexistente C-1581`**.

Este ensayo es técnico, no una nueva lectura científica de S435. Demuestra préstamo oculto preexistente, expuesto por la correcta exclusión nueva de retiradas. **No debe repararse permitiendo que C1581 glosa vuelva a suministrar fuerza**, cambiando históricos positivos, saltando disposiciones o dejando de validar dependencias explícitas corregidas.

Reparación candidata a proponer y revisar aparte: distinguir soporte directo primario adjudicado de candidatos históricos rechazados; no tratarlos como premisas cuando la fila es expresa. Toda C propia declarada debe seguir verificándose y una corrección explícita mantiene prioridad sobre las cuatro ramas directas. La Fuerza de una rama directa requiere ancla nominal revisada y guardia de invariancia, no un alta por defecto ni una lectura circular de cualquier fila viva. Este informe **no aprueba una implementación futura ni una etiqueta científica de fuerza**.

## Límites

No certifico atomicidad ni ciencia de las seis proyecciones S240/S352 por tener disposición. Esa revisión nominal se registra aparte. No cierro 210 controles, inventario, integraciones científicas ni make verify completo. No modifiqué ningún dictamen anterior. La evidencia original de esta ejecución se conserva en `docs/auditorias/EVIDENCIA_INDEPENDIENTE_BUILDER_RETIRADAS_2026-09-27.json`.


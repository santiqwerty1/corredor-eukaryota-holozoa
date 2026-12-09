# Propuesta autoral: unicidad operativa de las fechas BN455

Autor `/root/revision_residuales/candidatos_editoriales`. **Propuesta no aplicada, pendiente de revisión independiente.** No se modificó el registro canónico ni `audit_chronology.py`; no se emite conformidad propia.

Propuesta nominal fija: `PROPUESTA_AUTOR_REPARACION_FECHAS_BN455_2026-09-27.json`, SHA `4d2bb496c0d4680212a58a235b64553ef4be40b0141a215afde0a551820479ff`, preparada a **2026-09-27T18:25:03Z**. Incluye los siete campos completos de cada inscripción a retirar exclusivamente del registro operativo y de su correspondiente inscripción a conservar: **408 parejas**.

## Diagnóstico y contrato

El registro vivo tiene **2.881 filas**: 2.065 previas, 408 ejecuciones autorales BN455 y 408 ejecuciones independientes de las mismas claves/huellas. Hay exactamente 408 identidades `(clave_bn, huella_fila_bn_sha256)` con dos inscripciones. El consumidor devuelve 408 errores de duplicado (líneas CSV2475–2882) y ninguna fecha utilizable; su rechazo es correcto y no se propone alterarlo.

Se leyó completo `CONTRATO_CRONOLOGIA_CIERRE.md` y `_load`/`load_search_dates`, además del consumo de fechas en `build_search_matrix`. El contrato requiere una inscripción por objeto/huella, evidencia ligada y clase temporal honesta. **No dispone una preferencia automática por primera/última ejecución ni por autor/revisor.** Ambas ejecuciones son reinspecciones documentadas y ninguna representa la fecha original desconocida.

## Elección propuesta y conservación

Se propone elegir las **408 ejecuciones independientes posteriores**, con el `fin_consulta_utc` ya observado entre **17:28:13 y17:30:41Z**, como única referencia operativa de las versiones BN455. No se usa la hora de revisión, la inscripción canónica ni una hora nueva. Se conserva literalmente `REINSPECCION` y cada ruta/hash/localizador existentes.

La elección es una decisión documental explícita, compatible con el contrato, **no una regla inventada del validador ni una certificación científica**. Para cada par se cotejaron misma clave/huella viva455, consulta literal, inventario455, resultado cero y C residual; la ejecución elegida es realmente posterior dentro del par inscrito. Preferirla permite que la salida operativa represente una ejecución independiente posterior de esa versión, sin afirmar que sea la última observación existente de cada BN: por ejemplo, la revisión documental de las tres glosas conserva además consultas posteriores de BN471/472 que no se inscribieron aquí. Esta reparación no agrega nuevas inscripciones ni reabre aquellas ejecuciones. La ejecución anterior no se presenta como falsa ni deja de existir.

Antes de cualquier retirada ya quedó materializado el archivo íntegro `historial_fechas_bn_2881_antes_reparacion_2026-09-27.csv`, **1.121.176 bytes**, SHA `ce3d5777ad85dcc134ffb4f67b1edb9dec030b5c61b832dca75e34cce52b15b3`, byteidéntico al canon observado. El archivo documenta el estado que contenía la incidencia; no se propone usarlo como prueba circular de ejecución.

Permanecen intactos ambos CSV de ejecuciones y sus JSON originales:

- Autor: `ejecuciones_autor_bn_prospectivas_inventario455_2026-09-27.csv`, SHA `dc73e98141377beec010cf50724238ae1ac43853af1986ddc8487ccffa3d0696`, ejecuciones17:06:43–17:10:11Z.
- Revisor: `ejecuciones_revision_independiente_bn455_2026-09-27.csv`, SHA `9cfbdb2c0deb82789710c1d49063678a36151dfcf21b3c92276a31819da402ae`.

La propuesta **sólo retira del registro operativo** las líneas2067–2474 después de comprobar preimagen y cada pareja completa. No borra archivos ni historia. Conserva los bytes de la cabecera y las2.065 inscripciones anteriores, cuyo SHA conjunto `089cd9b1a227238a9574084d649a77070a41a72d48143133835623b391873b57` coincide con el estado previo a la integración del lote, y conserva las408 inscripciones independientes sin reescribirlas.

Resultado previsto: **2.473 filas**,957.266 bytes, SHA `8caa116a397914959d962796d02d2ebe74118c1db0ea50232316e32120843763`. No se propone deduplicar genéricamente, ordenar, fusionar campos, cambiar fechas o aceptar indistintamente cualquiera de dos filas. Si cambia la preimagen, debe pararse y revisarse de nuevo.

## Ensayo autoral, no aprobación

`fixtures/propuesta_autor_fecha_bn455_unica_20260927.py`, SHA `1be633be5a4b77e9321b3d2ace6d27b83edc18c6b10bde39bf5a1a8d45fbfef6`, sólo usa fixtures temporales. Evidencia durable `EVIDENCIA_AUTOR_REPARACION_FECHAS_BN455_2026-09-27.json`, SHA `ac99a0d03e0499a835f1d8bd85674e9237e01786a98e9bb4041f54799253e04b`, ensayo18:24:31–18:24:41Z.

- Snapshot,408 parejas y huellas de las408 BN vivas cotejados sin editar.
- Candidato temporal: `load_search_dates` sin errores y2.473 identidades.
- Reintroducir una duplicada vuelve a producir error y ninguna fecha utilizable.
- Alterar la evidencia independiente produce408 errores de huella y ninguna fecha utilizable.
- Canon y archivo histórico íntegros al final. Validador y contrato sin cambios.

La primera ejecución del mismo análisis (18:24:00–18:24:11Z) terminó correctamente, pero su salida excedió el límite de captura; se redujo sólo la representación del listado a recuento/huella/primera/última pareja y se repitió para obtener evidencia durable completa. No se asignan esas horas a las consultas BN.

La revisión independiente debe cotejar esta selección, las408 parejas, la preservación y los hashes antes de que raíz aplique el cambio. Después corresponde regenerar y revisar los derivados, manteniendo las Q históricas congeladas. Esta reparación resuelve una incompatibilidad de cardinalidad del registro; **no convierte cero léxico en ausencia, no cierra búsquedas científicas ni controles manuales y no declara `make verify` completo**.

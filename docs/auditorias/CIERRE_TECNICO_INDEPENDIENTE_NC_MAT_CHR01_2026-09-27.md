# Cierre técnico independiente de NC-MAT-CHR01

Dictamen: **CONFORME_CIERRE_TECNICO_NC_MAT_CHR01** para el registro exacto inspeccionado y sus 408 ligaduras. Revisor `/root/verificacion_fuentes_nuevas`, sin autoría de la aplicación canónica; se conserva la declaración de que ejecuté la serie independiente previa elegida. **No es cierre científico ni global.**

Cotejo posterior real: **2026-09-27T18:45:58Z–18:46:12Z**, 2265 comprobaciones, cero fallos. Raíz mantuvo quietud de registro, BN, índice, entradas congeladas, mapa de claves y Q durante esta lectura. No modifiqué canon ni derivados globales; la quietud se libera con esta entrega.

El registro materializado tiene exactamente **2473 filas, 957.266 bytes y SHA256 `8caa116a397914959d962796d02d2ebe74118c1db0ea50232316e32120843763`**. Es el candidato revisado, no una deduplicación diferente. El consumidor real `load_search_dates` devuelve 2473 identidades y cero errores. Cada una de las 408 entradas elegidas conserva los siete campos de su propuesta, la huella de la BN viva y la hora exacta `fin_consulta_utc` de su prueba independiente.

El archivo histórico de 2881 filas conserva SHA256 `ce3d5777ad85dcc134ffb4f67b1edb9dec030b5c61b832dca75e34cce52b15b3`; los 2065 registros previos y las 408 entradas independientes conservan bytes. Ambas series CSV/JSON de ejecución permanecen íntegras. Las 408 entradas autorales ya no están en el índice operativo, pero siguen recuperables en ese historial completo y en sus pruebas originales. No se reescribió una fecha ni se convirtió el archivo histórico en prueba circular.

El diario autoral cotejado es `MATERIALIZACION_REPARACION_FECHAS_BN455_2026-09-27.json`, SHA256 `93590dadba4401d9476d3886a5aa9b440280636c6a7e87f79b49e0b501c3f694`. Su hora 18:42:21Z es una comprobación declarada por raíz; no la atribuyo a observación propia del instante físico de aplicación. Mi dictamen corresponde al estado posterior observado arriba.

## Proyección Q comprobada sin sobrescribir matrices

Ejecuté directamente `build_search_matrix` en memoria, con las entradas reconstruidas validadas por sus huellas congeladas, la historia BN construida oficialmente y el mapa de claves actual. No ejecuté el builder global ni declaré satisfechas sus puertas de fuentes, censos o segunda revisión.

- Dos construcciones sucesivas produjeron **602 Q idénticas**, payload SHA256 `ee37966a50a8bc65feda6437593388b404588d2ac351c0f193dcf08321f939d8`.
- Las **165 Q históricas completas** son idénticas a las primeras 165 del derivado previo. Además cotejé fecha, bloque, objetivo, consulta, servicio, fuentes evaluadas, resultado, acción inicial, ID y huella original contra la reconstrucción validada: cero diferencias.
- Cada una de las **408 BN afectadas** produce una Q posterior única con la fecha elegida, la huella de fila BN, ruta/hash/localizador de prueba y `clase_fecha=REINSPECCION`. La evidencia conserva expresamente que la reinspección no acredita la fecha original.
- Las 408 Q conservan `HUECO_CIENTIFICO_ETIQUETADO`; una fecha válida no las cierra ni prueba ausencia biológica.
- Al proporcionar en una copia temporal el registro anterior de 2881 filas, el mismo constructor Q sigue rechazándolo con 408 errores de duplicado. No se cambió ni se eludió el guard.

La matriz proyectada se dejó sólo en `/tmp/postcotejo-bn455-independiente-20260927.yDqpWR/Q_generadas_en_memoria.csv`. No se sobrescribió `registro_busquedas_2026-08-08.csv`, ninguna matriz de cierre ni Q histórica. Las otras Q fuera de las 408 ligaduras no reciben aprobación científica o cronológica nueva por esta prueba parcial.

## Evidencia e invariantes

Evidencia durable: `cotejo_posterior_reparacion_bn455_2026-09-27.json`, SHA256 **`dcee84a442f66585ecce34be71270c445fa985a52defe10fd5e2f821b3bdaec6`**. Incluye las 408 correspondencias BN→Q, fechas y huellas. Fixture propia: `fixtures/cotejo_posterior_reparacion_bn455_20260927.py`, SHA256 `ac66d89c791b1f00883bfdfa17dc4e29cd43c49857ba41de4004683c895c1178`.

Código sin cambios durante el cotejo: `audit_chronology.py` SHA256 `7d977bae7c206eb61f20bae52035a133f31983fc05ae58c3f890f96b5ec7dba0`; `build_audit_deliverables.py` SHA256 `1bba155d719359d0d1009b8329bd061890725c88cf64a597418c2077c063596f`. Las entradas se releyeron iguales al finalizar. Esta estabilidad no equivale a una garantía transaccional frente a escrituras posteriores.

Quedan preservados el informe inicial NO_CONFORME, la revisión de la propuesta y sus adversarios. **NC-MAT-CHR01 se cierra sólo como incompatibilidad de cardinalidad y ligadura temporal en esta versión exacta**, no como corrección retrospectiva del ensayo fallido. No se aprueban ciencia C/S, búsquedas negativas sustantivas, censo, controles manuales, segundas revisiones globales ni `make verify`.

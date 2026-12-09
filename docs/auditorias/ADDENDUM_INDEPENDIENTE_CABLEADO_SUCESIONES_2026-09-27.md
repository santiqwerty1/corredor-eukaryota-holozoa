# Addendum: incorporación del control de sucesiones a verify-core

**CONFORME, limitado al cableado.** Revisor `/root/revision_residuales/candidatos_editoriales`, autor del cambio `/root`. Ejecución independiente UTC 2026-09-27T16:50:49Z. No se modificó Makefile ni el checker.

Objeto exacto: Makefile SHA `6c20a6a3300b00a7f78b1878ccf9fbb963bb65d41c6499f0880ce0fbcc820282`. Llama al checker tras check_preserved_rows y antes de build_material_g_trace. No se retira ninguna receta existente. El checker conserva SHA `e2ebc93da039cacca0ce23be4a444ae1e8c84abd3289119991cb1050593b8e80`.

Este addendum posterior resuelve la falta de cableado observada en `REVISION_INDEPENDIENTE_CONTROL_SUCESIONES_2026-09-27.md`, que permanece intacto y describe su momento de observación.

Se copiaron el Makefile exacto y el checker exacto a dos fixtures temporales propias. Los predecesores son marcadores explícitos; el primer consumidor posterior es un marcador que sale con 6. Se usó la función real copy_workspace y verify_environment de check_isolated_verify (SHA `4064b6ddcde9090a7e762bff40d396662ea46820215fa2185c88b3f8a9d745e9`), comparando inventario y bytes del script en origen/copia.

- Con C003 ausente, el checker real sale con 1; GNU Make sale con 2 y sólo se ejecutan los tres predecesores. El consumidor posterior no se ejecuta.
- Con C003 incorporada al fixture, el checker real declara integridad documental y se ejecuta el primer consumidor posterior. Su salida intencional con 6 detiene la ficción. No se presenta este escenario como una puerta completa verde.
- La copia contiene el nuevo checker y el Makefile exactos; el origen no recibe los marcadores creados durante la ejecución de la copia.

La evidencia fija ambos stdout/stderr y la lista de marcadores. No se ejecutó make verify sobre el repositorio, no se generaron firmas científicas y no se certificó la conservación del original ni la fecha real por este cableado.

Artefactos nuevos:

- `probe_cableado_sucesiones_2026-09-27.py`, SHA `8608bbd8330b23c8e6ca78af85734dd4fe52d0c3c650684dfb6467cb6563e7a4`.
- `EVIDENCIA_INDEPENDIENTE_CABLEADO_SUCESIONES_2026-09-27.json`, SHA `97f51c70428c30cf6daee9b3660c2eb6a105c27e0d0020a30440cd405b5e6376`.

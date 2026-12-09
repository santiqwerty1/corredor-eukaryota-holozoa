# Plan autoral exacto S240/S352, sin integración

Autor: `/root/inspeccion_relojes`. Ensayo real: **2026-09-27T17:37:50Z–17:37:54Z**. Rama viva: `codex/cierre-plan-pendiente`.

Se entrega `PLAN_AUTOR_MATERIALIZACION_S240_S352_2026-09-27.json`, SHA256 **efb6b7ad3facd05cf20d837e68c2d0c110e4c03deae91d0a7b64f31af96c15a7**, en el formato `operaciones` solicitado por raíz. Es una composición autoral de propuestas y adjudicaciones ajenas fijadas, no una nueva aprobación.

## Alcance exacto

172 operaciones: 141 filas, 5 reemplazos de texto, 6 disposiciones, 13 archivos históricos y 7 sucesiones. Incluyen 42 altas C (2839–2878, 2903/2904), correcciones de C1037/C1040, retirada C1581, proyección C2473 exacta revisada, seis registros de retirada documental, A/S563, B/F, H83/H84, tres filas de tablas, prosa y definiciones, R0267, G y su proyección de integración. Los ocho mapas son las filas completas adjudicadas por el revisor, no las propuestas pendientes del autor.

Se conservan por separado los seis originales canónicos que describen huecos y las seis proyecciones compuestas **nunca integradas**, además del original C1581. Ninguna proyección compuesta se materializa como ciencia activa. Las seis disposiciones y los 44 componentes previamente adjudicados no cambian; sólo se enlaza su revisión ajena exacta. En el CSV de correcciones, el campo `evidencia_correccion` se sincroniza explícitamente con `evidencia_autor.ruta` de la disposición final correspondiente; los contenidos científicos y sus hashes no se cambian.

Los destinos de historias siguen ausentes. Las siete fechas de sucesión son `null` y deben recibir la UTC real de aplicación. La huella de cada sucesión aquí fija el objeto prospectivo con `fecha=null`, no la futura fila datada. Cada operación incluye hashes de antes/después; el plan documenta su algoritmo. Se exige conservar íntegros los bytes históricos y escribirlos antes de retirar las filas.

## Revisión ajena enlazada

Se incorporan las dos filas del mapa C1581 (`b1cc1c32…`) y seis del nuevo expediente `adjudicacion_independiente_mapeos_seis_retiradas_2026-09-27.json` (**6e8232b9c8640582c0fd06dde6e5694e2b3623b29a0f4d9be68039f73a4dfd20**). El informe `REVISION_INDEPENDIENTE_SEIS_RETIRADAS_B_E_2026-09-27.md` (**b3ed0046e9fb846114769805dfc503035b864c07b8fe89ee267e2e1c4a1b3e50**) y sus dictámenes CSV fijan también las dos anclas B y H83/H84. La lectura del generador distingue `CONFORME_LIMITADO_MAPEOS_NOMINALES`, `CONFORME_EDITORIAL_LIMITADO` y `CONFORME_LIMITADO_PASAJE`; no amplía esos alcances a cierre global.

## Ensayos y límites

Fixture: `fixtures/plan_materializacion_s240_s352_20260927.py`, SHA256 **b68d13a230852ce87f406b259ab98ab48ebd1d8a106efd8e7a25fd8ea46a278a**. Dos ejecuciones nuevas produjeron exactamente los mismos 270044 bytes que el plan fijado. Recalculé las huellas de todas las operaciones, comprobé 37 entradas capturadas intactas al finalizar y la ausencia de los 13 destinos históricos. El generador verifica los hashes de propuestas/revisiones, las cadenas antes/después, columnas canónicas y precondiciones vivas, sin escribir canon. El primer ensayo de desarrollo falló por esperar un dictamen genérico en lugar del alcance nominal real y el segundo por consultar `#` en vez de `clave` en E; corregí sólo mi fixture. Esos errores no son defectos de las revisiones ajenas.

Esto demuestra repetibilidad del **plan**, no punto fijo del corpus integrado. Raíz debe fusionarlo con S10/C1664/DTL/C2472 y las altas reservadas, respetando orden numérico de altas sin renumerar filas históricas, revalidar precondiciones y aplicar con fecha real. C2472 no se toca en este plan: su reparación técnica y revisión son separadas. La proyección de G debe cotejarse contra el constructor real después de integrar todo el lote. Faltan esa ejecución integrada, regeneración, censo/control global y `make verify` determinista, idempotente y aislado. No se modificaron fuentes, datos canónicos, prosa viva ni firmas ajenas.

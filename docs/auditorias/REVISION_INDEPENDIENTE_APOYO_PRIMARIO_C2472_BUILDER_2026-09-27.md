# Reinspección técnica independiente: apoyo primario nominal C2472

Revisor: `/root/revision_residuales/candidatos_editoriales`. Dictamen UTC **2026-09-27T17:37:33Z**.
Rama comprobada: `codex/cierre-plan-pendiente`. **CONFORME TÉCNICO LIMITADO** a la reparación exacta de C2472; no cierre del pipeline global.

## Versiones y separación de funciones

Constructor `scripts/build_atomic_cell_claims.py`: **`760892c34f00ff582223fcf08e48a6cf46adf2dbd2a3cb65f9da6aa459bbe066`**.
Tests `tests/test_build_atomic_cell_claims.py`: `fa37a352a2cc9e1ef90bbc0c3b1aa65746b90d5b61067844d9a0fc65d076735f`.

Leí el informe autoral `ENTREGA_AUTORAL_APOYO_PRIMARIO_C2472_BUILDER_2026-09-27.md` y el código real. La propuesta primaria `a9a15bf4b2d1d59d5590d0e45e3e234929a9de49952e332a1fd01a9946da8ba3` tiene revisión científica ajena, archivo `revision_independiente_apoyo_primario_c2472_2026-09-27.json` SHA `80335b0fbf20970b8317a1865ed351c902da8163313135f1a3e8e895a01fe33f`, por `/root/verificacion_fuentes_nuevas`. Leí el objeto completo y cotejé sus doce campos con la salida; **no convierto mi prueba de código en otra aprobación científica de S435**.

La fila exacta tiene SHA `a1129c1248597a82e4a5e7374f5425d37cec1b63bda03524bd1adc0be0bf27b4`; el target completo exacto, `194e5184ffa86c5b548eccc94094cd5b660f80f0082a46a6047474632afd63e8`. JSON compacto ordenado UTF-8, sin LF, como contrato nominal.

## Delta acotado e invariancia

Revertí **en memoria**, no en el repo, exclusivamente el import json, el helper nuevo y la rama C2472 hacia el texto anterior. El hash de todo el resultado es exactamente **d2 `d2cab0f00e523301130121e5842489c7fc2f0b3451d7734482f4677136ed6393`**. No se reconstruyó un archivo pretendidamente observado ni se sobrescribió historia.

Esta igualdad fija que el resto del constructor, incluidas guardas de retiradas, capturas, validación residual, exclusión de retiradas del catálogo científico y las otras ramas directas, no cambió en este parche. No implica aprobación científica de C2489/S49. Los contratos POSITIVE_CLAIMS y de disposiciones no se editaron.

La excepción ahora devuelve la fila nominal completa antes de consultar candidatos históricos. Sólo admite el target exacto y el sujeto Hedgehog. No usa la C2472 viva arbitraria como plantilla ni Fuerza=alta como regla general. El resto de la tabla puede evolucionar legítimamente sin cambiar esa identidad; la fila tabular completa no está congelada por este helper. **El helper supone el control de valor del caller**: el flujo build valida contenido/hash vivo antes de llamarlo. Esa composición se probó, no se confundió el helper con un validador completo de tabla.

## Pruebas propias

Probe `probe_independiente_apoyo_primario_c2472_2026-09-27.py`, SHA `bc56ea9af7c1b2344839f4ca5eca685aadbd367c1d8b93a767d905c1865e8a18`.
Ejecución real **17:37:01–17:37:15Z**; entradas/canon intactos.

- **35 adversarios/controles nominales**, todos con resultado esperado: fuerzas históricas alta/media/baja/desconocida y valor inválido no influyen; un catálogo que lanza error ante cualquier lectura no se consulta; mutación y omisión de cada campo del target, clave extra, otro sujeto, dimensión/taxón añadido y orden que cambia identidad fallan.
- Correcciones con C propias siguen precediendo a la excepción: devuelven sintesis y fuerza de esas C, no S435/alta. Dependencia ausente, autocita, rango inverso y corrección sin C ajena al objeto nominal fallan; rango ascendente completo conserva los apoyos.
- **Cinco pipelines completos temporales propios**, con 815 targets ficticios y el target real exacto C2472. Se simuló retirada documental de C1581 hacia C032 ficticia; no se alegó que ésa fuera una propuesta científica real. El caso base produce la fila adjudicada exacta, mantiene 816 IDs, repite la salida y conserva el punto fijo tras escribir sólo la copia temporal. Cambiar valor vivo, sujeto o evidencia histórica falla. Una corrección residual positiva sin disposición también falla en la puerta inicial; no se inventó firma positiva para intentar eludir POSITIVE_CLAIMS.
- Repetí **29 escenarios de retiradas, 21 del probe propio V1 y 10 intercalaciones**. Los 29 y las diez intercalaciones cumplen su expectativa; el conjunto V1 conserva sus aceptaciones y rechazos. Única adaptación de mi fixture previo: su C2472 ficticia usa una corrección ligada con C029 explícita; no se falsea el target nominal ni se mockea la guardia.
- **79 pruebas disponibles** constructor/sucesiones: exit 0, 8.187 s. Son regresión suplementaria, no el fundamento exclusivo de la revisión independiente.

En dos builds vivos de sólo lectura se mantienen los 816 IDs y el mapa exacto. Único delta de C: **C2472, Fuente y Motivo**, de hash `d2261bd5078ed38cd7db4db8efa34855e3b0f28fa387872f2cd0e6e67afffc34` a `a1129c1248597a82e4a5e7374f5425d37cec1b63bda03524bd1adc0be0bf27b4`. Payload C `3f3816cbdad6b34619d5d177ffcaeb6ba1a54bc4ca989085b45ec5980bc05e64`.

## Dictamen y pendientes separados

Queda reparado nominalmente el bloqueo técnico de C2472 observado en d2: puede generarse con apoyo primario adjudicado aun cuando C1581 esté retirada, sin heredar su fuerza ni volver a incluir una glosa como premisa. La NC d2 y su evidencia **no se editan ni se borran**.

Esto no demuestra idempotencia de todos los remediadores ni valida las futuras integraciones S240/S352/S10. Raíz comunicó después otros dos deltas pendientes: el remediador residual sobrescribe notas de mapas revisados y ciertas expectativas antiguas de tests presuponen que todos los 816 targets siguen siendo C literales o que sólo hay quince correcciones. No los corregí ni aprobé; requieren sus pruebas/revisión separadas. La suite de 79 aquí corresponde al estado vivo anterior a la integración total.

No edité canon, fuentes, código autoral, tests autorales ni registros de firmas. No se aprueba el censo, 210 controles, segundas revisiones globales ni make verify. Evidencia completa y CSV de seis dictámenes técnicos: `EVIDENCIA_INDEPENDIENTE_APOYO_PRIMARIO_C2472_BUILDER_2026-09-27.json` y `dictamenes_independientes_apoyo_primario_c2472_builder_2026-09-27.csv`.


# Reparación nominal del apoyo primario de C-2472

Autor: `/root`. Fijación UTC: 2026-09-27T17:20:37Z. Pendiente revisión técnica independiente; no se integra ciencia por este informe.

## Objetos fijados

- Constructor: `760892c34f00ff582223fcf08e48a6cf46adf2dbd2a3cb65f9da6aa459bbe066`.
- Tests: `fa37a352a2cc9e1ef90bbc0c3b1aa65746b90d5b61067844d9a0fc65d076735f`.
- Propuesta primaria: `PROPUESTA_AUTOR_APOYO_PRIMARIO_C2472_2026-09-27.json`, SHA `a9a15bf4b2d1d59d5590d0e45e3e234929a9de49952e332a1fd01a9946da8ba3`.
- Antecedente técnico no conforme para integración: d2, `d2cab0f00e523301130121e5842489c7fc2f0b3451d7734482f4677136ed6393`. Su informe y pruebas permanecen intactos.

La nueva función `_primary_hedgehog_claim` reproduce explícitamente los doce campos nominales propuestos. Fuerza alta está justificada para presencia de Hedgehog en el repertorio animal, no por herencia de C-1581, no por lectura de una fila viva arbitraria, ni por un valor por defecto de todas las ramas expresas. El dictamen científico ajeno se solicita sobre ese objeto separado.

La excepción requiere la huella completa del target histórico exacto y la identidad de sujeto producida desde la fila tabular. La huella del target es `194e5184ffa86c5b548eccc94094cd5b660f80f0082a46a6047474632afd63e8`; la fila primaria propuesta es `a1129c1248597a82e4a5e7374f5425d37cec1b63bda03524bd1adc0be0bf27b4`, ambas JSON compacto UTF-8 ordenado sin LF. Un cambio de target, alcance o identidad requiere adjudicación y modificación explícita; no se acepta automáticamente otro valor porque conserve la ID.

En `_generated_claim`, únicamente se reemplaza la antigua rama fija C-2472 por la llamada nominal. Una corrección con C propias o disposición sigue entrando primero en la rama exacta: no recibe S435 ni fuerza fija, y sus dependencias deben existir. El resto de la función sigue byte por byte igual a f0. No se alteran POSITIVE_CLAIMS, los 816 targets, sus candidatos históricos, las guardas de sucesiones, la exclusión de glosas retiradas, ni el cargador de disposiciones. Las otras ramas directas C-2489 y S49 no quedan científicamente aprobadas por este parche.

## Comprobaciones autorales reales

Dos builds vivos de sólo lectura devuelven los mismos 816 IDs y payloads. El mapa sigue idéntico al vivo. Sólo cambia C-2472 (Fuente y Motivo); payload C SHA `3f3816cbdad6b34619d5d177ffcaeb6ba1a54bc4ca989085b45ec5980bc05e64`. No se escribió canon.

Las 79 pruebas focales de constructor/sucesiones terminaron exit 0 en 8.374 segundos. Cubren la fila C2472 exacta sin catálogo y con C1581 alta/media/baja/desconocida; adulteración de cada campo histórico; sujeto distinto o dimensión extra; prioridad de corrección con C explícita existente y rechazo si falta; rechazo de corrección sin C propia ajena al objeto nominal. La prueba del snapshot f0 ahora coteja exactamente el único reemplazo de rama permitido y conserva la verificación SHA del antecedente completo, en vez de aceptar cualquier nueva huella.

Se conserva aquí el ensayo inicial fallido: 79 pruebas, 11 fallos y 21 errores porque la ficción de 816 targets atribuía la ID C2472 a un sujeto ficticio. La guardia nominal rechazó correctamente esa identidad. Se reparó sólo el fixture de snapshots: su C2472 ficticia declara ahora una corrección ligada con C029 propia, usando la rama general existente. No se mockea la guardia ni se falsifica un target primario. La ciencia nominal se prueba aparte sobre su target verdadero. No se alegó éxito de aquel primer ensayo.

## Límites

Las pruebas no son revisión de S435 ni aprobación del censo. Falta el dictamen técnico independiente, la integración nominal con las demás retiradas y el punto fijo sobre ese conjunto real. Un hash de target fija identidad documental, no prueba verdad científica ni vigencia de fuente; éstas siguen sujetas al censo y a sus revisiones. El parche deliberadamente no generaliza una fuerza alta a toda atribución expresa.

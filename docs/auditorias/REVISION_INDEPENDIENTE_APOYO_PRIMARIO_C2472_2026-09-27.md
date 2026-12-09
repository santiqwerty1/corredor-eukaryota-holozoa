# C-2472: presencia de Hedgehog en Metazoa

UTC real de adjudicación: 2026-09-27T17:18:46Z. Revisor `/root/verificacion_fuentes_nuevas`, sin participación en la corrección autoral. Rama `codex/cierre-plan-pendiente`.

**Dictamen CONFORME para el objeto completo después de la propuesta y su target nominal exacto**, no para la implementación del constructor ni para toda la tabla. Se leyó primero S435, antes de abrir la justificación autoral; esa lectura previa y de contexto quedó completada a las 17:15:45Z. Después se cotejaron todos los campos, el target histórico y el mapa de celda.

Propuesta fija: `PROPUESTA_AUTOR_APOYO_PRIMARIO_C2472_2026-09-27.json`, SHA256 `a9a15bf4b2d1d59d5590d0e45e3e234929a9de49952e332a1fd01a9946da8ba3`.

## Qué afirma y qué sostiene la fuente

La proposición es una sola presencia: Hedgehog en el repertorio de Metazoa. El registro literal de celda no exime de revisar su ciencia; se comprobó tanto la celda como su respaldo biológico. No se adjudica simultáneamente prevalencia, universalidad, completitud de la vía en cada especie ni actividad experimental.

En el XML local de S435, Results → Animal-specific gene families: innovation and loss, párrafo 1 (`.//sec[@id='s2-3']/p[1]`), los autores incluyen expresamente Hedgehog entre las familias animales identificadas. En Results → Choanozoan-specific gene families: innovation and loss, párrafo 3 (`.//sec[@id='s2-4']/p[3]`), lo identifican expresamente como vía de señalización animal y explican la procedencia mosaico de sus componentes. No son dos fuentes independientes, sino dos pasajes de S435.

Introduction, párrafo 3 (`.//sec[@id='s1']/p[3]`), documenta pérdida de Hedgehog en C. elegans. Se leyó además el contexto inmediato: resultados distingue familias animales de familias conservadas universalmente y discusión trata ensamblaje y pérdida. La pérdida particular **no contradice la presencia en el repertorio agregado**, pero sí impide convertir «Metazoa: presente» en «presente en todo metazoo». La propuesta conserva esta excepción y rechaza expresamente esa universalización.

`expresa` es correcta: los resultados declaran la presencia/clasificación; no se obtiene de la ausencia de detección en Capsaspora/Monosiga ni de C-1581. El SPO conserva la misma relación nominal. `alta` resulta defendible para esta presencia acotada, afirmada directamente y coherente con los pasajes de conservación/pérdida. No se usa para atribuir universalidad, ausencia de todos los componentes en no metazoos, función experimental por especie, un porcentaje de confianza o replicación en varias fuentes independientes. El Motivo nuevo justifica exactamente esa fuerza y sus límites. No se hereda fuerza de C-1581.

`no evaluado` no transforma un artículo en consenso. `resuelta/vigente` se limita a esta presencia, no al resto de problemas de la tabla. La propuesta cambia sólo Fuente y Motivo; mantiene identidad, proposición, SPO, atribución y estados. Los nueve criterios nominales están desglosados en el JSON adjunto.

## Identidad exacta y evidencia durable

Target: `data/auditoria/celdas_no_conformes_trazabilidad_v1.csv`, C-2472, tabla54/fila CSV7/columna Metazoa, fila Hedgehog, contenido `presente`. Se comprobó igualdad íntegra del target con la propuesta y coincidencia de la celda y mapeo actuales. No se reescribe el rechazo histórico de la atribución previa a C-1581.

Huellas de JSON compacto UTF-8, claves ordenadas, **sin LF final**:

- Fila C-2472 adjudicada: `a1129c1248597a82e4a5e7374f5425d37cec1b63bda03524bd1adc0be0bf27b4`.
- Target histórico: `194e5184ffa86c5b548eccc94094cd5b660f80f0082a46a6047474632afd63e8`.

El JSON conserva además las variantes con LF y la fila completa adjudicada, evitando ambigüedad de serialización. Las tres huellas de pasaje declaradas por el autor corresponden exactamente a `join(itertext)`, blancos colapsados, **sin LF**. La primera corrida propia esperaba LF como los expedientes S10; sus cuatro diferencias se preservan en `cotejo_independiente_c2472_LF_INICIAL_2026-09-27.json`. No eran cambios de contenido ni fallos científicos: se comprobó la igualdad y se documentan ambos formatos sin alterar la propuesta.

Artefacto leído: `fuentes/S435 [2018] Gene family innovation conservation and loss on the animal stem lineag.xml`, SHA256 `195bca8cc8b4c253c8f7a78f2bb85b91fa0d65129e10dbec220dce78dc3d8bb2`. El JSON conserva XPath, fragmentos de control breves y huellas normalizadas de cada pasaje. No se afirma inspección de suplementos o ensayo experimental no leído.

Fixture independiente `fixtures/cotejo_independiente_c2472_20260927.py`: 16 comprobaciones mecánicas sin fallos, entradas estables antes/después. Reextraer y rehashear no sustituyó la lectura científica anterior. No se ejecutó el constructor ni se modificó `POSITIVE_CLAIMS`.

## Límites pendientes

La reparación técnica deberá vincular esta fila y este target exactos, sin tomar fuerza de una glosa retirada ni de una fila viva arbitraria; requiere su propia revisión. Integración y derivados tampoco están certificados aquí. No se adjudican las otras celdas Hedgehog, las BN329–332, C-1581, C-2489, ausencia en no metazoos, controles, censos C/S, segundas globales o `make verify`. No se editaron canon, fuentes, propuestas ni evidencias anteriores.

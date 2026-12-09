# Revisión independiente de la adenda S10 V3

Fecha real de adjudicación: 2026-09-27T16:55:46Z. Revisor: `/root/verificacion_fuentes_nuevas`, sin participación en la corrección autoral. Rama comprobada: `codex/cierre-plan-pendiente`.

**Dictamen: CONFORME en el alcance nominal de la adenda; no certifica integración ni cierre global.** Las siete NC del expediente V3 tienen reparación prospectiva adecuada. El NO_CONFORME histórico de V3 y sus evidencias se conservan sin modificación: no se transforma retrospectivamente aquel objeto en conforme.

## Objeto fijo y cobertura

Adenda `ADENDA_AUTOR_S10_V3_2026-09-27.json`, SHA256 `14e8801162fc15592de8bcfc655a8db2c129b354ee5a1130bd0e2f971ff2894e`; prueba autoral `EVIDENCIA_AUTOR_ADENDA_S10_V3_2026-09-27.json`, SHA256 `a8e6aa8f6bd1f33ff7d98605b56bf49ec3534be804480ee29f654c198a2d4438`. Ambas leídas completas. Antecedente propio: `revision_independiente_propuesta_s10_v3_2026-09-27.json`, SHA256 `dc694dd87f85e016f2dbb2fbabb4720f06c944f4e6abcc539a55c85d6bab24c5`.

JSON y CSV nominales adjuntos contienen 18 adjudicaciones: siete objetos cambiados, dos altas C, tres retiradas documentales, cuatro mapas, una corrección de celda y una disposición de dos componentes. No se vuelven a adjudicar los objetos V3 no modificados ni se transfiere conformidad a objetos fuera del delta.

## Ciencia y atomicidad

- C-2908 identifica un solo análisis de 21 genes, figura 3a, y su método bayesiano CAT+GTR+G4 con SR4. F3a y el cierre de su leyenda, P31 y la fila correspondiente de ST11 p.13 sostienen esa relación. La unidad genes/proteínas se lee en su contexto de matriz de ortólogos, no se inventa una equivalencia genómica general.
- C-2909 identifica por separado el análisis de 43 genes, figura 3b. F3b, P31 y ST11 p.13 sostienen su método; P30 y el encabezado de ST11 corroboran la concatenación. No se hereda 125 como número de taxones de este panel, ni se le atribuye una raíz global: F3b carece de grupo externo bacteriano.
- Modelo y recodificación califican un único procedimiento del análisis nominal. No se agregan a estas C dos resultados, dos matrices o un resultado y una cantidad independientes. `tiene_metodo*` no se usa como exención general de atomicidad.

Se reinspeccionaron visualmente por este agente figura 3 (PDF físico p.34) y ST11 (PDF p.13), además del texto JATS. No fue inspección humana. La lectura distingue las filas sin recodificar de las filas SR4, y distingue 21/125 de 43/92. No resuelve las discrepancias AU entre P8/ST2 o P10/ST11 ni la discrepancia de denominador P17/P30: continúan conservadas por las proposiciones de V3.

Los tres enlaces F cambian únicamente `#`: log-verosimilitud aproximada 2D a C-2905, AU 2D publicado en P8 a C-2906 y recuento de 21 genes a C-2907. Conservan unidades, aproximación, matriz/modelo y versión documental de cada cifra.

## Retiradas y consumidores

C-2598, C-2601 y C-2612 pasan prospectivamente a glosa superada, no se reducen a una mitad con el mismo ID. La adenda preserva en campos separados el original canónico íntegro y la propuesta V3 rechazada, nunca integrada. Sus fechas null no simulan una materialización realizada.

C-2598 remite a C-2894/C-2895, una discrepancia AU por topología. C-2601 remite a C-031/C-2893/C-2896, conservando ambas transcripciones y su diferencia; C-031 preexistente no se duplica ni se reusa una clave retirada. C-2612 remite a C-2908/C-2909, un procedimiento por matriz. Los tres mapas de las celdas afectadas eliminan la glosa como apoyo; el cuarto mapa, análisis de fila 12, adquiere apoyo expreso para «inferencia bayesiana».

El inventario independiente ampliado recorrió 415 rutas declaradas, con hashes iguales antes/después, y localizó 32 registros de las tres claves retiradas. Se adjudicó su función nominal en `inventario_consumidores_adenda_s10_2026-09-27.json`. No aparecieron otras dependencias científicas de estas tres claves dentro del ámbito. Esto no afirma ausencia universal en archivos excluidos ni lectura científica íntegra de las 415 rutas.

Los objetivos de celda, rechazo residual, cinco ejecuciones de BN-435 y Q-0483 conservan C-2612 como identidad histórica: no se retargetean los términos de búsqueda a los nuevos métodos. Esta revisión no acredita la antigua fecha de Q-0483. Las matrices derivadas de procedencia/trazabilidad y los expedientes de altas deberán regenerarse y volver a revisarse según versión; un CERRADO antiguo no certifica las nuevas glosas. R-0052 incorpora retiradas y nuevas C como cobertura y sigue PENDIENTE; H02 sólo añade las dos referencias de método, sin aprobación integral de la hipótesis.

## Firma nueva y prueba reproducible

Se emite únicamente `revision_disposicion_s10_adenda_C2612_2026-09-27.json`, ligada a la disposición SHA256 `98c304251a86ece4d5448e4d2ef9e792ff000a4a775449e7a6750bbcfd874689`. Sus dos componentes se adjudican por separado con pasajes y huellas. El identificador C-2612 identifica la transición de celda histórica: **no aprueba una C compuesta ni autoriza resucitar el contenedor**. Las siete firmas V3 anteriores conservan exactamente sus bytes y ligaduras.

Fixture propia: `fixtures/cotejo_independiente_adenda_s10_20260927.py`, sólo lectura, sin importar el constructor ni ejecutar consumidor real. Corrida: 2.972 comprobaciones, cero fallos; 110 comprobaciones documentales más recorrido de dependencias del catálogo prospectivo. Esto no equivale a un censo científico de C. La primera fixture exigía incorrectamente `expresa` a contrastes documentales `sintesis` previamente revisados; sus cuatro fallos se preservan en `cotejo_independiente_adenda_s10_PRIMERA_FIXTURE_2026-09-27.json`. Se corrigió sólo ese supuesto del diagnóstico propio, sin cambiar producción, propuesta ni validadores.

Fuentes rehasheadas: XML S10 `7e6d524b255fe17298149e1f0295b5350413ae68b5f6242f44f3014101cb5c98`; PDF S10 `6591a788679345020c30c61533273fa385e72d19f1297d6115f85ec3d3455768`; suplemento temporal `dfe47e4d3e8a1fb086db29ae6f423cf92d55037ef411f77bc4fa84cb4d01d6c5`. F3/P31/ST11 p.13 se reextrajeron y sus huellas coinciden. El PDF suplementario sigue en `/tmp/s10-figuras-cierre-20260927.pBwbOd/EMS84653-supplement-Supplementary_information.pdf`; la ruta futura `fuentes/` declarada en la disposición aún no existe.

## Límites de la entrega

No se ejecutó el consumidor contra C o archivos futuros inexistentes. Integrar exige materializar exactamente los objetos y el suplemento, fechar realmente las sucesiones, impedir técnicamente que el constructor regenere las tres C retiradas y cotejar los derivados vivos. La revisión técnica de esa reparación es separada. No se certifican BN-435, ciencia de H02 completa, censo C/S, segundas revisiones globales, controles o `make verify`. No se editaron canon, fuentes, propuestas, evidencias autorales ni dictámenes previos.

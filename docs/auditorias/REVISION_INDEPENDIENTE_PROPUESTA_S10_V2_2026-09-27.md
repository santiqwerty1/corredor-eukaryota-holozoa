# Revisión independiente de la propuesta S10 V2

Emisión científica: 2026-09-27T16:02:19Z. Comprobación de integridad y cierre del informe: 2026-09-27T16:06:39Z. Revisor: /root/verificacion_fuentes_nuevas.

**Dictamen del paquete: NO_CONFORME.** Hay siete disposiciones nominales conformes; no son una aprobación de las otras partes del paquete ni del cierre global.

## Objeto exacto e independencia

Se revisó la propuesta `PROPUESTA_AUTOR_S10_C028_C036_V2_2026-09-27.json`, SHA-256 `f45995c5712765883b75dbca82163d4d4a4e10f383c851b3adbb68362f3f3e8b`, y la evidencia del autor `EVIDENCIA_AUTOR_S10_C028_C036_V2_FINAL_2026-09-27.json`, SHA-256 `d7a4556b8fb8d9c39999bff21452671563d0ee8f9281db1aa149a5196ccc0b4b`.

No participé en la escritura ni integración de esta corrección científica. Mi lectura primaria y los diagnósticos anteriores son antecedentes, no una aprobación automática. Soy autor de la fixture de cotejo mecánico, no de la propuesta. No he editado canon, fuentes, propuestas del autor, código de producción ni firmas anteriores durante esta revisión. Los cambios del constructor y la V3 en preparación no son objeto de este dictamen.

La pausa por cuota interrumpió la persistencia: no se reconstruye una firma de madrugada. Las revisiones se emiten ahora, con UTC real; los resultados mecánicos anteriores se conservan. El repositorio sigue en `codex/cierre-plan-pendiente`.

## Cobertura nominal y fuentes

Se leyeron los 65 objetos propuestos, C-031 conservada, 54 celdas de las seis filas, 42 mapeos, 18 C atómicas prospectivas, 13 correcciones y ocho disposiciones con 22 componentes. El JSON de evidencia conserva dictamen, motivo, identidad y huellas por objeto; el CSV contiene los 65 objetos y C-031 por separado.

Se cotejaron el XML y PDF locales S10, y el suplemento EMS84653 de 43 páginas. Se inspeccionaron visualmente Fig. 1 (PDF físico p. 32), Fig. 3 (p. 34, incluido detalle del nodo LC_3), ST2 (suplemento p. 3) y ST11 (pp. 12–13). Las imágenes propias y sus hashes están en la evidencia; no se sustituyó la inspección visual por OCR.

Huellas de fuentes:

- XML S10: `7e6d524b255fe17298149e1f0295b5350413ae68b5f6242f44f3014101cb5c98`.
- PDF S10: `6591a788679345020c30c61533273fa385e72d19f1297d6115f85ec3d3455768`.
- Suplemento: `dfe47e4d3e8a1fb086db29ae6f423cf92d55037ef411f77bc4fa84cb4d01d6c5`, leído en `/tmp/s10-figuras-cierre-20260927.pBwbOd/EMS84653-supplement-Supplementary_information.pdf`.

El PDF Bristol y el XML PMC son manuscritos de autor; no se presentan como versión editorial corregida. No se revalidó aquí universalmente la nota histórica de corrección de A. El suplemento aún no está en la ruta futura de fuentes indicada por la propuesta. No se ejecutó el consumidor real contra archivos o C futuros ausentes.

## Resultado científico del cotejo

La propuesta distingue correctamente la matriz original de 36 genes/104 taxones descrita en P6, el reanálisis de Da Cunha de 35 genes/81 taxones y la ampliación posterior de 35 genes/125 taxones. Los 81 no se deducen por resta. S09 es Williams 2013 (referencia R5 de S10), no el artículo Williams 2020 que publica los valores examinados; la sustitución S09→S10 en estas seis filas es correcta.

Las discrepancias numéricas permanecen explícitas:

| Comparación | Texto principal | Suplemento |
| --- | --- | --- |
| AU 2D, LG+G4+F | P8: 0.771 | ST2: 0.767 |
| AU 3D, LG+G4+F | P8: 0.229 | ST2: 0.233 |
| AU rechazo 3D, LG+C60+G4+F | P10: 0.036 | ST11: 0.0036 |

No se elige una cifra única, se promedian valores ni se declara una errata. Los lnL aproximados de P8 se conservan como aproximaciones, no como cifras exactas por programa de ST2 ni intervalos de incertidumbre.

Los nodos se identifican correctamente: Fig. 1 da PP=1 al clado Eukaryota+Heimdallarchaeota+Lokiarchaeum muestreados; P11/ST11 dan PP=0.98 a Eukaryota+Heimdallarchaeota tras SR4 en 35 genes. En Fig. 3a, PP=0.79 es del nodo Eukaryota+Heimdallarchaeota (21 genes/125 taxones), no del clado mayor Eukaryota+Asgard. Fig. 3b distingue PP=1 del clado Eukaryota+Heimdallarchaeota y PP=0.95 del nodo interno Eukaryota+MAG LC_3 (43 genes/92 taxones, SR4). Se mantiene el carácter formalmente no enraizado de ese árbol. No se equipara el recuento de 92 taxones de ST11 con la descripción de 92 genomas de Methods ni con las 125 especies de Results.

C-029, C-030 y C-034 ya no reúnen los pares independientes que motivaron la NC inicial: se separan 2D/3D para lnL y AU, y 21/43 genes/muestreo. Se revisó expresamente la prueba de atomicidad de §16, no sólo cifras.

C-031 es conforme **como transcripción del rechazo condicionado publicado en P10**, dentro de este contexto V2 que hace visible ST11. No se firma una cifra AU universalmente resuelta. Su enlace real `cuestionado_por` a la hipótesis de C-018 no se elimina. `difiere_documentalmente_de*` es admisible para las tres parejas de transcripciones examinadas porque ambas pueden ser fieles a sus respectivos pasajes; no autoriza a reemplazar `cuestionado_por` cuando haya una refutación o debilitamiento real. La NC histórica previa permanece intacta.

F fue cotejado nominalmente (21 deltas/altas): valores, unidades, método, nodo, aproximación y denominadores. Las ocho altas B tienen identidad y primera aparición pertinentes; OMA/versión y los alias de MAG se verificaron en P7/P18/P30. En B-Heimdallarchaeia sólo se aprueba el cambio de ancla, no una nueva revisión de sus campos nomenclaturales conservados. En A sólo el delta sobre versiones/discrepancias/consulta, no la nota histórica de corrección ni el recuento antiguo de soporte único. Las trece oraciones de prosa se cotejaron con sus C/S y localizadores; esto no exime los pendientes documentales de las C soporte.

## No conformidades abiertas de V2

### NC-S10-V2-01 — diez atómicas con dependencias impropias (P1)

C-2597, C-2598, C-2600, C-2601, C-2603, C-2604, C-2605, C-2606, C-2607 y C-2610 siguen heredando referencias de la fila o del texto anterior. Incluyen BN-115 y C que no expresan el contenido de la celda; varias mezclan lnL bajo LG+G4+F con celdas CAT o C60. C-2606 conserva además C-1983, agregado negativo, para un límite positivo del alcance de PP.

Que el texto visible sea fiel y exista alguna C pertinente no hace correcta toda la atribución de síntesis. La evidencia enumera cada caso y un soporte propio candidato; no implementa una poda global de dependencias.

### NC-S10-V2-02 — dos mapeos añaden 2D sin C correspondiente (P1)

Las celdas `resultado publicado` de las filas CSV 10 y 11 añaden «dentro del árbol de dos dominios», pero sus mapeos declaran sólo C-032 y C-033, cuya base Afirmación/Objeto/Motivo no expresa esa proposición global. Los pasajes primarios sí contienen 2D: la ciencia de la celda es fiel, el mapeo es incompleto. No se solicita borrar esa información verdadera para hacer pasar el control.

Sumadas las diez celdas ligadas a atómicas no conformes, quedan **12/42 mapeos NC**. Los otros 30 tienen cobertura nominal conforme en el alcance declarado; eso no aprueba automáticamente cada eje documental de sus C ni la integración.

### NC-S10-V2-03 — tres fragmentos epistemológicos ausentes (P2)

C-035, C-2893 y C-2897 son fieles científicamente, pero faltan fragmentos literales ingleses exigidos por §16: soporte máximo condicionado al modelo en P19/F3; rechazo condicionado de ST11; y negación/alcance formal de no enraizamiento en F3, respectivamente. El localizador y una nota de inspección visual no sustituyen esa exigencia literal.

La disposición C-2612 usa el hash actual de C-035: por ello sus dos componentes pueden estar científicamente cotejados, pero **no se emite JSON CONFORME de cierre**. Reparar C-035 obliga a renovar las ligaduras afectadas, no a editar esta negativa retrospectivamente.

## Disposiciones y conservación de historia

Se emiten siete JSON cerrados, individualmente ligados al hash de la propuesta de cada disposición y a sus C/artefactos exactos:

- C-2595, C-2596, C-2599, C-2602 y C-2608: 35 genes/81 taxones, con cinco contextos de fila cotejados en ST11 p. 12.
- C-2609: concatenación de 35 genes y SR4, P11/ST11.
- C-2611: PP=0.98, nodo Eukaryota+Heimdallarchaeota y condición 35/SR4/CAT+GTR+G4, P11/ST11.

Son **20 componentes de siete disposiciones**. Los dos de C-2612 están cotejados científicamente, pero retenidos documentalmente. No se ha ejecutado el consumidor real ni alterado el registro activo. No se reescriben búsquedas, BN ni rechazos históricos; una BN no se convierte en soporte positivo. Las seis celdas de metadatos conservan BN-115 y permanecen sin dictamen integral sobre esa búsqueda.

La eventual copia del suplemento a la ruta futura debe preservar sus bytes; su integración y las C nuevas deberán verificarse aparte. Si cambia la evidencia autoral común o cualquier C/artefacto ligado, estas revisiones V2 no pasan automáticamente a V3.

## Reparación mínima propuesta, no implementada

Se requieren deltas explícitos de dependencias por celda y revisión ajena, que sustituyan nominalmente las referencias impropias sin añadirlas de nuevo desde la fila. Deben fijar identidad/contexto, textos y hashes, conservar historia y fallar cerrado ante cambios o ausencia de prueba. No se propone una regla general que altere sin revisión las quince correcciones canónicas previas.

Las dos cláusulas 2D necesitan proposiciones expresas o una descomposición registrada con cobertura completa. Los tres literales deben completarse sin cambiar valores ni escoger una versión. El nuevo código y la V3 requieren revisión propia: esta entrega no los aprueba.

## Evidencia y comprobaciones

- Evidencia nominal JSON: `revision_independiente_propuesta_s10_v2_2026-09-27.json`, SHA `b2ba41413ca486c81f114b7325f317bc0d8b9e3dba6a71e614f82af13c0d086b`.
- CSV de 66 objetos (65+conservada): `revision_independiente_propuesta_s10_v2_2026-09-27.csv`, SHA `68b3b5234422b66acbba1538e7cebfa8fb23c8f241a7700a800f3848a39b90e4`.
- Resultado mecánico de emisión: `cotejo_mecanico_s10_v2_emision_2026-09-27.json`, SHA `36dfd53270421351c1bd24096caeb541fb5262a171904f026a1895ddee7a1a17`.
- Fixture independiente: `fixtures/cotejo_independiente_propuesta_s10_v2_20260927.py`, SHA `8d0d0a70efcea0d217c9222fa4062d4340e7bd0ce173061e57c735dd62bf3d67`.
- `chequeo_emision_revision_s10_v2_2026-09-27.json` fija los hashes de las siete revisiones y comprueba su estructura, cobertura y ligadura.

La fixture vuelve a dar **3332 comprobaciones mecánicas, cero fallos e inputs estables**. No son 3332 adjudicaciones científicas. Se conserva el resultado preliminar con veinte fallos falsos de mi propia fixture (registro histórico equivocado y concatenación XML), junto al resultado corregido: esos fallos no se atribuyen al autor. El chequeo de emisión confirma siete revisiones/20 componentes, CSV con 66 filas y ausencia de firma C-2612; no sustituye al consumidor de integración.

No se firma ciencia global, censo C/S, segundas revisiones, controles, R0393, BN ni `make verify`. El antecedente `LECTURA_PRIMARIA_INDEPENDIENTE_S10_C028_C036_2026-09-27.md` y sus resultados NO_CONFORME se conservan.

# Revisión independiente de la propuesta S10 V3

**Dictamen del paquete: NO_CONFORME.** Hay siete no conformidades nominales: tres referencias de F a registros retirados, un mapeo de método incompleto y tres proyecciones C científicamente compuestas. Las cifras y los componentes científicos examinados son fieles a los pasajes primarios; eso no convierte en conformes sus ligaduras o su atomicidad.

Revisor: `/root/verificacion_fuentes_nuevas`. Autor: `/root`. Rama comprobada: `codex/cierre-plan-pendiente`. Adjudicación y firmas nuevas: **2026-09-27T16:37:13Z**; chequeo de emisión: **2026-09-27T16:39:05Z**. No participé en la redacción ni implementación de esta propuesta. Mis lecturas primarias anteriores son antecedentes; no se importaron sus dictámenes ni las firmas V2 como aprobación V3.

## Versiones exactas y cobertura

| Artefacto | SHA-256 |
| --- | --- |
| `PROPUESTA_AUTOR_S10_C028_C036_V3_2026-09-27.json` | `1de85ffcd16f8c9b1a1664a59cdd3275a3bd1349a8716ce7e2ad1201ffc38c10` |
| `EVIDENCIA_AUTOR_S10_C028_C036_V3_2026-09-27.json` | `f9a96146662a8550dc619c23ef08a46563dbfabecb1073c84bc371071bee392f` |
| `HISTORIAL_FILAS_COMPUESTAS_S10_2026-09-27.json` | `8adb6ff5edc4fde92eb2ccd995ad7d2260e095f140155c5d0f173da815ed19b3` |
| JSON independiente `revision_independiente_propuesta_s10_v3_2026-09-27.json` | `dc694dd87f85e016f2dbb2fbabb4720f06c944f4e6abcc539a55c85d6bab24c5` |
| CSV independiente del mismo nombre | `58f0ed28d7d7494f9177b2ff6cbd40812577228c3027cf33991a8b19ee46e66f` |
| Cotejo mecánico `cotejo_mecanico_s10_v3_2026-09-27.json` | `3e2deb3c827fe3afc0b1415ae55da98fd249fc444ac3e5ef382a51c55cee2d54` |
| Chequeo `chequeo_emision_revision_s10_v3_2026-09-27.json` | `76e068879e9ace07996083026677b1c98b6ce658d2f6b444aeab38b619f0314d` |

Se leyeron los 74 objetos propuestos, C-031 conservada, las 54 celdas de las seis filas, los 42 mapeos sustantivos, las 18 proyecciones C, sus 18 correcciones y las ocho disposiciones con 22 componentes. El CSV contiene **215 registros** de esas categorías. Las huellas ligan los dictámenes a cada objeto o celda, no sólo al nombre del paquete.

- Las 48 celdas descriptivas/científicas son fieles en su contenido primario. Las seis celdas de bibliografía y BN-115 no reciben conformidad integral: conservan una relación histórica que este lote no vuelve a revisar.
- Quedan conformes **38 de 42 mapeos**. Se retienen el de análisis de la fila 12 y los tres que incorporan las proyecciones compuestas identificadas abajo. No se interpreta `REVISADA` como prueba de revisión independiente.
- Quedan conformes **15 de 18 proyecciones** en el alcance nominal examinado. En las tres restantes los componentes son fieles, pero no constituyen una única proposición científica.
- Se emiten **siete firmas nuevas** para 20 componentes de disposiciones. C-2612 queda sin firma cerrada; sus dos componentes están leídos y respaldados, pero la unidad propuesta falla atomicidad.

## No conformidades

Todas son P1 para la integración de este paquete; no se presentan como falsedad de las cifras de la fuente.

| Identificador | Objeto exacto | Hallazgo |
| --- | --- | --- |
| NC-S10V3-F-01 | objeto 24, F: lnL de dos dominios | `despues['#']` sigue siendo C-029, convertida en glosa superada por la misma propuesta. |
| NC-S10V3-F-02 | objeto 26, F: AU de dos dominios | Conserva C-030 como soporte, aunque pasa a registro de sucesión. |
| NC-S10V3-F-03 | objeto 30, F: 21 genes | Conserva C-034 como soporte, aunque ya no contiene la proposición científica. |
| NC-S10V3-MAP-01 | tabla 01, fila CSV 12, `análisis` | El texto dice «inferencia bayesiana». La base declarada es `Afirmación+Objeto+Motivo`, pero C-2890 y C-035 no expresan ese método en esos campos. F3/P31 sí lo publican; no basta con que esté en la fuente. |
| NC-S10V3-ATOM-01 | C-2598 prospectiva | Junta la discrepancia AU para 2D (C-2894) y la discrepancia AU para 3D (C-2895). Una puede existir sin la otra. |
| NC-S10V3-ATOM-02 | C-2601 prospectiva | Junta el contraste documental entre cifras (C-2896) y el rechazo condicionado (C-031/C-2893). Puede haber rechazo sin discrepancia. |
| NC-S10V3-ATOM-03 | C-2612 prospectiva | Junta la aplicación de CAT+GTR+G4/SR4 al análisis de 21 genes y al de 43 genes. Son dos análisis separables. |

La frase «tiene el valor literal de una celda» no exime a las proposiciones científicas contenidas de la prueba de §16: una mitad puede ser verdadera y la otra falsa. La tabla narrativa sí puede presentar varias proposiciones, siempre que sus registros científicos y sus dependencias las separen correctamente. En las otras quince proyecciones, número de genes, recodificación o identidad del nodo actúan como condiciones de una misma magnitud o propiedad; no se aprobaron por tener una sola celda física.

Los cuatro F restantes afectados por C-029/C-030/C-034 sí apuntan a las nuevas posiciones pertinentes. Las reparaciones mínimas requieren retarget nominal de los tres F, registro expreso del método ausente y sucesiones de las tres proyecciones compuestas. No se ha aplicado ni aprobado aquí ninguna reparación posterior; tampoco se permite reescribir una propuesta nunca integrada como si hubiera sido el canon histórico.

Observación menor: el campo narrativo `alcance` de propuesta y evidencia todavía dice diecisiete altas; la población realmente enumerada es de 22. El censo de esta revisión usa las 22, sin omitir las cinco añadidas.

## Cotejo primario

Se releyeron P8/P10/P11/P17/P18/P19/P30/P31 y F1/F3 del XML local; se reinspeccionaron visualmente Fig. 1, Fig. 3a/b y el detalle LC_3, además de ST2 p. 3 y ST11 pp. 12–13. La referencia 2 del suplemento, p. 42, identifica nominalmente a Da Cunha et al. 2017. La comprobación no es sólo OCR ni una inspección humana atribuida ficticiamente.

| Artefacto realmente leído | SHA-256 |
| --- | --- |
| S10 XML local | `7e6d524b255fe17298149e1f0295b5350413ae68b5f6242f44f3014101cb5c98` |
| S10 PDF Bristol local | `6591a788679345020c30c61533273fa385e72d19f1297d6115f85ec3d3455768` |
| Suplemento EMS84653, 43 páginas, conservado en `/tmp/s10-figuras-cierre-20260927.pBwbOd/EMS84653-supplement-Supplementary_information.pdf` | `dfe47e4d3e8a1fb086db29ae6f423cf92d55037ef411f77bc4fa84cb4d01d6c5` |

Los SHA de cada pasaje normalizado constan en el JSON. Las imágenes de la lectura independiente anterior fueron comprobadas de nuevo sin cambios: Fig1 `7eb73ea8…958b`, Fig3 `93349aac…ebb2f`, detalle `f27ec4aa…98dc7`, ST11p12 `9774c442…4ece`, ST11p13 `588e58ff…cf76`, ST2p3 `a1855d32…0582`; las huellas completas y rutas constan en el antecedente de lectura primaria. Las copias principales son AAM/manuscrito de autor, no la versión editorial corregida.

Se mantienen, sin resolver por inferencia:

- P8: lnL aproximadas de −684701.2 y −684716.1; no sustituyen los valores específicos por programa de ST2.
- AU de LG+G4+F: 0.771/0.229 en P8 y 0.767/0.233 en ST2. Ambos pasajes declaran una comparación equívoca/no significativa, pero eso no hace iguales sus cifras.
- AU de C60: 0.036 en P10 y 0.0036 en ST11. Ambos se transcriben y enlazan; no se decide cuál es una errata.
- Matriz de Da Cunha reanalizada: 35 genes/81 taxones; no se confunde con la ampliada de 35 genes/125 taxones de ST11.
- Matrices ampliadas: 21 genes/125 taxones/SR4 con PP 0.79 para eucariotas + Heimdallarchaeota; 43 genes/92 taxones/SR4 con PP 1 para ese clado y PP 0.95 para eucariotas + LC_3. Ninguna de esas PP es la probabilidad del árbol completo.
- Las 125 especies de Results y los 92 genomas eucariotas, arqueanos y bacterianos descritos en Methods quedan atribuidos a sus pasajes. No se igualan por una resta ni se equiparan los últimos a los 92 taxones arqueano-eucariotas.

C-035, C-2893 y C-2897 ya incluyen los literales ausentes en V2; se comprobaron contra P19, ST11 y F3. C-2901/C-2902 expresan ahora los resultados 2D propios; resuelven el préstamo de contexto de los dos mapeos V2 correspondientes, pero no el de análisis de la fila 12. El soporte de cada nuevo modelo/nodo se examinó nominalmente; no se aprueba todo el método de cada topología ni las posiciones del alineamiento aún pendientes.

**C-031 se revisó íntegramente**, no sólo en sus tres localizadores. C-018 representa la topología 3D cuestionada. P10 publica el rechazo condicionado bajo C60 y la cifra 0.036; la conservación de esa posición es conforme junto con C-2893/C-2896, que mantienen visible la cifra discordante. El predicado nuevo `difiere_documentalmente_de*` funciona en los tres usos examinados como contraste entre transcripciones fieles; no reemplaza el rechazo científico de C-031 ni permite suprimir contraevidencia real.

F se cotejó en valor, unidad, referente, método, incertidumbre y observado/inferido. Las diez entradas o cambios de B se contrastaron con sus nombres y primera aparición prospectiva: AU aparece primero en C-031 tras las retiradas; OMA en C-2886, LG y lnL en C-2884. La ancla de Heimdallarchaeia se aprueba sólo como ancla según su alias ya declarado, no como nueva adjudicación de circunscripción. La prosa contiene trece oraciones con sus C y localizadores propios. La nota nueva de A distingue copias y discrepancias; la nota antigua de Author Correction se conserva sin renovarle aquí la revisión.

## Sucesiones y consumidores

Los tres originales canónicos C-029/C-030/C-034 se conservan completos y con huellas exactas en el historial. Las glosas no se aceptan como nuevas premisas científicas. Las fechas de materialización permanecen nulas. Para C-034 se preserva como historia la afirmación errónea del muestreo común de 125, sin convertirla en una posición publicada válida.

Se usó el inventario independiente `inventario_consumidores_s10_sucesiones_2026-09-27.json`, SHA `e3eb9206114b722ddc4a6e2d7fad94d7b9f741c32456053329ab1695d596817a`: 229 registros sobre 415 rutas. Los cambios de H02, MREQ-0001 y cobertura R-0052 se revisaron nominalmente. H02 incorpora también método y limitaciones, no 22 nuevas pruebas positivas independientes. R-0052 conserva `CONTROL_DEFINIDO` y sus pendientes; no cierra el control por incorporar IDs. MREQ retira las glosas como terminales cuantitativas.

Quedan para la integración y revisión posterior los derivados, la matriz científica y las segundas revisiones, el freeze y los controles afectados. Los alias históricos son cruciales: iniciales C023/C024/C028 corresponden a canónicas C029/C030/C034 y a REV00019/20/24. No deben confundirse con los homónimos iniciales C029/C030/C034 ni con REV00025/26/30. Las consultas exactas BN, los mapas históricos y las firmas previas se conservan. G no requiere retarget por estas tres retiradas, pero su traza deberá cotejarse tras la prosa final.

## Firmas nominales nuevas y pruebas

Se han escrito siete JSON cerrados `revision_disposicion_s10_v3_C{n}_2026-09-27.json`:

| C | SHA-256 de la revisión |
| --- | --- |
| C-2595 | `bae968c4284d0b7f428f49977de0d44bf2286584eed4a39d1d39ebb66d413157` |
| C-2596 | `4f30bb2b19afecd063e9c921a126369dd9bdf92f5021cb7a3031d737288d391b` |
| C-2599 | `11666506012c9b3514388ce84d273f7bcb8ad1eb16dc877aee037a600b20391f` |
| C-2602 | `f286ddf131cda6314db7ed28cdd90e852ad2348400dd9ee2fce5f35c0bd9ed47` |
| C-2608 | `aec03440deadcc086b7c32f297bb511a7f763eefef17bd8f1c5c063d0ce54cd1` |
| C-2609 | `aac3067fa85bd5a9aac9e5c2cb0fb11761274933891f370f17d1f6778d172aba` |
| C-2611 | `91b12634a6c550760028deb7b041677060a65c528beae2c9c35b3e2abbfb06f4` |

Cada una liga el hash de su disposición V3, la evidencia autoral exacta, C de soporte y artefactos/pasajes, con cobertura individual de componentes y límites explícitos. El suplemento tiene una ruta futura declarada, pero se leyó realmente en `/tmp`; no se ejecutó el consumidor real contra ese archivo o C futuras ausentes. No se emitió una revisión cerrada C-2612.

La fixture independiente de cotejo (`434d8110…34a4`) hizo **3455 comprobaciones**, con **tres fallos**: los tres F que remiten a glosas. Las otras NC son adjudicaciones semánticas y no se ocultan porque el chequeo mecánico no las detecte. Los inputs capturados permanecieron idénticos. La fixture independiente de emisión (`30aaef44…18a3`) verificó **113 ligaduras**, todas correctas: población exacta de siete firmas, UTC, diferencias de identidad autor/revisor, hashes, pasajes, cobertura, fragmentos y artefactos efectivamente leídos. Eso comprueba integridad de emisión, no sustituye la lectura científica.

La revisión técnica del constructor `f0aca797…71ba3`, hecha por otro agente, se leyó como antecedente de infraestructura. No se heredó de ella una aprobación científica. Los 702 chequeos del autor tampoco constituyen este dictamen.

No se modificaron canon, propuestas, fuentes, código de producción, firmas anteriores ni derivados. No se aprueba BN-115, un censo C/S, sus dos revisiones globales, los controles ni `make verify`. La V2 y sus rechazos permanecen intactos. Las no conformidades de V3 sólo podrán cerrarse con adendas exactas y reinspección de sus efectos.

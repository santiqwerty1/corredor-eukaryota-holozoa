# Propuesta autoral: sucesión de C1581 y cinco anclas B

Autor: `/root/inspeccion_relojes`. Captura reproducida: **2026-09-27T16:13:16Z**. Emisión de este informe: **2026-09-27T16:13:49Z**. Rama comprobada: `codex/cierre-plan-pendiente`. Esta entrega es **autoral y no aprobatoria**: no he integrado filas, fuentes, sucesiones, matrices ni mapeos, y no emito un dictamen independiente sobre mi propuesta.

## Objetos fijados

| Objeto | SHA-256 |
| --- | --- |
| `PROPUESTA_AUTOR_PARTICION_C1581_B_2026-09-27.json` | `ba7c1615d7ca124c7c55f9893b79c1fb40de713df697d1a79e89edf434502c9f` |
| `EVIDENCIA_AUTOR_PARTICION_C1581_B_2026-09-27.json` | `26c9d2188b52418978d6d2a00bb140229f0de1b243bb4ac51a1ceeefc19210a0` |
| `fixtures/preparar_adenda_particion_c1581_b_20260927.py` | `b42fbce5061038b7b5095d3e4e76696de0f4f8243e726ff46e6076ac221b71a2` |

La captura se ejecutó dos veces con la misma UTC y produjo idénticos objetos. El preparador sólo lee y emite JSON por stdout. Los archivos nuevos se materializaron con `apply_patch`. Sus aserciones comprueban identidades, orden de columnas, referencias, preservaciones y anclas; **no convierten esos controles en aprobación científica**.

Se conservan intactas la propuesta v2 `96d36be9…`, la adenda `cf00495b…`, las revisiones `3ae43f1b…` y `2926a3ca…`, sus CSV y sus rechazos. La nueva autorización resuelve la elección editorial de cómo conservar el original, no aprueba las nuevas filas.

## Partición de C1581

La inspección del archivo vivo corrigió un error del resumen de coordinación: C2845/C2846 son Patched/Dispatched de Monosiga; **no** son las dos posiciones de Capsaspora. Se mantienen sin reutilizar sus IDs. Las cuatro sustitutas científicas correctas son:

| Organismo | Objeto de la posición textual | Sustituta |
| --- | --- | --- |
| Monosiga brevicollis | receptores Hedgehog | C2843 |
| Monosiga brevicollis | ligandos Hedgehog | C2844 |
| Capsaspora owczarzaki | receptores Hedgehog | C2903, nueva |
| Capsaspora owczarzaki | ligandos Hedgehog | C2904, nueva |

Se relee el cuarto párrafo directo de **Results → Gene repertoire of Capsaspora** y **Methods → Gene family analysis** de S352. Cada sustituta conserva un fragmento original de la negación y limita su alcance en Motivo al genoma analizado y las familias anotables; no se presenta como ausencia funcional universal. Las nuevas C2903/C2904 se reservan después de C2902 y se proponen al final de `15.csv`, sin renumerar.

El original C1581 se conserva completo en el contenido CSV prospectivo de `data/auditoria/historial_afirmaciones/C-1581_2026-09-27.csv`: SHA de bytes `c287960ba0c3b408578a0c26dc620c0ed9b277473dffbcc3bb6ef6c316ac6e67`; SHA de la fila JSON `9bdb1a21bbf293aed15a0e5a71b4bc62ac893567a672da0f7a356d3fd3f0ce16`. El historial propuesto incluye incluso el localizador previo incorrecto y los estados originales, sin corregirlos retrospectivamente.

La representación activa propuesta de C1581 es una sola glosa de sucesión, `tiene_estado*`, `Vigencia=superada`, que nombra las cuatro sustitutas. La resolución «resuelta» describe sólo la operación documental; Fuerza queda desconocida y Aceptación no evaluada. La inscripción prospectiva en `sucesiones_afirmaciones.csv` deja la fecha expresamente pendiente de la **UTC real de integración**: no se fecha una transición aún no aplicada.

## Posición, contraevidencia y función no se confunden

Se reinspeccionó visualmente Fig.4 con su leyenda y se releyó Note5, pp.95–96. Se mantienen Patched/Dispatched y los dominios separados, sin convertirlos en ensayos de una vía funcional. C2850 conserva intacta la relación `cuestionado_por` entre la posición C2843 y Patched C2845.

C2851 se propone como glosa **del enlace documental**: remite el componente del original archivado a C2843/C2850. No usa la nueva glosa activa C1581 como premisa científica ni inventa una segunda refutación. Su antigua propuesta se conserva íntegra en v2. C2852 mantiene su proposición documental ya revisada; sólo se precisa en Motivo que la referencia a la formulación C1581 es a su versión histórica. Los dominios no refutan por sí solos falta de ligando completo.

## Consumidores cotejados

La evidencia incluye un inventario de referencias literales y rangos, con archivos, filas y huellas. Se distinguen consumidores activos, derivados y expedientes históricos que no deben reescribirse.

- **C2473:** reanclada a las cuatro posiciones, con un límite que habla de posiciones textuales acotadas, no de ausencia biológica indiferenciada.
- **Tabla54, fila7:** propone criterio, límite y referencias nuevos. Presenta también las celdas Monosiga/Capsaspora de los expedientes anteriores para fijar la vista completa. Los huecos de **otros choanoflagelados/BN331** y **otros holozoos unicelulares/BN332**, así como Metazoa, permanecen byte a byte intactos.
- **C2472:** expresa S435, no una síntesis de C1581. No se reescribe ni se aprueba su soporte por este lote.
- **B:** las dos etiquetas previas ligadas a C1581 siguen literalmente en el Motivo de la glosa como nombres del registro archivado, no como ciencia vigente. Se añaden dos entidades de posición textual para C2903/C2904.
- **Mapeos:** se proponen dos deltas, pero se marcan deliberadamente `PENDIENTE_REVISION_INDEPENDIENTE`. No son operativos bajo el validador actual y no deben copiarse como `REVISADA` sin adjudicación ajena.
- **R0267:** se cambia sólo el alcance nominal; se conservan `CONTROL_DEFINIDO` y los estados pendientes. No se cierra por tener referencias nuevas.
- **G y su derivado:** se propone reanclar la fila de repertorio preanimal a las C científicas y se da la proyección estructural del hash. `integracion_material_g.csv` se debe regenerar después de la integración revisada; su estado estructural no es dictamen científico.

No se cambia ninguna congelación, censo firmado, consulta negativa histórica o rechazo anterior. Los derivados finales y las nuevas ligaduras del censo deberán regenerarse y revisarse posteriormente.

## Cinco reparaciones B

Se relee S563 **DNA Preparation and Sequencing** y **Genome Assembly**, XML temporal SHA `bef0178c91ff7ad19da896857bb861fc1dc2bf60ce02da5a99b7febc2df29094`. El procedimiento efectivamente usa Gapfiller/Image para cierre de huecos, ICORN para corregir bases y REAPR para partición de scaffolds. Esos nombres y funciones se añaden sólo a **Motivo de C2839**; no se cambian 39.9 Mbp, su modalidad inferida, el taxón ni la comparación nuclear.

Gapfiller, Image, ICORN y REAPR pasan así a tener mención literal prospectiva en C2839. Sus filas B conservan sus bytes; la prueba del ancla cambia. **HMMER se ancla a C2865**, primera mención literal cotejada en el registro prospectivo, no a la referencia indirecta F→C2864. La evidencia identifica también la nueva huella C2839 para las cuatro anclas B Illumina HiSeq/SGA/Velvet/SSPACE, sin transferir sus firmas previas.

La fila nueva C2839 tiene SHA `1433f1df7f1faa5101d6961aa7870d516c50a47ba978f4d3d7ad7ce8a45d5a7c`. Esto obliga a **una nueva revisión de C2708**. Se entrega expediente sin firma, SHA sin `revision_independiente` `8a9c2ddde587874adca4ed2e9e6fa139e53a913ae0790174425b2977d2704512`. También se entrega C2468 con los nuevos Motivos de C2843/C2844 y sin firma, SHA `775775003059623ba0f1c2e817624a94d4f3d041148afefb0e995d000b2a6fda`.

## Dictamen autoral y entrega

**Propuesta lista para revisión independiente, no aprobada.** Son siete deltas C, dos altas C, cinco reparaciones B, dos altas B y los consumidores nominales descritos. No afirmo cierre de los seis residuales, del censo científico, de sus segundas revisiones, de los controles manuales ni de `make verify`. La fuente suplementaria y S563 siguen en `/tmp`; su eventual integración debe coordinarse con el inventario y las consultas históricas, no ocultarse como simple cambio editorial.

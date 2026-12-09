# Propuesta autoral V2 de partición C1581: deltas operativos

Autor: `/root/inspeccion_relojes`. Captura: **2026-09-27T16:40:38Z**.
Emisión: **2026-09-27T16:41:20Z**. Rama: `codex/cierre-plan-pendiente`.
Estado: **propuesta no integrada y pendiente de revisión independiente**.

Se leyó íntegro el informe independiente V1 (`8e7e67c8ea466d7228ed8f1974da3d6bd82be60431236ace9d43369515e35bc1`)
y sus 44 dictámenes (`b057bbc72cdf3985528bdd26805c33bdc1c5dfe12c5fcf2cbf1e845890396ca1`).
La V1 `ba7c1615…502c9f` y su **NO_CONFORME** permanecen intactos.
No se han editado canon, fuentes, mapeos, matrices, targets históricos o firmas.

## Paquete nuevo, exacto y separado

- `PROPUESTA_AUTOR_PARTICION_C1581_B_V2_2026-09-27.json`: SHA-256 `a63d3847456e23d107a037e97bd7f25bdb9e4b09686cf59f1cc350b1dd2a6b23`.
- `EVIDENCIA_AUTOR_PARTICION_C1581_B_V2_2026-09-27.json`: SHA-256 `d74026fd77c0f73dee4d7d76557c3b78928ba4ed28de7a1a1db0a076f461d673`.
- Fixture de sólo lectura `fixtures/preparar_particion_c1581_b_v2_20260927.py`: SHA-256 `30eb1414fbaa889b707c3c53a4db4e0f4f395bea03efa9bbc869e5c140e542fb`.

V2 es un **delta sobre V1**; no reemplaza ni duplica las cuatro sustitutas,
C2839, B, historia o sucesión. El orden explícito de composición es propuesta
base S240/S352 V2, su adenda, partición C1581 V1 y este delta V2. Las huellas y
objetos antes/después permiten rechazar una integración sobre otra versión.

## Tres C que cambian

1. **C2473**: la celda límite añade sus cuatro C científicas explícitas. Se
   propone una fila exacta de `correcciones_celdas_semanticas_v1.csv`, ligada a
   `no se extiende la ausencia a otros linajes` y SHA histórico
   `5d953365bec796acd75c9a9a7109b131e25566c776006e1c8e869bba6e1533bc`.
   `_apply_corrections` y `_generated_claim` del constructor vivo
   `f0aca797c4fa2ae0f9deaa374ac55b3e45cb8326f9fa478e23a68132f1c71ba3`
   se ejecutaron sin escribir. La fila propuesta es su resultado exacto,
   SHA `bd896efcac49ea14a1c53fe5461130cf90f12e104004635df62c6ba9a148b545`.
   Conserva GENERATED_MARKER y depende únicamente de C2843/C2844/C2903/C2904,
   no de la glosa C1581. Fuerza baja y Resolución resuelta son valores del
   constructor, no decisiones de aprobación del autor; la revisión nominal
   sigue siendo necesaria. La corrección propuesta tiene SHA
   `293a512d337a79bb8cd57d3c941221f0973b6d0789c86f109be46fbded3a3a87`.
2. **C2852**: Fuente queda exactamente `n/a`; el contexto documental y la
   procedencia de C2847–49 pasan a Motivo. No cambia su proposición, predicado,
   alcance, Fuerza o Resolución. SHA nuevo
   `b6a29c681d4275c498316bddb9508b44c95f04e63fc6dbd3cae02bfcc4cdd694`.
   La prosa sincroniza exclusivamente esa anotación documental. El auditor de
   glosas rechaza la V1 y no encuentra ese defecto en el overlay V2.
3. **C2850**, reparación adicional solicitada por raíz: cambia sólo Objeto a
   «representación de Patched como componente presente en Monosiga brevicollis
   en Fig. 4». Sujeto conserva el único destino cuestionado C2843; Afirmación
   y `sintesis(C-2843, C-2845)` conservan la contraevidencia C2845. Motivo,
   límites, fuente y demás campos no cambian. SHA nuevo
   `14d38098ad130c5982430901a5f6da6801d9930116ed23818a208a092c0aa0fc`.
   El auditor real ya no emite AF120 para ese objeto en memoria; **no se ha
   modificado ni suprimido AF120**. El nuevo objeto y la vigencia de sus enlaces
   requieren revisión independiente, aunque la proposición no cambie.

## Derivados propuestos y preservaciones

La fila completa de tabla54 cambia sólo el límite respecto de V1; SHA nuevo
`7cedf111ad73ed7671cb3eb385c695099f7fcd39312e5c4188c7b928dd812491`.
El mapeo del límite tiene SHA
`59c36e8e1caa504ab997afe8a7246ac0f58722f355c1428ded11fe24fbc0eaaa`:
sigue **no operativo**, con estado pendiente y sin apropiarse de REVISADA.
El objeto de prosa tiene SHA
`92dab92dec9e2fc37f60afae5a235fcabe2be2661d6487e99275afb02f65e671`;
su texto, `1f43fbd597336c1713d61475b8ddd54cccc443a8b184178399270b97f0e8d559`.

El criterio de tabla54, C2851, R0267 y G conservan bytes, pero se identifica
expresamente que consumen la nueva versión de C2850. No se traslada una firma
de fila a un hash distinto. Las cuatro posiciones y los tres registros de
dominios conservan sus hashes y límites. C2472 permanece intacta. Los métodos
y cinco B ya cotejados no se vuelven a redactar ni se les asigna una revisión
autoral.

Las disposiciones C2708 y C2468 y todos sus soportes son exactamente los de V1;
ninguna usa C2850, C2852 ni C2473 como soporte. Se enlazan sus nuevos expedientes
independientes existentes por ruta y hash sin modificarlos, copiarlos a otro
objeto ni afirmar que autorizan el paquete completo.

La evidencia primaria de V1 mantiene su identidad de archivo y pasaje. Esta
captura comprueba esas huellas: **no se inventa una fecha nueva de lectura
científica**. La nueva evidencia distingue los ensayos autorales de los
dictámenes ajenos. Dos ejecuciones de la fixture con la UTC de captura dieron
idénticos hashes de propuesta y evidencia. La lectura final comprobó que los
inputs y la membresía del catálogo C no habían cambiado.

## Límites que siguen abiertos

Reinspección nominal de V2, adjudicación operativa de ambos mapeos, integración
real del historial y sucesión con UTC real, y revisión técnica independiente de
los consumidores de dependencias/retiradas. El validador de sucesiones se ha
entregado por separado y tampoco se autoaprueba. Nada de este delta cierra el
censo científico, controles globales, `make verify` o revisiones pendientes.

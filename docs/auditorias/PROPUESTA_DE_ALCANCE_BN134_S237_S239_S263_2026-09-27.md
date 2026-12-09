# Siguiente lote BN-134: inventario autoral acotado S237/S239/S263

Autor: `/root/inspeccion_relojes`. Rama: `codex/cierre-plan-pendiente`.
Captura inicial de consumidores: **2026-09-27T18:01:32Z**.
Verificación final de sus bytes: **2026-09-27T18:07:53Z**.

**Propuesta de alcance y proposiciones, no aprobación ni parche.** No se
reservan IDs, no se modifica el canon ni fuentes/, no se reejecutan búsquedas
ni se adjudica una fecha retrospectiva. Los consumidores se fijan antes de la
integración coordinada del lote anterior; cualquier implementación necesita
cotejo nuevo. El archivo JSON adjunto conserva las 35 filas completas, cinco
líneas de prosa, hashes de objetos/archivos y pasajes primarios leídos:

`INVENTARIO_AUTOR_SIGUIENTE_LOTE_BN134_S237_S239_S263_2026-09-27.json`,
SHA-256 `86ce3a9625ac2e661f7fd7bb1e222883d22a68a8d94f422597c0b53df41d9e01`.

El método del inventario es buscar referencias C explícitas y expandir rangos
C en C/apéndices/tablas/secciones, requisitos_disposiciones, mapeo y
integracion_material_g. Es exhaustivo respecto de esa selección mecánica,
**no demuestra exhaustividad de dependencias semánticas implícitas**. Los
expedientes y firmas históricos se conservan, no se actualizan por arrastre.

## 1. Lote mínimo útil: tamaño y comparando de Kinetoplastibacterium

El literal §9 pide comparar tamaños por caso; no impone una técnica homogénea
ni un cociente calculado. S237 ya ofrece un comparando nominal de vida libre.
C1030 contiene dos proposiciones separables: tamaño y pérdida de genes de
división. Una nueva versión no debe reutilizar el ID para una mitad: requiere
historial íntegro, retirada documental y sucesión según el protocolo autorizado.

Proposiciones candidatas separadas, **sin IDs asignados**:

| Etiqueta de trabajo | Proposición | Pasaje |
|---|---|---|
| K-TAM-GRUPO | Los cinco genomas secuenciados presentan longitudes entre **810 y 833 kbp**. | S237 Results and Discussion, Overall Genomic Content, P2: «being between 810 and 833 kbp in length». |
| K-CASO | S237 identifica **Ca. K. crithidii** como endosimbionte de **A. deanei**. | S237 Introduction P4, lista de pares terminada en «respectively»; Methods, Organisms and Growth Conditions P1 identifica cultivo **TCC036E**. |
| K-COMPARANDO | S237 selecciona **A. xylosoxidans** como representante de vida libre de Alcaligenaceae. | Introduction P4: «a free-living representative in the family». |
| K-TAM-COMPARANDO | S237 publica para **A. xylosoxidans 7.36 Mbp**. | Overall Genomic Content P3: «a 7.36 Mbp genome»; Table1 nota a incluye secuencias plasmídicas. |
| K-DIVISOMA | Maurya et al. describen como ausentes «almost all core divisome proteins besides FtsZ» en los Kinetoplastibacteria analizados. | S239 RESULTS, Kinetoplastibacteria lack most essential bacterial cell division genes, P5. |
| K-ANTIGUEDAD-ATRIBUIDA | S237 recoge como probable un evento ancestral en el **Cretácico tardío**. | Overall Genomic Content P1: «was probably the result of a single event that occurred in the late Cretaceous Period», atribuido a Du1994 y Teixeira2011. |

K-TAM-GRUPO y K-DIVISOMA descomponen el alcance de C1030; las otras
proposiciones añaden contexto nominal distinto. La última es una **posición
atribuida pendiente de profundizar**, no nueva fecha de S237 ni cierre de la
edad individual. No convertir el periodo a Ma.

Límites indispensables para la propuesta exacta posterior:

- **810–833 kbp corresponde a cinco genomas**, no es la longitud individual
  publicada de Ca. K. crithidii. Table1, fila Genome length, imprime CKcri
  **821,932** y Axylo **7,359,146**, pero la cabecera/fila XML no imprime unidad.
  Se conserva el dato tabular y se deja explícito ese límite; no se asigna
  `bp` como si estuviera escrito allí. Las unidades inequívocas anteriores
  proceden de la prosa. Una F individual exacta requiere adjudicar esta
  cuestión, no convertir cifras ni suprimir el tamaño nominal recuperable.
- **T. equigenitalis no es el comparando de vida libre**: S237 lo presenta
  como patógeno equino y pariente más próximo conocido. A. xylosoxidans se
  presenta como libre y también como posible patógeno oportunista.
- El ensamblaje de los simbiontes usa Roche454, Newbler2.3, separación por
  similitud y cierre mediante PCR larga, secuenciación capilar y revisión
  manual. Es longitud de secuencia ensamblada/cerrada, no medición física
  directa del ADN; no trasladar sin examen «observado» de la F antigua.
- S237 publica además «both ∼9 times larger than the respective endosymbiont
  numbers» para tamaño y recuento génico. Es comparación propia publicada,
  no cálculo nuestro; no es imprescindible añadirla para completar los
  tamaños y no se normaliza su redacción.
- La proposición colectiva de S239 **no dice que sólo quede FtsZ**: P4
  conserva FtsZ y Min; P5 conserva FtsK en cinco de seis especies y FtsA/
  FtsN-like en Ca. K. sorsogonicusi. Si se desglosan esos componentes,
  cada uno requiere fila propia. No inferir ausencia de EGT en general.

### Consumidores exactos y reparación necesaria

| Objeto vivo | Estado capturado / delta que necesitará revisión |
|---|---|
| C1030, data/afirmaciones/09.csv, fila lógica60 | Compuesta. Historial+retirada+sucesión; no corregirla conservando el ID científico. SHA `d24e99c99a55cd5af39541037d7ad93c1054985282d40dea522de92492b11b65`. |
| table43, fila CSV6, genoma | Actualmente «aprox.0,8Mb… comparación… NO LOCALIZADA». Sustituir por los componentes nominales publicados con sus límites y C inline una vez asignadas/revisadas. La fila integra el caso A.deanei, no cinco valores intercambiables. |
| mapeo_celdas_afirmaciones, fila lógica1652 | **La celda genómica mapea directamente a C1030.** Requiere adjudicación ajena nueva; no heredar la antigua nota de cobertura total. |
| C2700–C2704, data/afirmaciones/15.csv | Heredan C1030 por metadatos de fila. C2700=aportes; C2701=edad; C2702=transmisión; **C2703=EGT/importación**; C2704=estado obligado. Ninguna puede recibir automáticamente todas las nuevas C de tamaño. La reconstrucción debe cotejar cada celda y conservar los huecos. |
| table43 metadatos «C1028–C1035; BN111» | Expandir sólo con soportes pertinentes tras retirar C1030; no conservarla como premisa científica. Mantener BN111/historia. |
| F_magnitudes, fila lógica245 | Redondeo0,8Mb y modalidadobservado ligados a C1030; reemplazar por magnitudes con unidades publicadas y método real, sin convertirlas. |
| B_entidades, filas lógicas390–391 | «aproximadamente0,8Mb» y «Candidatus Kinetoplastibacterium» ancladas a C1030. Revisar anclas reales después de las altas/retirada; no fingir primera aparición. Nuevos nombres/métodos efectivamente usados necesitarán B. |
| C_eventos E57 | Intervalo «origen:no consta…». S237 sí recoge la posición Cretácico tardío; no implica datación propia ni calificación de consenso. Nueva referencia exige átomo atribuido y revisión. |
| A_fuentes S237 | Nota «USO EN UNA SOLA C C1030» deja de describir el nuevo lote. Recalcular documentalmente sin convertir recuentos en valoración de calidad. |
| Prosa09, líneas133 y229 | Descomponer oración científica; actualizar referencias del caso y preservar estado de retirada sin heredar ciencia a la glosa. |
| R0191/R0193/R0200 | Enlaces explícitos a C1030. Actualizar adjudicación exacta de sucesoras; **no cerrar** controles o BN134 por este lote. |

El mapeo de **C2703** (fila lógica1653) corresponde a EGT/importación, no a
genoma. Su frase «proteínas nucleares regresan» sigue necesitando reparación
nominal separada: S239 Discussion, ETP9 might be part of a more complex
endosymbiont division machinery, P1 dice **«We assume»** para la función de
ETP9 en la **cara externa de la membrana externa**. No demuestra importación
al interior. El análisis no elimina ni revisa aquí las posiciones de OCD/S238.
La antigüedad sin cifra y las BN469/470 tampoco se resuelven por tamaños.

## 2. S263: siguiente sublote parcial, no comparativa completa aprobada

Datos positivos leídos en PDF física1/impresa81:

- Cromosoma de BuchneraAPS **640,681 base pairs (bp)**.
- **Dos plásmidos** circulares, pLeu y pTrp.
- pLeu **7,786bp**; no se calcula un tamaño total sumando compartimentos.
- El procedimiento declarado es whole-genome random sequencing.
- «only a seventh of that of E.coli» es antecedente atribuido a **ref5**,
  Charles&Ishikawa1999; esta captura no leyó ese original ni determina
  cepa/comparando libre nominal.
- **200–250Myr** para el establecimiento es atribución a **ref7**,
  Moran1993; no es datación nueva de Shigenobu2000. **C1099/S264 se refiere
  a divergencia de cepas80–150Ma**, otro objeto. No se sustituye ni se
  declara falsa con esta lectura de S263.

C1096 mezcla cromosoma y recuento de plásmidos: requiere sucesión a dos
proposiciones, no basta borrar una mitad. C2754/BN511 (table43CSV19/genoma)
podrá recibir los componentes positivos **con límite de comparación todavía
no plenamente adjudicada** y disposición independiente; el cero literal
histórico de BN511 se conserva. No se promueve a positivo del viejo texto.

Consumidores inventariados: C1096 y C1099; C2753–C2755 por metadatos; B494,
495,499,500; E73; D115; F261–262; table42CSV8; table43CSV19; mapas1754
(edad) y1756(genoma); R0191/R0200; prosa09líneas255,329,335; A263 yA264
por sus notas. C2753=aportes/BN510 yC2755=EGT/BN512 siguen sin soporte
suficiente por este lote. E73 añade «al menos» a80–150Ma: no está justificado
por el pasaje S263 leído; requiere cotejar S264 antes de cambiar el alcance.
No se ha leído aquí el original S264 ni las referencias5/7 de S263.

## 3. Rectificaciones expresas y límites del dictamen

El diagnóstico independiente de01:32:36UTC queda intacto. Esta adenda
**rectifica su precisión documental excesiva** al etiquetar como `bp` las
celdas exactas de Table1S237 sin declarar que la cabecera/fila XML no imprime
la unidad. No afirma que los valores sean falsos. También deja constancia del
pasaje temporal S237 que impide elevar una lectura parcial a «no existe edad
en la fuente».

No se aprueban de modo independiente estas proposiciones autorales. No
concluye la inspección de las 19 asociaciones, no cierra BN134/MREQ0032/
R0200 y no resuelve el conjunto de controles. Las nuevas fuentes Lind2018 y
otras candidatas siguen en /tmp y fuera de este lote mínimo; no se requiere
alta S para los datos S237/S239/S263 que aquí se proponen.


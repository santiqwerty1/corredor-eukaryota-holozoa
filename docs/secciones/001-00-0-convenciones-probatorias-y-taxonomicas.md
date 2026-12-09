# 0. Convenciones probatorias y taxonómicas: el corredor es un alcance de muestreo, no es una dirección u orientación hacia Holozoa; cada nodo tuvo ramas hermanas y algunas persisten hoy

## 0.0. Autoridades y recursos operativos

La clasificación eucariota de esta parte adopta como autoridad taxonómica operativa la revisión de Adl et al. 2019. [C-001; S01 clasificación]

Los nombres cronoestratigráficos se contrastan con la Tabla Cronoestratigráfica Internacional, versión 2026/06 localizada para este corte. [C-002; S02 descripción de metadatos; encabezado de versión]

EukProt aporta el conjunto publicado de 993 especies eucariotas usado como referencia genómica. [C-003; S03 resumen; Data set description] PR2 se trata como base curada de secuencias SSU rRNA con taxonomía asociada. [C-004; S04 resumen] UniEuk se trata como marco comunitario para armonizar nombres, conceptos taxonómicos y datos, no como código nomenclatural vinculante. [C-005; S05 tesis general]

### 0.0.1. Contrato de trazabilidad y ausencia

No se inventan nombres, fechas, taxones, relaciones ni cifras. Una cifra se transcribe únicamente cuando una fuente recuperada en esta sesión la publica con su unidad, denominador y localizador; no se estima, interpola, redondea ni sustituye por un «orden de magnitud razonable». Si la magnitud pedida no tiene un valor publicado localizado, la respuesta literal es **«no hay valor publicado»**, seguida del alcance de la búsqueda y de la razón por la cual las fuentes recuperadas no proporcionan esa magnitud. Un hueco declarado y reproducible es un resultado utilizable; una cifra plausible sin fuente no lo es.

Solo se citan trabajos recuperados en la sesión y enlazados en el Apéndice A. No se cita de memoria ni se reconstruye un DOI: cuando el DOI no pudo resolverse contra el recurso recuperado, se consigna **«DOI no verificado»** y se conserva la URL efectivamente recuperada. Un trabajo relevante conocido pero no recuperado no entra en la bibliografía; se registra, si corresponde, como **«trabajo conocido no recuperado»** dentro de un hueco reproducible. Entre una referencia que no resuelve y un hueco declarado se conserva el hueco.

Estas reglas son contractuales, no prueba retroactiva de que cada recuperación se haya ejecutado: la evidencia de recuperación debe seguir resolviendo a una fuente, un pasaje y un localizador concretos.

En los apéndices, `n/a` significa exclusivamente **no aplicable**. Cuando el campo sí aplica pero la fuente recuperada no aporta el dato, se escribe literalmente **«no consta en la fuente recuperada»**; expresiones como «duración no localizada», «origen no localizado» o «sin unidad publicada» no sustituyen esa fórmula. La distinción impide convertir una ausencia de evidencia en un valor o en una inferencia.

### 0.0.2. Glosas bilingües que conservan el término original

En su primera glosa se conservan juntos el término español y el inglés: atracción de ramas largas (*long-branch attraction*), reloj molecular relajado bayesiano (*Bayesian relaxed molecular clock*) y transferencia génica endosimbiótica (*endosymbiotic gene transfer*, EGT). Las menciones posteriores pueden usar la forma ya definida sin volver a traducirla.

### 0.0.3. Predicado personalizado para trazabilidad atómica de celdas

`tiene_valor_literal_de_campo*` relaciona un estudio, matriz, taxón o sistema identificado en el sujeto con el nombre y el contenido literales de una sola celda tabular consignados en el objeto. [C-1996] No afirma que el contenido sea verdadero fuera del alcance de esa celda ni transforma «no consta» en ausencia biológica. [C-1996] Ejemplo: C-1996 vincula el sistema resumido de Martijn et al. 2018 con el campo «ecología o hábitat por taxón: no consta por cada clado en la evidencia resumida [BN-114]». [C-1996]

`dura*` relaciona un episodio o crono identificado en el sujeto con la duración publicada, y no calculada por el corpus, consignada en el objeto. [C-2570–C-2571] Ejemplo: C-2570 vincula el crono glacial Sturtiano con el intervalo publicado de 57,0–59,0 millones de años. [C-2570]

`tiene_densidad_estimada*` relaciona un organismo o conjunto delimitado en el sujeto con una densidad inferida publicada, conservando en el objeto su unidad y el ámbito del modelo. [C-2822] Ejemplo: C-2822 vincula Sphaeroforma arctica con la densidad de intrones por kbp de secuencia codificante estimada mediante Malin en el análisis de S434; no la presenta como un recuento directo de todo el genoma. [C-2822; S434 Materials and methods, Comparative analysis of intron content]

`tiene_recuento_inferido*` relaciona un conjunto delimitado en el sujeto con el número publicado de elementos que un procedimiento de inferencia asigna a ese conjunto, conservando la unidad y el muestreo en el objeto o sus calificadores. [C-1163; C-2824] Ejemplo: C-1163 vincula los genes nucleares clasificados como de origen mitocondrial por Wang y Wu con el recuento inferido de su muestra; C-2824 cuenta familias, no episodios de transferencia. [C-1163; C-2824; S560 Results and Discussion, Identifying mitochondria-derived nuclear genes]

`tiene_proporcion_publicada*` relaciona un conjunto delimitado en el sujeto con la proporción publicada de una propiedad, conservando la unidad y el denominador en el objeto o sus calificadores. [C-2825; C-2828; C-2830; C-2832] No equipara publicación con validación independiente ni confunde clados, grupos de ortólogos y genes. [C-2825; C-2828; C-2832] Ejemplo: C-2828 relaciona los grupos candidatos a HGT de Rossoni y colaboradores con su proporción entre los grupos analizados; C-2830 expresa colocalización entre candidatos, no frecuencia de transferencias. [C-2828; C-2830]

`tiene_limite_de_resolucion*` relaciona un análisis delimitado con una limitación de resolución declarada explícitamente por sus autores. [C-2835] Ejemplo: C-2835 vincula el análisis de Blochmannia de Degnan y colaboradores con la imposibilidad de situar temporalmente pérdidas particulares; no infiere ausencia de datos desde una búsqueda negativa. [C-2835]

`tiene_parametro_dtl*` relaciona un conjunto de ramas filogenéticas con el parámetro publicado de duplicación, transferencia o pérdida estimado para ellas, conservando el estadístico y su dispersión. [C-2836–C-2837] Ejemplo: C-2836 registra la mediana y desviación estándar del parámetro de pérdida en ramas de establecimiento de endosimbiosis; no significa genes por año. [C-1120; C-2836]

`difiere_documentalmente_de*` enlaza dos afirmaciones que transcriben valores distintos de pasajes documentales identificados para la comparación indicada. No declara falsa ninguna transcripción ni atribuye a los autores una refutación que no hayan publicado. [C-2894; C-2895; C-2896] Ejemplo: C-2896 enlaza el AU de P10 registrado en C-031 con el AU distinto de la tabla suplementaria 11 registrado en C-2893, sin escoger un valor único. [C-2896; S10 Results and Discussion → Analysis of core genes consistently supports two primary domains, not three, párrafo 5 (JATS P10); S10 Supplementary information → Supplementary Table 11, PDF p. 12]

`tiene_longitud_ensamblada*` Relaciona un ensamblaje identificado con su longitud publicada. La longitud procede de reconstrucción desde lecturas; no equivale a medición citométrica del contenido completo de ADN. [C-2839] Ejemplo: C-2839.

`localizado_en*` Registra un gen, dominio o familia identificado por un análisis delimitado; no atribuye una función experimental al objeto. [C-2845] Ejemplo: C-2845.

`no_localizado_en*` Registra la falta de identificación de un objeto en un análisis y muestreo explícitos; no afirma una ausencia biológica universal. [C-2853] Ejemplo: C-2853.

`tiene_distribucion_proteica*` Relaciona dominios identificados con su distribución publicada entre proteínas; no convierte presencia de dominios en una vía funcional. [C-2849] Ejemplo: C-2849.

`tiene_valor_estimado*` Relaciona una magnitud con su estimación publicada conservando unidad y aproximación. [C-1037] Ejemplo: C-1037.

`no_equivale_documentalmente_a*` Distingue el contenido explícito de una descripción documental de otra identificación que esa descripción no enuncia; no establece una ausencia biológica ni refuta una afirmación diferente. [C-2852] Ejemplo: C-2852.

### 0.0.4. Sucesiones documentadas de filas

La afirmación compuesta C-029 queda superada como registro científico y se sustituye por C-2905, C-2884. [C-029; glosa documental de sucesión]

La afirmación compuesta C-030 queda superada como registro científico y se sustituye por C-2906, C-2885. [C-030; glosa documental de sucesión]

La afirmación compuesta C-034 queda superada como registro científico y se sustituye por C-2907, C-2886, C-2887, C-2889. [C-034; glosa documental de sucesión]

La síntesis multiclado que ocupaba esta fila fue retirada por no ser atómica; sus cuatro proposiciones permanecen en C-487, C-537, C-570 y C-580. [C-681; glosa documental de sucesión]

La formulación compuesta original de C-1581 queda retirada del registro científico activo y sustituida por C-2843, C-2844, C-2903 y C-2904. [C-1581; glosa documental de sucesión]

La formulación compuesta original de C-1664 queda retirada y descompuesta en C-2910, C-2879, C-2880, C-2881 y C-2882. [C-1664; glosa documental de sucesión]

La clave C-2468 queda retirada como contenedor científico y se conserva como registro documental; sus proposiciones se registran separadamente en C-2843; C-2844; C-2845; C-2846; C-2847; C-2848; C-2849. [C-2468; glosa documental de sucesión]

La clave C-2469 queda retirada como contenedor científico y se conserva como registro documental; sus proposiciones se registran separadamente en C-2853; C-2854; C-2855; C-2856; C-2857; C-2858; C-2859. [C-2469; glosa documental de sucesión]

La clave C-2474 queda retirada como contenedor científico y se conserva como registro documental; sus proposiciones se registran separadamente en C-2860; C-2861; C-2865; C-2866; C-2867; C-2868; C-2875; C-2876; C-2877. [C-2474; glosa documental de sucesión]

La clave C-2475 queda retirada como contenedor científico y se conserva como registro documental; sus proposiciones se registran separadamente en C-2862; C-2863; C-2864; C-2869; C-2870; C-2871; C-2872; C-2873; C-2874; C-2878. [C-2475; glosa documental de sucesión]

La clave C-2598 se conserva como registro de retirada del contenedor histórico de celda; su contenido científico se descompone en C-2894; C-2895. [C-2598; glosa documental de sucesión]

La clave C-2601 se conserva como registro de retirada del contenedor histórico de celda; su contenido científico se descompone en C-031; C-2893; C-2896. [C-2601; glosa documental de sucesión]

La clave C-2612 se conserva como registro de retirada del contenedor histórico de celda; su contenido científico se descompone en C-2908; C-2909. [C-2612; glosa documental de sucesión]

La clave C-2708 queda retirada como contenedor científico y se conserva como registro documental; sus proposiciones se registran separadamente en C-1037; C-2839. [C-2708; glosa documental de sucesión]

La clave C-2709 queda retirada como contenedor científico y se conserva como registro documental; sus proposiciones se registran separadamente en C-2840; C-2841; C-2842. [C-2709; glosa documental de sucesión]

## 0.1. Clases de evidencia

Un genoma ensamblado a partir de metagenomas (*metagenome-assembled genome*, MAG) se genera ensamblando lecturas metagenómicas en contigs y agrupándolos en bins poblacionales. [C-006; S559 §Metagenome-assembled genomes] Ese procedimiento reconstruye secuencias desde una comunidad y no constituye por sí mismo una observación de la célula, su morfología ni su fisiología en cultivo. [C-006; S559 §Metagenome-assembled genomes]

La distinción experimental no se infiere del nombre: en *Dictyostelium discoideum*, las cepas silvestres no axénicas del estudio crecieron sobre bacterias y las axénicas pudieron crecer en medio líquido sin bacterias. [C-007; S447 Introduction, párrafos 2–3] En este documento, un cocultivo (*co-culture*) mantiene dos o más organismos juntos y un cultivo de enriquecimiento (*enrichment culture*) aumenta la proporción de un organismo sin garantizar que sea el único. [C-008–C-009; glosa documental]

En esta parte, la evidencia genómica reconstruida desde una comunidad se mantiene separada de la evidencia procedente de cultivos axénicos, cocultivos y cultivos de enriquecimiento. [C-006–C-009; glosa documental]

## 0.2. Grupo corona, grupo tronco y grupo total

*Grupo corona* (*crown group*) designa aquí el clado originado en el ancestro común más reciente de dos o más especies u organismos vivientes. [C-010; S381 art. 2.2, p. 7]

*Grupo tronco* (*stem group*) es la diferencia entre el grupo total y su grupo corona: reúne los linajes extinguidos más próximos a esa corona que a cualquier especie viviente externa. [C-011; síntesis de C-010 y C-012]

*Grupo total* (*total group*) contiene la corona y todos los organismos que comparten con ella un ancestro común más reciente que con cualquier especie u organismo viviente externo. [C-012; S381 art. 2.2, p. 7]

Estas definiciones son relacionales. Un fósil no entra en un tallo por ser antiguo, y un linaje viviente no puede convertirse en troncal respecto de otro linaje viviente por conservar una combinación particular de rasgos. [C-010–C-012; glosa documental]

La guía de aplicación del PhyloCode exige una definición filogenética y el cumplimiento de requisitos de publicación y registro; esa obligación nomenclatural no convierte por sí sola una hipótesis filogenética en evidencia. [C-1707; S382 pp. 31–38, checklist y apartados «The phylogenetic definition» y «Registering a name in RegNum»]

## 0.3. Registro de afirmaciones de la sección 0

---

<!-- TABLE:claims-00 -->

---


---

# 2. El punto de partida: dos dominios o tres

## 2.1. Tres dominios, eocitos y dos dominios

### 2.1.1. Tres topologías que no deben fundirse

**Árbol de tres dominios** [C-017–C-018; S06 fig. 1]

```text
raíz del árbol celular [C-018]
├─ Bacteria [C-018]
└─┬─ Archaea [C-018]
  └─ Eukaryota [C-018]
```

En su formulación de 1990, Bacteria, Archaea y Eucarya fueron tratados como tres dominios primarios. [C-017; S06 título; fig. 1] El esquema representa a Eukaryota como grupo hermano de Archaea; esa topología histórica no debe confundirse con el árbol de dos dominios. [C-018; S06 fig. 1]

**Hipótesis del eocito** [C-019–C-021; S07 resumen; fig. 4]

```text
raíz del árbol celular no especificada
├─ Bacteria [C-021]
└─ Archaea sensu inclusivo [C-021]
   ├─ otros linajes arqueanos [C-021]
   └─┬─ eocitos [C-019]
     └─ Eukaryota [C-019]
```

Lake et al. distinguieron cuatro patrones ultraestructurales ribosómicos y recuperaron una relación estrecha entre los eocitos termoacidófilos examinados y los eucariotas. [C-019–C-020; S07 resumen; figs. 1–4] La consecuencia cladística es que el uso de Archaea que excluye Eukaryota pasa a ser parafilético. [C-021; S08 fig. 1; S14 tesis general]

**Árbol de dos dominios con Asgardarchaeota** [C-043–C-044; S10 figs. 1–3; S25 fig. 1; S26 fig. 3]

```text
raíz del árbol celular no especificada
├─ Bacteria [C-021]
└─ Archaea sensu inclusivo [C-043]
   └─ Asgardarchaeota [F] ⚠ [C-043–C-044]
      └─ Eukaryota [C-043–C-044]
```

Las filogenómicas recientes recuperadas sitúan Eukaryota dentro de Archaea y, más concretamente, dentro de Asgardarchaeota. [C-043; S09 tesis general; S10 figs. 1–3; S25 fig. 1; S26 fig. 3] El punto exacto de inserción dentro de Asgardarchaeota sigue sin resolverse. [C-044; S10 fig. 3; S25 fig. 1; S26 fig. 3]

### 2.1.2. Por qué el modelo cambia el árbol

Cox et al. analizaron 53 genes y separaron dos problemas: heterogeneidad composicional entre linajes (*compositional heterogeneity*) y heterogeneidad entre sitios (*site heterogeneity*). [C-022; S08 resumen; Methods] Su matriz combinada de rRNA incluyó 40 taxones y 1.048 caracteres. [C-023; S08 Methods: Ribosomal RNA analyses]

Con GTR homogéneo, esa matriz produjo tres dominios; con NDCH y dos vectores de composición, produjo la topología del eocito. [C-024–C-025; S08 Results; fig. 1] En proteínas se aplicaron modelos CAT y CAT-GTR. [C-026; S08 Methods: Protein analyses] La comparación demuestra que el modelo puede cambiar la topología sin cambiar el problema biológico estudiado. [C-027; S08 Results; Discussion]

Williams et al. hicieron una comparación cuantitativa adicional. La tabla resume resultados sin convertir probabilidad posterior (*posterior probability*, PP), prueba AU y log-verosimilitud a una escala común. Los modelos sitio-homogéneos (*site-homogeneous*) y sitio-heterogéneos (*site-heterogeneous*) se mantienen diferenciados.

Williams et al. seleccionaron mediante OMA (Orthologous MAtrix) y filtrado manual una matriz concatenada de 21 genes marcadores con bacterias, arqueas y eucariotas. [C-2907; S10 Results and Discussion → Expanded gene and taxon sampling supports a clade of eukaryotes and Asgard archaea, párrafo 2 (JATS P18); S10 Methods → Sequences and alignment (JATS P30)] Con recodificación SR4 bajo CAT+GTR+G4, la agrupación de eucariotas y Heimdallarchaeota en esa matriz de 125 taxones obtuvo PP = 0.79. [C-2890; S10 Results and Discussion → Expanded gene and taxon sampling supports a clade of eukaryotes and Asgard archaea, párrafo 2 (JATS P18); S10 figura 3a y leyenda (JATS F3); S10 Supplementary information → Supplementary Table 11, PDF p. 13]

La matriz arqueano-eucariota comprende 43 genes y 92 taxones. [C-2886; C-2889; S10 Results and Discussion → Expanded gene and taxon sampling supports a clade of eukaryotes and Asgard archaea, párrafo 2 (JATS P18); S10 Supplementary information → Supplementary Table 11, PDF p. 13] Bajo CAT+GTR+G4 con SR4, el clado de eucariotas y Heimdallarchaeota obtuvo PP = 1. [C-035; S10 Results and Discussion → Expanded gene and taxon sampling supports a clade of eukaryotes and Asgard archaea, párrafo 3 (JATS P19); S10 figura 3b y leyenda (JATS F3); S10 Supplementary information → Supplementary Table 11, PDF p. 13] Dentro de él, la agrupación de eucariotas con el MAG Heimdallarchaeota archaeon LC_3 obtuvo PP = 0.95. [C-036; S10 Results and Discussion → Expanded gene and taxon sampling supports a clade of eukaryotes and Asgard archaea, párrafo 3 (JATS P19); S10 figura 3b y leyenda (JATS F3)] El árbol de 43 genes es formalmente no enraizado por no incluir un grupo externo bacteriano. [C-2897; S10 figura 3b, leyenda (JATS F3), apartado Expanded gene and taxon sampling]

El apartado de resultados declara un muestreo ampliado de 125 especies. [C-2887; S10 Results and Discussion → Expanded gene and taxon sampling supports a clade of eukaryotes and Asgard archaea, párrafo 1 (JATS P17)] El apartado Methods describe un conjunto de 92 genomas eucariotas, arqueanos y bacterianos para OMA; se conserva esa descripción con su procedencia, sin identificarla por deducción con otra matriz. [C-2898; S10 Methods → Sequences and alignment (JATS P30)]

En la comparación bajo LG+G4+F, el texto principal informa AU = 0.771 para dos dominios y 0.229 para tres dominios. [C-2906; C-2885; S10 Results and Discussion → Analysis of core genes consistently supports two primary domains, not three, párrafo 3 (JATS P8)] El pie de la tabla suplementaria 2 informa, respectivamente, 0.767 y 0.233. [C-2891; C-2892; S10 Supplementary information → Supplementary Table 2, PDF p. 3] Estas diferencias se conservan como discrepancias internas sin adjudicar un valor único. [C-2894; C-2895; S10 Results and Discussion → Analysis of core genes consistently supports two primary domains, not three, párrafo 3 (JATS P8); S10 Supplementary information → Supplementary Table 2, PDF p. 3]

Para el rechazo de tres dominios bajo LG+C60+G4+F, el texto principal informa AU = 0.036 y la tabla suplementaria 11 informa AU = 0.0036. [C-031; C-2893; S10 Results and Discussion → Analysis of core genes consistently supports two primary domains, not three, párrafo 5 (JATS P10); S10 Supplementary information → Supplementary Table 11, PDF p. 12] La discrepancia es numérica; se conservan ambos pasajes sin declarar que uno sea una errata. [C-2896; S10 Results and Discussion → Analysis of core genes consistently supports two primary domains, not three, párrafo 5 (JATS P10); S10 Supplementary information → Supplementary Table 11, PDF p. 12]

<!-- TABLE:table-01-2-1-2-por-que-el-modelo-cambia-el-arbol -->

[C-028; C-031; C-032; C-033; C-035; C-036; C-2905; C-2906; C-2907; C-2884; C-2885; C-2886; C-2887; C-2888; C-2889; C-2890; C-2891; C-2892; C-2893; C-2894; C-2895; C-2896; C-2897; C-2898; C-2899; C-2900; C-2901; C-2902; C-2908; C-2909; S10 Results and Discussion → Analysis of core genes consistently supports two primary domains, not three, párrafos 3–6 (JATS P8–P11); S10 Results and Discussion → Expanded gene and taxon sampling supports a clade of eukaryotes and Asgard archaea, párrafos 1–3 (JATS P17–P19); S10 Supplementary information → Supplementary Tables 2 y 11; S10 Methods → Phylogenetics (JATS P31)]

### 2.1.3. Una oposición publicada al resultado asgard

Da Cunha et al. separaron 36 proteínas universales en 11 «Woese proteins» y 25 «eocyte proteins», con 3.499 y 4.869 posiciones respectivamente. [C-037–C-038; S11 Results; figs. 1–2] Después de retirar secuencias rápidas, el conjunto de 11 proteínas recuperó monofilia arqueana con bootstrap de 100 %. [C-039; S11 fig. 1]

Los árboles individuales, sin embargo, no distribuyeron el apoyo de manera uniforme: la relación Eukaryota–Lokiarchaeota quedó por debajo de 70 % en la mayoría, con SecY en 84 % y EF2 en 100 %. [C-040; S11 Results; Supplementary figs.] La retirada de una secuencia EF2 alteró esa relación. [C-041; S11 Results; fig. 3]

Spang et al. publicaron una respuesta que cuestionó la selección de proteínas, el tratamiento de los datos y la interpretación, y volvió a recuperar a Asgard como los parientes procariotas más próximos de Eukaryota. [C-042; S12 tesis general; figs. 1–3] El episodio muestra una discrepancia en datos seleccionados y modelado, no dos observaciones celulares incompatibles.

### 2.1.4. Consecuencia nomenclatural

Bajo el árbol de dos dominios, «Archaea» usado para designar solo arqueas sin eucariotas es parafilético. [C-045; S14 tesis general] Fournier y Poole propusieron asumir esa consecuencia en una clasificación cladística. [C-046; S14 tesis general]

La literatura filogenómica, sin embargo, conserva habitualmente los nombres Archaea y Eukaryota mientras representa a Eukaryota dentro de Archaea. [C-047; S10; S25; S26] Esta práctica es convencional: no convierte dos topologías incompatibles en una sola ni resuelve por sí misma qué rango o código debe recibir cada nombre.

### 2.1.5. La posición neomurana

Cavalier-Smith y Chao defendieron en 2020 una variante neomurana que deriva Neomura, es decir, arqueas y eucariotas en su terminología, de bacterias planctobacterianas. [C-048; S13 título; resumen] Se trata como posición minoritaria porque no fue recuperada por las filogenómicas de dos dominios examinadas.

Devos publicó en 2021 una defensa conceptual independiente y Bernabeu et al. recuperaron en 2026 una contribución planctomicetotal temprana. [C-049; C-050] La primera no es un experimento discriminante y la segunda no identifica hospedador ni relación endosimbiótica: el hueco residual es una prueba primaria que seleccione la hipótesis neomurana planctobacteriana completa frente a los modelos Asgard de dos dominios. [C-049–C-050; C-051; S530 resumen y modelo final; S59 fig. 3; BN-001]

## 2.2. Bacteria, Archaea y la divisoria lipídica

### 2.2.1. Química de membrana

<!-- TABLE:table-02-2-2-1-quimica-de-membrana -->

[C-052–C-054; S15 introducción; fig. 1]

La discordancia entre un hospedador de afinidad arqueana y una membrana eucariota predominantemente bacteriana es la divisoria lipídica (*lipid divide*). [C-055; S15 introducción; Discussion] No es una prohibición química simple: bacterias FCB poseen potencial para sintetizar lípidos éter arqueanos, de modo que las rutas no se distribuyen absolutamente por dominio. [C-056–C-057; S15 Results; Discussion]

### 2.2.2. Membranas heteroquirales experimentales

Caforio et al. diseñaron *Escherichia coli* con hasta aproximadamente 30 % de lípidos de tipo arqueano. [C-058; S16 Results; figs. 2–4] Las células fueron viables durante el experimento. [C-059; S16 Results; figs. 3–5] Esto cuestiona una incompatibilidad absoluta, pero no identifica qué ocurrió en el tallo eucariota. [C-060; S16 Discussion]

Justice et al. obtuvieron una membrana mínima heteroquiral capaz de sostener crecimiento. [C-061; S17 Results; fig. 5] En ese sistema, la heteroquiralidad redujo aptitud, ralentizó crecimiento y elevó permeabilidad y fragilidad hipoosmótica. [C-062; S17 Results; fig. 5] Por tanto, «viable» y «funcionalmente equivalente» no son sinónimos. [C-063; S16 Discussion; S17 Discussion]

### 2.2.3. Soluciones propuestas y estado del problema

<!-- TABLE:table-03-2-2-3-soluciones-propuestas-y-estado-del-problema -->

[C-064–C-066; S15, S16, S17]

Mascotti et al. añadieron una ruta cuantitativa candidata: en dinámica molecular, intermediarios arqueanos con un borde transitorio se fusionan con vesículas bacterianas y producen una bicapa mixta estable. [C-065; S539 Abstract; resultados] No existe, sin embargo, una reconstrucción consensuada del orden molecular de la transición. [C-067; S15, S16, S17; S539] Los experimentos y simulaciones acotan lo químicamente posible y algunos costes, pero no seleccionan una historia histórica única.

## 2.3. Naturaleza quimérica del genoma eucariota

Rivera et al. distinguieron una tendencia: genes informacionales con afinidad principalmente arqueana y genes operacionales con afinidad principalmente bacteriana. [C-068; S18 resumen; figs. 1–3] La separación no es universal ni exhaustiva. [C-069; S18 Discussion; S20 Results]

Brueckner y Martin compararon 150 genomas eucariotas con 19.050.992 proteínas de 5.443 bacterias y 212 arqueas. [C-070; S20 Methods; Results] Dentro del subconjunto con afinidad procariótica identificable, atribuyeron 44 % a Archaea y 56 % a Bacteria; al excluir linajes plastidiales, la fracción bacteriana fue 53 %. [C-071–C-072; S20 Results; fig. 2]

Cotton y McInerney encontraron que los genes de afinidad arqueana examinados tendían a ser más esenciales, expresados y conectados que los de afinidad bacteriana. [C-073; S19 Results; figs. 1–3] Un recuento de genes y una medida de importancia funcional responden preguntas distintas. [C-074; S19 Discussion; S20 Discussion]

Un análisis mucho más reciente usó aproximadamente 75 millones de proteínas procarióticas de 47.545 genomas, incluidos 63 asgard, y aproximadamente 30 millones de secuencias de 993 especies eucariotas. [C-075; S21 Methods; Extended Data] Tobiasson et al. atribuyeron a Asgard una contribución dominante a numerosos sistemas funcionales conservados y concentraron la contribución alfa-proteobacteriana reconstruida en energía y ensamblaje Fe–S. [C-076–C-077; S21 Results; figs. 1–4]

Las cifras no son promediables: cambian el universo de genes, el criterio de origen, la unidad funcional y el denominador. [C-078; S19, S20, S21] La frase defendible no es un porcentaje único de «genoma arqueano» o «genoma bacteriano», sino una lista condicionada por método.

## 2.4. Asgardarchaeota como conjunto de actores

### 2.4.1. De Lokiarchaeota a una diversidad mucho mayor

Lokiarchaeota fue descrito desde MAG de sedimentos marinos. [C-079; S22 Methods; fig. 1] Sus ESP iniciales fueron inferidas por secuencia. [C-080; S22 Results; figs. 2–4]

En 2017, Asgard agrupaba Loki-, Thor-, Odin- y Heimdallarchaeota. [C-081; S23 fig. 1] El registro SeqCode consultado contiene 17 clases hijas y registra nombres alternativos o solapados como Wukongarchaeia y Sifarchaeia. [C-082–C-085; S50 lista de children; related names] Esa lista es nomenclatural, no una topología cerrada. [C-085; S50 notas]

Zhang et al. añadieron 223 MAG y propusieron 16 linajes nuevos a partir de 40 muestras y 11.878 MAG reconstruidos. [C-086–C-087; S26 resumen; Methods] Su colección principal reunió 411 genomas asgard y 14 eucariotas; solo dos genomas asgard procedían de linajes cultivados. [C-088–C-089; S26 Methods; fig. 3] La completitud media fue 85.3 % y la contaminación media 3.6 %. [C-090; S26 Results; Supplementary table] El predominio de MAG sigue siendo una propiedad central del terreno probatorio. [C-091; S26 Methods]

### 2.4.2. Divisiones nombradas y clase de evidencia localizada

En S37, la identificación de células afiliadas a Hodarchaeales usó hibridación fluorescente *in situ* amplificada por deposición catalizada del reportero (*catalysed reporter deposition–fluorescence in situ hybridization*, CARD-FISH) y microscopía; no procedió de cultivo. [C-107; S37 Methods]

El término sintrofía (*syntrophy*) se usa aquí para la dependencia documentada de *Promethearchaeum syntrophicum* respecto de socios que consumen H₂ o formiato. [C-092; C-098; S34 Results; S35 fisiología]

<!-- TABLE:table-04-2-4-2-divisiones-nombradas-y-clase-de-evidencia-localizada -->

La evidencia ya permite perfiles individualizados —todavía inferenciales— para ocho de los nueve nombres antes agrupados como vacíos: S24, S27 y S536–S538 aportan procedencia, rutas genómicas, expresión o proxies térmicos para Asgard-, Atabey-, Baldr-, Borr-, Frey-, Jordi/Jord-, Kari- y Ranarchaeia. [C-162; C-163; C-164; C-165; C-166; C-167; C-168; C-169; C-171] Shennonarchaeia conserva bajo el nombre exacto sólo un registro nominal accesible, y Frey/Jordarchaeia debe reconciliarse antes de contar fichas independientes. [C-162–C-170; C-171; S24; S27; S50; S536–S538; BN-004]

### 2.4.3. Ecologías y metabolismos documentados

Thorarchaeota fue reconstruido desde sedimentos con rutas de acetogénesis y reducción de azufre. [C-111; S28 resumen; figs. 2–4] Helarchaeota fue propuesto como participante en oxidación anaerobia de hidrocarburos. [C-112; S29 resumen; figs. 2–4]

Heimdallarchaeia de un nicho lacustre iluminado y microóxico presentó potencial de mixotrofia (*mixotrophy*) y rodopsinas. [C-113; S30 resumen; figs. 1–5] Gerdarchaeota y otros Asgard mostraron genes y transcritos asociados con degradación de materia orgánica. [C-114; S31 resumen; figs. 2–5]

Dos MAG de Sifarchaeota codificaron rutas de degradación de polisacáridos y metilotrofia anaerobia. [C-115; S32 resumen; figs. 2–4] Hermodarchaeota fue descrito con potencial de degradación de alcanos y aromáticos; «potencial» conserva la modalidad epistémica del trabajo. [C-116; S33 título; Results]

Appler et al. analizaron 404 MAG, incluidos 136 Heimdallarchaeia nuevos, e identificaron genes para complejo IV, hemo, detoxificación de especies reactivas e hidrogenasas. [C-117–C-118; S27 resumen; Results] En conjunto, Asgard ocupa ambientes anóxicos, microóxicos, iluminados y costeros con oxígeno variable. [C-119; S27, S28, S29, S30, S31, S32, S33] No existe una ecología única que pueda asignarse al clado completo.

## 2.5. Cultivos y observaciones celulares directas

### 2.5.1. *Promethearchaeum syntrophicum*

La publicación inicial usó *Candidatus Prometheoarchaeum syntrophicum*; la descripción taxonómica de 2024 adoptó *Promethearchaeum syntrophicum*. [C-172; S34 título; S35 título] No es una mera variante tipográfica.

El organismo se mantiene en cocultivo puro con un socio consumidor de H₂ o formiato y no en cultivo axénico independiente. [C-092; S35 descripción] Sus células midieron 300–750 nm. [C-093; S35 descripción morfológica] Creció entre 4 °C y 30 °C, con óptimo de 20 °C. [C-094; S35 fisiología]

Un crecimiento completo necesitó aproximadamente tres meses y alcanzó alrededor de 6.7 × 10^6 copias de 16S rRNA ml−1 bajo las condiciones descritas. [C-095–C-096; S35 resumen; Results §Physiology; fig. S2b] El cromosoma publicado mide 4.32 Mb y posee 31.1 % GC. [C-097; S35 Genome characteristics]

El catabolismo de aminoácidos y péptidos depende de socios que retiran hidrógeno o formiato. [C-098; S34 Results; S35 fisiología] Las protrusiones se observaron por microscopía. [C-099; S34 figs. 2–3] El modelo E3 extrapola desde esas observaciones; el proceso histórico no fue observado. [C-100; C-101; S34 Discussion; fig. 5]

### 2.5.2. *Lokiarchaeum ossiferum*

*Lokiarchaeum ossiferum* procede de un enriquecimiento, no de un cultivo axénico. [C-102; S36 Methods] La criotomografía electrónica mostró protrusiones ramificadas y filamentos helicoidales de doble hebra compatibles con actina arqueana. [C-103–C-104; S36 figs. 1–4]

### 2.5.3. Hodarchaeales observados sin cultivo

En sedimentos de Aarhus Bay, células afiliadas a Hodarchaeales representaron 0.1 % de las lecturas relativas de rRNA examinadas. [C-105; S37 resumen; Results] Las células marcadas midieron en promedio 3 µm, con rango de 1.5–5.2 µm. [C-106; S37 resumen; fig. 2] La identificación usó CARD-FISH y microscopía in situ, no cultivo. [C-107; S37 Methods]

### 2.5.4. *Nerearchaeum marumarumayae*

El enriquecimiento de *Nerearchaeum marumarumayae* alcanzó 89 % y permaneció asociado con *Stromatodesulfovibrio nilemahensis*. [C-108–C-109; S38 resumen; fig. 1] El genoma indicó potencial para producir H₂, acetato, formiato y sulfito. [C-110; S38 Results] La fuente no autoriza llamarlo cultivo puro ni convertir todos esos potenciales en flujos medidos.

## 2.6. Posición interna de Eukaryota dentro de Asgard

### 2.6.1. Hipótesis Hodarchaeales–Eukaryota

La matriz NM54 de Eme et al. tuvo 54 proteínas no ribosómicas, 313 taxones arqueanos y 13.513 posiciones. [C-120; S25 Methods] En datos sin filtrar, Eukaryota se asoció con Njordarchaeales; al retirar sitios rápidos, la asociación pasó a Hodarchaeales. [C-121; S25 Results; Extended Data]

Los análisis principales CAT+GTR y recodificados recuperaron Hodarchaeales como grupo hermano de Eukaryota. [C-122; S25 fig. 1] El mismo trabajo publicó tamaños genómicos medianos de 2.4, 2.7, 3.4, 3.7 y 5.1 Mb para Njord-, Kari-, Gerd-, Heimdall- y Hodarchaeales. [C-123; S25 fig. 3]

La reconstrucción ancestral produjo 4.053 familias proteicas para el ancestro de Hodarchaeales y 3.134 para el ancestro asgard considerado. [C-124; S25 Results; fig. 3] La temperatura óptima mediana de Hodarchaeales fue inferida en 36.7 °C. [C-125; S25 Results; fig. 4] Ninguna de esas magnitudes es una medición en un Hodarchaeales cultivado.

### 2.6.2. Hipótesis de origen más profundo fuera de Heimdallarchaeia

La matriz de 97 proteínas de Zhang et al. reunió 97 proteínas, 411 Asgard, 14 eucariotas y 20.067 posiciones. [C-126; S26 Methods; fig. 3] El análisis SR4-CAT+GTR produjo PP = 1; la matriz de 150 proteínas produjo PP = 0.8 y NM57 PP = 1 para posiciones fuera de Heimdallarchaeia. [C-127–C-128; S26 fig. 3; Extended Data]

La topología principal situó Eukaryota dentro de Asgardarchaeota pero como hermana de Heimdallarchaeia, no dentro de ella. [C-129; S26 fig. 3] Además, algunos MAG de Njordarchaeota contenían 22–51 % de fracciones afiliadas a TACK, lo que cuestionó su uso sin depuración. [C-130; S26 Results; Extended Data]

Ambos estudios sostienen dos dominios; discrepan en el nodo interno. [C-131; S25 fig. 1; S26 fig. 3] `linaje asgard más próximo a Eukaryota no resuelto` es, por tanto, la etiqueta correcta en esta fase.

## 2.7. Proteínas de firma eucariota: detección y función

Los genomas asgard codifican homólogos de actina, profilina, gelsolina, ESCRT, ubiquitina, GTPasas pequeñas y tubulina. [C-132; S22, S23, S24] La tabla separa la clase de evidencia, porque una secuencia con buen alineamiento no produce por sí sola un filamento, una vesícula ni un tráfico intracelular.

<!-- TABLE:table-05-2-7-proteinas-de-firma-eucariota-deteccion-y-funcion -->

La actina y las tubulinas de *Lokiarchaeum ossiferum* cuentan con evidencia celular nativa. [C-133; C-139; S36; S531] OdinTubulin sigue caracterizada de forma recombinante, mientras una tubulina de Heimdallarchaeales ya fue reconstituida con dinámica y deformación de membrana. [C-138, C-141; C-140; S43; S532] Las GTPasas ArfR se asocian con membranas in vitro y alteran endomembranas en sistemas heterólogos, pero aún no se han colocalizado y perturbado causalmente en una célula Asgard. [C-146; C-143; C-144; C-145; S533–S535; BN-003] Colapsar esas clases produciría una certeza que los experimentos no contienen. [C-147]

## 2.8. El simbionte alfa-proteobacteriano

### 2.8.1. Lo ampliamente aceptado

La comparación del genoma de *Rickettsia prowazekii* con sistemas mitocondriales fue una línea histórica de apoyo a la afinidad alfa-proteobacteriana. [C-148; S45 resumen] La ascendencia alfa-proteobacteriana de la mitocondria tiene consenso amplio. [C-149; S45, S46, S47, S48]

La etiqueta `simbionte alfaproteobacteriano ancestral no muestreado` evita identificar al ancestro con una especie o familia viviente. [C-161; n/a]

### 2.8.2. El grupo vivo más próximo no está resuelto

<!-- TABLE:table-06-2-8-2-el-grupo-vivo-mas-proximo-no-esta-resuelto -->

<!-- TABLE:table-06a-2-8-2-diversidad-ecologia-metabolismo-posicion-alphaproteobacteria -->

La comparación nominal conservada para Alphaproteobacteria no debe confundirse con una lista de candidatos mitocondriales. [C-160; C-1973–C-1982] El estudio S49 reunió 314 genomas en 15 linajes desde Rickettsiales de divergencia temprana hasta Rhodobacterales de divergencia tardía; para Rhodospirillales usó alrededor de 60 taxones y para Rhizobiales representantes de todas las familias principales. [C-1973; C-1978–C-1979; S49 Methods §Taxonomic sampling] En los linajes menos diversos de su repositorio —Pelagibacterales, Sphingomonadales, Caulobacterales y Rhodobacterales— muestreó ramas profundas y géneros principales, una limitación del diseño que no se convierte en escasez ecológica universal. [C-1980; S49 Methods §Taxonomic sampling]

El eje ecológico positivo no se deriva de los nombres. [C-1974–C-1976; C-1978] MarineAlpha reúne HIMB59, MAG relacionados y bacterias marinas TMED109/TMED127; los nuevos clados próximos a Sneathiellales son MAG marinos; Methylocystaceae se documenta como metanótrofa; e Iodidimonadales reúne cultivos y MAG de un nicho hidrotermal anóxico próximos a MAG de zonas marinas con gradiente de oxígeno. [C-1974–C-1976; C-1978; S49 Results §§Distribution of genes for ceramide; Selection of candidate bacteria; Methods §Taxonomic sampling] Para los otros linajes, la matriz dice `no consta` cuando los pasajes locales no aportan una ecología representativa y no lo convierte en ausencia.

El eje metabólico separa perfiles en lugar de adjudicar un metabolismo único a la clase. [C-1981] Sneathiellales y clados marinos próximos, Kordiimonadales, Rhizobiales, Sphingomonadales y Caulobacterales tuvieron puntuaciones aerobias comparables a las mitocondriales; MarineProteo1, MarineAlpha, Rickettsiales, Holosporales, Pelagibacterales y Rhodobacterales tuvieron puntuaciones menores. [C-1981; S49 Results §Distribution of aerobic traits; fig. 2; tabla S4] Iodidimonadales combina ese eje aerobio con M16B–ISP, dos tipos de cardiolipina sintasa y rasgos anaerobios, mientras los nuevos clados marinos concentran OFOR; ninguna de esas combinaciones se transforma en parentesco demostrado. [C-1975; C-1977; C-158; S49 Results; tabla 2]

La matriz representativa conserva juntos diversidad interna, ecología, metabolismo y posición filogenética para doce unidades, pero acota cada nivel de evidencia: hábitat de procedencia de MAG, metabolismo inferido de genomas y topología de proteínas no equivalen a fisiología cultivada ni a reconstrucción directa de la protomitocondria. [C-1973–C-1982]

Martijn et al. recuperaron una divergencia anterior a los grupos alfa muestreados. [C-150–C-151; S46 fig. 1] Fan et al. recuperaron inserción dentro de Alpha IIb. [C-152–C-153; S47 figs. 1–4] Muñoz-Gómez et al., con 108 proteínas y MAM60+GFmix, volvieron a recuperar una posición hermana de las alfa-proteobacterias conocidas. [C-154–C-156; S48 resumen; fig. 2]

Geiger et al. identificaron a Iodidimonadales como candidato funcional por combinación metabólica. [C-157; S49 Results] Esa semejanza no es una prueba de hermandad filogenética. [C-158; S49 Discussion]

La comparación metabólica de S49 no se limita a Iodidimonadales: distribuye 20 rasgos aerobios entre linajes alfa-proteobacterianos nombrados y distingue perfiles comparables con mitocondrias aerobias de otros con puntuaciones menores. [C-1956; S49 Results and Discussion §Distribution of aerobic traits in mitochondria and alphaproteobacterial lineages; fig. 2; tabla S4] Ese eje amplía la diversidad interna y metabólica documentada, pero no aporta por sí solo fichas ecológicas completas para todo Alphaproteobacteria. [C-1956; BN-114]

Los trabajos discrepan sobre una inserción interna o externa respecto de los grupos alfa vivientes muestreados. [C-159; S46, S47, S48] No existe una familia viviente única aceptada como el pariente más próximo. [C-160; S46, S47, S48, S49] La etiqueta estable es `linaje alfaproteobacteriano más próximo a la mitocondria no resuelto`.

## 2.9. Qué no se sabe en esta parte

1. La posición interna exacta de Eukaryota dentro de Asgardarchaeota permanece sin resolver. [C-044; C-131]
2. La composición de membrana del linaje hospedador arqueano no identificado no puede observarse directamente. [C-066–C-067]
3. El orden histórico de reemplazo, mezcla o retención de rutas lipídicas no está resuelto. [C-064–C-067]
4. La mayor parte de las divisiones asgard sólo posee MAG o metatranscriptómica; hay perfiles metabólicos inferidos para muchos nombres, pero no fisiología medida en aislamiento, y Shennonarchaeia conserva un hueco registral. [C-091; C-171; C-162–C-170]
5. La función nativa de tubulinas Asgard se demostró en Lokiarchaeia, pero no para OdinTubulin en Odinarchaeota; las GTPasas pequeñas carecen todavía de colocalización y perturbación causal nativas. [C-139; C-141; C-143–C-146]
6. La familia alfa-proteobacteriana viviente más próxima a la mitocondria no está resuelta. [C-159–C-160]

---

## 2.10. Registro de afirmaciones de la sección 2

<!-- TABLE:claims-02 -->

---

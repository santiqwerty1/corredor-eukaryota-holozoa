# C1030 fase2: revisión independiente de 23 filas

Revisor `/root`, distinto del autor `/root/inspeccion_relojes`. Se revisó el núcleo de la propuesta fija `PROPUESTA_AUTOR_CONSUMIDORES_C1030_FASE2_2026-09-27.json`, SHA-256 `7118316febd8575887fa98609996fafa4e3757a38c452b70f7ee97be6d354fc3`: 21 altas C2911–2931 y correcciones C1032/C1035. No se modificó canon.

## Resultado

Veinte filas son conformes con los límites individuales de la tabla; tres tienen pendiente **NC-C1030-F2-01**, precisión entre codificación y localización nuclear. El paquete no es integrable por este dictamen. No se declara un bloque científicamente aprobado por compartir fuente o por pasar tests.

Se leyeron directamente los XML locales S237 y S239: introducciones, apartados de resultados, discusión y métodos vinculados a cada proposición, incluida Table1 de S237. La captura propia fijó 41 pasajes/tabla y 23 filas completas a `2026-09-27T19:07:51Z`, más hashes de entradas y 107 comprobaciones mecánicas sin fallos. La lectura inicial de la introducción S239 usó una selección de títulos sensible a mayúsculas y no produjo texto; fue corregida y la lectura efectiva incluyó sus siete párrafos. Ese resultado vacío no se interpretó como ausencia.

| Fila | Dictamen nominal | Fundamento y límite |
|---|---|---|
| C-2911 | CONFORME_NOMINAL | El intervalo 810–833 kbp corresponde a cinco genomas, no al individuo CKcri. Ensamblaje/cierre es reconstrucción de secuencia, no citometría; la unidad y el alcance se conservan. |
| C-2912 | CONFORME_NOMINAL | La pérdida de casi todo el divisoma es una interpretación expresa del análisis comparativo. Conserva calificadores y excepciones FtsZ/FtsK/FtsA/FtsN-like; no equivale a pérdida de todos los componentes ni a una fecha observada. |
| C-2913 | CONFORME_NOMINAL | La lista terminada en respectively enlaza A. deanei con Ca. K. crithidii y Methods identifica TCC036E. No se extrapola ese identificador a PRA-265 o ATCC 30969. |
| C-2914 | CONFORME_NOMINAL | El autor elige A. xylosoxidans como representante de vida libre; señala además vida asociada a humanos y oportunismo. La fila registra el papel comparativo, no exclusividad ecológica ni parentesco más próximo. |
| C-2915 | CONFORME_NOMINAL | 7.36 Mbp figura en el párrafo y la nota incluye secuencias plasmídicas. La nueva redacción limita el método a secuencia incorporada a la comparación, sin afirmar que Alves secuenció el comparando. |
| C-2916 | CONFORME_ATRIBUCION_LIMITADA | Registra probablemente Cretácico tardío y atribución a Du/Teixeira, sin convertirlo en Ma ni fingir lectura de calibraciones originales. La otra edad de S239 permanece separada. |
| C-2917 | CONFORME_DOCUMENTAL_LIMITADO | 821,932 consta literalmente en la columna correcta. No aparece unidad impresa en cabecera/fila; no se aprueba como bp. El apartado añadido es correcto y el límite de adjudicación permanece explícito. |
| C-2918 | CONFORME_ATRIBUCION_LIMITADA | Alrededor de 40 a 120 millones de años es la posición introducida con likely y around y referencia 26. La fila no afirma reloj propio, recuento de orígenes ni equivalencia con la pareja experimental. |
| C-2919 | CONFORME_ATRIBUCION_LIMITADA | La fuente atribuye aporte de heme a Kinetoplastibacteria asociados a Strigomonadinae. Se conserva como posición introductoria, no un ensayo nuevo, flujo medido ni propiedad experimental adjudicada a una cepa individual. |
| C-2920 | CONFORME_ATRIBUCION_LIMITADA | Purines se encuentra expresamente en la lista de aportes; el ámbito y la dependencia de trabajos previos se explicitan. La palabra no se sustituye por purina concreta no identificada. |
| C-2921 | CONFORME_ATRIBUCION_LIMITADA | Vitamins es la clase expresamente mencionada; la proposición no inventa especies moleculares ni cantidades, y no declara releído el ensayo original. |
| C-2922 | CONFORME_ATRIBUCION_LIMITADA | Amino acids está en la lista expresa. Mantiene la clase publicada sin asignar un flujo o un experimento propio de S239. |
| C-2923 | CONFORME_ATRIBUCION_LIMITADA | La referencia a una transferencia documentada se enlaza explícitamente con el producto OCD. Una documentada no es un límite superior de EGT; la fila no finge haber repetido el análisis del trabajo citado. |
| C-2924 | CONFORME_ATRIBUCION_LIMITADA | Has acquired glycosomal localization respalda la posición atribuida. No se aprueba el ensayo completo S238 ni sus límites de detección. La localización se distingue de la proposición negativa siguiente. |
| C-2925 | CONFORME_ATRIBUCION_LIMITADA | Is not imported back es una negación textual de S239, no una inferencia desde falta de hallazgos. El campo Motivo distingue la formulación histórica no fue detectada y el acceso incompleto al estudio citado; no se certifica aquel experimento. |
| C-2926 | NO_CONFORME_PRECISION_NOMINAL | La incertidumbre de penetración al periplasma sí es textual. Afirmación y Sujeto dicen componentes nucleares, que debe precisarse como componentes codificados en el núcleo: el origen de codificación no es localización nuclear. NC-C1030-F2-01. |
| C-2927 | CONFORME_NOMINAL | Una bacteria en cada hija es el resultado de la reconstrucción de etapas a partir de más de mil células fijadas con marcador; se conserva que no es seguimiento live-cell ni transmisión horizontal. La cepa experimental se identifica correctamente. |
| C-2928 | CONFORME_NOMINAL | ATCC 30969 se obtuvo como aposimbiótica y se mantuvo en BHI/hemina/suero. No se confunde con un éxito de eliminación del simbionte en PRA-265 ni con readquisición o facultatividad general. |
| C-2929 | CONFORME_NOMINAL | El fallo de aislar/cultivar por diluciones límite se publica para esos mutantes y tres composiciones de medio. La negación queda acotada al ensayo; no se deduce imposibilidad bajo cualquier condición. |
| C-2930 | CONFORME_INTERPRETACION_LIMITADA | Further supporting explicita una interpretación de dependencia para PRA-265. Se conserva supporting y se distingue la cepa aposimbiótica 30969; no es demostración universal de obligatoriedad. |
| C-2931 | NO_CONFORME_PRECISION_NOMINAL | La incertidumbre de penetración al citosol es explícita y está separada del periplasma. Falta la misma precisión de nucleus-encoded en Afirmación y Sujeto que en C2926. NC-C1030-F2-01. |
| C-1032 | NO_CONFORME_PRECISION_NOMINAL | Perturbaciones y comparación simbiótica/aposimbiótica respaldan la función de división. Afirmación conserva proteína nuclear, pero la fuente demuestra proteína codificada en el núcleo y localizada en ESDS/citosol, no localización nuclear. Precisar sin alterar función. NC-C1030-F2-01. |
| C-1035 | CONFORME_SINTESIS_LIMITADA | Las dos posiciones publicadas dan un contraejemplo a deducir retorno de proteína desde la mera transferencia del gen. La síntesis disminuye fuerza y declara no releído el ensayo original; no extiende a ausencia general de importación. |

## NC-C1030-F2-01

C1032 conserva «Una proteína nuclear…». C2926/C2931 dicen «componentes nucleares» en Afirmación y Sujeto. La fuente trata de componentes **codificados en el núcleo**; no demuestra localización nuclear de ETP9, sino señales en ESDS y citosol. Debe precisarse el origen de codificación y revisar sus consumidores nominalmente, sin cambiar el resultado de función ni la incertidumbre de penetración. El autor debe proponer la adenda sobre el paquete fijo; este revisor no redacta y aprueba su propio cambio.

C1035 se cotejó como síntesis de C2923/C2925: el contraejemplo publicado impide inferir regreso de proteína desde transferencia de gen. No certifica de nuevo el trabajo original S238. La posición de S239 «is not imported back» no se convierte retrospectivamente en la distinta formulación histórica «no fue detectada»; el original de C1034 debe conservarse íntegro.

## Evidencia y revisión pendiente

- Evidencia nominal íntegra: `REVISION_INDEPENDIENTE_NUCLEO_C1030_FASE2_2026-09-27.json`, SHA-256 `f400e92db548d011be10346f4e0859231ee510a1323e5ebf5156fc0c63939ddf`.
- Fixture de captura propia: `fixtures/captura_raiz_nucleo_c1030_fase2_20260927.py`, SHA-256 `3d79208ea462d11f8ce909e740b5a50ceab76859daf812c5d07ff0f8693f77ed`.

La fixture no decide soporte científico: verifica huellas, filas/preimágenes e inmovilidad durante la captura. Las adjudicaciones anteriores son lecturas nominales independientes. Se conserva la revisión de fase1 y sus límites. F2915 ya no atribuye secuenciación del comparando a S237; F2917 incorpora el literal con unidad ausente, y C2917 añade el apartado contenedor; esas mejoras no dan por cerrada la revisión del resto de anexos.

La revisión de consumidores está encomendada separadamente a `/root/verificacion_fuentes_nuevas`: tabla, mapeos, E/D/F/B/A, historias, requisitos, correcciones/disposiciones y prosa. Ninguna se firma por extensión desde este núcleo. No se cambian resultados de búsquedas negativas, no se promueve S238 como texto completo recuperado ni se cierra censo C/S, densidad, revisiones globales o `make verify`.

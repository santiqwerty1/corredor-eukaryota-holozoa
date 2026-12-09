# C1030: cotejo independiente del núcleo de siete filas

Revisor `/root`, distinto del autor `/root/inspeccion_relojes`. Se leyeron los pasajes primarios de S237/S239 antes de la propuesta fija `d333f9c29e33e57bb053eda3fa7eb085e2987582296dc736de1168e0d70ee329`. La evidencia captura pasajes y filas a las 18:39:30Z del 27 de septiembre de 2026. No se editó canon.

Las seis proposiciones C-2911–C-2916 coinciden nominalmente con los pasajes y límites declarados. C-2917 es conforme exclusivamente como transcripción documental de una celda sin unidad impresa; no aprueba una magnitud en bp. La retirada conserva correctamente las dos proposiciones de C-1030 mediante C-2911/C-2912, sin convertir las otras altas en sucesoras.

**El lote sigue sin ser integrable.** La evidencia registra tres reparaciones pendientes: método de F-C2915 que puede atribuir indebidamente la secuenciación del comparando a S237; tipos de entidad FtsZ/divisoma demasiado genéricos; y ausencia de la F documental de C-2917. También pide el apartado contenedor de Table1 en esa Fuente, precisión de la unidad nominal D y resolución de todos los consumidores. No se aprobó por extensión la tabla completa ni sus mapeos.

En particular, el rango S237 pertenece a cinco genomas. S239 conserva Min/FtsZ y excepciones FtsK/FtsA/FtsN-like; «casi todo» no significa todos. La fecha recogida por S237 es una atribución a trabajos previos, no un nuevo reloj ni la única posición publicada.

Evidencia: `REVISION_INDEPENDIENTE_NUCLEO_C1030_FASE1_2026-09-27.json`, SHA `d0fcff2fee97755fab529b671db6638cc45b3c67ad746de6dadd8194c5f9b1a9`. Incluye las siete filas completas, SHA de fuentes y pasajes, localizadores, siete dictámenes separados y límites. La captura A/F de la propuesta precede a la adenda editorial materializada a las 18:34:22Z y deberá rebasarse; ello no altera los pasajes primarios leídos.

La lectura XML inicial intentó importar lxml y falló porque no está instalado; la lectura efectiva usó ElementTree de Python sin instalar dependencias. No se oculta ese intento ni se presenta como fallo del corpus. Este cotejo no es la segunda revisión del censo semántico final, no aprueba BN134, controles manuales, ciencia fuera de esas filas ni `make verify`.

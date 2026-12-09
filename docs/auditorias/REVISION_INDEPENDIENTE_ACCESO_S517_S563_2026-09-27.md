# Revisión independiente del delta de acceso S517/S563

Revisor: `/root/verificacion_fuentes_nuevas`; `2026-09-27T17:37:42Z`.
Sin autoría de la propuesta ni participación en su descarga. No se usó red.

**CONFORME**, exclusivamente para identidad y procedencia documental de las
dos filas propuestas en `PROPUESTA_AUTOR_ACCESO_S517_S563_2026-09-27.json`,
SHA-256 `1e0e49844322d23d3fa7ad1749177fdf5d8a08d990c6c62012ceeaa16893fd4d`.
La integración y los impactos finales siguen pendientes; no se aprueba ciencia.

## Adjudicación nominal

S517: leí la primera página del PDF por extracción textual e inspección visual
de agente. Coinciden título, Sara B. Weinstein/Armand M. Kuris, Biology Letters
12:20160324, año 2016 y DOI `10.1098/rsbl.2016.0324`; el archivo tiene cinco
páginas. Su SHA-256 es
`61955ee69452e0303df9d90382515529529cefeb3513141d485f926711d5a247`.
La procedencia UCSB y estos bytes ya constan en la preparación V4 y en la
integración de las cuatro altas. El antecedente HTTP 403 coincide íntegramente
con la fila viva y permanece conservado en `antes`. La nueva fila dice copia
de autores: no afirma que el editor se haya desbloqueado. La marca de descarga
del 30 de agosto de 2016 impresa en la página y los metadatos antiguos del PDF
no son fechas de recuperación local en 2026.

S563: leí directamente el `front/article-meta` del JATS y sus localizadores
`title-group`, `contrib-group`, `article-id`, `pub-date` y `permissions/license`.
Constan título, 14 autores encabezados por Andrew P. Jackson y terminados por
Matthew Berriman, DOI `10.1016/j.cub.2015.11.055`, PMC4728078, publicación el
25 de enero de 2016 y licencia CC BY 4.0. El año no se deduce del DOI. El cuerpo
incluye las secciones del artículo y 56 referencias; no es sólo un abstract.
El SHA-256 local es
`bef0178c91ff7ad19da896857bb861fc1dc2bf60ce02da5a99b7febc2df29094`.
La identidad coincide con el alta A prospectiva. Se declara XML/JATS tanto en
la ruta como en el detalle: el nombre heredado `url_pdf` no convierte ese
artefacto en PDF. La procedencia Europe PMC y fecha de preparación de esta
sesión se cotejan documentalmente, sin repetir la descarga.

La copia durable de los dos artefactos pertenece al acto posterior de
16:54:50–16:57:55Z; no se confunde con su recuperación previa documentada el
2026-09-27. Tampoco se usa la ausencia local de una alerta editorial como
certificación universal de correcciones o retractaciones.

## Evidencia y límites de integración

El fixture propio `fixtures/cotejo_independiente_acceso_s517_s563_20260927.py`
produce 31 comprobaciones conformes, con relectura de todas sus entradas.
Su SHA-256 es
`2780cae616e96b553ab2f04e0c46f8b61405932ed120bf2ff836b58d28153945`.
El resultado está en `cotejo_independiente_acceso_s517_s563_2026-09-27.json`,
SHA-256 `ad6e9fdc8e200bfa0ac131535d3c6225c16f1684ab3f469e0ad9bdbd85241f35`.
El dictamen nominal y las huellas exactas de ambas filas se conservan en
`revision_independiente_acceso_s517_s563_2026-09-27.json`.

La primera salida del fixture se conserva separadamente como
`cotejo_acceso_s517_s563_FIXTURE_INICIAL_2026-09-27.json`
(SHA-256 `8e76061e91029d7c06eadb127bc3691c240e833e444164d2d73ef5a9a42cdc67`).
Su único fallo era una exigencia errónea mía de `back` separado: este JATS sitúa
la lista de referencias dentro de `body`. Corregí únicamente el fixture,
sin cambiar el artefacto ni la propuesta; no es una NC científica del artículo.

Los cuatro `null` son marcadores de los dos impactos por cada fila, no valores
aprobados para el CSV. Su cálculo debe usar todas las C finales y la expansión
canónica de referencias, deduplicadas por C. Esta revisión ni los calcula ni
los firma. Las otras 526 filas no forman parte del delta de acceso; su
preservación material, salvo esos impactos derivados, deberá cotejarse después
de aplicar. El JSON distingue el hash de fila prospectiva completa —que aún
contiene placeholders— del hash de los campos de acceso adjudicados, excluyendo
los dos impactos.

No edité canon, fuentes, export, cronología ni propuestas. No se extiende el
dictamen al soporte de ninguna C, al censo de fuentes, a revisiones globales o
a `make verify`.

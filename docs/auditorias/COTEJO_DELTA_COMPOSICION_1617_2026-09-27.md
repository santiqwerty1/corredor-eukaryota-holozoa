# Cotejo mecánico de composición 1617 frente a 1613

Revisor: `/root/verificacion_fuentes_nuevas`. Ejecución real:
`2026-09-27T18:04:16Z–18:04:19Z`. Canon no escrito.

**La composición coincide exactamente con el delta anunciado.** Queda una NC
documental de nomenclatura de hashes, detallada abajo. No se aprueba ciencia
nueva ni la adenda G de mi autoría; su cotejo independiente corresponde a raíz.

La fixture final `plan_integracion_adenda_final_20260927.py` tiene SHA-256
`3c77f515a38c2d55ab8fb2789d7bf52e4574f219b28fe3acca12ad1adcff6e95`.
El plan original conserva sus 1.613 operaciones con hash JSON canónico+LF
`a17c2a940c94b678deb1006bc00cc294ea9fe22a4a3898b2be5f21a03b0db7fb`;
el plan final contiene 1.617, con el hash anunciado
`6ef599428bda97cb4062340cdac7a26a3d2dc07ec5aa2da68e31dd45dcaa52fc`.

Se verificó mediante igualdad de objetos y materialización en memoria:

- Las primeras 1.607 operaciones permanecen idénticas y en el mismo orden.
- Se insertan sólo C2705, C2706 y C2707 según la propuesta 7315db1… y las
  filas adjudicadas de la revisión 7645942…; cambian únicamente Atribución,
  Fuente, Fuerza, Motivo y Resolución. No se incorporan otros cambios C.
- Se incorpora exactamente la única operación de la adenda G67a0649…,
  sin modificarla. Esta igualdad no es una aprobación independiente de G.
- Las seis operaciones de acceso son idénticas a las anteriores, y también
  lo es el archivo resultante completo. No se conservan sólo las cifras:
  todos sus bytes coinciden.
- Ambos planes afectan los mismos 49 archivos y parten de los mismos hashes
  anteriores. Usando un mismo UTC real de ensayo para sus sucesiones, sólo
  difieren los resultados de `data/afirmaciones/15.csv` (exactamente esas tres
  filas) y `data/auditoria/integracion_material_g.csv` (exactamente esa fila G).
  Los otros 47 resultados son idénticos, incluidos BN, fechas, disposiciones,
  históricos, mapas y acceso.

La fecha utilizada en el overlay es la de este ensayo, no la futura inscripción
de las sucesiones. Las 14 firmas anteriores no se reemiten ni se extienden.

## NC documental de normalización

La revisión fija
`revision_independiente_tres_glosas_perkinsela_2026-09-27.json`, SHA-256
`76459421e684f2fa9a98eb18fa3ce97ee7430510d80d124399c4d93be5a30e7c`,
rotula sus hashes como `sha256_fila_sin_lf` y `sha256_target_sin_lf`, pero los
seis valores son hashes del JSON canónico **con LF final**. Los objetos
adjudicados y las filas propuestas coinciden; la discrepancia es la descripción
del algoritmo, no el contenido científico o el delta.

Ejemplo C2705: el hash de fila declarado d7356c3… es el cálculo con LF; sin LF
da e5305e0…. No se acepta silenciosamente uno u otro algoritmo. El diagnóstico
con los seis pares de valores y fórmulas reproducibles se conserva en
`diagnostico_huellas_glosas_composicion_1617_2026-09-27.json`, SHA-256
`560c86d68da1e4911aaab2eb4c80f2a87957961e86a7d7d36bc0e71ab0aad015`.

La aclaración debe venir del revisor en una fe de erratas separada, ligada al
SHA completo 7645942…, sin reescribir esa firma ni cambiar sus filas/dictámenes.
Debe fijar ambos hashes reales por fila y target, declarar explícitamente la
convención +LF y conservar su identidad y UTC real. El consumidor continuará
usando el algoritmo +LF exacto, no una alternativa permisiva. La fe, cuando
exista, se cotejará por separado; este informe no la presume emitida.

## Artefactos y límites

Fixture propio: `fixtures/cotejo_delta_composicion_1617_20260927.py`, SHA-256
`91912e11d450ab834f82e8d141ff0ec016731b1da32ebe6e500064b2db67f6a3`.
Salida íntegra preservada:
`cotejo_delta_composicion_1617_NC_HUELLAS_2026-09-27.json`, SHA-256
`6fa57e24109e368031c10677a6b5555c8a6279c1ab36be6678e7099aefa0757a`.
Resultado: 126/129 comprobaciones pasan; las tres restantes son el cotejo
contra la convención rotulada sin LF, cuya discrepancia se explica arriba.
No se reescribe esa salida para convertirla retrospectivamente en conforme.

No se prueba aquí la ciencia de las glosas, el código nuevo, el punto fijo del
constructor ni la materialización canónica todavía futura. No se cierra
NC-PLAN-G01 por autorrevisión ni se declara `make verify` conforme.

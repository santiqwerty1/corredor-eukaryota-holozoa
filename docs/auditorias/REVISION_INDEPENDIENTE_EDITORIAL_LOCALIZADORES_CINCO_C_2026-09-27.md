# Revisión independiente editorial: cinco notaciones de localizador

Revisor: `/root/inspeccion_relojes`; autor de la propuesta: `/root`.
Ejecución y captura final: **2026-09-27T18:18:15Z**.
Propuesta examinada: `PROPUESTA_AUTOR_NOTACION_LOCALIZADORES_CINCO_C_2026-09-27.json`,
SHA-256 `4a19eeb1c68a33a94f9c39aeac42e9e822e1c9bb0b091433ae53d1c5c8536185`.

**CONFORME_EDITORIAL_LIMITADO_CINCO_INSERCIONES.** Se puede integrar exactamente
el delta de Fuente fijado en la propuesta, condicionado a que sus filas antes
sigan siendo las vivas. No se autoriza otro cambio ni se certifica toda la
ciencia de C1121/C2880/C2881/C2883/C2898. El revisor no redactó esta propuesta.

## Comprobaciones ejecutadas sin escribir canon

- Las cinco filas tienen los doce campos en el orden canónico; antes coincide
  exactamente con la fila viva. Sólo cambia Fuente: se inserta un carácter
  **§** y las otras once columnas son idénticas, incluidas incertidumbres.
- S513 XML, SHA `97c37c51e5148821ade14fbab6cdf1c873aaad82b02bcd6e30d69c3944b8e040`:
  C1121 añade § ante **Nutrient deficiencies and obligate symbiosis**
  (sección XML S2, P12); C2880/2881/2883 ante **Evolutionary origins of
  obligate symbiosis** (sección XML S1, P7). Los P son IDs reales.
- S10 XML, SHA `7e6d524b255fe17298149e1f0295b5350413ae68b5f6242f44f3014101cb5c98`:
  C2898 añade § ante **Methods** (XML S8), padre de **Sequences and
  alignment** (XML S9, P30). No se confunde con S09 ni se equiparan las
  distintas descripciones de muestreo.
- Títulos y DOI se cotejaron con A. Los XML contienen identificadores de
  manuscrito; esta revisión no afirma identidad entre versiones de autor y
  versión editorial corregida.
- Se ejecutaron las funciones reales `audit_all_localizers` y
  `audit_glosa_source_contract` de audit_semantics, sobre una copia en memoria
  del censo vivo de **2910 C**. Antes: exactamente cinco errores, esos cinco
  IDs. Después de aplicar sólo los deltas en memoria: **cero errores de
  localizadores y cero de glosas**. No se modificó regex ni validador.
  Esto no equivale a ejecutar o aprobar make verify.
- Las **14 disposiciones** actuales no incluyen esas cinco C en
  afirmaciones_soporte; sus **14 JSON independientes** tampoco contienen
  esos IDs. Sus hashes corresponden a los registrados. No se revalidó su
  contenido científico ni se arrastraron sus firmas.
- Bytes de propuesta, filas canónicas implicadas, XML, script, manifiesto de
  disposiciones y revisiones consultadas: iguales antes/después del ensayo.

## Observación editorial preexistente, separada del delta

En C1121, la ruta no modificada **General statistical methods → MR-BPMMs,
P53** no transcribe literalmente el título de subsección: el XML dice
**BPMMs**. P53 existe y menciona MR-BPMMs; el pasaje es inequívoco. Esta
observación no invalida la nueva notación §Nutrient… ni altera la conclusión
científica, pero no se certifica «MR-BPMMs» como encabezado literal. C2880
identifica *The number of origins of obligate symbiosis* mediante el
rótulo inicial de P60, no como título de una sección independiente.

## Evidencia nominal

`revision_independiente_editorial_localizadores_cinco_c_2026-09-27.json`
SHA `3793e2d2361a8ccac3fc44bf7e57ce5ffad5ecc446f901e6ce2411a5e6bfdbec`
conserva antes/después, huellas, pasajes, snapshots y salidas de las funciones.

`dictamenes_independientes_editoriales_localizadores_cinco_c_2026-09-27.csv`
SHA `ef076968afe919146b701c94addb6f26c54bf8034c84855037194d556809f162`
contiene una fila por C. Las huellas de fila son SHA-256 de JSON UTF-8 con
claves ordenadas, separadores compactos, ensure_ascii=False y **LF final**.

No se escribe fecha de aplicación, cronología ajena, corpus, fuente, censo,
control manual ni cierre global. Las revisiones históricas permanecen intactas.


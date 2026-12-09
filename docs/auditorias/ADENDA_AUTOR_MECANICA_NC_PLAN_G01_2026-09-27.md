# Adenda autoral mecánica de NC-PLAN-G01

Autor: `/root/verificacion_fuentes_nuevas`. Ejecución autoral real:
`2026-09-27T17:58:51Z`. **Pendiente de cotejo independiente; no integrada**.
Mi rechazo anterior se conserva: no es una aprobación de esta reparación.

La adenda JSON del mismo nombre contiene una operación adicional, aplicable
después de las 1.613 operaciones del plan fijo. Su `antes` es la fila G
prospectiva, no la fila canónica anterior al lote. Cambia exclusivamente
`destinos_narrativos` de la fila 8, `repertorio preanimal`, para añadir
`docs/secciones/001-00-0-convenciones-probatorias-y-taxonomicas.md` en el orden
que devuelve el constructor. No retira ninguno de los seis destinos previos
ni altera otros campos, estados, ciencia o firmas.

Reconstruí G de nuevo con `build_material_g_trace.build()` real en la copia
privada del ensayo revisado. Los insumos coinciden por hash con aquel snapshot
y se releen al final; 223 comprobaciones autorales pasan. El único cambio de
todo el archivo es el campo señalado. Estas comprobaciones no sustituyen la
revisión ajena.

- Hash de fila antes: `cb6231dcf050f3dd3ecf5d8e4f35063643ab7881fbbd06eec616513ba49f1115`.
- Hash de fila después: `920448019006b0a3abc8f29aa2da1d529184a124a20930ad381cba5b2927c438`.
- Archivo G reconstruido: `074954cc5ca1c763e018a9e65212df569534250fab0f8c8a04987339b5144610`.

Los hashes de fila emplean JSON Unicode de claves ordenadas, separadores
compactos y LF final. Con sólo esta adenda serían 1.614 operaciones y los
mismos 49 archivos; la reparación independiente de C2705–C2707 puede modificar
posteriormente el plan conjunto y no queda cubierta aquí.

Se adjunta `fixtures/cotejar_integracion_g01_readonly_20260927.py` para el
cotejo posterior: lee la fila integrada, vuelve a construir G y comprueba que
sus entradas no cambien. Su sintaxis fue comprobada; **no se ejecutó como
certificación de una integración todavía inexistente**. No escribe archivos,
no firma revisión independiente ni valida las demás operaciones del lote.

No se ha modificado canon ni el plan fijo, ni reescrito la NC anterior.

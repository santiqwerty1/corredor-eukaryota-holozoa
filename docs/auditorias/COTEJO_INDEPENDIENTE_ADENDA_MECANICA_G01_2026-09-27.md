# Cotejo de la adenda G01

Revisor del delta G: `/root`, distinto de su autor `/root/verificacion_fuentes_nuevas`. Dictamen mecánico limitado **CONFORME** el2026-09-27, tras el ensayo terminado18:04:54Z. No es autoaprobación del plan científico: raíz compuso parte de ese plan y su revisión general pertenece a los otros revisores.

Objeto: `ADENDA_AUTOR_MECANICA_NC_PLAN_G01_2026-09-27.json`, SHA-256 `67a0649e024725e5d637093fa749033ab1cfa2803bbd1741db39951799964500`. Se conserva el rechazo previo del plan1613 y su evidencia2d703b.

Leí antes/después y comprobé directamente que el único campo cambiado es `destinos_narrativos`: seis destinos anteriores íntegros, más `docs/secciones/001-00-0-convenciones-probatorias-y-taxonomicas.md`, en orden del constructor. No cambia C declarada, hash de fila G, resultado, material ni sección propuesta.

En el overlay final, §0 comparte exactamente C2845/C2849/C2853 con las C declaradas de esa fila G; por eso debe figurar como destino. Cotejo ejecutado18:03:15Z. El archivo proyectado tiene SHA `074954cc5ca1c763e018a9e65212df569534250fab0f8c8a04987339b5144610`.

Además ejecuté desde cero el constructor real `build_material_g_trace.build` (códigoa405cbe347229c01beafb9b3d269c6788e2402a2b0dc7f23d4ca85ed41bd265e) sobre una nueva copia temporal propia con el plan1617. Reprodujo el mismo archivo completo byte a byte, sin diferencias en otras filas. Resultado guardado en `ENSAYO_AUTOR_INTEGRACION_ADENDA_FINAL_2026-09-27.json`; fixture `fixtures/ensayo_integracion_adenda_final_20260927.py`. La parte de ensayo científico sigue etiquetada autoral; este dictamen sólo revisa la adenda G ajena.

La adenda se aplica después de la operación G del plan original, no directamente contra el canon previo. No aprueba los huecos documentales, el censo, controles globales ni make verify.

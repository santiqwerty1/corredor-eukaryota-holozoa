# Revisión editorial independiente: cuatro notas A y un localizador F

Dictamen: **CONFORME_EDITORIAL_METADATA_A_F** para la propuesta `PROPUESTA_AUTOR_METADATA_A_F_POSTLOTE_2026-09-27.json`, SHA256 `fbd0ba5d2b0ce7498a0c2243f044cfcd8bc90cfe84858fbe49f8abb785de3e6f`. Revisor `/root/verificacion_fuentes_nuevas`, sin autoría de la propuesta. Cotejo real **2026-09-27T18:29:06Z**; 2968 comprobaciones, cero fallos. Canon intacto durante esta revisión.

Reconté las referencias S de las 2910 C con el parser propio y contrasté cada conjunto con el contrato del auditor. Los listados de la propuesta son exactos:

| Fuente | C que la citan | C donde es la única clave S declarada |
|---|---|---|
| S517 | C-1666, C-2879, C-2910 | C-2879, C-2910 |
| S561 | C-1188, C-1198, C-1199, C-2828–C-2831 | C-1188, C-2828–C-2831 |
| S562 | C-2833–C-2835 | C-2833–C-2835 |
| S563 | C-2839 | Ninguna: C-2839 también cita S240 |

Los tres marcadores `[SOPORTE ÚNICO ACTUAL]` enumeran exactamente esos IDs. Su cautela bibliográfica es necesaria y se conserva: una sola clave declarada no acredita suficiencia epistémica. El marcador `[USO EN UNA SOLA C] C-2839.` describe frecuencia de uso, no apoyo exclusivo. S517 reemplaza el marcador obsoleto de C-1664 por constancia histórica de su retirada; no borra la identidad ni el antecedente. Ningún campo bibliográfico, tipo ni fecha de consulta cambia, y las notas anteriores de S561/S562/S563 permanecen como prefijo íntegro, sin que este cotejo vuelva a adjudicar sus contenidos científicos o estados editoriales.

La única operación F conserva las nueve celdas salvo la inserción exacta de `§`: `S291 Highlights, cuarto punto` → `S291 §Highlights, cuarto punto`. No cambia cifra, denominador, método, incertidumbre, clasificación ni C-2832. El apartado y ordinal estaban declarados antes y constan en la reinspección HGT previa; añadir el símbolo no demuestra nueva lectura primaria, PDF completo ni mayor precisión que la ya documentada. El dictamen NC inicial de C-2832 tampoco se convierte retrospectivamente en conforme.

En memoria, `audit_full.audit_sources` reproduce AF224 para S517/S561/S562 y AF227 para S563 antes del delta, y ninguno de esos cuatro hallazgos después. Los otros hallazgos de fuentes de esa llamada permanecen idénticos; no se modifica criterio ni implementación. Esto no equivale a pasar `audit_full` completo.

Evidencia con las cinco filas después completas y sus huellas: `revision_independiente_metadata_a_f_2026-09-27.json`, SHA256 `f33b983aad8e7fa1af6f534dee1c3c06a761f6068bd23fcf2592cc7e20625cd9`. Fixture `fixtures/cotejo_metadata_a_f_postlote_20260927.py`, SHA256 `476fd93fa0ff5726ead8f0fd75e0937c4ef499bd6bf8ed84ae4580de65144d49`. El primer intento del fixture falló antes de emitir dictamen al buscar la cabecera inexistente `clave` en el CSV HGT; la cabecera real es `id_afirmacion`. Se conserva íntegro como `fixtures/cotejo_metadata_a_f_postlote_INICIAL_20260927.py`, SHA256 `867fe961305feb65b3168f5b021a7823c774f7d5d80cdba9a910ba94c748dc14`; sólo se corrigió la lectura de esa cabecera y la salida temporal. No era una NC del corpus y no se oculta el intento fallido.

Las notas nuevas cambiarán las huellas de cuatro filas A. Esta aprobación editorial del delta no renueva firmas científicas, fechas de verificación ni censos previos ligados a otros hashes. Se mantiene el historial y el alcance de cada evidencia. No se adjudican biología, estado editorial integral, BN, controles globales ni `make verify`; la NC cronológica documentada aparte sigue abierta.

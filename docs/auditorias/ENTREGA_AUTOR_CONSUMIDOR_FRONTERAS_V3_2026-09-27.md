# Entrega autoral V3: propuesta de reparación de NC-FRON-03

Autor: `/root/revision_residuales/candidatos_editoriales`. **Candidata fija para reinspección independiente, sin integración ni aprobación propia.** No se firma ninguna frontera real ni se cierra densidad/ciencia/R0393/R0394. La revisión ampliada no conforme de V2 conserva su vigencia histórica.

## Versiones y preservación

- Módulo V3 `scripts/reviewed_sentence_spans.py`: SHA256 `7d55a62b2b13c6be86e3e79c27f6b7eea54578bca15eb554f36dd9b9abb91348`.
- Tests V3 `tests/test_reviewed_sentence_spans.py`: SHA256 `422828eb5abefa1b8ad9d676c31db1ff3e72b078e10b314ffef18fde6eb5d162`.
- Contrato nuevo `CONTRATO_AUTOR_CONSUMIDOR_FRONTERAS_V3_2026-09-27.md`: SHA256 `c709e4c9229f518058ed4ba2244a6129daf4ed8760408a31c88cb9fa5170c91a`.

Se conservó el snapshot exacto de código V2 ya fijado por el revisor, `fixtures/consumidor_fronteras_v2_66db11c_20260927.py`, SHA `66db11c8fcb359ca5e162ebec2d31a9b99d750e735677f7f00ac29282854f574`. Antes de editar se copiaron por `apply_patch` tests y contrato íntegros a `fixtures/test_reviewed_sentence_spans_v2_e03fbce_20260927.py` y `fixtures/contrato_consumidor_fronteras_v2_c6a9cfe_20260927.md`, con SHA respectivas `e03fbcefaea5f35f42a6928da386c76abf25dbc32a8ff0b7d0eb5106daa6abf7` y `c6a9cfeb6618d554de0aba683ee85ee1258288c7e0394c9b4e3aa87959cf0fb5`.

No se editaron V1, su fallo autoral, los dictámenes previos, sus evidencias ni las fixtures ajenas. `delta_fronteras_v2_66db_a_v3_7d55_20260927.patch` conserva el diff exacto de código y tests frente a los snapshots V2. Segmentador y sus tests preexistentes siguen en `f6f808cf1102901616ca8e77984f4c4e5db11493d902169b0e35ca334f1f3854` y `9d1a9545f7f2bd39e436de7c9d451eec4fc3551a65f65a354c015d43f5264296`.

## Defecto y reparación acotada

La revisión ajena demostró que `Se analizaron spp. [C-001] Otro resultado. [C-002]`, con elección `corte`, podía dejar `[C-001]` como span independiente; S y BN reproducían el mismo defecto. La cita no se prestaba necesariamente a la tercera oración: la NC es que se separaba del tramo precedente. Comprobar sólo que el grupo estuviera íntegro no bastaba.

V3 conserva la composición exacta de elecciones y añade una guarda posterior, sin normalizar o mover los cortes. Para cada grupo nominal completo, `_postposed_anchor` busca hacia atrás la posición del terminal precedente, atravesando únicamente espacios, cierres y grupos nominales contiguos (incluidos sus enlaces). Si hay esa posición formal, el span que contiene íntegra la cita debe contener también el terminal. De lo contrario se rechaza la propuesta completa con `Cita pospuesta separada del tramo precedente; requiere propuesta compatible nueva`.

No se elige `abreviatura` por cuenta del revisor ni se fusiona una unidad de sólo-cita. Una propuesta que se rechaza necesita una propuesta compatible nueva y revisión exacta; V3 no rescata firmas de decisiones incompatibles. Las citas iniciales o inline no se asignan a una proposición anterior por mera proximidad. La guarda es de pertenencia formal de citas pospuestas, no validación del soporte científico ni de la aplicabilidad de densidad.

Los arreglos previos de carreras/identidades no cambian. Tampoco cambian el catálogo del segmentador, el esquema de los expedientes o las elecciones ya suministradas. El contrato V3 explicita la condición adicional; no se ha reescrito ningún expediente real para acomodarla.

## Comprobaciones autorales observadas

Corrida registrada: `python3 -m unittest tests.test_reviewed_sentence_spans tests.test_content_trace_sentence_boundaries`, **77 tests, cero fallos/errores, 8.131 s**, entre 2026-09-27T19:14:24Z y 19:14:32Z. Una corrida preliminar también pasó en 8.089 s; no sustituye a la registrada.

Los tres métodos nuevos incluyen 21 combinaciones de C/S/BN, cadenas, enlaces Markdown y cierres (`»`/negrita), con positivo de fusión explícita y rechazo del corte incompatible; tres casos de citas iniciales diferenciadas; y una comprobación de que el último grupo de una cadena conserva el terminal del tramo previo, no se ancla arbitrariamente a otra cita. Las propuestas rechazadas se comparan antes/después para comprobar que no se modificaron silenciosamente.

A las 19:14:32Z se reejecutaron **sólo los tres contraejemplos** usando `Case` de la fixture ajena original `740e7381…`, sin modificarla ni usar la factoría autoral para construirlos: los tres se rechazan por la nueva guarda y las propuestas quedan idénticas. Es una **reejecución autoral**, no dictamen del revisor original. No se llamó a su `main`, no se cambió su guarda `CODE_SHA` fijada a V2 y no se afirma haber reejecutado los otros 96 casos de aquella revisión.

Una primera envoltura autoral para registrar esa reproducción falló por buscar `SEGMENTER` en el módulo equivocado (`AttributeError`), antes de ejecutar los tres casos. Se corrigió sólo esa envoltura a `mod.mod.SEGMENTER`, sin alterar consumidor, tests ni fixture ajena. El incidente se conserva en `EVIDENCIA_AUTOR_CONSUMIDOR_FRONTERAS_V3_2026-09-27.json`; no se inventaron horas del intento que no registró su salida final.

La evidencia contiene UTC reales, hashes antes/después de todos los objetos, salida de unittest, los tres rechazos y sus límites. La captura del universo de densidad entregada previamente permanece ligada a su fotografía independiente; esta corrección no adjudica sus 226 bloques ni sus 44 diagnósticos sin C.

Pendiente: reinspección ajena de V3 y de su interacción completa con el catálogo. No se toca el segmentador, `corpus_io`, Makefile, prosa o datos reales, y no se presenta `make verify` como aprobado.

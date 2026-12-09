# Reinspección independiente de dependencias explícitas — V2

Revisor: `/root/revision_residuales/candidatos_editoriales`. Autor del cambio: `/root`. Rama: `codex/cierre-plan-pendiente`. Ejecución propia: **2026-09-27T16:09:34Z–16:09:40Z**. Adjudicación: **2026-09-27T16:10:12Z**.

**Dictamen: CONFORME_ALCANCE_REPARACION_TECNICA** para DEP-EXPLICITA-01 y DEP-EXPLICITA-02 en la versión exacta examinada. La conformidad no se extiende a correcciones científicas S10, celdas, firmas, disposiciones aún pendientes ni al cierre de `make verify`. Los dos NO_CONFORME de V1 permanecen intactos como historia de la versión anterior.

## Versión y evidencia

| Artefacto | SHA-256 |
| --- | --- |
| `scripts/build_atomic_cell_claims.py` | `f0aca797c4fa2ae0f9deaa374ac55b3e45cb8326f9fa478e23a68132f1c71ba3` |
| `tests/test_build_atomic_cell_claims.py` | `0eacd8e10332f7dc92f3b5e63e178dccc6449909b53e0abc68c1efb21ba18fc6` |
| Evidencia propia V2 | `abc754e5c5cfb5da1234340b7cfc170db33e7fb366343e623bd45b75b74a93b8` |
| Probe propio V2 | `1768807ca628c54d53b693c652b10d066511a611ac6eb6178cfff4ff94147faf` |
| CSV de dictámenes V2 | `f421d212299f38f4af1d7f4ff7344a098001f81aabcd5026e65ac4f15fece95e` |

Nombres completos: `evidencia_independiente_dependencias_celda_explicita_v2_2026-09-27.json`, `probe_independiente_dependencias_celda_explicita_v2_2026-09-27.py` y `dictamenes_independientes_dependencias_celda_explicita_v2_2026-09-27.csv`. El snapshot `snapshot_build_atomic_cell_claims_f0aca797_2026-09-27.txt` conserva exactamente los bytes del código revisado y su mismo SHA. El probe V1 sigue con `156faf23a8404df3afa59908802fe30670216c1102ea17bbe93737cecc702f97`; no fue editado.

## DEP-EXPLICITA-01: precedencia reparada

Se repitieron los cuatro casos que fallaron: table-06 tabla 2, table-06 tabla 3 y las dos condiciones nominales S435. La corrección ficticia ligada que escribe sólo C032 produce ahora `sintesis(C-032)`, `n/a; dependencias canónicas C-032` y Fuerza baja, sin S49/S435 prestadas, sin C1983/C028 del contexto ni BN115 de fila. Los cuatro casos adicionales con C999 ausente se rechazan explícitamente.

La prioridad de `exact_dependencies` precede a las excepciones fijas, y la validación de existencia de las dependencias ya no queda dentro de una sola rama. Se conserva BN010 cuando aparece en la celda corregida. Los rangos ascendentes incluyen interiores; las autocitas, rangos invertidos y dependencias ausentes siguen bloqueados.

Las condiciones C2472/C2489 aisladas son pruebas internas de precedencia, no autorización para corregir positivos residuales. En dos pipelines nuevos que sí incluyen esos IDs en la historia residual, sus correcciones sin disposición se rechazan. La corrección residual C2708 con C explícita y sin revisión también sigue fallando. No se encontró evasión de la puerta independiente mediante una referencia C escrita.

## DEP-EXPLICITA-02: captura y catálogo reparados

El constructor consume los bytes capturados de objetivos, correcciones, tablas, catálogo C, manifiesto y definición. La lista de archivos del catálogo se fija y se compara de nuevo; la relectura final contrasta contenido e identidad de archivo. No basta con volver a leer exclusivamente C15 o los soportes de disposiciones residuales.

El probe nuevo reutiliza sólo la infraestructura ficticia del probe independiente V1, no fixtures del autor. Ejecuta **22 intercalaciones nuevas**: once mutaciones, cada una antes de consumir el catálogo y durante la generación de celdas:

- alta de CSV no citado y alta con una C duplicada;
- baja de CSV no citado y baja del archivo de soporte;
- renombre conservando cantidad de archivos;
- reemplazo por un archivo de bytes idénticos;
- symlink del archivo y del directorio del catálogo;
- cambio semántico de Fuerza;
- cambio semántico temporal y restauración de bytes (ABA);
- intercambio de contenido entre archivos conservando sus nombres.

Las 22 fueron rechazadas. En el caso ABA anterior al catálogo se verificó además que la Fuerza consumida fue `baja`, procedente de la captura, nunca la `desconocida` intermedia. La restauración posterior de los bytes no elude la guarda de identidad. Los dos ataques de V1 contra C032 fuera de C15, antes aceptados, ahora fallan.

Esto verifica el alcance de estabilidad durante la construcción. No se presenta el constructor como una transacción global ni como un bloqueo frente a un escritor externo que actúe después de devolver los payloads. No se inventa una garantía de concurrencia ilimitada a partir de un conjunto finito de intercalaciones.

## Invariancia, determinismo y límites

Se ejecutaron **49 escenarios propios**: los 21 de V1 sobre código nuevo, las 22 intercalaciones, cuatro faltantes de dependencia en ramas fijas y dos controles de positivos residuales. Todas las salidas se guardan con su clase de error o payload. Los objetivos históricos de las fixtures permanecieron idénticos; no hubo aprobaciones científicas ficticias.

Dos construcciones de una misma fixture dieron bytes idénticos sin modificar entradas. Tras materializar sólo sus outputs en `/tmp`, una tercera construcción dio exactamente el mismo resultado: punto fijo idempotente. En el repositorio vivo, dos `build()` adicionales también coincidieron entre sí y con C15/manifiesto: **816 objetivos, quince correcciones actuales, cero correcciones con C propia**. Se conservaron los bytes de objetivos, correcciones, mapeo y todos los CSV de afirmaciones inspeccionados.

La regresión disponible se reejecutó: `python3 -m unittest tests.test_build_atomic_cell_claims tests.test_residual_semantic_dispositions tests.test_remediate_trace_residuals`, **60 tests, 8.006 s, OK**. El constructor vivo sin `--write` declaró las 816 atómicas exactas. Esas regresiones complementan la revisión; no constituyen por sí solas su dictamen. No se ejecutó aquí la suite global ni se declaró `make verify` cerrado.

No se alteraron implementación, tests del autor, canon, fuentes, revisiones reales ni V1. El estado técnico `REVISADA` del manifiesto continúa acompañado por la nota de rerevisión ajena pendiente; esta revisión no lo convierte en conformidad científica. Las nuevas celdas S10 necesitan propuestas exactas y revisión independiente de contenido antes de cualquier cierre científico.

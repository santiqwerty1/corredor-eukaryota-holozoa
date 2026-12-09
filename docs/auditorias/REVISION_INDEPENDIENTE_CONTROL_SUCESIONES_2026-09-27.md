# Revisión independiente del control documental de sucesiones

Dictamen: **CONFORME al contrato técnico acotado declarado**. No certifica conservación del original, autenticidad de fecha, autorización, atomicidad, ciencia ni cierre del protocolo completo.

Revisor `/root/revision_residuales/candidatos_editoriales`; autor `/root/inspeccion_relojes`; UTC real `2026-09-27T16:48:36Z`; rama `codex/cierre-plan-pendiente`. No participé en la implementación ni edité código, canon o firmas. Esta revisión es distinta de la del DAG de síntesis.

## Objetos exactos

- `scripts/check_claim_successions.py`: `e2ebc93da039cacca0ce23be4a444ae1e8c84abd3289119991cb1050593b8e80`.
- `tests/test_check_claim_successions.py`: `a4b65d71319d92540ab340a79951a80512d0be3e394df750650240e178f6e59b`.

Se leyeron completamente ambos archivos y el protocolo de sucesiones. Los hashes inicial y final coinciden.

## Qué se verificó

El verificador lee todos los CSV del catálogo, incluso no usados, anidados o con sufijo CSV mayúsculo. Rechaza entradas no regulares, symlinks en archivos/directorios y cabeceras/anchuras/identidades inválidas. El registro exige los cuatro campos exactos y serialización UTF-8, comillas y LF.

Comprueba existencia de retirada y sustitutas, la terna glosa/tiene_estado*/superada de la retirada, destinos explícitos sin duplicación/rangos/autocita, mención en Afirmación u Objeto y ausencia de ciclos. Exige inscripción de todos los registros que presentan esa terna; no reclasifica automáticamente las demás proposiciones históricas o superadas.

Las sucesiones encadenadas conservan los eslabones originales. El algoritmo no aplana la historia ni sustituye destinos de forma silenciosa. Las referencias en Motivo o subcadenas como C-0020 no sustituyen la mención explícita C-002.

Captura bytes e identidad del sistema de archivos y revalida pertenencia y huellas del catálogo. No escribe ni utiliza reloj/red/Git en producción. No constituye un bloqueo transaccional; su declaración no garantiza que los archivos permanezcan inmutables después de retornar.

## Adversarios propios

El probe independiente ejecutó **43 escenarios** sobre directorios temporales propios:

- Casos válidos, registro vacío con/sin retiradas, destino ausente todavía reservado, retirada ausente/reutilizada como ciencia o síntesis, registro duplicado y autocita.
- Siete variantes inválidas de gramática de destinos, incluidas grafía no canónica, dígitos de anchura completa, separadores y espacios.
- Tres formas de mención falsa/subcadena, fechas inválidas o placeholder y motivo vacío.
- Cadena/diamante, intermedio sin inscripción, ciclo distante, CSV ajeno duplicado/anidado, cabecera de CSV no usado, FIFO y symlink del catálogo.
- **13 interposiciones concurrentes reales**: altas/bajas/renombres antes de capturar, después de validar y durante relectura; reemplazo de inode con bytes idénticos; edición/restauración ABA; cambio de bytes; modificación de una entrada ya releída al leer otra. Todos los casos exigidos fueron rechazados.

Además, **120 grafos de sucesión** se cotejaron contra una clausura transitiva booleana propia, semilla 8809; las decisiones de ciclo concordaron. El CLI produjo bytes idénticos desde /tmp con tres PYTHONHASHSEED y no modificó los CSV del fixture.

Se repitieron los **29 tests disponibles**, todos pasan en 0.782 s. No se usan sus expectativas como reemplazo de las pruebas independientes anteriores.

## Límites comprobados, no promesas ampliadas

Se incluyó deliberadamente un motivo que menciona un archivo histórico inexistente y una fecha del año 9999. El script los acepta y conserva `historial_original=NO_VERIFICADO_POR_ESTE_CONTROL`, `aprobacion_cientifica=false`. Esto es coherente con su contrato explícito de calendario/sintaxis, **no acredita historia ni fecha auténtica**.

Por tanto, esta conformidad no permite cerrar la exigencia de conservar íntegro el original, verificar su hash y procedencia, fechar la transición realmente aplicada ni revisar sus sustitutas. Esas obligaciones del protocolo permanecen y requieren los expedientes y verificaciones independientes correspondientes. Un motivo no vacío no es evidencia.

El script vivo devuelve exit 0, una sucesión y 2838 C, con los mismos indicadores de no aprobación. Sólo se registró C681; no se trató la propuesta C1581 como transición ya aplicada.

En el estado inspeccionado no se encontró llamada a check_claim_successions desde Makefile, validate, audit_full o build_atomic_cell_claims. **El cableado operativo posterior sigue pendiente**; no se afirma que el nuevo control forme ya parte de make verify. Tampoco sustituye la prohibición de usar tombstones como premisas científicas, examinada separadamente en el DAG.

## Evidencia propia

- Probe `probe_independiente_sucesiones_2026-09-27.py`: `c3b8d51410cddf160b0c9d831dfc8459133b799de1a15ccfd38cb91aa62f7080`.
- Evidencia `EVIDENCIA_INDEPENDIENTE_CONTROL_SUCESIONES_2026-09-27.json`: `735378bbff5079a58aaa967d600f21f37cda5edc16d7bdb5fcad9296b0181774`.
- Dictámenes `dictamenes_independientes_control_sucesiones_2026-09-27.csv`: `1a7be8f026d8ecfeb076efaa1f7f7a2215b83ad15ec5b477dab87dd1311e8aff`.

Ejecución propia: 2026-09-27T16:47:38Z. Las únicas escrituras son fixtures ficticias temporales y estos artefactos nuevos. No se fabricaron revisiones científicas ni se modificó la propuesta/implementación del autor para acomodar los adversarios. No se encontró bypass de este contrato acotado.

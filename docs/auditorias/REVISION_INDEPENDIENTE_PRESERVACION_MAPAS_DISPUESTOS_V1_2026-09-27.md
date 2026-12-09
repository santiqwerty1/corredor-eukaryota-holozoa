# Revisión independiente V1: preservación de mapas dispuestos

Revisor `/root/revision_residuales/candidatos_editoriales`. Dictamen UTC **2026-09-27T17:42:08Z**. Rama `codex/cierre-plan-pendiente`.

**NO_CONFORME: falta comprobar existencia y unicidad del mapa por disposición.** Se preservan resultados favorables de los otros aspectos. Este rechazo no afirma evasión de make verify ni adjudica ciencia.

## Objetos congelados

- `scripts/remediate_trace_residuals.py`: `6b266f63aa4c275e120fee4d4fe5571ded5fe531b83b96bf8082cc2f945601b2`.
- `tests/test_remediate_trace_residuals.py`: `078788112ecce51aa1c5a2ca7c751f559b52dddc180ccf62788531563b19897f`.
- Informe autoral leído: `ENTREGA_AUTORAL_PRESERVACION_MAPAS_DISPUESTOS_2026-09-27.md`, SHA `c82fbfc6d18b89854b3d0814888776718284057afaa078f15c6900df77f7d23b`.
- Probe propio: `probe_independiente_preservacion_mapas_dispuestos_v1_2026-09-27.py`, SHA `0b909f9ec01d58e5e312e2d5cafa0396b94ca4adaa803a0a8613c4b687b28c14`.

Leí el helper, su llamada real dentro de build, la carga/revalidación de disposiciones y los consumidores posteriores. La llamada recibe las disposiciones validadas antes del bucle y se conserva la revalidación final. No sustituye esa puerta.

Al retirar en memoria sólo el helper extraído y restaurar el bucle original se obtiene exactamente `85dfdc2db6e85ee2d4344321e4bfae7059a6f46a490a1d5b9f767e4a244d71c4`, antecedente autoral. No cambiaron consultas, POSITIVE_CLAIMS, carga de firmas ni otras ramas de este archivo. Esta comprobación no vuelve a aprobar BN455 ni sus resultados.

## Adversarios propios y hallazgo

Ejecución **17:41:53Z**: 54 casos sobre identidades/contenidos de mis seis mapas adjudicados, más 200 comparaciones con el bucle previo, semilla 2472331.

De los 54 casos, 18 estados preservados y 18 contenidos/huellas erróneos responden correctamente. Los otros **18 casos** —tres tipos repetidos en seis identidades— son aceptados incorrectamente:

1. `rows=[]`: disposición asignada, ningún mapa.
2. Una fila de mapa con número de fila vecino: ninguna coincidencia con la identidad dispuesta.
3. Dos copias idénticas de la fila exacta: dos coincidencias, ambas conservadas.

El helper construye lookup de residuales e itera sólo filas presentes del manifiesto. Así, sólo exige contenido/hash exactos **si** encuentra alguna coincidencia; no comprueba cardinalidad de esa relación. Ejemplo nominal: C2708, tabla43, fila 7, campo de comparación genómica. La evidencia incluye los seis objetos completos y salidas, no sólo una afirmación de fallo.

Son ensayos unitarios de la precondición local con un sentinela explícito para representar que el caller ya devolvió disposiciones; **no se falsificó una firma científica ni se declaró que el sentinela fuese aceptado por el loader**. El defecto es demostrable en el helper independientemente de esa puerta: incluso una disposición válida no garantiza que el mapa exista o sea único. No se afirma que pase los controles posteriores de trazabilidad/constructor.

Reparación necesaria: para cada disposición recibida, exigir exactamente una fila con su identidad; cero o más de una deben fallar, sin inventar un mapa. Después mantener la exigencia de contenido/hash y preservación íntegra. La presencia no debe convertirse en aprobación de ciencia, estado o apoyos.

## Resultados favorables conservados

- Con una fila exacta se conservan todos los campos, incluidas notas, apoyos y estados REVISADA/PENDIENTE_REVISION_INDEPENDIENTE/NO_CONFORME; no promoción.
- La segunda aplicación sobre los seis mapas exactos es idéntica.
- Contenido antiguo, hash antiguo o ambos provocan rechazo.
- **200 casos** sin disposición dan salida idéntica al bucle anterior, incluida una fila no residual intacta.
- **88 pruebas disponibles** repetidas, exit 0, 14.322 s. No detectaban la carencia de cardinalidad local; no sustituyen los adversarios propios.
- Huellas de código, tests, mapa canónico, registro de disposiciones y adjudicación independiente de mapas: intactas.

## Alcance y conservación

No modifiqué código autoral, canon, propuestas, fuentes ni registros de firmas. No revisé otra vez ciencia de los soportes. No ejecuté ni certifiqué un pipeline final sobre todos los lotes; éste es el dictamen técnico del delta fijado. La nueva versión que repare la cardinalidad necesitará reinspección; este V1 y su NC no deben sobrescribirse.

Evidencia: `EVIDENCIA_INDEPENDIENTE_PRESERVACION_MAPAS_DISPUESTOS_V1_2026-09-27.json`. Dictámenes nominales: `dictamenes_independientes_preservacion_mapas_dispuestos_v1_2026-09-27.csv`.


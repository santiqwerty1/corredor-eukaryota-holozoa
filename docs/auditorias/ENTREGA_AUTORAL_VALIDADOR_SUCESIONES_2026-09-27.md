# Entrega autoral del validador de sucesiones

Autor: `/root/inspeccion_relojes`. UTC de emisión: **2026-09-27T16:35:09Z**.
Rama comprobada: `codex/cierre-plan-pendiente`.

Esta entrega implementa un control documental, **no constituye revisión
independiente ni aprobación científica**. No se han modificado datos canónicos,
fuentes, Makefile, otros scripts, dictámenes ni sucesiones existentes.

## Objetos fijados

- `scripts/check_claim_successions.py`: SHA-256 `e2ebc93da039cacca0ce23be4a444ae1e8c84abd3289119991cb1050593b8e80`.
- `tests/test_check_claim_successions.py`: SHA-256 `a4b65d71319d92540ab340a79951a80512d0be3e394df750650240e178f6e59b`.

El contrato operativo y sus límites están documentados en la cabecera del
script. El archivo de sucesiones mantiene exactamente cuatro columnas. El
control rechaza esquema, serialización, identidades o cardinalidades inválidas,
duplicados, destinos ausentes, autocitas y ciclos. Exige la terna
`glosa / tiene_estado* / superada` para la retirada y cobertura inversa de todas
las filas con esa terna. Las demás afirmaciones históricas no se reclasifican.
Las sustitutas deben aparecer explícitamente en Afirmación u Objeto del
registro retirado; una mención en Motivo no suple esa representación.

Las cadenas de sucesión conservan los eslabones inscritos: el programa no
aplana ni reescribe la historia. La fecha se comprueba como instante UTC válido
en formato exacto; no se presenta como prueba de ejecución. El motivo debe
estar presente, pero no acredita la conservación del original. El protocolo no
especifica un formato de archivo histórico para comprobarlo automáticamente:
el resultado declara `historial_original=NO_VERIFICADO_POR_ESTE_CONTROL` y
`aprobacion_cientifica=false`.

## Ensayos ejecutados por el autor

`PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tests.test_check_claim_successions tests.test_claim_dependency_graph -v`

Resultado: **39 pruebas correctas**, de las cuales 29 pertenecen al archivo
nuevo y 10 al módulo de dependencias de raíz. Las 29 propias incluyen
subcasos de fechas inválidas, esquema, cadenas de 1499 sucesiones, diamante,
ciclo, cobertura inversa incluso con CSV vacío, CSV no utilizados y anidados,
symlinks, FIFO y cambios de membresía/bytes/identidad durante las capturas y
relecturas. El ensayo de CLI usa otro directorio de trabajo y tres valores de
`PYTHONHASHSEED`, con salida idéntica. Los ensayos usan catálogos ficticios y
directorios temporales; no son dictámenes sobre afirmaciones reales.

La ejecución viva de sólo lectura encontró **2838 C y una sucesión**, C-681.
El CSV de sucesiones leído tenía SHA-256
`0844073c7b8750d3def69eb9ef8acf8e79dbc2ec1c44dcfb073200abfab0d0fa`.
No se han inscrito C-1581 ni las particiones prospectivas de S10. Esta ejecución
comprueba sólo las invariantes documentales indicadas.

El control vuelve a leer todos los CSV canónicos, incluidos los no utilizados
por las sucesiones, y comprueba membresía y metadatos de identidad. Rechaza
también cambios de una entrada ya releída mientras se lee otra. **No es un
bloqueo transaccional del sistema de archivos ni promete estabilidad después
del retorno.** No utiliza reloj, red ni Git, y no ofrece modo de escritura.

## Pendiente

Revisión técnica adversaria independiente y decisión de integración por raíz.
No se ha alterado ninguna puerta para que este control sustituya validadores,
revisiones científicas o evidencia de conservación del original.

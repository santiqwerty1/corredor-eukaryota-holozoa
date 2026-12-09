# Reinspección independiente V2: cardinalidad de mapas dispuestos

Revisor `/root/revision_residuales/candidatos_editoriales`. Dictamen **2026-09-27T17:50:52Z**. Rama `codex/cierre-plan-pendiente`.

**CONFORME TÉCNICO LIMITADO**: corregida la carencia de existencia/unicidad observada en V1. No se reescribe la NC anterior ni se aprueba integración/ciencia global.

## Objetos exactos

- Remediador: `87ec861f175946c51bea6f3cde9b9cf9e3ddf3ede5dfe0aaed57df612dd2f037`.
- Tests: `fc97cafa73b5a358a67849c24e4e699d9f13f2bada53594ba6851f606bb8a971`.
- Adenda autoral leída: `ADENDA_AUTOR_PRESERVACION_MAPAS_DISPUESTOS_V2_2026-09-27.md`, SHA `337e30dfdc61c4184a6a2e5efc8c74dae9458755216e6d04364f296be00256ab`.
- Probe propio nuevo: `probe_independiente_preservacion_mapas_dispuestos_v2_2026-09-27.py`, SHA `36095f0a14dbf287d4546a8635140a5011b8d5b509a72dbcd1196e12ddc81a61`.

Leí el delta real y su llamada dentro de build. Eliminar exclusivamente las tres adiciones del contador en memoria reproduce exactamente todo el remediador V1 `6b266f63aa4c275e120fee4d4fe5571ded5fe531b83b96bf8082cc2f945601b2`. Se exige una coincidencia por cada disposición recibida, no una suma agregada; una desconocida permanece en cero y falla. Contenido/hash y preservación íntegra permanecen iguales. El contador no promueve estados ni juzga los apoyos.

## Pruebas independientes

Ejecución propia **17:50:39Z**:

- Repetí el probe V1 **sin editarlo**. Sus **54 casos** cumplen ahora la expectativa: las 18 aceptaciones indebidas antiguas (ausente/vecina/duplicada por cada una de seis identidades) son rechazos. Continúan los 18 controles de estado intacto y los 18 rechazos de contenido/huella.
- Los **200 casos**, semilla 2472331, sin disposición siguen dando exactamente el resultado del bucle original.
- **16 casos adicionales**: disposición desconocida, residual dispuesto omitido, colisión entre identidades, orden inverso válido, omisión y duplicado de cada una de las seis filas dentro del conjunto completo. Todos cumplen su expectativa; el orden no concede ni retira una coincidencia.
- Pipeline CSV propio en directorio temporal: serializar seis mapas, leerlos, llamar al helper real, materializar y repetir. Bytes idénticos las tres veces, SHA `b48121236e294384451bf94aa68334eb3a82c283c22726b4b0a749b12957b130`. No se escribió canon.
- Cotejé el orden de llamada de build: al inyectar un rechazo sentinela en la puerta previa de disposiciones, el helper no se ejecuta. Es prueba de propagación/orden, **no prueba de que un sentinela sea una disposición validada ni revisión de firmas**. Las pruebas de la puerta real siguen siendo separadas.
- **89 tests disponibles**, exit 0, 12.699 s, como regresión suplementaria.

La evidencia registra hashes antes/después intactos. No se modificaron propuestas, mapas canónicos, disposiciones o firmas. El fixture unitario que representa disposiciones recibidas no constituye una adjudicación científica.

## Alcance y pendientes

Se conserva el mapa único exacto sin modificar apoyos, estado o nota. Cero o múltiples filas no producen un mapeo fabricado: falla el remediador. Ése es el cierre nominal de MAP-DISP-CARDINALIDAD, no una aprobación del resto del pipeline.

No se ha atribuido a 87ec el ensayo conjunto autoral que se ejecutó con 6b. El pipeline propio anterior es el ciclo de mapas, **no un build global con todas las fuentes/disposiciones integradas**. Siguen pendientes el ensayo conjunto sobre este código, las derivadas C2705/2706/2707 y futuras adaptaciones de tests al corpus final. No se declara make verify pasado ni se reabre ciencia intacta.

Evidencia `EVIDENCIA_INDEPENDIENTE_PRESERVACION_MAPAS_DISPUESTOS_V2_2026-09-27.json`; CSV `dictamenes_independientes_preservacion_mapas_dispuestos_v2_2026-09-27.csv`. V1 continúa inmutable.


# Preservación de mapas nominales en el remediador

Autor `/root`; fijación UTC 2026-09-27T17:38:08Z. Pendiente revisión técnica ajena. No se escribe canon ni se aprueba el contenido de un mapa.

- `scripts/remediate_trace_residuals.py`: SHA `6b266f63aa4c275e120fee4d4fe5571ded5fe531b83b96bf8082cc2f945601b2`.
- `tests/test_remediate_trace_residuals.py`: SHA `078788112ecce51aa1c5a2ca7c751f559b52dddc180ccf62788531563b19897f`.
- Antecedente en la captura independiente BN455: SHA `85dfdc2db6e85ee2d4344321e4bfae7059a6f46a490a1d5b9f767e4a244d71c4`.

El bucle anterior del manifiesto sobrescribía `nota_adjudicacion` con la plantilla histórica para todas las celdas residuales. Esto incluye C2612 y las seis celdas S240/S352 cuyos mapas nominales ahora excluyen los contenedores retirados; sus notas adjudicadas no son aquella plantilla. El constructor atómico preserva correctamente esos mapas y no debe reponer una nota ajena.

La modificación extrae ese bucle a `_remediate_manifest` y añade una única rama para C con disposición ya validada por `semantic_dispositions()`: exige que el mapa presente exactamente contenido y huella nuevos y conserva todos sus campos, incluido su estado, apoyos y nota. Un mapa antiguo o con hash incorrecto produce error; no se fabrica un mapeo nominal. Esto no declara conformidad de las C del mapa: sus controles posteriores siguen siendo necesarios. Las celdas sin disposición mantienen exactamente la asignación histórica de contenido, huella y nota; las celdas no residuales permanecen intactas.

No se toca la puerta de firmas, autor/revisor, evidencia primaria, 408 negativas, dos positivos, consultas, inventario, generador BN ni validación posterior de estabilidad. El nuevo helper sólo recibe del `build` las disposiciones que ese cargador ya ha verificado. No se promueve automáticamente PENDIENTE o NO_CONFORME a REVISADA; conservar esos estados tampoco los aprueba.

Se ejecutaron 88 tests de remediación, disposiciones y constructor: exit 0, 13.542 s. Nuevas pruebas: preservación íntegra y segunda aplicación idéntica con tres estados; rechazo de contenido antiguo, hash antiguo o ambos; preservación de campos no intervenidos en la rama histórica y de una celda vecina no objetivo. Los fixtures aislados de la puerta de disposiciones continúan probando firmas y soporte; el helper no sustituye esa puerta.

Falta revisión independiente y ensayo real sobre la integración completa de los lotes. Estas pruebas no equivalen a make verify ni certifican ciencia. La ejecución BN455 anterior sigue siendo evidencia de aquellas consultas realizadas con sus bytes de código originales; no se reescribe ni se le atribuye este parche futuro.

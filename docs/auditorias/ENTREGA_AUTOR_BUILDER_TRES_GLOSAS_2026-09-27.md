# Implementación autoral nominal: tres glosas Perkinsela

Autor `/root`. Sin escritura científica canónica ni aprobación propia.

Código `scripts/build_atomic_cell_claims.py`: SHA-256 `84d60b0fbbe3882bb5159510fa2b6eba37c5760f700a791d83044dbb52cb255c`.
Tests `tests/test_build_atomic_cell_claims.py`: `32046f8226b81e815a0d3fa429c751d3f8fd40b8cdaa78a231ef06b75832c19d`.
Base técnica revisada: constructor `760892c34f00ff582223fcf08e48a6cf46adf2dbd2a3cb65f9da6aa459bbe066`.

Se añade `_perkinsela_documentary_claim`, que fija los doce campos de las tres filas de la propuesta7315 revisada documentalmente por otro agente. Se exige hash completo del target (JSON Unicode ordenado compacto **con LF final**), identidad real de fila y contenido real exacto de la celda. No consulta catálogo, fuerza, fuentes o BN de otras columnas. No valida por sí mismo la ejecución de búsquedas ni adjudica ausencia.

El único cambio en `_generated_claim` frente a760892 son dos líneas después de la prioridad de correcciones con C propias y de C2472: derivar C2705/2706/2707 al helper nominal. Las ramas generales y guardas anteriores no cambian. La prueba de comparación contra f0 exige exactamente las ramas nominales especificadas.

Se añaden cuatro pruebas: igualdad de las doce columnas bajo metadatos ajenos, rechazo de mutación de cada campo target, rechazo de identidad/valor real alterado y prioridad de corrección con C propia (incluido rechazo de inexistencia). La ficción de AtomicSnapshotTests usa correcciones explícitas con C029 para estas tres identidades, como ya hacía para C2472; no se falsea identidad ni se parchea la guardia.

## Ejecuciones reales y errores preservados

- Primera corrida:93 tests,9.539s,11 fallos y35 errores. Error autoral de contrato de hash: el helper calculaba sin LF frente a hashes con LF. Se corrigió sólo la serialización nueva; código provisional15f685 no es candidato.
- Segunda corrida:93 tests,9.481s,11 fallos y21 errores. El código84d60 pasaba los casos nominales y el corpus vivo, pero la ficción de AtomicSnapshotTests no tenía las identidades nominales. Se adaptó sólo su preparación con correcciones propias explícitas; tests4cd45 eran provisionales.
- Tercera corrida: `python3 -m unittest tests.test_build_atomic_cell_claims tests.test_residual_semantic_dispositions tests.test_remediate_trace_residuals`: **93 tests,13.403s,exit0** sobre código84d60/tests32046.

No se han integrado todavía las72altas ni retiradas. El ensayo conjunto prospectivo sobre estos hashes y el remediador87ec sigue separado. Faltará adaptar dos expectativas antiguas del corpus (816 filas todas activas y quince correcciones) cuando se materialice el lote, con control nominal de retiradas y nuevas correcciones; no se eliminan esas pruebas. Requiere revisión técnica independiente.

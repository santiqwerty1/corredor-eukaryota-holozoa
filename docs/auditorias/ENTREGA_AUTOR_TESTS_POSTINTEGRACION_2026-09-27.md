# Adaptación estricta de expectativas al lote integrado

Autor `/root`,2026-09-27. Código de producción intacto84d60/87ec. Tests anteriores32046f8226b81e815a0d3fa429c751d3f8fd40b8cdaa78a231ef06b75832c19d; nuevos5fb4c802e6aa5fe2643878eb5921391efed2c626863421931b2309da1cd99717.

Se conserva exactamente el parche aplicado en `fixtures/delta_tests_32046_a_5fb4_20260927.patch`. Sólo modifica dos métodos. No elimina casos ni excepciones de rechazo.

- De816targets históricos, nueve IDs nominales son ahora retiradas. Se exige el conjunto exacto, igualdad íntegra con la fila canónica, terna glosa/tiene_estado*/superada, sustitutas nombradas y presentes en el mapa, y ninguna retirada como soporte. El mapa debe conservar su fila completa. Las807activas mantienen las aserciones literales y todas las816 conservan Fuente no vacía/estado revisado. Se añade igualdad de bytes de ambos payloads con los archivos actuales.
- Se exigen40correcciones exactas: las15anteriores y25IDs nuevos explícitos. Las14antiguas de criterio y C2783 conservan sus expectativas anteriores. Las25nuevas conservan contenido/huella rechazados y todos los otros campos originales del target, verificando además hash del nuevo literal. No se presenta esa comprobación mecánica como una nueva revisión científica.

Ejecución real posterior a la materialización: `python3 -m unittest tests.test_build_atomic_cell_claims tests.test_residual_semantic_dispositions tests.test_remediate_trace_residuals`,93 tests,16.851s,exit0. Está solicitada revisión ajena del delta y de las aserciones mediante adversarios propios. No se declara la suite global ni make verify cerrados.

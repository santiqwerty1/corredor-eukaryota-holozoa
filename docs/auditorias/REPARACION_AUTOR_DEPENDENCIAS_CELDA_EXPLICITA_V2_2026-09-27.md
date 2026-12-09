# Reparación autoral V2 de dependencias explícitas de celda

Autor: `/root`. Registro: 2026-09-27T16:07:45Z. No es una revisión
independiente ni una aprobación científica. El rechazo V1 se conserva intacto.

## Objetos fijados para reinspección

- `scripts/build_atomic_cell_claims.py`: SHA-256
  `f0aca797c4fa2ae0f9deaa374ac55b3e45cb8326f9fa478e23a68132f1c71ba3`.
- `tests/test_build_atomic_cell_claims.py`: SHA-256
  `0eacd8e10332f7dc92f3b5e63e178dccc6449909b53e0abc68c1efb21ba18fc6`.

## Reparaciones que el autor somete a revisión

1. El soporte exacto de una corrección tiene precedencia sobre las cuatro
   excepciones históricas de fuente fija S49/S435. Sus C se validan, se conservan
   como dependencias y determinan la fuerza. Una corrección residual sigue
   necesitando la disposición independiente específica; citar una C no la sustituye.
2. Se captura el conjunto completo de CSV del catálogo C, no sólo `15.csv`.
   Objetivos, correcciones, tablas, catálogo, manifiesto y definición de predicado
   se consumen desde los bytes capturados. Al terminar se comprueban membresía
   fresca, contenido e identidad del archivo. Altas, bajas, renombres, reemplazos
   y symlinks no pueden pasar por la captura original. Un cambio intermedio
   restaurado no puede aportar al catálogo bytes distintos de los fijados.

Se añadieron regresiones sobre fixtures explícitamente ficticias de 816 objetivos,
con el constructor y consumidor residual reales, y sin firmas científicas fingidas.
Incluyen precedencia de las cuatro ramas, dependencias ausentes, cambios de fuerza
fuera de C15, alta y baja de archivos usados y no usados, renombre conservando
cantidad, reemplazo con bytes idénticos, symlink y cambio-restauración antes de
leer el catálogo. Las pruebas comprueban también igualdad de dos construcciones
y ausencia de escrituras sobre sus entradas.

## Evidencia autoral y límites

- `python3 -m unittest tests.test_build_atomic_cell_claims tests.test_residual_semantic_dispositions tests.test_remediate_trace_residuals -q`:
  60 pruebas, 8.319 s, OK.
- `python3 -m unittest discover -s tests -q`: 355 pruebas, 27.300 s, OK.
- `git diff --check -- scripts/build_atomic_cell_claims.py tests/test_build_atomic_cell_claims.py`:
  sin errores.

Estos resultados no declaran que `make verify` pase, no integran las propuestas
S10/S240/S352 y no cierran las dos no conformidades de V1 por decisión del autor.
La reinspección se encargó a `/root/revision_residuales/candidatos_editoriales`
con las dos huellas anteriores. No se alterarán esos objetos durante su revisión.

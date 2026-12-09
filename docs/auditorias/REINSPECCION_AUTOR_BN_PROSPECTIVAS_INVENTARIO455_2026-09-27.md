# Reejecución autoral prospectiva de las 408 consultas BN

Autor ejecutor: `/root/inspeccion_relojes`. Informe emitido a
`2026-09-27T17:11:10Z`, en `codex/cierre-plan-pendiente`.

**Las 408 consultas conservan cero coincidencias literales; los dos positivos
históricos permanecen positivos.** No se integraron las filas BN455, no se
escribieron fechas canónicas y esto no es una revisión científica independiente.

El experimento completo se ejecutó entre `17:04:19Z` y `17:10:14Z` del
2026-09-27. Primero se llamó a `remediate_trace_residuals.build()` real, de
`17:04:21Z` a `17:05:59Z`, sin error. Produjo 30 payloads; únicamente los siete
CSV BN difieren de sus versiones vivas. Las diferencias nominales de sus 408
filas se limitan al universo `451→455` y su hash. No se aplicó ningún payload.

Después se repitieron las 410 consultas mediante comparación directa de los
tres componentes normalizados en cada artefacto, cotejando cada resultado con
`ExactCooccurrenceIndex.count`. Las 408 negativas tienen fecha individual real
entre `17:06:43Z` y `17:10:11Z`. Los positivos son C2472 (3 artefactos) y C2489
(5); la evidencia enumera los nombres exactos y las horas de ambos. No hubo
resultado divergente, positivo nuevo ni ampliación de `POSITIVE_CLAIMS`.

## Objetos fijados

- Fixture nuevo `fixtures/reinspeccion_autor_inventario455_20260927.py`:
  `6670b988f5c5da207ef24a375e143d919a020c601ab5ccca8dd4abc9f02bb150`.
- Código consultado `scripts/remediate_trace_residuals.py`:
  `85dfdc2db6e85ee2d4344321e4bfae7059a6f46a490a1d5b9f767e4a244d71c4`.
- Censo histórico de 410 residuales:
  `8a33be0a189a42fe8a6c4b14ae5e36aa8df9da89aa312c045c6fd99de3c3f355`.
- Inventario455:
  `3750d9fa24ff5e6ed83d6a0a1fa088498d669380579671c6bfb899d03986956f`.
- Evidencia JSON `evidencia_autor_bn_prospectivas_inventario455_2026-09-27.json`:
  `59d3e858816917022a04630a5b870151ebc74b1de1d88306d4c83b9cdaed6b05`.
- CSV de ejecuciones `ejecuciones_autor_bn_prospectivas_inventario455_2026-09-27.csv`:
  `dc73e98141377beec010cf50724238ae1ac43853af1986ddc8487ccffa3d0696`.

El JSON conserva **cada fila viva451 íntegra y cada fila prospectiva455
íntegra**, con sus hashes JSON canónicos; no llama integrada a la segunda.
Cada fila previa coincide además con el hash registrado en la evidencia451.
Los payloads completos quedan identificados por ruta/hash antes/después; las
filas BN permiten reconstruir y cotejar exactamente la futura integración.
Las copias duraderas JSON/CSV se materializaron mediante `apply_patch` y se
compararon byte a byte con las salidas nuevas del experimento en `/tmp`.

## Snapshot y límites

Se capturaron bytes, identidad de archivo y membresía de todo `data/`,
`docs/secciones/` y `scripts/` (sin cachés Python), y los 455 artefactos de
`fuentes/`. La captura final coincide con la inicial; hay una segunda relectura
de entradas y un último barrido de identidad de fuentes. El inventario451 se
reconstruyó excluyendo sólo las cuatro altas declaradas por la integración,
con el hash anterior exacto. No se modificaron canon, fuentes, disposiciones,
constructores congelados ni evidencias previas.

Esto no es un bloqueo transaccional ni garantiza un estado posterior. Antes
de aplicar, el integrador debe comprobar de nuevo las entradas y los payloads
contra esta evidencia. Las fechas del CSV describen la ejecución ya realizada
sobre el universo455 y la fila prospectiva, **no una inscripción canónica
preexistente**. La inscripción posterior debe mantener esa distinción.

El método histórico decodifica bytes UTF-8 con errores ignorados, normaliza
mayúsculas/blancos y busca coocurrencia literal; no extrae texto PDF, no hace
OCR y no busca equivalencias semánticas. Por ello estos ceros no prueban
ausencia científica, no invalidan evidencia positiva leída en un suplemento y
no rehabilitan los valores rechazados. BN557/BN558 quedan fuera del lote. Las
disposiciones científicas y sus revisiones nominales continúan por su contrato
separado. No se declara cerrado ningún control, censo o segunda revisión, ni
se afirma que `make verify` pase.

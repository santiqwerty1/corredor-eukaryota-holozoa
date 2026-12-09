# Cotejo independiente de la materialización del lote 1617

Revisor: `/root/verificacion_fuentes_nuevas`, sin autoría de la ejecución canónica. Captura efectiva: **2026-09-27T18:19:01Z–18:19:12Z**, rama `codex/cierre-plan-pendiente`. No se escribió canon ni se aplicó ningún payload. La quietud solicitada se liberó después de fijar la captura; cambios posteriores, incluidas las cinco correcciones editoriales de § anunciadas por raíz, no forman parte de este estado.

Dictamen desglosado: **coincidencia exacta de los 49 archivos materializados; NO_CONFORME para el consumo cronológico del lote**. No se confunde identidad de bytes con aceptación por todos los consumidores.

## Evidencia y procedimiento

Partí de mi copia prospectiva anterior en `/tmp/revision-plan-final-independiente-r2-20260927.v34AyZ/corpus_prospectivo`. Verifiqué sus 49 hashes contra mi evidencia fijada antes de integrar, SHA256 `2d703b7278d8d90637d8e6079f58477de2ae1b0b57c688656d96afb58b1198e0`. Sobre esos bytes, en memoria, apliqué exclusivamente las tres filas C-2705/C-2706/C-2707 de la propuesta `7315db…`, la adenda G `67a064…` y el reemplazo de las 14 fechas ficticias de ensayo por la fecha efectiva de inscripción **2026-09-27T18:10:53Z**. C-681 y su fecha histórica permanecieron intactas.

El resultado coincide byte a byte con los 49 archivos vivos y con los hashes de después del diario autoral `MATERIALIZACION_LOTE_NOMINAL_1617_2026-09-27.json`, SHA256 `659b93f672bd03602b6289a7beaa452dfe7142dc5b7ed311b85269ec4480ad55`. Los 49 hashes de antes también coinciden con mi prueba anterior, incluidos los 13 destinos históricos entonces ausentes. La identidad del plan sigue siendo `6ef599428bda97cb4062340cdac7a26a3d2dc07ec5aa2da68e31dd45dcaa52fc` (JSON compacto con LF).

La evidencia cruda nueva contiene 6958 comprobaciones: 6955 conformes y tres flags. Archivo `cotejo_independiente_materializacion_1617_NC_2026-09-27.json`, SHA256 `f340c80c68c2e15ceab96f56ee3ba2976f927c948948c8461eab0efec2e3b040`, idéntico al original temporal. Fixture propia `fixtures/cotejo_materializacion_independiente_1617_20260927.py`, SHA256 `d3f24958cb54f1a17bf63abbee46002a0f8d91a6f4b15c98ebb37e57f252faf1`. No se alteró este resultado al clasificar los flags.

## Cobertura material comprobada

- 2910 C únicas; 72 altas continuas C-2839–C-2910, sin renumeración; hashes de cada alta iguales a los del prospectivo revisado. Las tres glosas posteriores son sus filas exactas, sin cambios adicionales.
- 15 sucesiones, incluidas C-681 anterior y 14 nuevas; sólo estas últimas reciben el UTC efectivo. Trece CSV históricos completos, siete originales y seis proyecciones nunca canónicas separadas; C-1581 original íntegra. El consumidor real de sucesiones acepta las 15, pero no prueba por sí mismo la historia original: la preservación se apoya en el cotejo independiente anterior y sus mismos bytes ahora integrados.
- 14 disposiciones: ocho S10 y seis de otros expedientes. Se rehasharon evidencias, firmas y artefactos primarios; objeto/huella/autor/revisor/fecha coinciden, y cada C soporte conserva la huella firmada. El consumidor real de disposiciones carga exactamente 14. No se reemiten las firmas ni se presenta este cotejo como segunda revisión de las ocho firmas científicas previas de este mismo agente.
- 54 mapas del prospectivo cotejados contra contenido y hash de las celdas vivas. Esto no equivale a que toda etiqueta de base semántica haya sido aceptada por `build_content_trace`: el autor ha anunciado una propuesta separada de siete mapas, todavía ajena a esta captura.
- 494 BN únicas, con las 408 filas del lote iguales a las efectivamente consultadas sobre el inventario 455. Las 2065 filas cronológicas anteriores se conservan, y las 816 agregadas coinciden con las dos pruebas nominales de 408 consultas cada una; todas sus horas preceden a la inscripción. No se reejecutaron las consultas en este cotejo ni se elevó cero léxico a ausencia biológica.
- 528 fuentes en A y acceso, con índices iguales; impactos recalculados desde todas las 2910 C mediante parser propio contrastado con el contrato canónico. El CSV entero de acceso coincide con el prospectivo que ya preservaba los 526 metadatos ajenos a S517/S563. Sin placeholders.
- 455 artefactos de fuentes con los mismos nombres, tamaños y hashes que la ejecución independiente anterior; inventario SHA256 `3750d9fa24ff5e6ed83d6a0a1fa088498d669380579671c6bfb899d03986956f`. Relecturas de los archivos inspeccionados e identidades finales estables durante la captura.

## NC-MAT-CHR01 — duplicación del registro cronológico activo

El consumidor real `audit_chronology.load_search_dates` devuelve **408 errores** para las filas CSV **2475–2882** de `data/auditoria/fechas_ejecuciones_bn.csv`. El registro integrado conserva dos metadatos para cada misma pareja `(clave_bn, huella_fila_bn_sha256)`: la ejecución autoral y la independiente. Sus fechas y pruebas son genuinas y distintas, pero el contrato vivo de `_load` exige unicidad de esa pareja y rechaza íntegramente el registro si existe cualquier error. Las 2881 filas no constituyen, por ello, un registro activo válido.

No es un fallo de los resultados de consulta ni justifica borrarlos. Tampoco autoriza debilitar la unicidad, escoger silenciosamente la última fila, fingir otra huella o cambiar una hora. La reparación debe preservar por separado el registro completo y ambas pruebas reales y representar el metadato activo conforme al contrato; necesitará propuesta, cotejo y addendum propios. Esta NC permanece abierta en este informe. Mi ensayo prospectivo anterior no había ejecutado este consumidor cronológico y, por tanto, no lo había aprobado: allí sólo se había cotejado la ligadura de cada hora con su prueba.

## Dos diferencias fuera de 49 clasificadas, sin borrar el resultado inicial

El fixture detectó además diferencias en `data/apendices/H_recuento_control.csv` y `data/tablas/19/claims-19.csv` respecto del snapshot antiguo. Raíz había anunciado la regeneración de derivados fuera de las 49 rutas antes de la captura. A las **18:21:53Z** ejecuté en lectura `corpus_io.control_csv_payload()` y `build_section19_claims.build()`: sus bytes son exactamente los ya capturados para ambos archivos. Son ocho filas de recuento H y tres vistas de C-1188/C-1197/C-1199 regeneradas; no nuevas proposiciones canónicas ajenas al lote. El flag inicial demasiado amplio se conserva y se clasifica mediante evidencia separada, no se transforma en un cambio científico oculto.

Evidencia de clasificación: `clasificacion_independiente_dos_derivados_postintegracion_2026-09-27.json`, SHA256 `eebb24db18b98cf11640c71993e58f96ec45e22d7de1e0956df3c6523521c5e4`; ocho comprobaciones, cero fallos. Los recuentos H no se interpretan como aprobación semántica ni como cierre de controles. Queda un único incumplimiento de consumidor demostrado por esta captura: NC-MAT-CHR01.

## Límites e independencia

La justificación de G no se autoaprueba: este agente escribió su adenda mecánica. Se comprobó su materialización exacta y la huella del cotejo ajeno de raíz `COTEJO_INDEPENDIENTE_ADENDA_MECANICA_G01_2026-09-27.md`, SHA256 `9ba7a2ddc28e76400ee35e15c3204ecd6b01737f6e987dac459cca7c5d477a06`. La fe de nomenclatura de las glosas se cerró separadamente contra la versión fija `2b2cfe…`; la firma original `764594…` y los rechazos anteriores permanecen intactos.

No observé retrospectivamente el orden físico de escritura de los 49 archivos. «Históricos primero y sucesiones último» consta en el diario del autor; este informe prueba el estado final, no convierte ese orden declarado en observación independiente. No se aprueban código integral, punto fijo, derivados ajenos a esta captura, censos C/S, segundas revisiones globales, 210 controles ni `make verify`. Las comprobaciones tampoco garantizan una transacción frente a modificaciones posteriores.

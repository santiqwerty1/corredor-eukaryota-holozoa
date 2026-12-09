# BN134: lectura primaria nueva, sin integración

Revisor: `/root/inspeccion_relojes`. La captura UTC y las huellas completas están en `CHECKPOINT_BN134_LECTURAS_7_2026-09-27.json`. Conserva la lectura S235 anterior en el checkpoint6, no la reescribe.

Recuperé la versión publicada de Lind et al. (2018), *Genomes of two archaeal endosymbionts show convergent adaptations to an intracellular lifestyle*, DOI10.1038/s41396-018-0207-9, y el suplemento DOCX desde el editor. Ambos permanecen exclusivamente en `/tmp/bn134-primary-20260927.FNs6zF/`; no tienen todavía clave S ni forman parte del inventario vivo.

## Positivo delimitado para tabla43, fila5, C2697/BN466

Supplementary Table1 separa dos magnitudes que no deben intercambiarse:

| Organismo/cepa | Longitud de ensamblaje publicada (bp) | Tamaño genómico estimado publicado (bp) |
| --- | --- | --- |
| Methanobrevibacter sp. NOE, de Nyctotherus ovalis | 1,923,477 | 2,007,341 |
| Methanocorpusculum sp. MCE, de Metopus contortus | 1,697,696 | 1,772,055 |
| Methanobrevibacter arboriphilus DH1 = DSM1125 | 2,445,031 | — |
| Methanocorpusculum labreanum Z | 1,804,962 | — |
| Methanocorpusculum bavaricum DSM4179 | 1,702,624 | — |

Las filas comparadoras están identificadas como parientes de vida libre en la tabla; no son estados ancestrales. Se transcriben unidades originales sin calcular razones. Table5 corrobora los tamaños de ensamblaje de los dos simbiontes y distingue genoma amplificado unicelular agrupado (NOE) de genoma reconstruido desde metagenoma (MCE). Ambos son borradores de alta calidad, no cromosomas completos cerrados. Table1 publica completitud estimada `0.96`; no la confundo con fracción del genoma perdida.

El texto principal, Results §Methanogenic endosymbiont genomes undergo pseudogenization, primer párrafo, afirma que **ninguno de NOE/MCE mostró reducción significativa del tamaño** frente a sus comparandos libres. Sí identifica pseudogenización y pérdida de funciones. Es indispensable conservar esa distinción, también al resumir el antecedente S235.

Este soporte cubre **dos asociaciones nominales**, no todos los ciliados metanógenos. La recuperación positiva necesita C atómicas nuevas, incorporación auditada de los dos artefactos y disposición revisada que preserve BN466 como consulta histórica. No es una coincidencia literal retrospectiva de la antigua celda ni autoriza cambiar aquel resultado.

## Límites que permanecen

- No se localizó una edad numérica de cada adquisición en los pasajes leídos. «Reciente», veinte años entre muestreos, fechas editoriales y longitudes de ramas no se convierten en antigüedades.
- Las proteínas potencialmente secretadas son predicciones en genes del simbionte: no EGT al núcleo ni demostración de importación de regreso. C2698/BN467 no se resuelve con esos recuentos.
- Los experimentos de eliminación con BES y la facultatividad se atribuyen a trabajos anteriores. No son experimentos nuevos de Lind2018 ni prueban facultatividad universal.
- El texto y la tabla discrepan en densidades codificantes (NOE63% frente0.61, MCE78% frente0.79, entre otras). No se armonizaron; no se usan para la propuesta de tamaños.
- Table1/5 fueron inspeccionadas como celdas del XML interno del DOCX, no mediante renderizado visual. Se conservan encabezados y filas; las futuras afirmaciones exclusivamente tabulares requieren la advertencia y revisión humana previstas, sin inventar página física.
- Beinart2018, sobre Methanobacterium CSS/Heterometopus, sigue pendiente de lectura primaria. No se le atribuyen los valores de NOE/MCE.

La evidencia conserva las filas canónicas actuales, pasajes, método de extracción, URLs exactas, hashes del HTML/DOCX y su miembro `word/document.xml`, así como los fallos de acceso anteriores a la descarga exitosa. No se editó canon ni se aprobó el caso completo o BN134.

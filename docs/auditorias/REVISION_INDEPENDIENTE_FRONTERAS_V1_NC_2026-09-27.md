# Consumidor de fronteras V1: revisión independiente no conforme

Revisor `/root`, sin autoría del módulo ni de sus tests. Versión inspeccionada: `scripts/reviewed_sentence_spans.py`, SHA `fc640bcbd7a2a5be20d82320203cbf0a7ce13f6d39457437191a5f105f5b7444`. Se leyeron el módulo completo, los tests y el contrato autoral. El segmentador permanece en `f6f808cf1102901616ca8e77984f4c4e5db11493d902169b0e35ca334f1f3854`.

La fixture propia `fixtures/revision_raiz_fronteras_v1_20260927.py` crea expedientes expresamente ficticios en directorios temporales. No ejecuta la factoría de tests del autor y no adjudica bloques del corpus. La corrida real de las 18:47:59Z produjo ocho resultados: el caso válido pasa, pero siete adversarios que deben rechazarse también pasan. Evidencia íntegra en `EVIDENCIA_INDEPENDIENTE_FRONTERAS_V1_NC_2026-09-27.json`.

## NC-FRON-01: cambio de entrada durante la última relectura

`_Inputs.verify` recorre sus archivos una sola vez. Al releer la última nota contextual, una escritura sobre la prosa ya releída permite devolver un bloque aprobado aunque el contexto actual haya cambiado. La misma ventana admite cambiar y restaurar los bytes de prosa (ABA), o cambiar el código del segmentador ya releído. Los tres casos devuelven un bloque sin error; se verificó que la mutación ocurrió durante la segunda lectura de la nota, dentro de la verificación, no después del retorno.

La limitación razonable frente a escrituras posteriores al último chequeo no cubre esta ventana concreta. Hace falta un barrido final de identidades sobre todas las entradas, como el ya revisado en el consumidor teleológico; el aislamiento final sigue siendo necesario. No se pide prometer transacciones del filesystem.

## NC-FRON-02: identidades y motivo pendientes aceptados

El esquema acepta `autor_texto=PENDIENTE`, `autor_propuesta=n/a`, `revisor=desconocido` y `motivo=pendiente` en cuatro casos separados. Las huellas de propuestas y expedientes son coherentes en cada fixture: el problema no es una alteración sin firmar, sino que no se ha aportado identidad o fundamento nominal real. El texto no vacío y la desigualdad entre cadenas no bastan para esos marcadores explícitos de ausencia.

Se debe rechazar este conjunto acotado de marcadores ausentes/pendientes, sin pretender que una lista léxica autentique identidades o pruebe lectura. La evidencia contextual y la revisión humana independiente continúan siendo indispensables. El resto de campos y guardas no debe relajarse.

No se edita código, prosa ni revisiones reales desde este dictamen. El autor comunicó además un fallo en su test final por expectativa incorrecta de mensaje; es separado de estas reproducciones. La revisión ampliada y la integración permanecen pendientes. No se cierra densidad, ciencia ni `make verify`.

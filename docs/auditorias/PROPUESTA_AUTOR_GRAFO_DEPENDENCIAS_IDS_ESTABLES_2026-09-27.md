# Dependencias de síntesis con IDs estables: propuesta técnica

Autor `/root`, 2026-09-27T16:32:50Z. Implementación pendiente de revisión
independiente; no es aprobación del corpus ni de sus nuevas dependencias.

## Requisito y conflicto comprobado

El usuario autorizó conservar IDs y dar claves nuevas a las proposiciones que
sustituyan filas no atómicas, actualizando sus consumidores. Las C científicas
nuevas quedan después de algunas síntesis existentes. `validate.py` y AF131
rechazaban esas dependencias únicamente porque el número de la premisa era
mayor. Renumerar para satisfacer ese orden contradice la política de identidad
estable y alteraría referencias y expedientes históricos.

Se sustituye ese indicador indirecto de no circularidad por una comprobación
explícita del grafo completo de dependencias declaradas en Atribución. No se
suprimen comprobaciones de existencia, sintaxis, unicidad, fuentes, huellas,
localizadores, cobertura, independencia ni revisión. Tampoco se autorizan
correcciones residuales sin disposición. AF121/AF120 y las referencias narrativas
no se modifican en este lote; las contraafirmaciones mantienen su contrato.

## Implementación y objetos fijados

| Archivo | SHA-256 |
| --- | --- |
| scripts/claim_dependency_graph.py | 4da57a10628df5e56d76264b5680ea28385518d0fbff55b4efa0d0a4314759af |
| scripts/validate.py | bcd9ee70fb2a252ccd3e696a4de3cfe3273d7a809bcd7949661963903a797950 |
| scripts/audit_full.py | 7c6dfc4cb9a2d7a0d8e203c50c64d520ad4eea0f8a2951d59d528673cecbfdb3 |
| tests/test_claim_dependency_graph.py | 1a0f0859698963e784235e47e6c0f86926fa2d3a0d78bfd6f12cbec3d1fc499b |
| tests/test_audit_full.py | 9679166979bcb92398638fd6bae6d163894bd8cc07208288c8f2e79416ab8bb5 |

El analizador conserva la gramática estricta de síntesis y expande interiores
de rangos. Rechaza IDs duplicados, referencias ausentes, autocitas, atribuciones
inválidas y ciclos de cualquier longitud. El recorrido es iterativo para no
depender del límite de recursión. Añade rechazo de una premisa que sea un
registro glosa/tiene_estado*/superada: la identidad conservada no puede ocupar
el lugar de la proposición científica que la sustituyó. No reclasifica otras
glosas ni infiere dependencias desde citas o texto narrativo.

AF131 conserva referencias ausentes y autocitas; AF133 identifica ciclos y
AF134 registros retirados utilizados como premisas. El control de secuencia C
continúa separado e intacto. `validate.py` consume el mismo grafo completo,
además de sus comprobaciones anteriores de esquema y contenido.

## Pruebas autorales, no dictamen

- 50 pruebas focales pasan en 0.662 s. Incluyen los 4096 grafos de cuatro nodos
  sin autocitas cotejados contra un oráculo independiente por eliminación
  topológica; también se comprueba invariancia al invertir el orden físico.
- Hay casos explícitos de autocitas, rango con interior ausente, rango invertido,
  duplicados, solapamientos, sintaxis inválida, diamante acíclico, ciclo separado,
  registro retirado y cadena/ciclo de 4000 nodos.
- Los nueve casos iniciales y la integración AF131/AF133/AF134 pasaron dentro
  de la suite de 368 pruebas (26.898 s), antes de añadir el caso exhaustivo.
- El catálogo vivo de 2838 C no presenta incidencias bajo este grafo.
- `validate.py` mantiene fallo por `manifest.json desactualizado`; no se ha
  regenerado para ocultar el estado pendiente y no se declara `make verify` verde.

El grafo sólo demuestra integridad estructural. Una dependencia acíclica puede
ser científicamente incorrecta y necesita el mismo cotejo primario y segunda
revisión que antes. La ampliación a IDs posteriores queda sometida a reinspección
técnica independiente y a la adjudicación científica de cada cambio concreto.

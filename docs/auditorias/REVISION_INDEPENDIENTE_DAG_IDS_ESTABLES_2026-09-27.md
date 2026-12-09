# Revisión independiente: DAG de dependencias e IDs estables

Dictamen: **CONFORME, limitado al delta técnico revisado**. No se aprueba la ciencia de una dependencia por ser acíclica, ni se declaran cerrados controles, sucesiones o make verify.

Revisor: `/root/revision_residuales/candidatos_editoriales`; autor: `/root`. Rama observada: `codex/cierre-plan-pendiente`. UTC real de dictamen: `2026-09-27T16:43:15Z`. No participé en la implementación ni modifiqué código, canon o firmas.

## Objetos fijos

- `scripts/claim_dependency_graph.py`: `4da57a10628df5e56d76264b5680ea28385518d0fbff55b4efa0d0a4314759af`.
- `scripts/validate.py`: `bcd9ee70fb2a252ccd3e696a4de3cfe3273d7a809bcd7949661963903a797950`.
- `scripts/audit_full.py`: `7c6dfc4cb9a2d7a0d8e203c50c64d520ad4eea0f8a2951d59d528673cecbfdb3`.
- `tests/test_claim_dependency_graph.py`: `1a0f0859698963e784235e47e6c0f86926fa2d3a0d78bfd6f12cbec3d1fc499b`.
- `tests/test_audit_full.py`: `9679166979bcb92398638fd6bae6d163894bd8cc07208288c8f2e79416ab8bb5`.

Se leyó la propuesta técnica y el módulo completo, validate completo, el consumidor audit_claims y sus dependencias de lectura/gramática, y los tests pertinentes. El diff frente a HEAD contiene además cronología y rangos S anteriores a este lote: esta revisión no les concede aprobación nueva por arrastre. Los cinco hashes permanecieron iguales antes y después de los adversarios.

## Contrato contrastado

Se sustituye sólo la condición «número anterior» de las síntesis por no circularidad explícita del grafo completo declarado en Atribución. Exigir una DAG es pertinente a IDs estables: un ID nuevo no equivale a una inferencia circular. Permanecen sintaxis, existencia, autocitas, unicidad y secuencia canónica; se rechazan ciclos y premisas con la representación glosa/tiene_estado*/superada.

El DFS iterativo no depende del límite de recursión. El recorrido y sus incidencias son deterministas respecto del orden físico. La gramática expande interiores de rangos y rechaza descendentes, duplicados y solapamientos. Ante claves duplicadas no elige silenciosamente una versión.

La detección de retirada está limitada a esa terna explícita de campos, no a cualquier mención documental ni a todo registro histórico. Las glosas ordinarias no se reclasifican mediante este mecanismo. Esto no reemplaza el contrato técnico de sucesiones ni prueba la validez científica de usar una glosa como premisa. Las revisiones semánticas y los consumidores especializados siguen siendo necesarios.

## Evidencia independiente propia

El probe nuevo ejecuta **29 casos a través de los consumidores reales**:

- `validate.main` sobre CSV e índice temporales. Sólo se aíslan construcción de informes, exportación, manifest y H para que errores ajenos no oculten la puerta examinada; no se sustituye dependency_issues.
- `audit_full.audit_claims` con AuditContext, índice y CSV reales en un directorio temporal.
- DAG con referencias posteriores, diamante, ciclo desconectado, ciclo a través del interior de un rango, autocita dentro de rango, interior ausente, rango descendente, solapamiento, seis formas malformadas, retirada directa/indirecta, duplicados y clave no canónica.
- Adversarios propios de AF120/AF121: cero/dos destinos, destino posterior, autocita y destino ausente siguen fallando. Un destino anterior correcto pasa. **No se amplió a contraafirmaciones la excepción de orden de las síntesis.**
- Las guardias de glosa bibliográfica AF203 y localizador propio AF202 permanecen activas.

El módulo aislado acepta una grafía C-0001 como coincidencia de su regex; los consumidores conservan su rechazo por secuencia canónica (AF103/validate). No se oculta esta separación entre gramática del helper y contrato del corpus.

Se contrastaron **780 grafos** de 2–14 nodos mediante un oráculo propio de clausura transitiva booleana, semilla 731209, distinto del DFS de producción y del oráculo topológico autoral. Todos concordaron sobre presencia de ciclos y dieron idénticas incidencias al permutar filas. Una cadena y un ciclo de **7000 nodos** pasaron sus expectativas sin recursión.

Estas pruebas se diseñaron y ejecutaron independientemente. También se repitieron los 50 tests disponibles de grafo, auditor y rangos S: 50/50, 0.664 s. Su éxito es evidencia adicional, no sustituto del probe ajeno.

## Comprobaciones vivas y límites

El grafo de las 2838 C vivas no presenta incidencias. Es integridad estructural, no conformidad científica.

`python3 scripts/validate.py` devuelve exit 1 por **manifest.json desactualizado**. La llamada viva a audit_claims conserva **AF110 en C2836 y C2837** por predicado personalizado inválido. Son problemas ajenos al delta DAG, no fueron corregidos ni descartados. No se afirma que audit_full completo o make verify pasen.

No se probaron aquí el nuevo consumidor de sucesiones ni la propuesta científica C1581 V2. Serán expedientes separados. No se modificó AF120/AF121, ninguna firma residual ni la obligación de disposiciones independientes.

## Artefactos y reproducción

- Probe: `probe_independiente_dag_ids_estables_2026-09-27.py`, SHA `9764a731ac5a97a69470e0a00a2613671f30140de21c5b12990e366311235811`.
- Evidencia: `EVIDENCIA_INDEPENDIENTE_DAG_IDS_ESTABLES_2026-09-27.json`, SHA `a27295d6cd4902e0b97f0da9ecdb0452a99c9b7f370858c9a530162414f15cea`.
- Dictámenes por objeto fijo: `dictamenes_independientes_dag_ids_estables_2026-09-27.csv`, SHA `39d03592192d6d1833601d124582e8401810f85d3936e9c22142b10f0b777f51`.

Ejecución del probe: 2026-09-27T16:42:07Z. Imprime JSON, crea y limpia exclusivamente fixtures ficticias temporales; no escribe canon. El primer intento preparatorio esperaba AF201 para una fuente sin localizador; el consumidor devuelve AF202 y se corrigió la expectativa del probe antes de fijar su evidencia. No se modificó el consumidor para hacer pasar el caso.

No se encontró un bypass del delta revisado en este alcance. La conclusión es técnica y nominal, no una firma global ni aprobación de las nuevas proposiciones científicas.

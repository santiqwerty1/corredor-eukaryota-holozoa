# Constructor de celdas: preservación de retiradas por sucesión

Autor: `/root/inspeccion_relojes`. Emisión UTC: **2026-09-27T16:54:13Z**.
Rama comprobada: `codex/cierre-plan-pendiente`.
Estado: **implementado por el autor, pendiente de revisión independiente**.

No he editado canon, fuentes, Makefile, targets históricos, propuestas fijadas
ni revisiones ajenas. El alcance productivo de esta entrega es únicamente
`scripts/build_atomic_cell_claims.py` y sus pruebas. El control de sucesiones
se entregó antes, por separado, y mantiene sus hashes.

## Versiones exactas

- Constructor previo: `f0aca797c4fa2ae0f9deaa374ac55b3e45cb8326f9fa478e23a68132f1c71ba3`, conservado en el snapshot independiente `snapshot_build_atomic_cell_claims_f0aca797_2026-09-27.txt`.
- Constructor nuevo: `d2cab0f00e523301130121e5842489c7fc2f0b3451d7734482f4677136ed6393`.
- `tests/test_build_atomic_cell_claims.py`: `93b12c560d899a9f5ec8eaed484c3dbcf903f5868d29a7839b2bdc1646da9187`.
- Validador consumido `scripts/check_claim_successions.py`: `e2ebc93da039cacca0ce23be4a444ae1e8c84abd3289119991cb1050593b8e80`.
- Pruebas de ese validador: `a4b65d71319d92540ab340a79951a80512d0be3e394df750650240e178f6e59b`.

La función `_generated_claim` queda **byte a byte intacta**: SHA del texto
devuelto por `inspect.getsource`, antes y después,
`7c275e80eb8594c6e8b052a7320288ab4707883825562710f555217f4036c19c`.
Una prueba de regresión fija esa invariancia. La propuesta científica V2 de
C1581 sigue fijada al constructor previo, reproducible desde su snapshot;
no se ha reescrito su evidencia para apuntar al nuevo código.

## Contrato de la rama de retirada

1. Se capturan el CSV de sucesiones y **todos** los CSV del catálogo C, incluidos
   los no utilizados y los de subdirectorios. El validador puro de sucesiones
   consume esa misma captura: no hace una lectura viva intermedia. Comprueba
   esquema, unicidad, terna de registro retirado, cobertura inversa, destinos
   existentes, autocitas, ciclos y UTC válida.
2. Los **816 targets y su secuencia histórica permanecen obligatorios**. Una
   retirada no omite comprobaciones de identidad de celda, contenido/huella,
   corrección enlazada al rechazo original, existencia del registro o ubicación
   en `15.csv`. No se elimina el target histórico ni se modifica su dictamen.
3. Un target retirado exige corrección ligada o disposición semántica consumida
   por la puerta existente. Debe tener un manifiesto **ya exacto del contenido
   corregido**, no la alternativa del hash histórico. Celda y manifiesto deben
   nombrar todas las sustitutas terminales y el mismo conjunto de C propias,
   sin C ausentes o retiradas. Los destinos explícitos del manifiesto no admiten
   rangos ni duplicados. Las cadenas se resuelven sólo para este cotejo de
   soporte; el CSV histórico no se aplana ni reescribe.
4. La fila retirada se copia **completa e intacta**, tenga o no el marker viejo.
   No se invoca `_generated_claim` para ella. Los registros retirados se excluyen
   del catálogo entregado a la generación de otras C: no pueden aportar ni
   dependencias ni una etiqueta de Fuerza a una proposición científica nueva.
5. Se conservan **todos los campos del manifiesto de retirada**, incluidos
   estado, base y nota. No se crea una revisión nueva ni se promueve un estado a
   REVISADA. Si falta el delta nominal exacto, la operación falla. Las celdas
   no retiradas conservan su comportamiento anterior.

Se rechazan asimismo identidades/huellas duplicadas del manifiesto, sin elegir
la última fila. La integración conserva la comprobación original de
disposiciones residuales; **C2612 no queda exenta de su disposición científica
independiente** por estar retirada o tener sucesión documental.

La relectura final coteja bytes e identidad, incluida la detección de cambios
que restauren los bytes anteriores. Se vuelve a comprobar la membresía tras la
relectura y se hace un barrido final de identidad para detectar alteraciones de
entradas ya releídas. Esto no constituye un bloqueo transaccional del sistema
de archivos ni promete inmutabilidad después de retornar.

## Ensayos del autor

`PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tests.test_build_atomic_cell_claims tests.test_check_claim_successions -v`

**77 pruebas correctas**: 48 del constructor y 29 del validador. El pipeline
ficticio conserva 816 targets; prueba retirada con/sin marker, no resurrección,
idempotencia tras escribir exclusivamente el fixture, cadenas, ciclos,
registro ausente, estado incorrecto, sucesión omitida, destinos inexistentes,
colisiones, manifestación histórica insuficiente, referencias incompletas,
premisas retiradas, corrección original errónea, contenido vivo cambiado,
secuencia histórica alterada, ubicación incorrecta, duplicados, CSV no usados,
symlinks y cambios/ABA durante captura y relectura. Las ficciones no representan
aprobaciones científicas.

`PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests`

**421 pruebas correctas**, 32.815 segundos, exit 0. Este resultado pertenece al
estado anterior a la incorporación de nuevos artefactos de fuentes anunciada
por raíz después; no se extiende automáticamente a esa integración.

Dos construcciones vivas adicionales, sin `--write`, resultaron idénticas entre
sí y a las salidas del constructor previo:

- Payload de C: `e5fa927ad150cec64bb2d49d1d6d32180d2a02f13d97fb324833174a796aceac`.
- Payload del mapeo: `bb4d26cd4bb6074a8d5cae5a2918cf220dd3bcfc11dddfcd7cf2d8b779ab5dc3`.
- Lista de los 816 IDs, SHA de `json.dumps(ids).encode()`: `a3ac951550729a5835795faf6d25ba42e8026b360870f84fe57847b00c5f8518`.

Se comprobaron hashes de los 16 CSV C, sucesiones, correcciones y mapeo antes y
después de esas dos construcciones: sin escrituras. El CSV de sucesiones leído
era `0844073c7b8750d3def69eb9ef8acf8e79dbc2ec1c44dcfb073200abfab0d0fa`;
correcciones, `5cfad5a16210d698f42d5a850e325ec9a441724ee8e9909741ec5928a180a270`.

## Límites y siguiente puerta

La validación documental no demuestra preservación del original, atomicidad,
fidelidad, independencia ni aprobación de las sustitutas. Los mapas exactos
que se reciban siguen sujetos a sus revisiones y validadores propios. No se ha
ejecutado ni declarado un cierre de `make verify`. La revisión independiente
de esta implementación y sus casos adversarios sigue pendiente; no se firma el
censo científico, los controles manuales o el cierre integral desde estos tests.

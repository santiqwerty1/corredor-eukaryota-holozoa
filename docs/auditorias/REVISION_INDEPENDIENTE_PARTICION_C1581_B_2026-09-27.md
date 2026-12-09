# Revisión independiente de la partición C1581 y reparaciones B

Dictamen del paquete: **NO_CONFORME**. Hay conformidades nominales científicas y documentales independientes, y dos nuevos expedientes científicos de disposición; no equivalen a integración aprobada.

Revisor: `/root/revision_residuales/candidatos_editoriales`. Autor revisado: `/root/inspeccion_relojes`. Rama observada: `codex/cierre-plan-pendiente`. Dictámenes nominales fijados en UTC real `2026-09-27T16:32:34Z`. No participé en la redacción de esta propuesta, no edité canónicos, fuentes, sucesiones, consumidores ni dictámenes previos.

## Objeto exacto y alcance

- Propuesta `PROPUESTA_AUTOR_PARTICION_C1581_B_2026-09-27.json`: `ba7c1615d7ca124c7c55f9893b79c1fb40de713df697d1a79e89edf434502c9f`.
- Evidencia autoral: `26c9d2188b52418978d6d2a00bb140229f0de1b243bb4ac51a1ceeefc19210a0`.
- Informe autoral: `9dcd8e1f24f43b8f9e9f62184b304a65cd3a2218fedc6a2c90d6affe42e84543`.

Se comprobaron las siete modificaciones C, dos altas, cinco reparaciones B, dos altas B, dos anclas históricas y cuatro anclas B con nueva huella C; historia, sucesión prospectiva, tabla54/fila7, dos mapeos, bloque narrativo, R0267, G y su proyección derivada. Se releyó §16 del mandato y el protocolo de sucesiones. La autorización del usuario para conservar la fila original íntegra y particionar la activa resuelve la elección editorial; **no demuestra la ciencia ni autoriza excepciones a los validadores**.

El censo de referencias expandió rangos C en CSV de afirmaciones, apéndices y tablas. Encontró C1581 en 12.csv/fila101, 15.csv/fila577, B/fila1437–1438, G/fila8 y tabla54/fila7. Se inspeccionaron también la prosa en sección12/línea257 y R0267/fila268. Este censo nominal no es un censo científico de todas esas filas ni de los 210 controles.

## Lectura primaria independiente

No se usó la conformidad del autor ni sus tests como evidencia científica. Se volvieron a leer:

- S240 XML: Par7, Par10 y Table1 completa con notas. Perkinsela: aproximadamente 9.5 Mbp, estimación nuclear; Bodo: 39.9 Mbp y cepa Konstanz, comparando de vida libre.
- S563 XML: Results §Comparative Analysis of Kinetoplastid Genomes y Experimental Procedures §§DNA Preparation and Sequencing/Genome Assembly. Confirma reconstrucción y herramientas: SGA, Velvet, SSPACE, Gapfiller, Image, ICORN y REAPR.
- S352 XML: §Gene repertoire of Capsaspora, párrafo hijo directo cuarto, y Methods §Gene family analysis completos.
- S352 PDF p.6: inspección visual de Fig.4 y leyenda íntegra, no inferencia desde OCR únicamente.
- S352 suplemento, Note5 §Other signal transduction systems, pp.95–96, incluida la continuación tras el salto de página.

El párrafo general S352 publica la negación de receptores/ligandos en ambos organismos. Fig.4 representa en gris punteado Patched, Dispatched, Hedge y Hog: ausentes en Capsaspora y presentes en Monosiga según la leyenda. El suplemento describe Hedge/Hog en proteínas distintas y limita las identificaciones en Capsaspora. La presencia de componentes no demuestra función de una vía completa; dominios en proteínas distintas tampoco refutan por sí solos la ausencia de un ligando completo.

Las extracciones nuevas y sus hashes están en la evidencia independiente. Normalización: colapso de blancos; SHA del texto normalizado sin LF. Las filas/objetos se hashean mediante JSON con claves ordenadas, separadores compactos, UTF-8 y LF final. Los artefactos binarios se hashean por sus bytes.

S563 y el suplemento se leyeron en las rutas /tmp declaradas. No se presume que ya estén incorporados a fuentes/. La imagen visual reinspeccionada fue `/tmp/S352-fig4-review-20260927.png`; su SHA está en la evidencia.

## Dictámenes nominales positivos y sus límites

Las cuatro sustitutas **C2843/C2844/C2903/C2904** son conformes en esta versión exacta: separan Monosiga/Capsaspora y receptores/ligandos, conservan los originales epistémicos y el alcance de anotación genómica. No añaden un consenso ni una ausencia universal. C2843 conserva la contraevidencia contextual C2850, y la lectura de C2844 no equipara dominio con ligando completo.

C1581 activa es conforme como glosa documental prospectiva de retirada, no como quinta afirmación científica. El CSV histórico propuesto produce exactamente la fila viva original; SHA de bytes `c287960ba0c3b408578a0c26dc620c0ed9b277473dffbcc3bb6ef6c316ac6e67`, SHA de fila `9bdb1a21bbf293aed15a0e5a71b4bc62ac893567a672da0f7a356d3fd3f0ce16`. El archivo todavía no existe: la operación documental deberá materializarse antes de su uso.

C2851 es conforme como enlace documental entre ese original histórico y C2843/C2845/C2850; no usa la glosa activa como premisa científica. C2850 conserva su texto y su hash, con contraste contextual, no negación absoluta de función.

C2839 y su nuevo Motivo son conformes: Gapfiller/Image cierran huecos, ICORN corrige bases y REAPR divide scaffolds en el método primario. 39.9 Mbp sigue siendo longitud de ensamblaje, no medida citométrica del genoma. Los cinco B son conformes nominalmente: los cuatro nombres aparecen ahora realmente en C2839, y HMMER se ancla a C2865. Se releyeron también las cuatro anclas conservadas de C2839 con su hash nuevo; no se transfirió la firma previa.

Las dos altas B de posiciones Capsaspora y las dos etiquetas históricas B de C1581 quedan justificadas por su mención literal. Estas últimas son anclas documentales, no prueba científica. No se inventaron hipótesis con nombre propio para completar E.

R0267 y G son conformes **sólo como redirección de referencias**: excluyen el tombstone y las glosas del conjunto de soporte científico. R0267 conserva CONTROL_DEFINIDO y PENDIENTE; no se aprueba su contenido completo. La proyección G no se materializa como INTEGRADO_Y_TRAZADO antes de la regeneración real.

## NC que impiden integrar el paquete íntegro

### PART-C2473-01: el objeto propuesto no es reproducible por su constructor

Fila propuesta SHA `ebb5d44c68f0d1297a8684a503de4698a86b8d5a2a8b485903cf4701832ce072`.

La propuesta cambia la celda límite, pero no aporta una corrección ligada al target histórico C2473. El valor nuevo no contiene referencias C propias. Una invocación pura de `_generated_claim`, simulando esa corrección sin escribirla, produce:

- `sintesis(C-1581)`, no las cuatro sustitutas;
- Fuerza desconocida, por el nuevo tombstone;
- Fuente, Motivo y Resolución diferentes de los propuestos.

Hay cinco campos distintos. Además, el Motivo manual propuesto elimina GENERATED_MARKER, que usa el constructor para separar preservadas y generadas. La revisión rechaza la fila propuesta completa, no el sentido conservador del límite.

Precisión respecto de mi aviso preliminar: **aquí no se incorpora el roll-up de otras glosas**, porque C2473 es anterior al umbral 2572. El préstamo reproducido es exactamente C1581. No se amplía el hallazgo más allá del resultado observado.

Reparación concreta: propuesta nueva con valor que cite explícitamente sus C científicas, corrección ligada al contenido/hash históricos, celda y fila exactamente generadas por el constructor vigente; reinspeccionar los nuevos bytes. No editar el target ni reescribir este dictamen.

### PART-C2852-02: Fuente de glosa incompatible con el contrato vigente

Fila propuesta SHA `633d0f0e22555a7fe44ce73de8de1eeab2b6c3027f97f3fc72a53dc9da6b9a92`.

La glosa documental es legítima y no afirma una ausencia biológica. Sin embargo, Fuente contiene S352, incluso dentro de «no nueva afirmación científica atribuida a S352». `audit_glosa_source_contract` rechaza exactamente esta fila.

Reparación concreta: mantener Fuente n/a y referencias documentales; situar el contexto bibliográfico en Motivo sin simular atribución expresa. Sincronizar también el párrafo de C2852 en la prosa. No cambiar el validador para tolerar ese token.

La adenda independiente anterior había aceptado el sentido documental y no detectó esta incompatibilidad de representación. Se declara aquí la nueva NC con hash nuevo; **no se reescribe ni se presenta como infalible el dictamen anterior**.

### Condiciones operativas adicionales, separadas de la ciencia

El probe usa un overlay en memoria, sin materializar canon, y reproduce:

- **AF131**: C2468 generada depende de C2843–2849 posteriores; C2708 de C2839; C2473 propuesta de C2843/C2844/C2903/C2904. `audit_full` exige anterioridad por posición, y Makefile lo llama.
- **AF120**: C2850 preservada tiene C2843 en Sujeto y C2845 en Objeto; el consumidor cuenta dos referencias aunque la relación contextual sea explícita.

No se autoriza suprimir estas puertas. Falta resolver expresamente la representación/contrato para mantener existencia, identidad, relaciones de dependencia y ausencia de ciclos, sin renumerar ni aceptar evidencia no revisada. Cualquier cambio de las filas requiere otra propuesta; cualquier cambio de consumidores requiere revisión técnica independiente.

El protocolo de sucesiones promete destinos presentes y ausencia de ciclos, pero el inventario por búsqueda de `sucesiones_afirmaciones|filas_sustitutas|fila_retirada` no encuentra consumidor en scripts/tests. `is_auditable_tombstone(C1581)` devuelve false porque exige una cadena literal del Motivo. `build_content_trace.validate_payload` sólo prohíbe nominalmente C681. Esto **no prueba una protección general** frente a sucesoras ausentes o nuevas glosas usadas como premisas. Se necesita un consumidor verificable; no basta añadir una etiqueta textual.

Los dos mapeos se presentan honestamente como no operativos. El criterio de tabla54 es semánticamente conforme sobre las cuatro posiciones y C2850, pero su estado pendiente no es operativo. El mapeo del límite depende de la C2473 rechazada. No heredar REVISADA ni relajar el consumidor para aceptar PENDIENTE.

## Disposiciones y preservaciones

Se emitieron **dos revisiones científicas nuevas**, no copias de las anteriores:

- C2708: disposición `8a9c2ddde587874adca4ed2e9e6fa139e53a913ae0790174425b2977d2704512`, tres componentes; revisión `revision_independiente_disposicion_c2708_particion_c1581_b_2026-09-27.json`, SHA `bb1fb445b855c6ed27307f75f45a5996a823588d2eb7e92adb3fb87c60e758be`.
- C2468: disposición `775775003059623ba0f1c2e817624a94d4f3d041148afefb0e995d000b2a6fda`, ocho componentes; revisión `revision_independiente_disposicion_c2468_particion_c1581_b_2026-09-27.json`, SHA `c97cf0141e6389a05fe77b665a26b0c6461f8e67a844fc66761bd706aa6c46ac`.

Ambos JSON cumplen localmente el contrato cerrado de revisión, la cronología real, independencia de identidades, cobertura exacta, fragmentos de hasta 25 palabras y representación de todos los artefactos. **No se ejecutó load como si las altas y fuentes propuestas ya existieran**, ni se afirma make verify conforme. Las limitaciones y la condición prospectiva constan en los propios JSON.

C2709, C2469, C2474 y C2475 conservan exactamente las disposiciones firmadas y todas sus C soporte. Ninguna usa C2851/C2852. No se las firma otra vez ni se traslada su firma a objetos distintos. La comparación se hizo aplicando base, adenda y propuesta en ese orden, no al revés.

C2472 permanece con hash `f06faa6e8ae298b2b30920ae443c60b4987bec03cef3ccf71f8623b0780d0d19`; esta comprobación no aprueba su ciencia por arrastre. BN329/330 preservan las consultas históricas, aunque sus celdas puedan sustituirse por evidencia científica. BN331/332 y sus huecos permanecen. Sus cuatro hashes vivos figuran en el CSV: cero coincidencias de consulta nunca se convierte en ausencia biológica.

La fecha de sucesión `__UTC_REAL_DE_INTEGRACION__` es deliberadamente prospectiva; no debe registrarse literalmente ni sustituirse por una fecha de esta revisión. Se fijará en la integración real.

## Evidencia propia y reproducibilidad

- Probe propio: `probe_revision_particion_c1581_b_2026-09-27.py`, SHA `85ccc492e80bd3b04d908c116fce7ce2eab17ed3d6e5565f37a9db5d23c0ecc3`.
- Evidencia: `EVIDENCIA_INDEPENDIENTE_PARTICION_C1581_B_2026-09-27.json`, SHA `0349b0d1423a8df0eb020ca53d521a6795452d3562f5ffa501a1d0d30d9a85ea`.
- 44 dictámenes/comprobaciones nominales: `dictamenes_independientes_particion_c1581_b_2026-09-27.csv`, SHA `b057bbc72cdf3985528bdd26805c33bdc1c5dfe12c5fcf2cbf1e845890396ca1`.

Ejecución registrada: 16:28:05Z. Revisión de disposiciones: 16:30:22Z. CSV final: 2026-09-27T16:32:34Z. El probe imprime evidencia y no escribe canon. Sus versiones preparatorias se corrigieron antes de fijar la evidencia; no se presentan ejecuciones fallidas de preparación como pruebas superadas.

No hay aprobación del paquete completo, de §16 global, del censo científico o de los 210 controles. Los derivados siguen pendientes de la integración autorizada y revisada y de su regeneración/validación posterior.

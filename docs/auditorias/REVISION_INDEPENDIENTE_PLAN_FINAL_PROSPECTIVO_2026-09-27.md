# Revisión independiente mecánica del plan final prospectivo

Revisor: `/root/verificacion_fuentes_nuevas`. Informe: `2026-09-27T17:52:25Z`.
Rama `codex/cierre-plan-pendiente`. No autoría del plan ni escritura canónica.

**NO_CONFORME**, por la diferencia nominal de traza G descrita abajo. El
resto de los controles ejecutados resulta conforme en su alcance mecánico:
15.809 de 15.810 comprobaciones. Esto no es un dictamen científico integral ni
una aprobación del punto fijo de los constructores o de `make verify`.

## NC-PLAN-G01 — proyección de destinos incompleta

El plan de 1.613 operaciones sobre 49 archivos propone modificar la fila
`material=repertorio preanimal` de
`data/auditoria/integracion_material_g.csv`. Su campo `destinos_narrativos`
omite `docs/secciones/001-00-0-convenciones-probatorias-y-taxonomicas.md`.
La ejecución real de `build_material_g_trace.build()` sobre mi copia privada
prospectiva lo incluye, debido a las nuevas referencias C de §0. Los demás
campos de esa fila coinciden; la comparación completa de ambas salidas
identificó exclusivamente esa diferencia.

- SHA-256 de G proyectado:
  `0d6c6a896cd9a4559de4eceae4ca28306a80614765750b760839780712de89e1`.
- SHA-256 de G reconstruido en la copia privada:
  `074954cc5ca1c763e018a9e65212df569534250fab0f8c8a04987339b5144610`.

La reparación mínima es una adenda nominal del campo que preserve los seis
destinos propuestos e inserte el destino adicional en el orden del constructor.
No exige cambiar ciencia, retirar una fuente, redefinir G ni relajar un
validador. No la apliqué y no doy por conforme una reparación futura.

## Ejecución y objetos fijados

La corrida definitiva se realizó realmente entre `17:50:52Z` y `17:51:00Z`
del 2026-09-27. El fixture propio es
`fixtures/revision_independiente_plan_final_20260927.py`, SHA-256
`16edbfd8996c1089ee364a134bbc86178e9eb945f2a67a48c3536dcae5799068`.
La evidencia completa está en
`evidencia_revision_independiente_plan_final_2026-09-27.json`, SHA-256
`2d703b7278d8d90637d8e6079f58477de2ae1b0b57c688656d96afb58b1198e0`.
Su copia durable fue comparada byte a byte con la salida original de `/tmp`.

El hash JSON canónico de las 1.613 operaciones, incluidas las fechas aún null
de sucesiones prospectivas, es
`a17c2a940c94b678deb1006bc00cc294ea9fe22a4a3898b2be5f21a03b0db7fb`.
La evidencia fija los 49 hashes antes/después y 208 archivos de entrada leídos.
Los hashes de objetos usan JSON Unicode, claves ordenadas, separadores
compactos y LF final; los hashes de archivos se calculan sobre sus bytes.

Usé el plan conjunto (211 raíz + 172 S240/S352 + 1.224 BN) y añadí los seis
deltas de acceso. Ejecuté el evaluador únicamente en memoria, y además un
segundo materializador propio: éste comprobó los `antes` exactos y únicos,
cabeceras, altas, fragmentos y dialectos CSV. Los 49 resultados son idénticos
a los del evaluador. No se cambió serialización incidentalmente: se cotejaron
comillas y LF/CRLF contra cada archivo anterior. La copia privada posterior
contiene esos bytes exactos; no se ejecutaron comandos procedentes de CSV.

## Cobertura nominal conforme

- Las 72 altas son exactamente C2839–C2910, sin huecos, renumeración ni
  sustitución de un ID previo. El catálogo prospectivo tiene 2.910 IDs únicos.
  Cada una de las 2.838 filas anteriores ajena a una operación conserva sus
  doce campos. Se comprobaron existencia de dependencias y aciclicidad, no
  pertinencia científica de sus premisas.
- Hay 14 sucesiones nuevas y 15 en total: la inscripción previa C681 está
  íntegra. Cada retirada queda como glosa / tiene_estado* / superada y sus
  sustitutas existen y están nombradas. El validador real de sucesiones sobre
  la copia privada devuelve 15 sucesiones y 2.910 C válidas documentalmente.
  La fecha aplicada en la copia es el UTC real del ensayo, **no** una fecha de
  inscripción canónica: al aplicar deberá usarse el UTC real de ese otro acto.
- Los 13 históricos nuevos contienen doce columnas completas: siete
  originales idénticos al canon previo, incluido C1581, y seis proyecciones
  nunca integradas separadas e idénticas a sus CSV embebidos, hashes de archivo
  y hashes de fila autorales. Para cada una de las 14 nuevas retiradas se
  resolvió además la ruta histórica duradera citada y se encontró su original
  canónico completo. No se confunde una proyección rechazada con ciencia que
  hubiese estado integrada.
- Las 14 disposiciones se ligan a 14 firmas exactas, 54 referencias a
  artefactos rehasheadas y 47 ligaduras nominales a filas C soporte actuales
  en el overlay. El consumidor real `residual_semantic_dispositions.load()`
  acepta las 14 sobre esa copia: incluye identidades de fila, correcciones,
  fuentes, componentes, cronología y declaración de independencia. Ocho
  firmas son mis dictámenes científicos previos del lote S10 y seis son del
  otro revisor: aquí sólo se comprueba su conservación/ligadura, **no se
  reemiten ni se autoaprueba su ciencia**.
- Se cotejaron 139 consumidores cambiados de B/F/E/G, tablas y prosa por
  resolución de IDs; los 54 mapeos corresponden a su celda exacta y hash, y no
  sustituyen las C terminales por contenedores retirados. Los seis deltas de
  controles mantienen tipo, estado, resultado y huella; no los cierran.
  Este cotejo de referencias no afirma que cada oración sea científicamente
  correcta ni adjudica nuevos localizadores.
- Las 408 filas BN cambian exclusivamente universo `451→455` y su hash.
  Se preservan íntegros los 2.065 registros de fecha anteriores, incluso como
  prefijo de bytes del archivo. Se agregan 816 registros: 408 de la ejecución
  autoral y 408 de mi ejecución independiente ya realizada. Cada uno resuelve
  su CSV/hash/fila exactos, fecha real y hash de la fila prospectiva455; no
  representa una hora retroactiva de inscripción canónica.
- A y acceso contienen las mismas 528 claves únicas. Recalculé los dos
  impactos de las 528 fuentes desde todas las 2.910 C, con un recorrido propio
  de referencias/rangos contrastado contra el parser canónico y deduplicación
  por C. No hay null ni placeholders en el resultado. Las otras 526 filas
  preservan todos sus metadatos de acceso; S517/S563 conservan exactamente sus
  campos no derivados ya adjudicados. Las seis filas cambiadas arrojan
  citas/únicas: S10 35/30, S240 10/8, S352 46/40, S513 6/4, S517 3/2 y S563 1/0.

## Captura inicial preservada y límites pendientes

La primera corrida (17:49:27–17:49:36Z) tenía siete fallos: NC-PLAN-G01 y seis
errores del fixture propio al buscar las proyecciones como diccionarios cuando
el expediente las conserva como CSV embebidos. No faltaban esos históricos.
Corregí sólo la lectura del fixture para exigir igualdad de bytes, hash de
archivo y fila contra cada registro nominal. Se conserva la salida inicial
íntegra en
`evidencia_revision_independiente_plan_final_FIXTURE_INICIAL_2026-09-27.json`
(SHA-256 `9af0e8a6c2b7585a60f8792f7059f9064916372ff599931c97e0576c232ec3e6`)
y el fixture inicial en
`fixtures/revision_independiente_plan_final_INICIAL_20260927.py`
(SHA-256 `1e38dd2782ee5b991175eb8ce2a7b98895894d3ddb122ff4e3fffa872939a1bf`).

La quietud acordada se respetó: las 208 entradas leídas y la membresía de
`data/` y `docs/secciones/` no cambiaron; los 13 destinos nuevos permanecieron
ausentes en vivo. La quietud se liberó tras la captura definitiva. Esta
observación no es un bloqueo transaccional ni garantiza estados posteriores.

Separadamente, raíz comunicó que su ensayo del constructor atómico cambia
C2705/C2706/C2707 por las nuevas dependencias de la fila Perkinsela. Ese
hallazgo autoral queda pendiente de su revisión nominal y reparación; **no lo
reproduje ni lo cerré en este cotejo**. Tampoco ejecuté aquí el remediador
87ec861… ni adjudico su arreglo de unicidad, que tiene revisión técnica aparte.
Por estas razones y por NC-PLAN-G01 no se certifica punto fijo, regeneración
final, censo científico, segundas revisiones globales ni `make verify`.

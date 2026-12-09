# Inventario independiente de consumidores de C-029, C-030 y C-034

Corte: 2026-09-27T16:18:48Z. Revisor: /root/verificacion_fuentes_nuevas. Rama: `codex/cierre-plan-pendiente`.

**Resultado: inventario de impacto; no aprobación de V3 ni asignación de destinos autorales.** No se ha editado canon, propuesta, tabla de sucesiones ni código de producción.

La nueva política preserva las filas originales completas y sus huellas; mantiene sus IDs como registros glosa-superada y asigna IDs nuevas a las proposiciones. Las reservas C-2905/C-2906/C-2907 comunicadas por el autor se registran como reservas, no como C existentes o aprobadas.

## Alcance y reproducción

Se censaron 415 archivos: CSV/JSON de data, prosa de docs/secciones, matrices operativas indicadas en la fixture y 252 artefactos de controles estructurales. La captura completa y su repetición final tienen las mismas huellas. Se registraron **223 coincidencias nominales y seis registros adicionales resueltos por el mapa de identidades**, todos clasificados en JSON/CSV. Los offsets son Unicode de Python; los rangos se expandieron, incluidos extremos abreviados cuando existieran. No se ejecutó ningún comando contenido en una celda.

La fixture `fixtures/inventario_consumidores_s10_sucesiones_20260927.py` permite `--summary` y `--slice inicio fin` para reproducir el inventario sin escribir corpus. El primer intento de devolver todo por stdout excedió la salida del terminal; se usaron páginas y una nueva comprobación integral de huellas, sin perder registros. Las seis resoluciones de alias son cotejo nominal adicional contra el mapa, no coincidencias de texto.

No se trataron archive/, exports ni informes/propuestas históricos sueltos como nuevos consumidores científicos vivos. Deben conservarse sus versiones; los derivados se regeneran desde canon revisado, no mediante reemplazos textuales de firmas antiguas. El inventario de referencias explícitas no pretende detectar exhaustivamente alusiones científicas sin ID.

## Consumidores fuera de las seis filas tabulares

| Consumidor vivo | Hallazgo | Clase de acción necesaria |
| --- | --- | --- |
| B, fila 20, «prueba AU» | Ancla C-030 | Reevaluar primera aparición pertinente tras materialización; no elegir automáticamente la nueva C-2906. |
| E, H02, fila 3 | Rango C-025–C-036 incluye las tres | Revisar qué proposiciones componen la hipótesis y sus nuevas C; no sustituir todo por todas las sucesoras. |
| F, filas 7–8 | lnL 2D y 3D comparten C-029 | Cada valor requiere su C expresa propia y la aproximación publicada, no la glosa retirada ni la mitad de otra topología. |
| F, filas 9–10 | AU 2D y 3D comparten C-030 | Separar los terminales por topología y pasaje; no perder las discrepancias P8/ST2. |
| F, filas 13–14 | 21 y 43 proteínas comparten C-034 | C propias para cada matriz; corregir unidad/alcance conforme a la propuesta revisada. |
| F, fila 15 | «125 genomas» anclados a C-034 | No basta retarget: requiere corregir contenido y procedencia. 125 especies de Results, 21/125 taxones de ST11, 43/92 taxones y 92 genomas de Methods no son un denominador común. |
| Prosa §2.1.2, línea 51 | Oración 43/125 usa C-034 | Necesita corrección científica y C expresas pertinentes, no cambiar por la nueva mitad de 21 genes. |
| Prosa §2.1.2, línea 55 | Roll-up C-028–C-036 | Registrar C nuevas pertinentes; conservar originales en su expediente histórico. |
| MREQ-0001 / R-0052 | Terminales C-029/C-030/C-034 bajo VALOR_PUBLICADO | Las retiradas como glosa no son terminales científicos. La especificación necesita decisión nominal; luego se regenera su derivado. |
| Disposición R-0052 | Cobertura explícita de las tres C | Revisar original, transición y sucesoras, separando prueba científica de conservación documental. |

Hay además **15 C consumidoras directas** en data/afirmaciones/15.csv: C-2595, C-2596, C-2597, C-2598, C-2599, C-2600, C-2601, C-2602, C-2603, C-2604, C-2605, C-2608, C-2609, C-2610 y C-2612. Todas son vistas de las seis filas ya incluidas en el trabajo S10. No apareció otro nivel de dependencias C en Atribución/Fuente. Deben revisarse sus soportes propios; no se propone sustituir cada antigua C por todas las sucesoras, ni mantener las glosas de retiro como mediciones.

En los mapeos vivos hay once registros con esas referencias, todos dentro de las seis filas. El inventario los conserva aunque ya pertenecían al parche: cinco de fila 7, tres de fila 8 y tres de fila 12. No les atribuye aprobación por su etiqueta REVISADA.

## Identidades históricas: no confundir números iguales

El mapa de la renumeración anterior establece:

| Clave inicial | Actual afectada por la nueva partición | Segunda revisión actual |
| --- | --- | --- |
| C-023 | C-029 | REV-00019, fila CSV 20 |
| C-024 | C-030 | REV-00020, fila CSV 21 |
| C-028 | C-034 | REV-00024, fila CSV 25 |

Por tanto, las filas pertinentes de la matriz de afirmaciones son las de claves iniciales C-023/C-024/C-028, no las filas que casualmente muestran C-029/C-030/C-034 en la columna inicial. Estas últimas corresponden a actuales C-035/C-036/C-040. Del mismo modo, REV-00025/00026/00030 no son las segundas revisiones de las tres retiradas objetivo.

El CSV de renumeración conserva una migración ya realizada: sus claves finales actuales seguirán existiendo como IDs retiradas. **No debe reescribirse para sustituir la tabla de sucesiones.** La matriz viva debe representar/revisar el original administrativo y las nuevas proposiciones con huellas y expedientes nuevos; no transportar el CONFORME anterior.

Las seis entradas por alias añaden al inventario los tres antecedentes iniciales reales y las tres segundas revisiones que la búsqueda literal no descubre. Este punto es especialmente importante para evitar corregir el objeto equivocado.

## Referencias que deben seguir siendo históricas

- A-S10, fila 11: el rango C-028–C-036 está dentro de una nota de corrección fechada 2026-08-08. Preservar ese alcance y el recuento del corte inicial; cualquier actualización actual se distingue y fecha.
- BN-428–BN-432: C-028–C-029 forma parte del texto exacto que se consultó. Cambiarlo fingiría otra consulta. La disposición positiva puede resolver el campo sin reescribir la búsqueda.
- BN-115: C-017–C-042 delimita relaciones/alcance registrado. Conservar consulta y resultado; relaciones nuevas con sucesoras necesitan alcance y fecha explícitos, no una búsqueda inferida.
- Censos históricos de celdas no conformes v2 y residuales v3: preservar referencias, contenido y huellas anteriores. Los deltas revisados documentan la sustitución.
- Entradas congeladas y columnas `*_iniciales`: conservar el espacio de nombres y contenido iniciales. En particular C-011–C-149 aparece en dieciséis requisitos históricos; no es una instrucción de retarget para los dieciséis actuales.

Rangos nominales encontrados con las IDs objetivo: C-025–C-036, C-028–C-036, C-028–C-029, C-034–C-036, C-017–C-042 y C-011–C-149. Su acción depende del campo y de la fecha, no de la forma del rango.

## Coberturas y derivados

Deben regenerarse y volver a ligar, después de las decisiones autorales/revisión pertinentes, los censos de campos topológicos, magnitudes copiadas de F, magnitudes por requisito, procedencia C, mapeos/traza y matrices vivas. La congelación semántica actual fija las tres versiones y las dependencias anteriores: cambiar el corpus la invalida; una nueva congelación no equivale a aprobar las sucesoras.

Las rutas de censo primario y segunda revisión semántica v1 no estaban presentes en esta captura; no se interpreta esa ausencia como exención de su futura cobertura. Las revisiones independientes anteriores deben preservarse y no recodificarse como firmas de IDs nuevas.

De los **252 controles estructurales activos**, 91 artefactos registran al menos una ruta afectada en sus localizadores; 68 incluyen data/afirmaciones/02.csv. El JSON conserva cada ID, ruta, hash e intersección. Es **impacto de ligaduras, no 91 fallos científicos**. Cuarenta listas de localizadores están truncadas: no se declara inmunidad de los otros 161. Tras integración se debe regenerar la capa de controles y revisar sus huellas/alcance, sin trasladar resultados por sólo cambiar referencias.

## H y material G

H no contiene referencias explícitas a las tres C, pero deberá regenerar recuentos de filas, entidades/magnitudes si cambian y controles de síntesis. Los tres IDs retirados **siguen siendo filas**: no deben restarse del total al añadir sucesoras. No se fija aquí un total futuro.

G y su integración no declaran C-029/C-030/C-034. La fila_g 2 comparte prosa003 como destino por otras C (148–160). Se leyó el constructor: usa intersección entre C declaradas en G y C narrativas. No hay base para retarget de G por estas tres retiradas; corresponde repetir y contrastar el generador después del parche completo, sin confundir existencia de destino con soporte científico.

## Artefactos y límites finales

- JSON con 223 coincidencias clasificadas, seis alias y 91 controles: `inventario_consumidores_s10_sucesiones_2026-09-27.json`, SHA `e3eb9206114b722ddc4a6e2d7fad94d7b9f741c32456053329ab1695d596817a`.
- CSV nominal de 229 registros: `inventario_consumidores_s10_sucesiones_2026-09-27.csv`, SHA `dee47d4a7d4cd828142130a9ac37e693001f4e7c2c5374c948c862eebe8e1e3e`.
- Fixture: `fixtures/inventario_consumidores_s10_sucesiones_20260927.py`, SHA `6d5858013c1f02406fa90191dfb41df4253769caa85f3826da14147a57f1953e`.

No se han elegido sustituciones autorales definitivas, aprobado V3 ni cerrado controles/censos/segundas revisiones. La sucesión se inscribe sólo después de materialización real, con UTC real y originales preservados. No se ejecutó renumeración global.

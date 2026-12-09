# Revisión independiente de la vista documental de quince sucesiones

Dictamen: **CONFORME_EDITORIAL_LIMITADO** sobre la única operación de `PROPUESTA_AUTOR_VISTA_SUCESIONES_2026-09-27.json`, SHA-256 `16e915adf59cee9100515742fe8c83076b2e1f5d40f6bd13c322dbc2f6fe6d6b`. No aplicada por este revisor.

Revisor: `/root/verificacion_fuentes_nuevas`. La propuesta de inserción es de `/root`; no redacté esta vista ni modifiqué su texto. He intervenido en revisiones anteriores de algunas sucesiones y fuentes; este dictamen no se presenta como segunda revisión científica de aquellas. Su objeto es la reproducción documental exacta y la comprobación del efecto editorial solicitado.

Leí la propuesta completa, las quince filas registrales completas y el contexto de §0. La ejecución propia transcurrió entre `2026-09-27T18:54:47Z` y `2026-09-27T18:54:48Z`; 415 comprobaciones, cero fallos. La rama es `codex/cierre-plan-pendiente`.

## Adjudicación nominal

Todos los párrafos reproducen sin cambios el campo `Afirmación` de su fila canónica, añadiendo una cita de su propia clave y el rótulo «glosa documental de sucesión». Las quince filas son glosas de estado documental, vigentes como registros de retirada, no proposiciones biológicas activas. La existencia de una vista del registro no concede fuerza científica a las sucesoras.

| Registro | Sustitutas verificadas | Motivo editorial concreto |
|---|---|---|
| C-029 | C-2905; C-2884 | Reproduce la retirada y ambas claves; no reutiliza C-029 para una mitad. |
| C-030 | C-2906; C-2885 | Reproduce la retirada y ambas claves sin restituir la afirmación compuesta. |
| C-034 | C-2907; C-2886; C-2887; C-2889 | Conserva la lista completa de cuatro sustitutas del registro. |
| C-681 | C-487; C-537; C-570; C-580 | La expresión «esta fila» queda identificada por su cita propia C-681 y el encabezado de sucesiones. No transforma el registro retrospectivo en fecha original de retirada. |
| C-1581 | C-2843; C-2844; C-2903; C-2904 | Reproduce la retirada de la formulación compuesta y las cuatro posiciones. Su `Fuente` remite al historial, no a una fuente S; comprobé el historial íntegro contra su huella declarada. |
| C-1664 | C-2910; C-2879; C-2880; C-2881; C-2882 | Enumera las cinco sustitutas exactas; no afirma resultados científicos nuevos ni elimina C-2883 del corpus. |
| C-2468 | C-2843–C-2849 | La lista literal conserva los siete componentes; «registro documental» delimita el alcance de la antigua clave. |
| C-2469 | C-2853–C-2859 | La lista literal conserva siete sustitutas; no convierte la retirada en ausencia biológica. |
| C-2474 | C-2860; C-2861; C-2865–C-2868; C-2875–C-2877 | Conserva las nueve sustitutas exactas, sin trasladar aquí sus afirmaciones científicas. |
| C-2475 | C-2862–C-2864; C-2869–C-2874; C-2878 | Conserva las diez sustitutas exactas y el carácter documental del contenedor retirado. |
| C-2598 | C-2894; C-2895 | Reproduce la retirada de un contenedor, no una nueva conclusión sobre los valores comparados. |
| C-2601 | C-031; C-2893; C-2896 | Conserva las tres claves, incluida la transcripción anterior C-031; no elige ni descarta uno de los valores documentales. |
| C-2612 | C-2908; C-2909 | Reproduce la descomposición del contenedor en dos claves diferenciadas. |
| C-2708 | C-1037; C-2839 | Mantiene las dos proposiciones separadas y el carácter retirado de C-2708. |
| C-2709 | C-2840; C-2841; C-2842 | Mantiene las tres proposiciones separadas y el carácter retirado de C-2709. |

Las expresiones con rangos de esta tabla son una presentación abreviada de mi informe: la propuesta conserva las listas literales completas. No se reescribe ninguno de los doce campos de C, fechas, CSV de sucesión, históricos o dictámenes anteriores. Todas las sustitutas existen y no están retiradas. La inserción no añade una exención al validador ni presenta las filas retiradas como premisas biológicas.

## Prueba real del alcance mecánico

Ejecuté `audit_claim_bidirectionality` de `scripts/audit_full.py`, SHA-256 `7c6dfc4cb9a2d7a0d8e203c50c64d520ad4eea0f8a2951d59d528673cecbfdb3`, sobre una copia privada de sus entradas, antes y después de aplicar exclusivamente el texto propuesto. No sustituí su lógica ni filtré los hallazgos. Repetí la consulta posterior con idéntico resultado.

Antes hay doce AF140: C-030, C-034, C-681, C-1990, C-2468, C-2469, C-2474, C-2475, C-2598, C-2601, C-2708 y C-2709. Después queda **C-1990**. Se resuelven once hallazgos, no quince: las otras cuatro filas ya tenían referencias externas. No desaparece ningún hallazgo ajeno a la población propuesta. Esto no es una ejecución completa de `audit_full` ni de `make verify`.

La sección original tiene SHA-256 `5326e1b2f42b6e76ce7bc7e47305ebc1fb3470a918011ae02db374c2579a7dc8`; la prospectiva, `60b198be89c208ebd223ee792f343246d9d6b182b19a6b68a91a0cc6d9684e04`. El resto de las entradas copiadas permanece idéntico. Las entradas vivas se releyeron al final y no cambiaron durante la comprobación. No se presupone resistencia a modificaciones posteriores.

## Evidencia y límites

- Fixture propia: `fixtures/revision_independiente_vista_sucesiones_20260927.py`, SHA-256 `f24697085215ce7c36f4e53d27eeda19953c2f8056607a89ab6b9d13979a8f07`.
- Evidencia de ejecución, con filas/localizadores/huellas/415 resultados: `revision_independiente_vista_sucesiones_2026-09-27.json`, SHA-256 `dd8d59903050cd92d0961cb55c99079db7aafa38a95c6efe3a459172ed1ad215`.
- Se conserva la primera fixture y su resultado `_INICIAL`: sus dos fallos eran suposiciones incorrectas de esta prueba (orden numérico del CSV, que conserva C-681 primero; y `Fuente` exactamente `n/a`, cuando C-1581 conserva una referencia documental al historial). No fueron defectos de la propuesta. La fixture corregida verifica población sin imponer un orden nuevo y coteja explícitamente el historial C-1581. No se ocultó ni se sobrescribió la primera ejecución.

No se aprueban aquí ciencia de las sucesoras, atomicidad científica global, controles R, densidad por oración, censo C/S, segundas revisiones ni cierre del plan. La nueva sección deberá integrarse y regenerarse con los consumidores correspondientes; la modificación legítima de contexto invalida los snapshots que dependan de sus bytes. C-1990 permanece fuera de este dictamen.

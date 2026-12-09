# Reparación de existencia y unicidad del mapa dispuesto

Autor `/root`, 2026-09-27T17:44:11Z. Adenda no aprobatoria a la entrega V1 y a la NC independiente `f84587fcbdba97be29bc4725a2293708596a15e31dccadf7e6b5a86cabafb2ab`; ambos expedientes permanecen intactos.

Constructor residual nuevo: `87ec861f175946c51bea6f3cde9b9cf9e3ddf3ede5dfe0aaed57df612dd2f037`. Tests: `fc97cafa73b5a358a67849c24e4e699d9f13f2bada53594ba6851f606bb8a971`.

El delta añade un contador inicialmente cero por cada disposición validada, suma las coincidencias de identidad del manifiesto y exige exactamente una al finalizar. Cero, una celda vecina que no coincide o duplicados ya no satisfacen la precondición local. Una disposición desconocida para las identidades residuales también queda con cero y se rechaza; el cargador real ya la rechaza antes. No se modifica el payload de casos válidos ni se promueven estados o se interpreta ciencia desde existencia/unicidad.

Las nuevas pruebas cubren falta total, fila vecina, duplicada, una disposición extra sin fila y el caso único correcto. Se repitieron 89 tests de remediación/disposiciones/constructor: exit 0 en 14.182 s. La revisión independiente V1 y sus 18 aceptaciones indebidas originales no se reescriben. Pendiente reinspección del código nuevo.

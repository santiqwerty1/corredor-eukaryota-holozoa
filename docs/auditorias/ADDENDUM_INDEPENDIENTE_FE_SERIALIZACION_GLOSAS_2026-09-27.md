# Addendum independiente: nomenclatura de hashes de tres glosas

Dictamen: **CONFORME_NOMENCLATURA_HASHES_CON_LF**. Revisor: `/root/verificacion_fuentes_nuevas`, sin autoría de la firma ni de su fe de erratas. Cotejo efectivo: 2026-09-27T18:14:17Z; 37 comprobaciones, cero fallos.

La fe fija `FE_ERRATAS_SERIALIZACION_REVISION_TRES_GLOSAS_2026-09-27.json`, SHA256 `2b2cfe9debc655e470077fa39f3a3d1ce20cdea55e75df5bb4012f7e77f5bcb0`, desambigua exactamente los seis hashes de fila/target de C-2705, C-2706 y C-2707 de la firma original `76459421e684f2fa9a98eb18fa3ce97ee7430510d80d124399c4d93be5a30e7c`. Las claves originales dicen `sin_lf`, pero sus valores corresponden a JSON compacto Unicode ordenado **con LF final**. Recalculé ambos algoritmos para cada objeto; los seis pares coinciden con la fe y con mi diagnóstico previo. También coinciden las tres filas con la propuesta `7315db1c3e597af0052bb7c83872825ae54af6a73df0c3bfa66cee4afbc8f28f`, incluidos sus hashes de antes/después con LF.

Se exige la convención con LF; la huella sin LF sólo documenta el contraste. No se autoriza aceptar indistintamente ambas convenciones ni un fallback. La fe conserva el mismo revisor y es posterior al dictamen original; no cambia filas, targets, ciencia, fecha de revisión ni alcance. Todos los documentos releídos permanecieron idénticos.

El hash `36ee9e…` comunicado inicialmente correspondía a un borrador, según confirmación posterior de raíz. No se capturó ni se usa como expediente final. La versión efectivamente inspeccionada y fijada es `2b2cfe…`, con contrato de consumo explícito. Esta secuencia no se oculta ni se reconstruye como lectura de otro archivo.

La NC histórica queda intacta en `COTEJO_DELTA_COMPOSICION_1617_2026-09-27.md` y su evidencia `6fa57e24109e368031c10677a6b5555c8a6279c1ab36be6678e7099aefa0757a`: 126/129 comprobaciones conformes y tres fallos de rótulo. Este addendum cierra únicamente esos tres fallos documentales. La coincidencia mecánica de la composición 1617/1613 previamente comprobada conserva su alcance; no se reescribe el resultado anterior como si nunca hubiera fallado.

Evidencia nueva: `cotejo_independiente_fe_serializacion_glosas_2026-09-27.json`, SHA256 `5bcbbc4d7e9e13a6a0bfb4e5bb0b453d11e6812982489baa4e3214fd7ab5aae2`. Fixture propia: `fixtures/cotejo_fe_serializacion_glosas_20260927.py`, SHA256 `35f1de5332bdce6558e1f8009ad470499ed88235e0f827599d99f8bc0ce28fb9`.

No se aprueban aquí la ciencia de las glosas, el censo, los controles globales, el punto fijo ni `make verify`. La adenda G fue escrita por este agente: su cotejo independiente corresponde al informe separado de raíz `COTEJO_INDEPENDIENTE_ADENDA_MECANICA_G01_2026-09-27.md`, SHA256 `9ba7a2ddc28e76400ee35e15c3204ecd6b01737f6e987dac459cca7c5d477a06`, leído como dictamen ajeno limitado, no reemitido. La materialización canónica posterior se cotejará por separado.

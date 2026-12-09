# Normalización del predicado DTL: revisión editorial independiente

UTC real: 2026-09-27T17:06:55Z. Revisor `/root/verificacion_fuentes_nuevas`, sin participación en la propuesta. Rama `codex/cierre-plan-pendiente`.

**CONFORME únicamente el delta editorial** de `PROPUESTA_NORMALIZACION_PREDICADO_DTL_2026-09-27.json`, SHA256 `6744435248350d55bb0162657ca01714e908e96fabdcb8e30ac14532bc8bd1e7`, leído completo y cotejado contra las filas vivas.

C-2836 y C-2837 cambian exclusivamente `Predicado`: `tiene_parametro_DTL*` → `tiene_parametro_dtl*`. Sus otros once campos permanecen idénticos, incluidos IDs, cifras, dispersión, unidades, localizadores, atribución y estados. La definición de §0 cambia únicamente el mismo nombre; la sigla científica DTL de la redacción no se normaliza indiscriminadamente.

Se inspeccionó la gramática real de `audit_full.py` (CUSTOM_PREDICATE y rama AF110/AF111): `^[a-z0-9_áéíóúñ]+\*$`. La grafía anterior se rechaza por mayúsculas, la propuesta pasa sin ampliar esa gramática y no introduce un predicado cerrado marcado con asterisco. La fixture independiente `fixtures/revision_editorial_predicado_dtl_20260927.py` importó la constante real y comprobó 25 condiciones, todas conformes, incluidas cuatro variantes inválidas que siguen rechazadas. Entradas iguales antes/después; SHA del auditor inspeccionado `7c6dfc4cb9a2d7a0d8e203c50c64d520ad4eea0f8a2951d59d528673cecbfdb3`.

Nuevas huellas nominales: C-2836 `eab11d02867a46a51680ee186682d199c0e0d2b62531f27e43e21db530def2d0`; C-2837 `243a98e0a7792ae6fb3c12fe9094815fede7100f71e5b5d5ab23205f79f90288`. El JSON adjunto conserva huellas previas y resultados reproducibles.

No se ejecutó ni aprobó la auditoría global. No se revisa aquí ciencia de S512 ni de las dos C completas, ni se heredan firmas a la nueva huella. La integración y regeneración quedan pendientes; las evidencias históricas deben conservar su versión original. No se modificaron canon, definición viva, validador, fuentes o firmas anteriores, ni se creó una nueva C.

# Leí las 805 líneas de \[TRASPASO.md](/home/santi/code/panel\_ejecutivo\_tesoreria/TRASPASO.md:1). La x

# 1\. \*\*Preparar una base de trabajo reproducible — medio día.\*\*

# &#x20;  Preservar los cambios locales, trabajar fuera de `docs/traspaso`, actualizar referencias y ejecutar typecheck, build, lint documental, ambos verificadores y una prueba visual del panel.

# 

# 2\. \*\*Cerrar los cuatro pedidos de la jefatura — 1 a 2 días.\*\*

# &#x20;  Quitar solamente las tres insignias solicitadas, conservar una advertencia global de demostración, recuperar los estilos del PDF y corregir la hoja en blanco y las tablas cortadas al imprimir. El cierre exige revisar PDF y vista previa de impresión reales.

# 

# 3\. \*\*Cerrar `fix/cabeceras-sin-adivinar` — medio día a 1 día.\*\*

# &#x20;  Corregir los tres hallazgos pendientes y comprobar los cuatro casos detallados en el traspaso. El verificador debe quedar completamente verde y los supuestos deben permanecer visibles incluso con treinta avisos numéricos.



4. \*\*Sanear los datos sensibles — medio día para el árbol actual.\*\*  
===

# &#x20;  Reemplazar la carátula y las denominaciones reales, comprobar que no sobrevivan en archivos actuales y decidir separadamente si se reescribe el historial. Esa última acción requiere coordinación porque altera commits publicados.

# 

# 5\. \*\*Resolver la política de privacidad antes de diseñar la base.\*\*

# &#x20;  El documento se contradice: por un lado exige conservar los archivos originales para trazabilidad y por otro prohíbe registrar números de cuenta y datos personales. Recomiendo almacenar hash, metadatos y una representación saneada, dejando el original únicamente en un archivo institucional externo y restringido.

# 

# 6\. \*\*Cerrar los defectos altos restantes — 1 a 2 días.\*\*

# &#x20;  Resolver `BUG-04`, `BUG-05`, `BUG-06` y reconciliar la diferencia documental: `TRASPASO.md` menciona cuatro defectos de guardado/respaldo, pero el catálogo visible enumera tres bugs ALTA pendientes. Ningún error de escritura puede cerrar un formulario como si hubiera guardado.

# 

# 7\. \*\*Abrir una puerta formal para el piloto — medio día.\*\*

# &#x20;  Ejecutar la batería completa, importar archivos representativos, restaurar un respaldo y recorrer los tres módulos en el navegador. Sin persistencia compartida, declarar el piloto como de un solo operador; no presentarlo como prueba multiusuario.

# 

# 8\. \*\*Montar la persistencia compartida — 4 a 7 días desde que esté confirmado el entorno.\*\*

# &#x20;  Confirmar primero el motor respaldado por Sistemas. Implementar API y base detrás de la frontera existente, sin modificar componentes; compartir reporte diario y vencimientos; migrar de forma reversible; y avisar quién guardó por última vez.

# 

# 9\. \*\*Conseguir y validar las fuentes reales — iniciar inmediatamente en paralelo.\*\*

# &#x20;  Ver dos o tres correos con importes sin enviarlos fuera del equipo, conseguir el extracto bancario diario por cuenta y confirmar meta “a la fecha”, necesidad de mostrar cuentas y vía de entrada del correo. Sin esto no se puede prometer cobertura del módulo principal.

# 

# 10\. \*\*Construir el ETL y el cargador único — 12 a 18 días después de recibir las fuentes.\*\*

# &#x20;   Separarlo en parsers puros, clasificador sin mutaciones y una interfaz con vista previa y confirmación. Empezar por cobros y pagos; construir posición por cuenta sólo cuando llegue el extracto bancario. No revivir la antigua `Carga Única Integrada`: fue eliminada deliberadamente.

# 

# 11\. \*\*Cerrar el endurecimiento previo al despliegue — 2 a 4 días.\*\*

# &#x20;   Eliminar las cifras mensuales fabricadas, revertir la exigencia de `IdProyecto`, ejecutar una revisión adversarial completa y adelantar control de acceso si las pruebas utilizan datos reales o salen del equipo.

# 

# La \*\*planilla de evolución\*\* puede utilizarse como mecanismo transitorio durante el piloto, pero no reemplaza el ETL ni constituye la futura carga única.

# 

# El bloque inmediato —objetivos 1 a 7— demanda aproximadamente \*\*4 a 7 días calendario\*\*. Por eso, para comenzar pruebas la semana del 17, recomiendo un piloto limitado, con una sola persona operando y sin considerar todavía resueltos persistencia ni carga única.


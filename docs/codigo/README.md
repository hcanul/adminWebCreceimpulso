# Documentación de funciones del código

- [Visor HTML](index.html): búsqueda por función, clase, archivo y módulo; parámetros, retornos y llamadas.
- [Índice por archivo](indice.md): referencia técnica Markdown.
- [Inventario estructurado](funciones.json): firmas, ubicaciones y resultados del análisis.

## Cobertura y límites

Incluye backend/app, rutas/config/bootstrap/migraciones y scripts de las tres apps, shared y Electron. No incluye tests, datos, dependencias, builds, código nativo generado, plantillas Blade ni declaraciones .d.ts. Para Vue se documenta JavaScript/TypeScript del bloque script; los eventos declarados solo en template no son funciones adicionales.

Cobertura de esta edición: 466 archivos inspeccionados, 1,371 funciones/métodos con nombre y 1,135 callbacks. El inventario enumera también archivos sin funciones.

**Limitación observada:** el parser señala errores en BuildConsolidationPlanAction.php (líneas 12, 30, 37, 160 y 169). PHP 8.3 acepta su sintaxis; la extracción de ese archivo se considera parcial, no una prueba de defecto de la aplicación.

Una selección de funciones críticas tiene explicación manual; el resto indica expresamente cuándo su propósito es inferido por nombre y estructura. No confundir extracción de llamadas con resolución completa del contenedor Laravel, tipo inferido con tipo declarado, ni código presente con prueba aprobada. Consultar funciones.json para archivos con errores de análisis sintáctico y archivos sin funciones.

Los documentos funcionales anteriores se conservan en [docs/funcional](../funcional/README.md). Esta referencia no añade docblocks dentro de los archivos de aplicación ni cambia su comportamiento.

## Regeneración

Se utiliza el parser AST ya instalado en el entorno compartido. No descarga nada ni ejecuta Laravel/Vue. Desde la raíz, ejecutar únicamente cuando se quiera reemplazar la documentación generada:

    /Users/hugocanulechazarreta/.local/share/codex-engineering/graphify/bin/python docs/codigo/generar_referencia.py

El generador lee código rastreado en carpetas permitidas y escribe docs/codigo. Revisar cambios Git y conservar ediciones manuales antes de regenerar. Las descripciones manuales están en OVERRIDES del generador.

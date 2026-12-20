# backend/app/Http/Controllers/Api/OperationalReportController.php

Referencia estática; código fuente: [archivo](../../../backend/app/Http/Controllers/Api/OperationalReportController.php).

## OperationalReportController::__invoke · línea 11

**Qué hace:** Realiza __invoke dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function __invoke(Request $request, OperationalReports $reports, string $kind)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $reports | OperationalReports | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $kind | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => $reports->render($request->user(), $kind, $filters)])->header(<texto>, <texto>)

**Llamadas directas observadas:** $request->validate, response, $reports->render, $request->user

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/OperationalReportController.php:11, hasta línea 20. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


# backend/app/Http/Controllers/Api/SessionActivityController.php

Referencia estática; código fuente: [archivo](../../../backend/app/Http/Controllers/Api/SessionActivityController.php).

## SessionActivityController::__invoke · línea 14

**Qué hace:** Realiza __invoke dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function __invoke(Request $request, CheckSessionActivity $action)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | CheckSessionActivity | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => <texto>, <texto> => <texto>], 401)->header(<texto>, <texto>); response()->noContent()->header(<texto>, <texto>)

**Llamadas directas observadas:** $request->user, $request->validate, $user->currentAccessToken, $action->execute, response

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/SessionActivityController.php:14, hasta línea 26. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


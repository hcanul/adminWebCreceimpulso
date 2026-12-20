# backend/app/Http/Controllers/Api/PaymentReversalController.php

Referencia estática; código fuente: [archivo](../../../backend/app/Http/Controllers/Api/PaymentReversalController.php).

## PaymentReversalController::__invoke · línea 13

**Qué hace:** Realiza __invoke dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function __invoke(ReversePaymentRequest $request, ReversePaymentAction $action, PaymentReceipt $receipts, string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | ReversePaymentRequest | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | ReversePaymentAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $receipts | PaymentReceipt | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($receipts->payload($id, true))->header(<texto>, <texto>)

**Llamadas directas observadas:** $request->validated, $action->execute, $request->user, new ReversePaymentData, response, $receipts->payload

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/PaymentReversalController.php:13, hasta línea 19. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


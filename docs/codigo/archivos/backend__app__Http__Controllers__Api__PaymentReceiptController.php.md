# backend/app/Http/Controllers/Api/PaymentReceiptController.php

Referencia estática; código fuente: [archivo](../../../backend/app/Http/Controllers/Api/PaymentReceiptController.php).

## PaymentReceiptController::show · línea 14

**Qué hace:** Prepara una consulta o representación de datos para Backend / app. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function show(Request $request, CreditAccess $access, PaymentReceipt $receipts, string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | CreditAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $receipts | PaymentReceipt | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($receipts->payload($id, true))->header(<texto>, <texto>)

**Llamadas directas observadas:** CreditCollections::authorizeRead, $request->user, DB::table, $access->query, response, $receipts->payload

**Validaciones/errores:** CreditCollections::authorizeRead

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/PaymentReceiptController.php:14, hasta línea 22. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## PaymentReceiptController::verify · línea 24

**Qué hace:** Realiza verify dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function verify(Request $request, PaymentReceipt $receipts, string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $receipts | PaymentReceipt | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->view(<texto>, [<texto> => $receipt], $receipt ? 200 : 404) ->header(<texto>, <texto>) ->header(<texto>, <texto>) ->header(<texto>, <texto>) ->header(<texto>, <texto>)

**Llamadas directas observadas:** $request->hasValidSignature, DB::table, $receipts->payload, response

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/PaymentReceiptController.php:24, hasta línea 36. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


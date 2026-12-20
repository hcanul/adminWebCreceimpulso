# backend/app/Http/Controllers/Api/ClientActivationController.php

Referencia estática; código fuente: [archivo](../../../backend/app/Http/Controllers/Api/ClientActivationController.php).

## ClientActivationController::search · línea 14

**Qué hace:** Realiza search dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function search(Request $request, ClientAccess $access)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | ClientAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => $clients])->header(<texto>, <texto>)

**Llamadas directas observadas:** $access->clients, $request->user, $request->validate, $query->where, response

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/ClientActivationController.php:14, hasta línea 23. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ClientActivationController::callback@L20 · línea 20

**Qué hace:** Callback anónimo utilizado en $query->where.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($q)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $q | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $q->where(<texto>, $identifier)->orWhere(<texto>, $identifier)

**Llamadas directas observadas:** $q->where

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/ClientActivationController.php:20, hasta línea 20. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ClientActivationController::issue · línea 25

**Qué hace:** Realiza issue dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function issue(Request $request, string $client, IssueClientActivationAction $action)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $client | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $action | IssueClientActivationAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($action->execute($request->user(), $client), 201)->header(<texto>, <texto>)

**Llamadas directas observadas:** $request->validate, response, $action->execute, $request->user

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/ClientActivationController.php:25, hasta línea 30. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ClientActivationController::recover · línea 32

**Qué hace:** Realiza recover dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function recover(Request $request, string $client, IssueClientActivationAction $action)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $client | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $action | IssueClientActivationAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($action->execute($request->user(), $client, true), 201)->header(<texto>, <texto>)

**Llamadas directas observadas:** $request->validate, response, $action->execute, $request->user

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/ClientActivationController.php:32, hasta línea 37. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ClientActivationController::activate · línea 39

**Qué hace:** Realiza activate dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function activate(Request $request, ActivateClientAccountAction $action)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | ActivateClientAccountAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => <texto>])->header(<texto>, <texto>)

**Llamadas directas observadas:** $request->validate, Password::min, $action->execute, response

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/ClientActivationController.php:39, hasta línea 45. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


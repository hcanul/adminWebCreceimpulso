# backend/app/Http/Controllers/Api/AuthController.php

Referencia estática; código fuente: [archivo](../../../backend/app/Http/Controllers/Api/AuthController.php).

## AuthController::login · línea 15

**Qué hace:** Realiza login dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function login(Request $request, LoginAction $action): JsonResponse
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | LoginAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** JsonResponse

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([ <texto> => <texto>, <texto> => $result, ])

**Llamadas directas observadas:** $request->validate, new LoginDTO, $action->execute, $request->input, response

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/AuthController.php:15, hasta línea 36. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AuthController::me · línea 38

**Qué hace:** Realiza me dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function me(Request $request): JsonResponse
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |

**Salida declarada:** JsonResponse

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($data)

**Llamadas directas observadas:** $request->user, $user->getAllPermissions, $user->toArray, response

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/AuthController.php:38, hasta línea 49. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AuthController::changePassword · línea 51

**Qué hace:** Realiza change password dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function changePassword(Request $request, \App\Actions\Auth\ChangeStaffPasswordAction $action): JsonResponse
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | \App\Actions\Auth\ChangeStaffPasswordAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** JsonResponse

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($action->execute($request->user(), $data[<texto>], $data[<texto>]))->header(<texto>, <texto>)

**Llamadas directas observadas:** $request->validate, \Illuminate\Validation\Rules\Password::min, response, $action->execute, $request->user

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/AuthController.php:51, hasta línea 58. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AuthController::logout · línea 60

**Qué hace:** Realiza logout dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function logout(Request $request, LogoutAction $action): Response
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | LogoutAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Response

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->noContent()

**Llamadas directas observadas:** $action->execute, $request->user, response

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/AuthController.php:60, hasta línea 65. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


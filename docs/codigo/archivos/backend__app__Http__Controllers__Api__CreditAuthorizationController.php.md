# backend/app/Http/Controllers/Api/CreditAuthorizationController.php

Referencia estática; código fuente: [archivo](../../../backend/app/Http/Controllers/Api/CreditAuthorizationController.php).

## CreditAuthorizationController::show · línea 18

**Qué hace:** Prepara una consulta o representación de datos para Backend / app. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function show(Request $request, CreditAccess $access, CreditAuthorization $service, string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | CreditAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $service | CreditAuthorization | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($service->payload($request->user(), $access->query($request->user())->findOrFail($id)))

**Llamadas directas observadas:** response, $service->payload, $request->user, $access->query

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/CreditAuthorizationController.php:18, hasta línea 21. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditAuthorizationController::propose · línea 23

**Qué hace:** Coordina la operación propose en Backend / app. Revisar validaciones, llamadas y efectos listados antes de utilizarla.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function propose(ProposeCreditRequest $request, ProposeCreditAction $action, string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | ProposeCreditRequest | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | ProposeCreditAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => $loan->authorization_status, <texto> => $loan->authorization_version])

**Llamadas directas observadas:** $action->execute, $request->user, ProposeCreditData::fromArray, $request->validated, response

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/CreditAuthorizationController.php:23, hasta línea 28. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditAuthorizationController::decide · línea 30

**Qué hace:** Coordina la operación decide en Backend / app. Revisar validaciones, llamadas y efectos listados antes de utilizarla.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function decide(AuthorizeCreditRequest $request, AuthorizeCreditAction $action, string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | AuthorizeCreditRequest | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | AuthorizeCreditAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => $loan->authorization_status, <texto> => $loan->authorization_version])

**Llamadas directas observadas:** $action->execute, $request->user, AuthorizeCreditData::fromArray, $request->validated, response

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/CreditAuthorizationController.php:30, hasta línea 35. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


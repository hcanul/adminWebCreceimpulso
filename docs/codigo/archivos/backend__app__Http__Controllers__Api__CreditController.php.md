# backend/app/Http/Controllers/Api/CreditController.php

Referencia estática; código fuente: [archivo](../../../backend/app/Http/Controllers/Api/CreditController.php).

## CreditController::index · línea 21

**Qué hace:** Prepara una consulta o representación de datos para Backend / app. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function index(Request $request, CreditAccess $access)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | CreditAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($query->with([<texto>, <texto>])->latest()->paginate(20, [<texto>, <texto>, <texto>, <texto>, <texto>, <texto>, <texto>, <texto>, <texto>, <texto>, <texto>, <texto

**Llamadas directas observadas:** $request->validate, $access->query, $request->user, $request->filled, $query->where, $request->input, $query->whereNotNull, response, $query->with

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/CreditController.php:21, hasta línea 44. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditController::callback@L40 · línea 40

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

**Expresiones de retorno observadas:** $q->where(<texto>, <texto>, <texto>.$request->string(<texto>).<texto>)->orWhereHas(<texto>, fn ($q) => $q->where(<texto>, <texto>, <texto>.$request->string(<texto>).<texto>))

**Llamadas directas observadas:** $q->where, $request->string

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/CreditController.php:40, hasta línea 40. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditController::callback@L40 · línea 40

**Qué hace:** Callback anónimo utilizado en $q->where.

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

**Expresiones de retorno observadas:** $q->where(<texto>, <texto>, <texto>.$request->string(<texto>).<texto>)

**Llamadas directas observadas:** $request->string

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/CreditController.php:40, hasta línea 40. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditController::show · línea 46

**Qué hace:** Prepara una consulta o representación de datos para Backend / app. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function show(Request $request, CreditAccess $access, string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | CreditAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($access->query($request->user())->with([<texto>, <texto>, <texto>])->findOrFail($id))

**Llamadas directas observadas:** response, $access->query, $request->user

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/CreditController.php:46, hasta línea 49. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditController::review · línea 51

**Qué hace:** Realiza review dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function review(Request $request, CreditAccess $access, CreditReview $review, string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | CreditAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $review | CreditReview | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($review->payload($request->user(), $access->query($request->user())->findOrFail($id)))

**Llamadas directas observadas:** response, $review->payload, $request->user, $access->query

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/CreditController.php:51, hasta línea 54. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditController::updateReview · línea 56

**Qué hace:** Realiza update review dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function updateReview(ReviewCreditRequest $request, ReviewCreditAction $action, string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | ReviewCreditRequest | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | ReviewCreditAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => $loan->review_status, <texto> => $loan->review_version])

**Llamadas directas observadas:** $action->execute, $request->user, ReviewCreditData::fromArray, $request->validated, response

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/CreditController.php:56, hasta línea 61. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditController::context · línea 63

**Qué hace:** Realiza context dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function context(Request $request, CreditEligibility $eligibility, string $teamId)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $eligibility | CreditEligibility | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $teamId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($eligibility->context($request->user(), $teamId))

**Llamadas directas observadas:** response, $eligibility->context, $request->user

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/CreditController.php:63, hasta línea 66. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditController::store · línea 68

**Qué hace:** Coordina la operación store en Backend / app. Revisar validaciones, llamadas y efectos listados antes de utilizarla.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function store(CreateCreditRequest $request, CreateCreditAction $action)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | CreateCreditRequest | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | CreateCreditAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($action->execute($request->user(), CreateCreditData::fromArray($request->validated())), 201)

**Llamadas directas observadas:** response, $action->execute, $request->user, CreateCreditData::fromArray, $request->validated

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/CreditController.php:68, hasta línea 71. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditController::rates · línea 73

**Qué hace:** Realiza rates dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function rates(Request $request, CreditAccess $access)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | CreditAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($query->when($request->filled(<texto>), fn ($q) => $q->where(<texto>, <texto>, <texto>.$request->string(<texto>).<texto>))->orderBy(<texto>)->paginate(20))

**Llamadas directas observadas:** $access->authorize, $request->user, $request->validate, Rate::query, $request->boolean, $query->where, response, $query->when, $request->filled

**Validaciones/errores:** $access->authorize, $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/CreditController.php:73, hasta línea 85. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditController::callback@L84 · línea 84

**Qué hace:** Callback anónimo utilizado en $query->when.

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

**Expresiones de retorno observadas:** $q->where(<texto>, <texto>, <texto>.$request->string(<texto>).<texto>)

**Llamadas directas observadas:** $request->string

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/CreditController.php:84, hasta línea 84. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditController::saveRate · línea 87

**Qué hace:** Realiza save rate dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function saveRate(Request $request, CreditAccess $access, SaveRateAction $action, ?string $id = null)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | CreditAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $action | SaveRateAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | ?string | Opcional · null | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($action->execute($request->user(), $data, $id), $id ? 200 : 201)

**Llamadas directas observadas:** $access->authorize, $request->user, $request->validate, response, $action->execute

**Validaciones/errores:** $access->authorize, $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/CreditController.php:87, hasta línea 93. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


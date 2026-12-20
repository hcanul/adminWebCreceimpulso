# backend/app/Http/Controllers/Api/AdministrationController.php

Referencia estática; código fuente: [archivo](../../../backend/app/Http/Controllers/Api/AdministrationController.php).

## AdministrationController::options · línea 19

**Qué hace:** Prepara una consulta o representación de datos para Backend / app. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function options()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([ <texto> => Branch::where(<texto>, true)->orderBy(<texto>)->get([<texto>, <texto>]), <texto> => Role::where(<texto>, <texto>)->with(<texto>)->orderBy(<texto>)->ge

**Llamadas directas observadas:** response, Branch::where, Role::where, Permission::where

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/AdministrationController.php:19, hasta línea 26. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AdministrationController::users · línea 28

**Qué hace:** Realiza users dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function users(Request $request)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json(User::whereNull(<texto>)->when($data[<texto>] ?? <texto>, fn ($q, $s) => $q->where(fn ($q) => $q->where(<texto>, <texto>, <texto>)->orWhere(<texto>, <texto>, <text

**Llamadas directas observadas:** $request->validate, response, User::whereNull

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/AdministrationController.php:28, hasta línea 33. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AdministrationController::callback@L32 · línea 32

**Qué hace:** Callback anónimo utilizado en User::whereNull.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($q, $s)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $q | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $s | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $q->where(fn ($q) => $q->where(<texto>, <texto>, <texto>)->orWhere(<texto>, <texto>, <texto>))

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/AdministrationController.php:32, hasta línea 32. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AdministrationController::callback@L32 · línea 32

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

**Expresiones de retorno observadas:** $q->where(<texto>, <texto>, <texto>)->orWhere(<texto>, <texto>, <texto>)

**Llamadas directas observadas:** $q->where

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/AdministrationController.php:32, hasta línea 32. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AdministrationController::saveUser · línea 35

**Qué hace:** Realiza save user dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function saveUser(SaveUserRequest $request, SaveUserAction $action, ?string $userId = null)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | SaveUserRequest | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | SaveUserAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $userId | ?string | Opcional · null | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($action->execute($request->user(), UserData::fromArray($request->validated()), $userId), $userId ? 200 : 201)

**Llamadas directas observadas:** response, $action->execute, $request->user, UserData::fromArray, $request->validated

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/AdministrationController.php:35, hasta línea 38. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AdministrationController::saveRole · línea 40

**Qué hace:** Realiza save role dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function saveRole(Request $request, SaveRoleAction $action, ?string $roleId = null)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | SaveRoleAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $roleId | ?string | Opcional · null | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($action->execute($request->user(), $data, $roleId), $roleId ? 200 : 201)

**Llamadas directas observadas:** $request->validate, Rule::unique, Rule::in, response, $action->execute, $request->user

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/AdministrationController.php:40, hasta línea 49. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


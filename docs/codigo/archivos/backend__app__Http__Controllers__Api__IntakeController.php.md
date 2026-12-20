# backend/app/Http/Controllers/Api/IntakeController.php

Referencia estática; código fuente: [archivo](../../../backend/app/Http/Controllers/Api/IntakeController.php).

## IntakeController::options · línea 28

**Qué hace:** Prepara una consulta o representación de datos para Backend / app. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function options(Request $request, IntakeAccess $access)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | IntakeAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => $branches->orderBy(<texto>)->get([<texto>, <texto>]), <texto> => $promoters->get([<texto>, <texto>]), <texto> => $candidates->get([<texto>, <texto>, <t

**Llamadas directas observadas:** $request->user, Branch::where, Promoter::assignable, User::where, Promoter::select, $access->global, $branches->whereKey, $promoters->where, $candidates->where, $actor->hasRole, $actor->can, $candidates->whereRaw, $access->field, $promoters->whereKey, response, $branches->orderBy, $promoters->get, $candidates->get

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/IntakeController.php:28, hasta línea 47. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeController::callback@L33 · línea 33

**Qué hace:** Callback anónimo utilizado en User::where.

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

**Expresiones de retorno observadas:** $q->where(<texto>, <texto>)->where(<texto>, <texto>)

**Llamadas directas observadas:** $q->where

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/IntakeController.php:33, hasta línea 33. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeController::registerPromoter · línea 49

**Qué hace:** Realiza register promoter dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function registerPromoter(Request $request, RegisterPromoterAction $action)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | RegisterPromoterAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($action->execute($request->user(), $data[<texto>]), 201)

**Llamadas directas observadas:** $request->validate, response, $action->execute, $request->user

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/IntakeController.php:49, hasta línea 54. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeController::searchTeams · línea 56

**Qué hace:** Realiza search teams dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function searchTeams(Request $request, IntakeAccess $access)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | IntakeAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => $rows->take(15)->values(), <texto> => $rows->count() > 15])

**Llamadas directas observadas:** $request->validate, $request->user, $access->global, Branch::whereKey, $access->teams, response, $rows->take, $rows->count

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/IntakeController.php:56, hasta línea 75. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeController::teams · línea 77

**Qué hace:** Realiza teams dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function teams(Request $request, IntakeAccess $access)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | IntakeAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($access->teams($request->user())->when($request->filled(<texto>), fn ($q) => $q->where(<texto>, <texto>, <texto>.$request->string(<texto>).<texto>))->with([<texto>

**Llamadas directas observadas:** $request->validate, response, $access->teams, $request->user, $request->filled

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/IntakeController.php:77, hasta línea 82. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeController::callback@L81 · línea 81

**Qué hace:** Callback anónimo utilizado en $access->teams.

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

**Evidencia:** backend/app/Http/Controllers/Api/IntakeController.php:81, hasta línea 81. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeController::createOfflineTeam · línea 84

**Qué hace:** Realiza create offline team dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function createOfflineTeam(Request $request, CreateOfflineTeamAction $action)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | CreateOfflineTeamAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($action->execute($request->user(), $data[<texto>], new SaveTeamData($data[<texto>], $data[<texto>], $data[<texto>])), 201)

**Llamadas directas observadas:** $request->validate, response, $action->execute, $request->user, new SaveTeamData

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/IntakeController.php:84, hasta línea 89. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeController::saveTeam · línea 91

**Qué hace:** Realiza save team dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function saveTeam(Request $request, IntakeAccess $access, SaveTeamAction $action, ?string $teamId = null)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | IntakeAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $action | SaveTeamAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $teamId | ?string | Opcional · null | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($action->execute($request->user(), new SaveTeamData($data[<texto>], $data[<texto>], $data[<texto>]), $team), $team ? 200 : 201)

**Llamadas directas observadas:** $request->filled, $request->user, $request->merge, $request->validate, $access->team, response, $action->execute, new SaveTeamData

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/IntakeController.php:91, hasta línea 100. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeController::team · línea 102

**Qué hace:** Realiza team dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function team(Request $request, IntakeAccess $access, string $teamId)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | IntakeAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $teamId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($team)

**Llamadas directas observadas:** $access->team, $request->user, response

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/IntakeController.php:102, hasta línea 107. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeController::committee · línea 109

**Qué hace:** Realiza committee dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function committee(Request $request, IntakeAccess $access, AssignCommitteeAction $action, string $teamId, string $membershipId)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | IntakeAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $action | AssignCommitteeAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $teamId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $membershipId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($action->execute($access->team($request->user(), $teamId), $membershipId, $data[<texto>]))

**Llamadas directas observadas:** $request->validate, Rule::in, response, $action->execute, $access->team, $request->user

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/IntakeController.php:109, hasta línea 114. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeController::lookup · línea 116

**Qué hace:** Realiza lookup dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function lookup(Request $request, LookupClientAction $action)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | LookupClientAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($action->execute($request->user(), $data[<texto>], $data[<texto>]))

**Llamadas directas observadas:** $request->input, $request->merge, Curp::normalize, $request->validate, new Curp, response, $action->execute, $request->user

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/IntakeController.php:116, hasta línea 124. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeController::applications · línea 126

**Qué hace:** Realiza applications dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function applications(Request $request, IntakeAccess $access)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | IntakeAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json(ClientApplication::whereIn(<texto>, $access->teams($request->user())->select(<texto>))->with([<texto>, <texto>])->latest()->paginate(20, [<texto>, <texto>, <texto>

**Llamadas directas observadas:** response, ClientApplication::whereIn, $access->teams, $request->user

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/IntakeController.php:126, hasta línea 129. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeController::createOfflineClient · línea 131

**Qué hace:** Realiza create offline client dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function createOfflineClient(SaveApplicationRequest $request, CreateOfflineClientAction $action)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | SaveApplicationRequest | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | CreateOfflineClientAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($action->execute($request->user(), SaveApplicationData::fromArray($request->validated()), $extra[<texto>]), 201)->header(<texto>, <texto>)

**Llamadas directas observadas:** $request->validate, response, $action->execute, $request->user, SaveApplicationData::fromArray, $request->validated

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/IntakeController.php:131, hasta línea 136. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeController::syncCorrection · línea 138

**Qué hace:** Realiza sync correction dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function syncCorrection(SaveApplicationRequest $request, SyncCorrectionAction $action)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | SaveApplicationRequest | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | SyncCorrectionAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($action->execute($request->user(), SaveApplicationData::fromArray($request->validated()), $operation[<texto>]))->header(<texto>, <texto>)

**Llamadas directas observadas:** $request->validate, response, $action->execute, $request->user, SaveApplicationData::fromArray, $request->validated

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/IntakeController.php:138, hasta línea 143. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeController::saveApplication · línea 145

**Qué hace:** Realiza save application dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function saveApplication(SaveApplicationRequest $request, SaveApplicationAction $action)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | SaveApplicationRequest | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | SaveApplicationAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($action->execute($request->user(), SaveApplicationData::fromArray($request->validated())))

**Llamadas directas observadas:** response, $action->execute, $request->user, SaveApplicationData::fromArray, $request->validated

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/IntakeController.php:145, hasta línea 148. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


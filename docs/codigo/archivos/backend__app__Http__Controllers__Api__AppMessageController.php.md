# backend/app/Http/Controllers/Api/AppMessageController.php

Referencia estática; código fuente: [archivo](../../../backend/app/Http/Controllers/Api/AppMessageController.php).

## AppMessageController::inbox · línea 16

**Qué hace:** Realiza inbox dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function inbox(Request $request, MessageAccess $access)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | MessageAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => $rows, <texto> => $page->hasMorePages(), <texto> => (clone $query)->whereNull(<texto>)->count()])->header(<texto>, <texto>)

**Llamadas directas observadas:** $access->identity, $request->user, $request->validate, DB::table, collect, $page->items, response, $page->hasMorePages

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/AppMessageController.php:16, hasta línea 25. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AppMessageController::callback@L22 · línea 22

**Qué hace:** Callback anónimo utilizado en collect.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($m)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $m | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [<texto> => $m->id, <texto> => $m->kind, <texto> => $m->title, <texto> => Crypt::decryptString($m->body), <texto> => $m->created_at, <texto> => $m->read_at]

**Llamadas directas observadas:** Crypt::decryptString

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/AppMessageController.php:22, hasta línea 22. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AppMessageController::read · línea 27

**Qué hace:** Prepara una consulta o representación de datos para Backend / app. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function read(Request $request, MessageAccess $access, string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | MessageAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->noContent()

**Llamadas directas observadas:** $access->identity, $request->user, DB::table, $q->exists, $q->whereNull, response

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/AppMessageController.php:27, hasta línea 35. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AppMessageController::branches · línea 37

**Qué hace:** Prepara una consulta o representación de datos para Backend / app. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function branches(Request $request, MessageAccess $access)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | MessageAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => $q->orderBy(<texto>)->get([<texto>, <texto>])])->header(<texto>, <texto>)

**Llamadas directas observadas:** $request->user, $access->authorizeSend, DB::table, $actor->hasAnyRole, $q->where, response, $q->orderBy

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/AppMessageController.php:37, hasta línea 47. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AppMessageController::recipients · línea 49

**Qué hace:** Realiza recipients dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function recipients(Request $request, MessageAccess $access)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | MessageAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => $q->orderBy($v[<texto>] === <texto> ? <texto> : <texto>)->limit(20)->get()->map(function ($r) { if (isset($r->last_name)) { $r->name .= <texto>.$r->las

**Llamadas directas observadas:** $request->validate, $access->recipients, $request->user, $q->where, response, $q->orderBy

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/AppMessageController.php:49, hasta línea 77. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AppMessageController::callback@L58 · línea 58

**Qué hace:** Callback anónimo utilizado en $q->where.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($w) use ($v, $term, $prefix)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $w | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** $w->whereRaw, $w->orWhereRaw

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/AppMessageController.php:58, hasta línea 67. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AppMessageController::callback@L69 · línea 69

**Qué hace:** Callback anónimo utilizado en $q->orderBy.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($r)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $r | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $r

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/AppMessageController.php:69, hasta línea 76. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AppMessageController::send · línea 79

**Qué hace:** Coordina la operación send en Backend / app. Revisar validaciones, llamadas y efectos listados antes de utilizarla.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function send(Request $request, MessageAccess $access, MessageWriter $writer)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | MessageAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $writer | MessageWriter | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => $result, <texto> => <texto>, <texto> => <texto>], 201)->header(<texto>, <texto>)

**Llamadas directas observadas:** $request->user, $access->authorizeSend, $request->validate, DB::transaction, response

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Http/Controllers/Api/AppMessageController.php:79, hasta línea 107. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AppMessageController::callback@L85 · línea 85

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $access, $writer, $v)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $saved[<texto>]; $id

**Llamadas directas observadas:** User::whereKey, $access->recipients, DB::table, $writer->create, now, Str::uuid

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Http/Controllers/Api/AppMessageController.php:85, hasta línea 104. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


# backend/app/Http/Controllers/Api/DocumentController.php

Referencia estática; código fuente: [archivo](../../../backend/app/Http/Controllers/Api/DocumentController.php).

## DocumentController::index · línea 18

**Qué hace:** Prepara una consulta o representación de datos para Backend / app. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function index(Request $request, DocumentAccess $access, string $type, string $source)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | DocumentAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $type | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $source | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => (bool) $canAuthorization, <texto> => $type === <texto> ? $record->version : ($type === <texto> ? ($documents->first()?->source_version ?? 1) : $record-

**Llamadas directas observadas:** $access->source, $request->user, DB::table, $documents->pluck, Team::findOrFail, $team->memberships, app, response, $documents->first

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/DocumentController.php:18, hasta línea 31. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## DocumentController::issue · línea 33

**Qué hace:** Realiza issue dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function issue(Request $request, IssueDocumentAction $action, string $type, string $source)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | IssueDocumentAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $type | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $source | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => $action->execute($request->user(), $type, $source, $v[<texto>])])

**Llamadas directas observadas:** $request->validate, response, $action->execute, $request->user

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/DocumentController.php:33, hasta línea 38. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## DocumentController::show · línea 40

**Qué hace:** Prepara una consulta o representación de datos para Backend / app. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function show(Request $request, DocumentAccess $access, string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | DocumentAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => $row->html, <texto> => $row->sha256])->header(<texto>, <texto>)

**Llamadas directas observadas:** $access->document, $request->user, response

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/DocumentController.php:40, hasta línea 46. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## DocumentController::print · línea 48

**Qué hace:** Realiza print dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function print(Request $request, PrintContractAccessAction $action, string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | PrintContractAccessAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => $action->execute($request->user(), $id)])->header(<texto>, <texto>)

**Llamadas directas observadas:** response, $action->execute, $request->user

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/DocumentController.php:48, hasta línea 51. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## DocumentController::attach · línea 53

**Qué hace:** Realiza attach dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function attach(Request $request, DocumentAccess $access, string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | DocumentAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => $existing]); response()->json([<texto> => $saved])

**Llamadas directas observadas:** $access->document, $request->user, $request->validate, $request->file, $file->getRealPath, DB::table, response, Str::uuid, Storage::disk, DB::transaction

**Validaciones/errores:** $request->validate, Excepción propagada por throw

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos. Contiene llamadas de escritura de archivo/almacenamiento.

**Evidencia:** backend/app/Http/Controllers/Api/DocumentController.php:53, hasta línea 88. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## DocumentController::callback@L69 · línea 69

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($request, $id, $hash, $path, $file, $fileId)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $existing; $fileId

**Llamadas directas observadas:** DB::table, $request->user, $file->getSize

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/DocumentController.php:69, hasta línea 78. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## DocumentController::download · línea 90

**Qué hace:** Realiza download dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function download(Request $request, DocumentAccess $access, string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | DocumentAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response($content)->header(<texto>, <texto>)->header(<texto>, <texto>.$id.<texto>)->header(<texto>, <texto>)->header(<texto>, <texto>)

**Llamadas directas observadas:** DB::table, $access->document, $request->user, Storage::disk, response

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Contiene llamadas de escritura de archivo/almacenamiento.

**Evidencia:** backend/app/Http/Controllers/Api/DocumentController.php:90, hasta línea 99. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


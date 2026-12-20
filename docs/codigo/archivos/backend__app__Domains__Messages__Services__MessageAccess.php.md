# backend/app/Domains/Messages/Services/MessageAccess.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Messages/Services/MessageAccess.php).

## MessageAccess::identity · línea 11

**Qué hace:** Realiza identity dentro de Backend / Messages. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function identity($actor): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | No declarado explícitamente | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [$actor instanceof ClientAccount ? <texto> : <texto>, $actor->id]

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Messages/Services/MessageAccess.php:11, hasta línea 14. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## MessageAccess::authorizeSend · línea 16

**Qué hace:** Realiza authorize send dentro de Backend / Messages. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function authorizeSend(User $actor): void
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |

**Salida declarada:** void

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** $actor->hasRole, $actor->can

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Messages/Services/MessageAccess.php:16, hasta línea 19. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## MessageAccess::recipients · línea 21

**Qué hace:** Realiza recipients dentro de Backend / Messages. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function recipients(User $actor, string $type)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $type | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $q

**Llamadas directas observadas:** $this->authorizeSend, DB::table, $actor->hasAnyRole, $q->where

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Messages/Services/MessageAccess.php:21, hasta línea 34. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## MessageAccess::callback@L27 · línea 27

**Qué hace:** Callback anónimo utilizado en DB::table.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($w)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $w | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $w->whereNull(<texto>)->orWhere(fn ($v) => $v->where(<texto>, true)->whereNull(<texto>))

**Llamadas directas observadas:** $w->whereNull

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Messages/Services/MessageAccess.php:27, hasta línea 27. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## MessageAccess::callback@L27 · línea 27

**Qué hace:** Callback anónimo utilizado en $w->whereNull.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($v)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $v | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $v->where(<texto>, true)->whereNull(<texto>)

**Llamadas directas observadas:** $v->where

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Messages/Services/MessageAccess.php:27, hasta línea 27. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## MessageAccess::active · línea 36

**Qué hace:** Realiza active dentro de Backend / Messages. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function active(string $type, string $id): bool
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $type | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** bool

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $a && $a->is_active && ! $a->must_change_password && $a->client && in_array($a->client->status, [<texto>, <texto>]) && $a->client->branch?->is_active; $a && $a->is_active && ! $a->deleted_at && (! $a->branch_id || DB::table(<texto>)->where(<texto>, $a->branch_id)->where(<texto>, true)->whereNull(<texto>)->exists())

**Llamadas directas observadas:** ClientAccount::with, User::find, DB::table

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Messages/Services/MessageAccess.php:36, hasta línea 46. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


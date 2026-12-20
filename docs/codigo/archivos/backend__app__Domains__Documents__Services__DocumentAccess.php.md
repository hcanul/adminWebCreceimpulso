# backend/app/Domains/Documents/Services/DocumentAccess.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Documents/Services/DocumentAccess.php).

## DocumentAccess::source · línea 14

**Qué hace:** Realiza source dentro de Backend / Documents. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function source(User $actor, string $type, string $id, bool $lock = false)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $type | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |
| $lock | bool | Opcional · false | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $q->findOrFail($id)

**Llamadas directas observadas:** app, $actor->can, Team::query, $intake->global, $q->where, $intake->teams, ClientApplication::query, $intake->allowed, $q->whereIn, $q->whereExists, $q->lockForUpdate, $q->findOrFail

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Solicita bloqueo de filas; su efecto depende del motor/transacción.

**Evidencia:** backend/app/Domains/Documents/Services/DocumentAccess.php:14, hasta línea 53. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## DocumentAccess::callback@L42 · línea 42

**Qué hace:** Callback anónimo utilizado en $q->whereExists.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($sub)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $sub | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $sub->selectRaw(<texto>)->from(<texto>)->join(<texto>, <texto>, <texto>, <texto>)->whereIn(<texto>, $visibleLoans)->whereColumn(<texto>, <texto>)->whereColumn(<texto>, <texto>)

**Llamadas directas observadas:** $sub->selectRaw

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Documents/Services/DocumentAccess.php:42, hasta línea 42. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## DocumentAccess::document · línea 55

**Qué hace:** Realiza document dentro de Backend / Documents. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function document(User $actor, string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $row

**Llamadas directas observadas:** DB::table, $this->source

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Documents/Services/DocumentAccess.php:55, hasta línea 62. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


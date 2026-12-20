# backend/app/Domains/Documents/Services/AuthorizationForm.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Documents/Services/AuthorizationForm.php).

## AuthorizationForm::available · línea 11

**Qué hace:** Realiza available dentro de Backend / Documents. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function available(Team $team): bool
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $team | Team | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** bool

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** ! LoanApplication::withTrashed()->where(<texto>, $team->id)->where(<texto>, $team->branch_id)->where(<texto>, <texto>)->exists()

**Llamadas directas observadas:** LoanApplication::withTrashed

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Documents/Services/AuthorizationForm.php:11, hasta línea 14. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AuthorizationForm::snapshot · línea 16

**Qué hace:** Realiza snapshot dentro de Backend / Documents. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function snapshot(Team $team, ?LoanApplication $source = null): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $team | Team | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $source | ?LoanApplication | Opcional · null | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => <texto>, <texto> => $team->branch?->name, <texto> => $team->name, <texto> => $previousCycle, <texto> => $previousCycle + 1, <texto> => $previous?->id, <texto> => $previ

**Llamadas directas observadas:** $this->available, LoanApplication::withTrashed, $history->where, $history->orderByDesc, collect, $team->load, $team->memberships->sortBy

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Documents/Services/AuthorizationForm.php:16, hasta línea 49. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AuthorizationForm::callback@L23 · línea 23

**Qué hace:** Callback anónimo utilizado en $history->where.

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

**Expresiones de retorno observadas:** $q->where(<texto>, <texto>, $source->created_at) ->orWhere(fn ($q) => $q->where(<texto>, $source->created_at)->where(<texto>, <texto>, $source->id))

**Llamadas directas observadas:** $q->where

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Documents/Services/AuthorizationForm.php:23, hasta línea 24. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AuthorizationForm::callback@L24 · línea 24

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

**Expresiones de retorno observadas:** $q->where(<texto>, $source->created_at)->where(<texto>, <texto>, $source->id)

**Llamadas directas observadas:** $q->where

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Documents/Services/AuthorizationForm.php:24, hasta línea 24. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AuthorizationForm::callback@L32 · línea 32

**Qué hace:** Callback anónimo utilizado en $team->memberships->sortBy.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($membership) use ($previousMembers)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $membership | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** null; [<texto> => $client->id, <texto> => $client->folio, <texto> => trim($client->first_name.<texto>.$client->last_name), <texto> => $prior[<texto>] ?? <texto>]

**Llamadas directas observadas:** $previousMembers->get

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Documents/Services/AuthorizationForm.php:32, hasta línea 42. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


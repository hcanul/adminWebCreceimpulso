# backend/app/Domains/Credit/Services/CreditStatement.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Credit/Services/CreditStatement.php).

## CreditStatement::payload · línea 13

**Qué hace:** Cruza 16 cuotas, pagos, reversos, mora y garantías para mostrar saldo y vencimientos.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function payload(User $actor, string $id): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::transaction(function () use ($actor, $id, $access) { // Collections and reversals acquire this lock before changing installments. // No balance or history query precedes it wit

**Llamadas directas observadas:** $access->authorize, DB::transaction

**Validaciones/errores:** $access->authorize

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Credit/Services/CreditStatement.php:13, hasta línea 124. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditStatement::callback@L18 · línea 18

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $id, $access)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [ <texto> => $fees, <texto> => [ <texto> => $loan->id, <texto> => $loan->folio, <texto> => $loan->status, <texto> => $loan->team?->name, <texto> => $loan->branch?->name, <texto> =>

**Llamadas directas observadas:** $access->query, DB::table, $collections->rows, now, $collections->memberBalances, $rows->count, collect, app, CreditCalculator::money, CreditCalculator::scaled, $payments->pluck, $payments->map, $guaranteeState[<texto>]->map, $members->sum, $rows->map

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditStatement.php:18, hasta línea 123. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditStatement::callback@L32 · línea 32

**Qué hace:** Callback anónimo utilizado en collect.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($r)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $r | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $r[<texto>].<texto>.$r[<texto>]

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditStatement.php:32, hasta línea 32. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditStatement::callback@L38 · línea 38

**Qué hace:** Callback anónimo utilizado en collect.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($member) use ($rows, $balances)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $member | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $balances[$member[<texto>]] + [ <texto> => $member[<texto>], <texto> => $member[<texto>], <texto> => $member[<texto>][<texto>], <texto> => $member[<texto>][<texto>], <texto> => $me

**Llamadas directas observadas:** $rows->where, $schedule->count, $schedule->pluck, CreditCalculator::scaled, CreditCalculator::money

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditStatement.php:38, hasta línea 61. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditStatement::callback@L74 · línea 74

**Qué hace:** Callback anónimo utilizado en $payments->map.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($payment) use ($loan, $allocations, $reversals, &$validPaid)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $payment | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $payment

**Llamadas directas observadas:** CreditCalculator::money, CreditCalculator::scaled, $payment->allocations->sum

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditStatement.php:74, hasta línea 90. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditStatement::callback@L79 · línea 79

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($a)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $a | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** ($a->kind ?? <texto>) === <texto>

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditStatement.php:79, hasta línea 79. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditStatement::callback@L79 · línea 79

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($a)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $a | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** CreditCalculator::scaled((string) $a->amount)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditStatement.php:79, hasta línea 79. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditStatement::callback@L81 · línea 81

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($allocation)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $allocation | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $allocation

**Llamadas directas observadas:** CreditCalculator::money, CreditCalculator::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditStatement.php:81, hasta línea 86. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditStatement::callback@L87 · línea 87

**Qué hace:** Callback anónimo utilizado en $payment->allocations->sum.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($a)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $a | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** CreditCalculator::scaled($a->amount)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditStatement.php:87, hasta línea 87. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditStatement::callback@L92 · línea 92

**Qué hace:** Callback anónimo utilizado en $guaranteeState[<texto>]->map.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($event) use (&$validPaid)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $event | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [<texto> => $event->id, <texto> => $event->amount, <texto> => $event->applied_on, <texto> => $event->reversal?->reversed_on, <texto> => collect($event->allocations)->map(fn ($a) =>

**Llamadas directas observadas:** CreditCalculator::scaled, collect

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditStatement.php:92, hasta línea 98. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditStatement::callback@L97 · línea 97

**Qué hace:** Callback anónimo utilizado en collect.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($a)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $a | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [<texto> => $a->client_id, <texto> => CreditCalculator::money(CreditCalculator::scaled((string) $a->amount)), <texto> => $a->number, <texto> => $a->due_on]

**Llamadas directas observadas:** CreditCalculator::money, CreditCalculator::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditStatement.php:97, hasta línea 97. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditStatement::callback@L99 · línea 99

**Qué hace:** Callback anónimo utilizado en $members->sum.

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

**Expresiones de retorno observadas:** CreditCalculator::scaled($m[<texto>])

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditStatement.php:99, hasta línea 99. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditStatement::callback@L115 · línea 115

**Qué hace:** Callback anónimo utilizado en $rows->map.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($r)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $r | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [ <texto> => $r->client_id, <texto> => $r->number, <texto> => $r->due_on, <texto> => CreditCalculator::money(CreditCalculator::scaled((string) $r->amount_due)), <texto> => CreditCa

**Llamadas directas observadas:** CreditCalculator::money, CreditCalculator::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditStatement.php:115, hasta línea 119. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


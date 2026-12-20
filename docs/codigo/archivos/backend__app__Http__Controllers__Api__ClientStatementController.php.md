# backend/app/Http/Controllers/Api/ClientStatementController.php

Referencia estática; código fuente: [archivo](../../../backend/app/Http/Controllers/Api/ClientStatementController.php).

## ClientStatementController::__invoke · línea 16

**Qué hace:** Realiza __invoke dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function __invoke(Request $request)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($data)->header(<texto>, <texto>)

**Llamadas directas observadas:** $request->user, DB::transaction, response

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Http/Controllers/Api/ClientStatementController.php:16, hasta línea 81. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ClientStatementController::callback@L19 · línea 19

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($clientId)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [<texto> => false]; [<texto> => true, <texto> => false, <texto> => $today, <texto> => $loan->folio, <texto> => $loan->team?->name, <texto> => [<texto> => CreditCalculator::scaled($member[<texto>]), <t

**Llamadas directas observadas:** LoanApplication::where, $loans->count, $loans->first, DB::table, app, collect, CreditCalculator::money, CreditCalculator::scaled, $expectedIds->contains, $rows->pluck, $expectedIds->all, $rows->groupBy, $schedule->count, $schedule->pluck, now, $personalFees->sum, $rows->where

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/ClientStatementController.php:19, hasta línea 78. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ClientStatementController::callback@L21 · línea 21

**Qué hace:** Callback anónimo utilizado en LoanApplication::where.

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

**Expresiones de retorno observadas:** $q->where(<texto>, $clientId)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/ClientStatementController.php:21, hasta línea 21. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ClientStatementController::callback@L31 · línea 31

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

**Evidencia:** backend/app/Http/Controllers/Api/ClientStatementController.php:31, hasta línea 31. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ClientStatementController::callback@L42 · línea 42

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($schedule) use ($today)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $schedule | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $schedule->groupBy(<texto>)->sortKeys()->map(function ($week, $number) use ($today) { abort_unless($week->pluck(<texto>)->unique()->count() === 1, 409, <texto>); $amount = $paid = 

**Llamadas directas observadas:** $schedule->groupBy

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/ClientStatementController.php:42, hasta línea 59. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ClientStatementController::callback@L43 · línea 43

**Qué hace:** Callback anónimo utilizado en $schedule->groupBy.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($week, $number) use ($today)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $week | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $number | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [<texto> => (int) $number, <texto> => $date, <texto> => $amount, <texto> => $paid, <texto> => $remaining, <texto> => $status]

**Llamadas directas observadas:** $week->pluck, CreditCalculator::scaled, $week->first

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/ClientStatementController.php:43, hasta línea 58. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ClientStatementController::callback@L62 · línea 62

**Qué hace:** Callback anónimo utilizado en collect.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($f)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $f | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [ <texto> => $f[<texto>], <texto> => CreditCalculator::scaled($f[<texto>]), <texto> => CreditCalculator::scaled($f[<texto>]), <texto> => CreditCalculator::scaled($f[<texto>]), <tex

**Llamadas directas observadas:** CreditCalculator::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/ClientStatementController.php:62, hasta línea 66. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


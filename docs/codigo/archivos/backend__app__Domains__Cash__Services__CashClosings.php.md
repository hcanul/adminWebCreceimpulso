# backend/app/Domains/Cash/Services/CashClosings.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Cash/Services/CashClosings.php).

## CashClosings::authorize · línea 16

**Qué hace:** Comprueba condiciones de autorización y detiene la operación cuando no se cumplen.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function authorize(User $actor, string $permission = <texto>): void
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $permission | string | Opcional · <texto> | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** void

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** $actor->hasRole, $actor->can

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:16, hasta línea 19. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CashClosings::authorizeBranch · línea 21

**Qué hace:** Comprueba condiciones de autorización y detiene la operación cuando no se cumplen.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function authorizeBranch(User $actor, string $branchId): void
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $branchId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** void

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** app, DB::table

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:21, hasta línea 25. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CashClosings::query · línea 27

**Qué hace:** Prepara una consulta o representación de datos para Backend / Cash. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function query(User $actor): Builder
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |

**Salida declarada:** Builder

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $q

**Llamadas directas observadas:** $this->authorize, DB::table, app, $q->where, $actor->hasRole, $actor->can

**Validaciones/errores:** $this->authorize

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:27, hasta línea 39. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CashClosings::pending · línea 41

**Qué hace:** Realiza pending dentro de Backend / Cash. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function pending(User $actor, string $branch, string $date): Builder
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $branch | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $date | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Builder

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::table(<texto>)->where(<texto>, $branch)->where(<texto>, $actor->id)->where(<texto>, $date)->whereRaw(<texto>) ->whereNotExists(fn ($q) => $q->selectRaw(<texto>)->from(<texto>)-

**Llamadas directas observadas:** DB::table

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:41, hasta línea 46. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CashClosings::callback@L44 · línea 44

**Qué hace:** Callback anónimo utilizado en DB::table.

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

**Expresiones de retorno observadas:** $q->selectRaw(<texto>)->from(<texto>)->whereColumn(<texto>, <texto>)

**Llamadas directas observadas:** $q->selectRaw

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:44, hasta línea 44. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CashClosings::callback@L45 · línea 45

**Qué hace:** Callback anónimo utilizado en DB::table.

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

**Expresiones de retorno observadas:** $q->selectRaw(<texto>)->from(<texto>)->whereColumn(<texto>, <texto>)

**Llamadas directas observadas:** $q->selectRaw

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:45, hasta línea 45. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CashClosings::summary · línea 48

**Qué hace:** Realiza summary dentro de Backend / Cash. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function summary(Collection $rows): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $rows | Collection | Requerido | Colección o lista de registros de trabajo; revisar tipo declarado. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => Money::money($cash), <texto> => Money::money($bank), <texto> => $rows->count(), <texto> => hash(<texto>, $rows->map(fn ($r) => [$r->id, $r->method, Money::money(Money::

**Llamadas directas observadas:** Money::scaled, Money::money, $rows->count, $rows->map

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:48, hasta línea 63. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CashClosings::callback@L62 · línea 62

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

**Expresiones de retorno observadas:** [$r->id, $r->method, Money::money(Money::scaled((string) $r->amount))]

**Llamadas directas observadas:** Money::money, Money::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:62, hasta línea 62. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CashClosings::preview · línea 65

**Qué hace:** Realiza preview dentro de Backend / Cash. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function preview(User $actor, string $branch, string $date, int $page): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $branch | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $date | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $page | int | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::transaction(function () use ($actor, $branch, $date, $page) { // Collection and closing use this same lock: a payment cannot slip into a reviewed batch. User::whereKey($actor->

**Llamadas directas observadas:** $this->authorize, $this->authorizeBranch, DB::transaction

**Validaciones/errores:** $this->authorize, $this->authorizeBranch

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:65, hasta línea 77. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CashClosings::callback@L70 · línea 70

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $branch, $date, $page)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $this->summary($rows) + [<texto> => $this->paymentDetails($this->pending($actor, $branch, $date), $page)]

**Llamadas directas observadas:** User::whereKey, $this->pending, DB::raw, $this->summary, $this->paymentDetails

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:70, hasta línea 76. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CashClosings::paymentDetails · línea 79

**Qué hace:** Realiza payment details dentro de Backend / Cash. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function paymentDetails(Builder $query, int $page)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $query | Builder | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $page | int | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $page

**Llamadas directas observadas:** $query->join, DB::raw, $page->setCollection, $this->withBreakdown, $page->getCollection

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:79, hasta línea 86. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CashClosings::withBreakdown · línea 88

**Qué hace:** Realiza with breakdown dentro de Backend / Cash. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function withBreakdown(Collection $rows): Collection
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $rows | Collection | Requerido | Colección o lista de registros de trabajo; revisar tipo declarado. |

**Salida declarada:** Collection

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $rows->map(function ($row) use ($fees) { $id = $row->credit_payment_id ?? $row->id; $total = Money::scaled((string) $row->amount); $fee = isset($row->cash_cut_amount) ? 0 : ($fees[

**Llamadas directas observadas:** app, $rows->map

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:88, hasta línea 103. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CashClosings::callback@L90 · línea 90

**Qué hace:** Callback anónimo utilizado en $rows->map.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($row)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $row | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $row->credit_payment_id ?? $row->id

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:90, hasta línea 90. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CashClosings::callback@L92 · línea 92

**Qué hace:** Callback anónimo utilizado en $rows->map.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($row) use ($fees)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $row | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $row

**Llamadas directas observadas:** Money::scaled, Money::money

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:92, hasta línea 102. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CashClosings::callback@L95 · línea 95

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

**Expresiones de retorno observadas:** Money::scaled($a->amount)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:95, hasta línea 95. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CashClosings::normalize · línea 105

**Qué hace:** Realiza normalize dentro de Backend / Cash. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function normalize(object $row): object
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $row | object | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** object

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $row

**Llamadas directas observadas:** CarbonImmutable::parse, Money::money, Money::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:105, hasta línea 115. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CashClosings::report · línea 117

**Qué hace:** Prepara una consulta o representación de datos para Backend / Cash. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function report(User $actor, string $id): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [ <texto> => $record, <texto> => $payments, <texto> => $adjustments, <texto> => [ <texto> => $adjustmentTotals[<texto>], <texto> => $adjustmentTotals[<texto>], <texto> => $adjustme

**Llamadas directas observadas:** $this->query, DB::table, DB::raw, $this->withBreakdown, $this->normalize, $this->summary, $adjustments->count, now

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:117, hasta línea 165. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CashClosings::callback@L128 · línea 128

**Qué hace:** Callback anónimo utilizado en DB::table.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($payment)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $payment | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $payment

**Llamadas directas observadas:** Money::money, Money::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:128, hasta línea 132. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CashClosings::callback@L146 · línea 146

**Qué hace:** Callback anónimo utilizado en DB::table.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($adjustment)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $adjustment | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $adjustment

**Llamadas directas observadas:** Money::money, Money::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:146, hasta línea 150. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CashClosings::detail · línea 167

**Qué hace:** Prepara una consulta o representación de datos para Backend / Cash. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function detail(User $actor, string $id, int $page = 1, int $adjustmentsPage = 1): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |
| $page | int | Opcional · 1 | Significado contextual; ver explicación del método y tipo de entrada. |
| $adjustmentsPage | int | Opcional · 1 | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => $adjustments, <texto> => $this->normalize($row), <texto> => $this->paymentDetails($q, $page)]

**Llamadas directas observadas:** $this->query, DB::table, DB::raw, $adjustments->setCollection, $this->withBreakdown, $adjustments->getCollection, $this->normalize, $this->paymentDetails

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:167, hasta línea 182. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CashClosings::callback@L173 · línea 173

**Qué hace:** Callback anónimo utilizado en DB::table.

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

**Llamadas directas observadas:** Money::money, Money::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Services/CashClosings.php:173, hasta línea 177. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


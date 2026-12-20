# backend/app/Domains/Guarantees/Services/GuaranteeBalance.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Guarantees/Services/GuaranteeBalance.php).

## GuaranteeBalance::activeAllocations · línea 16

**Qué hace:** Realiza active allocations dentro de Backend / Guarantees. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function activeAllocations(string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::table(<texto>)->join(<texto>, <texto>, <texto>, <texto>)->where(<texto>, $id)->whereNotExists(fn ($q) => $q->selectRaw(<texto>)->from(<texto>)->whereColumn(<texto>, <texto>))->

**Llamadas directas observadas:** DB::table

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Guarantees/Services/GuaranteeBalance.php:16, hasta línea 19. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## GuaranteeBalance::callback@L18 · línea 18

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

**Evidencia:** backend/app/Domains/Guarantees/Services/GuaranteeBalance.php:18, hasta línea 18. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## GuaranteeBalance::payload · línea 21

**Qué hace:** Prepara una consulta o representación de datos para Backend / Guarantees. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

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

**Expresiones de retorno observadas:** DB::transaction(function () use ($visible) { $loan = LoanApplication::whereKey($visible->id)->lockForUpdate()->firstOrFail(); return $this->forLoan($loan); })

**Llamadas directas observadas:** app, DB::transaction

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Guarantees/Services/GuaranteeBalance.php:21, hasta línea 30. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## GuaranteeBalance::callback@L25 · línea 25

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($visible)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $this->forLoan($loan)

**Llamadas directas observadas:** LoanApplication::whereKey, $this->forLoan

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Guarantees/Services/GuaranteeBalance.php:25, hasta línea 29. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## GuaranteeBalance::forLoan · línea 32

**Qué hace:** Realiza for loan dentro de Backend / Guarantees. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function forLoan(LoanApplication $loan): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $loan | LoanApplication | Requerido | Crédito y su contexto financiero. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => $loan->folio, <texto> => $loan->status, <texto> => $today, <texto> => $availableOn, <texto> => $today >= $availableOn, <texto> => hash(<texto>, app(CreditCollections::c

**Llamadas directas observadas:** DB::table, app, $this->activeAllocations, $rows->count, collect, Money::money, Money::scaled, $active->where, $rows->where, $history->pluck, CarbonImmutable::parse, now, $active->toJson

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Guarantees/Services/GuaranteeBalance.php:32, hasta línea 69. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## GuaranteeBalance::callback@L41 · línea 41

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

**Evidencia:** backend/app/Domains/Guarantees/Services/GuaranteeBalance.php:41, hasta línea 41. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## GuaranteeBalance::callback@L50 · línea 50

**Qué hace:** Callback anónimo utilizado en $active->where.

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

**Expresiones de retorno observadas:** Money::scaled((string) $a->amount)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Guarantees/Services/GuaranteeBalance.php:50, hasta línea 50. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## GuaranteeBalance::callback@L51 · línea 51

**Qué hace:** Callback anónimo utilizado en $rows->where.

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

**Expresiones de retorno observadas:** Money::scaled((string) $r->amount_due) - Money::scaled((string) $r->amount_paid)

**Llamadas directas observadas:** Money::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Guarantees/Services/GuaranteeBalance.php:51, hasta línea 51. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## GuaranteeBalance::callback@L60 · línea 60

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

**Expresiones de retorno observadas:** Money::scaled((string) $a->amount)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Guarantees/Services/GuaranteeBalance.php:60, hasta línea 60. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


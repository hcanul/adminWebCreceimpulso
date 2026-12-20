# backend/app/Domains/LateFees/Services/LateFeeLedger.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/LateFees/Services/LateFeeLedger.php).

## LateFeeLedger::policy · línea 14

**Qué hace:** Realiza policy dentro de Backend / LateFees. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public static function policy(): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => WeeklyLateFeeCalculator::POLICY, <texto> => 10, <texto> => <texto>, <texto> => <texto>, <texto> => false, <texto> => [<texto>, <texto>, <texto>], <texto> => <texto>]

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:14, hasta línea 19. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::enabled · línea 21

**Qué hace:** Realiza enabled dentro de Backend / LateFees. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function enabled(LoanApplication $loan): bool
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $loan | LoanApplication | Requerido | Crédito y su contexto financiero. |

**Salida declarada:** bool

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** (bool) $policy

**Llamadas directas observadas:** self::policy

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:21, hasta línea 34. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::state · línea 37

**Qué hace:** Prepara una consulta o representación de datos para Backend / LateFees. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function state(LoanApplication $loan, Collection $rows, bool $persist = false): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $loan | LoanApplication | Requerido | Crédito y su contexto financiero. |
| $rows | Collection | Requerido | Colección o lista de registros de trabajo; revisar tipo declarado. |
| $persist | bool | Opcional · false | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => $manualPaid->all(), <texto> => false, <texto> => <texto>, <texto> => <texto>, <texto> => <texto>, <texto> => []]; $this->calculate($loan, $rows, $saved, $paid, null, $persist) + [<texto> => $manualPaid->all()]

**Llamadas directas observadas:** DB::table, $this->enabled, $manualPaid->all, $this->calculate

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:37, hasta línea 51. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::callback@L40 · línea 40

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

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:40, hasta línea 40. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::callback@L41 · línea 41

**Qué hace:** Callback anónimo utilizado en DB::table.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($parts)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $parts | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Money::money($parts->sum(fn ($part) => Money::scaled((string) $part->amount)))

**Llamadas directas observadas:** $parts->sum

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:41, hasta línea 41. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::callback@L41 · línea 41

**Qué hace:** Callback anónimo utilizado en $parts->sum.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($part)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $part | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Money::scaled((string) $part->amount)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:41, hasta línea 41. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::callback@L45 · línea 45

**Qué hace:** Callback anónimo utilizado en DB::table.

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

**Expresiones de retorno observadas:** $row->loan_installment_id.<texto>.$row->charged_on

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:45, hasta línea 45. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::callback@L47 · línea 47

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

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:47, hasta línea 47. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::statesFor · línea 54

**Qué hace:** Prepara una consulta o representación de datos para Backend / LateFees. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function statesFor(Collection $loans): Collection
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $loans | Collection | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Collection

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** collect(); $loans->mapWithKeys(fn ($loan) => [$loan->id => $this->calculate($loan, $installments->get($loan->id, collect()), $saved->get($loan->id, collect())->keyBy(fn ($row) => $row->loan_i

**Llamadas directas observadas:** $loans->filter, $loans->isEmpty, $loans->pluck, DB::table, $payments->concat, $loans->mapWithKeys

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:54, hasta línea 81. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::callback@L56 · línea 56

**Qué hace:** Callback anónimo utilizado en $loans->filter.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($loan)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $loan | No declarado explícitamente | Requerido | Crédito y su contexto financiero. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $this->enabled($loan)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:56, hasta línea 56. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::callback@L65 · línea 65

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

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:65, hasta línea 65. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::callback@L69 · línea 69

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

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:69, hasta línea 69. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::callback@L73 · línea 73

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

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:73, hasta línea 73. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::callback@L77 · línea 77

**Qué hace:** Callback anónimo utilizado en $loans->mapWithKeys.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($loan)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $loan | No declarado explícitamente | Requerido | Crédito y su contexto financiero. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [$loan->id => $this->calculate($loan, $installments->get($loan->id, collect()), $saved->get($loan->id, collect())->keyBy(fn ($row) => $row->loan_installment_id.<texto>.$row->charge

**Llamadas directas observadas:** $this->calculate, $installments->get, $saved->get

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:77, hasta línea 80. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::callback@L79 · línea 79

**Qué hace:** Callback anónimo utilizado en $saved->get.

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

**Expresiones de retorno observadas:** $row->loan_installment_id.<texto>.$row->charged_on

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:79, hasta línea 79. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::calculate · línea 83

**Qué hace:** Realiza calculate dentro de Backend / LateFees. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
private function calculate(LoanApplication $loan, Collection $rows, Collection $saved, Collection $paid, ?Collection $events, bool $persist): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $loan | LoanApplication | Requerido | Crédito y su contexto financiero. |
| $rows | Collection | Requerido | Colección o lista de registros de trabajo; revisar tipo declarado. |
| $saved | Collection | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $paid | Collection | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $events | ?Collection | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $persist | bool | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => true, <texto> => self::policy(), <texto> => $sum(<texto>), <texto> => $sum(<texto>), <texto> => $sum(<texto>), <texto> => $result]

**Llamadas directas observadas:** app, now, $saved->get, Uuid::uuid5, Money::money, Money::scaled, DB::table, collect, self::policy

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:83, hasta línea 106. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::callback@L98 · línea 98

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($part)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $part | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Money::scaled((string) $part->amount)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:98, hasta línea 98. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::callback@L102 · línea 102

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

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:102, hasta línea 102. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::callback@L103 · línea 103

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($key)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $key | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Money::money(array_sum(array_map(fn ($r) => Money::scaled($r[$key]), $result)))

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:103, hasta línea 103. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::callback@L103 · línea 103

**Qué hace:** Callback anónimo utilizado en Money::money.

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

**Expresiones de retorno observadas:** Money::scaled($r[$key])

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:103, hasta línea 103. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::allocations · línea 108

**Qué hace:** Une aplicaciones de mora calculada y mora cobrada manualmente para recibos e historial.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```php
public function allocations(array $paymentIds): Collection
```

**Entradas:** paymentIds: UUIDs de pagos a consultar.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $paymentIds | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Collection

**Resultado:** Collection de aplicaciones identificadas como late_fee; no registra un nuevo cobro.

**Expresiones de retorno observadas:** DB::table(<texto>)->join(<texto>, <texto>, <texto>, <texto>) ->join(<texto>, <texto>, <texto>, <texto>)->whereIn(<texto>, $paymentIds) ->orderBy(<texto>)->orderBy(<texto>)->get([<t

**Llamadas directas observadas:** DB::table

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:108, hasta línea 121. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::callback@L115 · línea 115

**Qué hace:** Callback anónimo utilizado en DB::table.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($row)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $row | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $row

**Llamadas directas observadas:** Money::money, Money::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:115, hasta línea 120. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::members · línea 123

**Qué hace:** Prepara una consulta o representación de datos para Backend / LateFees. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function members(Collection $members, array $state): Collection
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $members | Collection | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $state | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Collection

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $members->map(function ($member) use ($state) { $fee = collect($state[<texto>])->where(<texto>, $member[<texto>])->sum(fn ($row) => Money::scaled($row[<texto>])); $member[<texto>] 

**Llamadas directas observadas:** $members->map

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:123, hasta línea 142. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::callback@L125 · línea 125

**Qué hace:** Callback anónimo utilizado en $members->map.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($member) use ($state)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $member | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $member

**Llamadas directas observadas:** collect, Money::money, Money::scaled, CarbonImmutable::parse, now

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:125, hasta línea 141. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::callback@L126 · línea 126

**Qué hace:** Callback anónimo utilizado en collect.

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

**Expresiones de retorno observadas:** Money::scaled($row[<texto>])

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:126, hasta línea 126. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::callback@L130 · línea 130

**Qué hace:** Callback anónimo utilizado en collect.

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

**Expresiones de retorno observadas:** Money::scaled($row[<texto>])

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:130, hasta línea 130. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeeLedger::callback@L132 · línea 132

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

**Expresiones de retorno observadas:** Money::scaled($r[<texto>]) > 0

**Llamadas directas observadas:** Money::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeeLedger.php:132, hasta línea 132. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


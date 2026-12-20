# backend/app/Domains/LateFees/Services/LateFeePreview.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/LateFees/Services/LateFeePreview.php).

## LateFeePreview::assessments · línea 13

**Qué hace:** Realiza assessments dentro de Backend / LateFees. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function assessments(string $loanId, Collection $installments, string $asOf, ?Collection $events = null): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $loanId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $installments | Collection | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $asOf | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $events | ?Collection | Opcional · null | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $details

**Llamadas directas observadas:** DB::table, $payments->concat, Money::scaled, $history->sum, $calculator->chargeDates, $history->count, $calculator->assess, Money::money

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeePreview.php:13, hasta línea 55. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeePreview::callback@L33 · línea 33

**Qué hace:** Callback anónimo utilizado en $history->sum.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($event)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $event | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Money::scaled((string) $event->amount)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeePreview.php:33, hasta línea 33. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeePreview::forLoan · línea 57

**Qué hace:** Realiza for loan dentro de Backend / LateFees. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function forLoan(string $loanId, Collection $installments, string $asOf): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $loanId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $installments | Collection | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $asOf | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [ <texto> => <texto>, <texto> => WeeklyLateFeeCalculator::POLICY, <texto> => 10, <texto> => $asOf, <texto> => Money::money($total), <texto> => $details, ]

**Llamadas directas observadas:** collect, $this->assessments, $rows->filter, $positive->isEmpty, $positive->first, $positive->sum, Money::money, $positive->map

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeePreview.php:57, hasta línea 78. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeePreview::callback@L62 · línea 62

**Qué hace:** Callback anónimo utilizado en $rows->filter.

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

**Expresiones de retorno observadas:** Money::scaled($row[<texto>]) > 0

**Llamadas directas observadas:** Money::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeePreview.php:62, hasta línea 62. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeePreview::callback@L67 · línea 67

**Qué hace:** Callback anónimo utilizado en $positive->sum.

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

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeePreview.php:67, hasta línea 67. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LateFeePreview::callback@L70 · línea 70

**Qué hace:** Callback anónimo utilizado en $positive->map.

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

**Expresiones de retorno observadas:** array_intersect_key($row, array_flip([<texto>, <texto>, <texto>, <texto>]))

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/LateFeePreview.php:70, hasta línea 70. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


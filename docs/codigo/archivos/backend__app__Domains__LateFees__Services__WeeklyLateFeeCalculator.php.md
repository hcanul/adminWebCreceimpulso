# backend/app/Domains/LateFees/Services/WeeklyLateFeeCalculator.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/LateFees/Services/WeeklyLateFeeCalculator.php).

## WeeklyLateFeeCalculator::chargeDates · línea 13

**Qué hace:** Realiza charge dates dentro de Backend / LateFees. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function chargeDates(string $dueOn, string $asOf): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $dueOn | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $asOf | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $dates

**Llamadas directas observadas:** $this->date, $due->addDay, $date->lessThanOrEqualTo, $date->addWeek, $date->toDateString

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/WeeklyLateFeeCalculator.php:13, hasta línea 23. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## WeeklyLateFeeCalculator::chargeCents · línea 26

**Qué hace:** Realiza charge cents dentro de Backend / LateFees. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function chargeCents(int $baseCents): int
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $baseCents | int | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** int

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** intdiv($baseCents + 5, 10)

**Llamadas directas observadas:** new InvalidArgumentException

**Validaciones/errores:** new InvalidArgumentException

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/WeeklyLateFeeCalculator.php:26, hasta línea 33. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## WeeklyLateFeeCalculator::assess · línea 36

**Qué hace:** Realiza assess dentro de Backend / LateFees. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function assess(string $dueOn, string $asOf, array $basesByDate): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $dueOn | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $asOf | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $basesByDate | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => self::POLICY, <texto> => $total, <texto> => $charges]

**Llamadas directas observadas:** $this->chargeDates, new InvalidArgumentException, $this->chargeCents

**Validaciones/errores:** new InvalidArgumentException

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/WeeklyLateFeeCalculator.php:36, hasta línea 55. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## WeeklyLateFeeCalculator::date · línea 57

**Qué hace:** Realiza date dentro de Backend / LateFees. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
private function date(string $value): CarbonImmutable
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $value | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** CarbonImmutable

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** CarbonImmutable::createFromFormat(<texto>, $value, <texto>)

**Llamadas directas observadas:** new InvalidArgumentException, CarbonImmutable::createFromFormat

**Validaciones/errores:** new InvalidArgumentException

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LateFees/Services/WeeklyLateFeeCalculator.php:57, hasta línea 65. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


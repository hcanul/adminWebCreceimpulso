# backend/app/Domains/Credit/Services/CreditCalculator.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Credit/Services/CreditCalculator.php).

## CreditCalculator::scaled · línea 11

**Qué hace:** Convierte un importe decimal no negativo a entero con la escala indicada, sin usar coma flotante.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```php
public static function scaled(string $value, int $places = 2): int
```

**Entradas:** value: cadena decimal sin separadores de miles; places: número de decimales, por defecto 2.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $value | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $places | int | Opcional · 2 | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** int

**Resultado:** Entero escalado: por ejemplo 800.25 y escala 2 producen 80025. No añade símbolo monetario.

**Expresiones de retorno observadas:** (int) $whole * (10 ** $places) + (int) str_pad($fraction, $places, <texto>)

**Llamadas directas observadas:** ValidationException::withMessages

**Validaciones/errores:** Excepción propagada por throw

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditCalculator.php:11, hasta línea 19. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditCalculator::money · línea 21

**Qué hace:** Formatea centavos enteros como cadena decimal de dos posiciones.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```php
public static function money(int $cents): string
```

**Entradas:** cents: cantidad entera en centavos; no interpreta unidades de pesos.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $cents | int | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** string

**Resultado:** Cadena de importe, por ejemplo 80025 produce 800.25. No es formato de presentación con moneda.

**Expresiones de retorno observadas:** intdiv($cents, 100).<texto>.str_pad((string) ($cents % 100), 2, <texto>, STR_PAD_LEFT)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditCalculator.php:21, hasta línea 24. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditCalculator::estimate · línea 26

**Qué hace:** Calcula la cuota semanal, total de 16 semanas, interés global, garantía del 10% y entrega neta, con redondeo entero.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```php
public function estimate(int $principal, string $factor): array
```

**Entradas:** principal: centavos del capital aprobado; factor: pesos semanales por cada 1,000 de capital.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $principal | int | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $factor | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** Array con principal, weekly_payment, total_repayment, interest, guarantee y net_delivery, como cadenas decimales.

**Expresiones de retorno observadas:** [<texto> => self::money($principal), <texto> => self::money($weekly), <texto> => self::money($total), <texto> => self::money($total - $principal), <texto> => self::money($guarantee

**Llamadas directas observadas:** self::scaled, ValidationException::withMessages, self::money

**Validaciones/errores:** Excepción propagada por throw

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditCalculator.php:26, hasta línea 38. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


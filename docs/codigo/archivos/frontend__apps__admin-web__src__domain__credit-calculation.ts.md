# frontend/apps/admin-web/src/domain/credit-calculation.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/admin-web/src/domain/credit-calculation.ts).

## cents · línea 2

**Qué hace:** Valida una cadena decimal monetaria y la convierte a centavos BigInt.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```ts
function cents(value: string): bigint
```

**Entradas:** value: cadena no negativa con hasta 12 dígitos enteros y dos decimales; sin comas.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| value | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** bigint

**Resultado:** bigint. Por ejemplo cents("800.25") representa 80025n.

**Expresiones de retorno observadas:** BigInt(whole!) * 100n + BigInt(fraction.padEnd(2, <texto>))

**Llamadas directas observadas:** /^\d{1,12}(?:\.\d{1,2})?$/.test, Error, value.split, BigInt, fraction.padEnd

**Validaciones/errores:** Excepción propagada por throw

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/domain/credit-calculation.ts:2, hasta línea 7. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## decimal · línea 8

**Qué hace:** Convierte centavos BigInt a una cadena monetaria decimal.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```ts
function decimal(value: bigint): string
```

**Entradas:** value: centavos BigInt; los consumidores financieros trabajan con importes no negativos.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| value | bigint | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** string

**Resultado:** string con dos posiciones decimales; no agrega símbolo monetario.

**Expresiones de retorno observadas:** <texto>

**Llamadas directas observadas:** String(value % 100n).padStart, String

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/domain/credit-calculation.ts:8, hasta línea 10. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## estimateCredit · línea 11

**Qué hace:** Calcula la estimación frontend equivalente al cálculo de 16 semanas del backend.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```ts
function estimateCredit(amount: string, factor: string): Estimate
```

**Entradas:** amount: capital en pesos como cadena; factor: tasa semanal con hasta cuatro decimales.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| amount | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| factor | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Estimate

**Resultado:** Estimate con capital, cuota, total, interés, garantía y neto. Puede lanzar Error por importe o factor inválido.

**Expresiones de retorno observadas:** { principal: decimal(capital), weekly_payment: decimal(weekly), total_repayment: decimal(total), interest: decimal(total - capital), guarantee: decimal(guarantee), net_delivery: de

**Llamadas directas observadas:** /^\d{1,4}(?:\.\d{1,4})?$/.test, Error, cents, factor.split, BigInt, fraction.padEnd, decimal

**Validaciones/errores:** Excepción propagada por throw

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/domain/credit-calculation.ts:11, hasta línea 28. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## sumEstimates · línea 29

**Qué hace:** Suma las propiedades monetarias de varias estimaciones usando centavos BigInt.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```ts
function sumEstimates(rows: Estimate[]): Estimate
```

**Entradas:** rows: array de Estimate individuales.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| rows | Estimate[] | Requerido | Colección o lista de registros de trabajo; revisar tipo declarado. |

**Salida declarada:** Estimate

**Resultado:** Estimate agregado; no modifica los elementos originales.

**Expresiones de retorno observadas:** Object.fromEntries( keys.map((key) => [key, decimal(rows.reduce((sum, row) => sum + cents(row[key]), 0n))]), ) as unknown as Estimate

**Llamadas directas observadas:** Object.fromEntries, keys.map

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/domain/credit-calculation.ts:29, hasta línea 41. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L39 · línea 39

**Qué hace:** Callback anónimo utilizado en keys.map.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(key)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| key | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [key, decimal(rows.reduce((sum, row) => sum + cents(row[key]), 0n))]

**Llamadas directas observadas:** decimal, rows.reduce

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/domain/credit-calculation.ts:39, hasta línea 39. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L39 · línea 39

**Qué hace:** Callback anónimo utilizado en rows.reduce.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(sum, row)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| sum | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| row | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** sum + cents(row[key])

**Llamadas directas observadas:** cents

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/domain/credit-calculation.ts:39, hasta línea 39. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## money · línea 42

**Qué hace:** Realiza money dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
(value: string | null | undefined)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| value | string  /  null  /  undefined | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** value == null ? <texto> : new Intl.NumberFormat(<texto>, { style: <texto>, currency: <texto> }).format(Number(value))

**Llamadas directas observadas:** new Intl.NumberFormat(<texto>, { style: <texto>, currency: <texto> }).format, new Intl.NumberFormat, Number

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/domain/credit-calculation.ts:42, hasta línea 45. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


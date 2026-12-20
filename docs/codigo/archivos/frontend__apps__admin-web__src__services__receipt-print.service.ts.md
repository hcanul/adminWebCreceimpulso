# frontend/apps/admin-web/src/services/receipt-print.service.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/admin-web/src/services/receipt-print.service.ts).

## escape · línea 10

**Qué hace:** Realiza escape dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
(value: string | number | null | undefined)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| value | string  /  number  /  null  /  undefined | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** String(value ?? <texto>).replace( /[&<><texto><texto>&quot;<texto>": <texto> })[char] ?? char, )

**Llamadas directas observadas:** String

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/services/receipt-print.service.ts:10, hasta línea 15. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L13 · línea 13

**Qué hace:** Callback anónimo utilizado en String.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(char)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| char | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** ({ <texto>: <texto>, <texto>: <texto>, <texto>: <texto>, <texto>: <texto>, <texto>: <texto> })[char] ?? char

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/services/receipt-print.service.ts:13, hasta línea 14. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## receiptPrintDocument · línea 18

**Qué hace:** Realiza receipt print document dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function receiptPrintDocument( receipt: PaymentReceipt, qr: string, logo: string, format: ReceiptPrintFormat, rowsPerPart = 6, ): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| receipt | PaymentReceipt | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| qr | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| logo | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| format | ReceiptPrintFormat | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| rowsPerPart | No declarado explícitamente | Opcional · 6 | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** <texto>body{width:${format === <texto> ? <texto> : <texto>}mm;margin:0 auto}header{display:block;text-align:center}.brand{max-width:100%;width:42mm}.facts{display:block}.facts>div{

**Llamadas directas observadas:** parts.push, receipt.allocations.slice, parts .map((rows, index) => letter ? <texto> : copy(rows, index, <texto>), ) .join, parts .map, escape

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/services/receipt-print.service.ts:18, hasta línea 56. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## copy · línea 32

**Qué hace:** Realiza copy dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function copy(rows: PaymentReceipt[<texto>], index: number, recipient: string)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| rows | PaymentReceipt['allocations'] | Requerido | Colección o lista de registros de trabajo; revisar tipo declarado. |
| index | number | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| recipient | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** <texto> · Parte ${index + 1} de ${parts.length}<texto><div class=<texto>><b>Banco / folio:</b> ${escape(receipt.bank_name)} · ${escape(receipt.bank_reference)} <b>Fecha depósito:</

**Llamadas directas observadas:** escape, money, rows.map((row) => <texto><br>Cargo ${escape(row.charged_on)}<texto>).join, rows.map

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/services/receipt-print.service.ts:32, hasta línea 41. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L39 · línea 39

**Qué hace:** Callback anónimo utilizado en rows.map.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(row)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| row | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** <texto><br>Cargo ${escape(row.charged_on)}<texto>

**Llamadas directas observadas:** escape, money

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/services/receipt-print.service.ts:39, hasta línea 39. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L39 · línea 39

**Qué hace:** Callback anónimo utilizado en rows.map.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(row)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| row | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** <texto><br>Cargo ${escape(row.charged_on)}<texto>

**Llamadas directas observadas:** escape, money

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/services/receipt-print.service.ts:39, hasta línea 39. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L43 · línea 43

**Qué hace:** Callback anónimo utilizado en parts .map.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(rows, index)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| rows | No declarado explícitamente | Requerido | Colección o lista de registros de trabajo; revisar tipo declarado. |
| index | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** letter ? <texto> : copy(rows, index, <texto>)

**Llamadas directas observadas:** copy

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/services/receipt-print.service.ts:43, hasta línea 46. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


# frontend/apps/staff-app/src/domain/credit-schedule.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/staff-app/src/domain/credit-schedule.ts).

## weeklyDates · línea 4

**Qué hace:** Realiza weekly dates dentro de staff-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function weeklyDates(firstDue: string): string[]
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| firstDue | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** string[]

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Array.from({ length: 16 }, (_, index) => { const date = new Date(first); date.setUTCDate(date.getUTCDate() + 7 * index); return date.toISOString().slice(0, 10); })

**Llamadas directas observadas:** /^\d{4}-\d{2}-\d{2}$/.test, Error, new Date, Number.isFinite, first.getTime, first.toISOString().slice, first.toISOString, Array.from

**Validaciones/errores:** Excepción propagada por throw

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/domain/credit-schedule.ts:4, hasta línea 14. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L9 · línea 9

**Qué hace:** Callback anónimo utilizado en Array.from.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(_, index)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| _ | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| index | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** date.toISOString().slice(0, 10)

**Llamadas directas observadas:** new Date, date.setUTCDate, date.getUTCDate, date.toISOString().slice, date.toISOString

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/domain/credit-schedule.ts:9, hasta línea 13. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## previewSchedule · línea 15

**Qué hace:** Realiza preview schedule dentro de staff-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function previewSchedule(terms: AuthorizationTerms, firstDue: string): Installment[]
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| terms | AuthorizationTerms | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| firstDue | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Installment[]

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** weeklyDates(firstDue).flatMap((due_on, index) => terms.members.map((member) => ({ client_id: member.client_id, number: index + 1, due_on, amount_due: member.estimate.weekly_payment

**Llamadas directas observadas:** weeklyDates(firstDue).flatMap, weeklyDates

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/domain/credit-schedule.ts:15, hasta línea 25. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L16 · línea 16

**Qué hace:** Callback anónimo utilizado en weeklyDates.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(due_on, index)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| due_on | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| index | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** terms.members.map((member) => ({ client_id: member.client_id, number: index + 1, due_on, amount_due: member.estimate.weekly_payment, amount_paid: <texto>, }))

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/domain/credit-schedule.ts:16, hasta línea 23. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L17 · línea 17

**Qué hace:** Callback anónimo utilizado en terms.members.map.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(member)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| member | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** ({ client_id: member.client_id, number: index + 1, due_on, amount_due: member.estimate.weekly_payment, amount_paid: <texto>, })

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/domain/credit-schedule.ts:17, hasta línea 23. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## groupSchedule · línea 26

**Qué hace:** Realiza group schedule dentro de staff-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function groupSchedule(rows: Installment[])
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| rows | Installment[] | Requerido | Colección o lista de registros de trabajo; revisar tipo declarado. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Array.from(new Set(rows.map((row) => row.number))) .sort((a, b) => a - b) .map((number) => { const members = rows.filter((row) => row.number === number); return { number, due_on: m

**Llamadas directas observadas:** Array.from(new Set(rows.map((row) => row.number))) .sort((a, b) => a - b) .map, Array.from(new Set(rows.map((row) => row.number))) .sort, Array.from, new Set, rows.map

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/domain/credit-schedule.ts:26, hasta línea 37. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L27 · línea 27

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

**Expresiones de retorno observadas:** row.number

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/domain/credit-schedule.ts:27, hasta línea 27. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L28 · línea 28

**Qué hace:** Callback anónimo utilizado en Array.from.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(a, b)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| a | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| b | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** a - b

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/domain/credit-schedule.ts:28, hasta línea 28. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L29 · línea 29

**Qué hace:** Callback anónimo utilizado en Array.from.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(number)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| number | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** { number, due_on: members[0]!.due_on, amount_due: decimal(members.reduce((sum, row) => sum + cents(row.amount_due), 0n)), }

**Llamadas directas observadas:** rows.filter, decimal, members.reduce

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/domain/credit-schedule.ts:29, hasta línea 36. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L30 · línea 30

**Qué hace:** Callback anónimo utilizado en rows.filter.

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

**Expresiones de retorno observadas:** row.number === number

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/domain/credit-schedule.ts:30, hasta línea 30. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L34 · línea 34

**Qué hace:** Callback anónimo utilizado en members.reduce.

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

**Expresiones de retorno observadas:** sum + cents(row.amount_due)

**Llamadas directas observadas:** cents

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/domain/credit-schedule.ts:34, hasta línea 34. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


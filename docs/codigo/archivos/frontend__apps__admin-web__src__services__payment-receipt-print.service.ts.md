# frontend/apps/admin-web/src/services/payment-receipt-print.service.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/admin-web/src/services/payment-receipt-print.service.ts).

## printSavedPayment · línea 7

**Qué hace:** Obtiene el recibo de un pago ya guardado, construye QR y formato de carta/ticket e inicia impresión.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```ts
async function printSavedPayment(target: Window, id: string, format: ReceiptPrintFormat)
```

**Entradas:** target: ventana; id: UUID del pago; format: letter, ticket80 o ticket58.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| target | Window | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |
| format | ReceiptPrintFormat | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Promise sin payload público declarado. Puede rechazar si recibo/QR/ventana fallan o el detalle no cabe. No crea otro cobro.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** receiptsService.get, QRCode.toDataURL, new URL, renderDocumentPrintWindow, receiptPrintDocument

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Interactúa con ventanas/DOM o impresión del dispositivo.

**Evidencia:** frontend/apps/admin-web/src/services/payment-receipt-print.service.ts:7, hasta línea 41. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L19 · línea 19

**Qué hace:** Callback anónimo utilizado en renderDocumentPrintWindow.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(doc)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| doc | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** [...doc.querySelectorAll<HTMLElement>(<texto>)].some, doc.querySelectorAll, new Error, Math.min, Math.max, Math.ceil, doc.body.getBoundingClientRect, doc.createElement, doc.head.appendChild

**Validaciones/errores:** new Error

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/services/payment-receipt-print.service.ts:19, hasta línea 39. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L23 · línea 23

**Qué hace:** Callback anónimo utilizado en [...doc.querySelectorAll<HTMLElement>.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(copy)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| copy | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** copy.scrollHeight > copy.clientHeight + 2

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/services/payment-receipt-print.service.ts:23, hasta línea 23. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


# frontend/apps/admin-web/src/stores/receipt-print.store.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/admin-web/src/stores/receipt-print.store.ts).

## callback@L5 · línea 5

**Qué hace:** Callback anónimo utilizado en defineStore.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** { format, setFormat }

**Llamadas directas observadas:** localStorage.getItem, ref, receiptPrintFormats.some

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Lee o modifica almacenamiento local/seguro, según las llamadas listadas.

**Evidencia:** frontend/apps/admin-web/src/stores/receipt-print.store.ts:5, hasta línea 27. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L13 · línea 13

**Qué hace:** Callback anónimo utilizado en receiptPrintFormats.some.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(item)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| item | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** item.value === saved

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/stores/receipt-print.store.ts:13, hasta línea 13. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## setFormat · línea 17

**Qué hace:** Realiza set format dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function setFormat(value: ReceiptPrintFormat)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| value | ReceiptPrintFormat | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** return sin valor

**Llamadas directas observadas:** receiptPrintFormats.some, localStorage.setItem

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Lee o modifica almacenamiento local/seguro, según las llamadas listadas.

**Evidencia:** frontend/apps/admin-web/src/stores/receipt-print.store.ts:17, hasta línea 25. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L18 · línea 18

**Qué hace:** Callback anónimo utilizado en receiptPrintFormats.some.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(item)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| item | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** item.value === value

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/stores/receipt-print.store.ts:18, hasta línea 18. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


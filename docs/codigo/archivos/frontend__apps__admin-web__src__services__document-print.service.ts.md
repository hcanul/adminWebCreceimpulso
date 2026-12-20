# frontend/apps/admin-web/src/services/document-print.service.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/admin-web/src/services/document-print.service.ts).

## openDocumentPrintWindow · línea 2

**Qué hace:** Reserva una pestaña de impresión durante el gesto del usuario para reducir bloqueos de ventanas emergentes.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```ts
function openDocumentPrintWindow(): Window
```

**Entradas:** Sin parámetros; depende de window.open del entorno.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** Window

**Resultado:** Window independiente con opener eliminado, o Error si no pudo abrirse. No registra un pago.

**Expresiones de retorno observadas:** target

**Llamadas directas observadas:** window.open, new Error

**Validaciones/errores:** new Error

**Efectos y dependencias:** Interactúa con ventanas/DOM o impresión del dispositivo.

**Evidencia:** frontend/apps/admin-web/src/services/document-print.service.ts:2, hasta línea 12. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## renderDocumentPrintWindow · línea 15

**Qué hace:** Sanitiza una copia HTML para impresión, espera imágenes/fuentes y abre el diálogo del sistema.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```ts
async function renderDocumentPrintWindow( target: Window, html: string, beforePrint?: (document: Document) => void, ): Promise<void>
```

**Entradas:** target: Window reservada; html: HTML de impresión; beforePrint: callback opcional de validación/ajuste.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| target | Window | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| html | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| beforePrint | (document: Document) => void | Opcional | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Promise<void>

**Resultado:** Promise<void>. Escribe solo la ventana de impresión y llama print; no confirma si salió papel.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** new Error, new DOMParser().parseFromString, new DOMParser, parsed .querySelectorAll(<texto>) .forEach, parsed .querySelectorAll, parsed.querySelectorAll(<texto>).forEach, parsed.querySelectorAll, parsed.createElement, parsed.head.prepend, parsed.head.append, target.document.open, target.document.write, target.document.close, target.document.createElement, tools.setAttribute, button.addEventListener, tools.append, target.document.body.prepend, [...target.document.images].map, Promise.race, Promise.all, new Promise<void>, clearTimeout, beforePrint, target.focus, target.print

**Validaciones/errores:** new Error

**Efectos y dependencias:** Interactúa con ventanas/DOM o impresión del dispositivo.

**Evidencia:** frontend/apps/admin-web/src/services/document-print.service.ts:15, hasta línea 85. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L26 · línea 26

**Qué hace:** Callback anónimo utilizado en parsed .querySelectorAll.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(node)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| node | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** node.remove()

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/services/document-print.service.ts:26, hasta línea 26. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L27 · línea 27

**Qué hace:** Callback anónimo utilizado en parsed.querySelectorAll.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(node)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| node | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** /^on/i.test, /^(?:javascript|vbscript):/i.test, attr.value.trim, node.removeAttribute

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/services/document-print.service.ts:27, hasta línea 32. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L52 · línea 52

**Qué hace:** Callback anónimo utilizado en button.addEventListener.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** target.focus, target.print

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Interactúa con ventanas/DOM o impresión del dispositivo.

**Evidencia:** frontend/apps/admin-web/src/services/document-print.service.ts:52, hasta línea 55. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L61 · línea 61

**Qué hace:** Callback anónimo utilizado en [...target.document.images].map.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(img)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| img | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** img.complete ? Promise.resolve() : new Promise<void>((resolve) => { img.addEventListener(<texto>, () => resolve(), { once: true }); img.addEventListener(<texto>, () => resolve(), {

**Llamadas directas observadas:** Promise.resolve, new Promise<void>

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/services/document-print.service.ts:61, hasta línea 67. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L64 · línea 64

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(resolve)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| resolve | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** img.addEventListener

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/services/document-print.service.ts:64, hasta línea 67. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L65 · línea 65

**Qué hace:** Callback anónimo utilizado en img.addEventListener.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** resolve()

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/services/document-print.service.ts:65, hasta línea 65. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L66 · línea 66

**Qué hace:** Callback anónimo utilizado en img.addEventListener.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** resolve()

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/services/document-print.service.ts:66, hasta línea 66. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L73 · línea 73

**Qué hace:** Callback anónimo utilizado en Promise.race.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(resolve)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| resolve | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** setTimeout

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/services/document-print.service.ts:73, hasta línea 75. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## printDocumentFrame · línea 87

**Qué hace:** Realiza print document frame dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function printDocumentFrame( frame: HTMLIFrameElement | null | undefined, ): Promise<void>
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| frame | HTMLIFrameElement  /  null  /  undefined | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Promise<void>

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** return sin valor

**Llamadas directas observadas:** new Error, /Electron\//.test, view.focus, view.print, openDocumentPrintWindow, renderDocumentPrintWindow, target.close

**Validaciones/errores:** new Error, Excepción propagada por throw

**Efectos y dependencias:** Interactúa con ventanas/DOM o impresión del dispositivo.

**Evidencia:** frontend/apps/admin-web/src/services/document-print.service.ts:87, hasta línea 109. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


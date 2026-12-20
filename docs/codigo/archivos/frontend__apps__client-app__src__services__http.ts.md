# frontend/apps/client-app/src/services/http.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/client-app/src/services/http.ts).

## callback@L10 · línea 10

**Qué hace:** Callback anónimo utilizado en api.interceptors.request.use.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
async (config)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| config | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** config

**Llamadas directas observadas:** readSession

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/services/http.ts:10, hasta línea 14. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L16 · línea 16

**Qué hace:** Callback anónimo utilizado en api.interceptors.response.use.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(response)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| response | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** response

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/services/http.ts:16, hasta línea 16. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L17 · línea 17

**Qué hace:** Callback anónimo utilizado en api.interceptors.response.use.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
async (error: unknown)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| error | unknown | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Promise.reject(error instanceof Error ? error : new Error(<texto>))

**Llamadas directas observadas:** axios.isAxiosError, sent.startsWith, removeSession, sent.slice, window.dispatchEvent, new Event, Promise.reject, new Error

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Puede emitir eventos para otros componentes.

**Evidencia:** frontend/apps/client-app/src/services/http.ts:17, hasta línea 28. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## errorMessage · línea 30

**Qué hace:** Realiza error message dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function errorMessage(error: unknown): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| error | unknown | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** <texto>; ( Object.values(data.errors || {}) .flat() .join(<texto>) || <texto> )

**Llamadas directas observadas:** axios.isAxiosError, Object.values(data.errors || {}) .flat() .join, Object.values(data.errors || {}) .flat, Object.values

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/services/http.ts:30, hasta línea 43. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


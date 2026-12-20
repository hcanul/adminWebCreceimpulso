# frontend/apps/client-app/src/services/server-settings.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/client-app/src/services/server-settings.ts).

## getServerAddress · línea 7

**Qué hace:** Realiza get server address dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function getServerAddress(): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** normalizeServerAddress(saved); defaultServer

**Llamadas directas observadas:** localStorage.getItem, normalizeServerAddress, localStorage.removeItem

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Lee o modifica almacenamiento local/seguro, según las llamadas listadas.

**Evidencia:** frontend/apps/client-app/src/services/server-settings.ts:7, hasta línea 17. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## saveServerAddress · línea 18

**Qué hace:** Realiza save server address dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function saveServerAddress(value: string): Promise<void>
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| value | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Promise<void>

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** normalizeServerAddress, removeBiometricAccess, rememberIdentifier, removeSession, localStorage.setItem, localStorage.getItem, new Error, window.location.reload

**Validaciones/errores:** new Error

**Efectos y dependencias:** Lee o modifica almacenamiento local/seguro, según las llamadas listadas.

**Evidencia:** frontend/apps/client-app/src/services/server-settings.ts:18, hasta línea 30. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## probeServer · línea 31

**Qué hace:** Realiza probe server dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function probeServer(value: string): Promise<number>
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| value | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Promise<number>

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Math.round(performance.now() - start)

**Llamadas directas observadas:** normalizeServerAddress, crypto.getRandomValues, new Uint8Array, Array.from(bytes, (v) => v.toString(16).padStart(2, <texto>)).join, Array.from, hex.slice, performance.now, axios.create, await probe.get, new Error, Math.round

**Validaciones/errores:** new Error

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/services/server-settings.ts:31, hasta línea 50. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L34 · línea 34

**Qué hace:** Callback anónimo utilizado en Array.from.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(v)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| v | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** v.toString(16).padStart(2, <texto>)

**Llamadas directas observadas:** v.toString

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/services/server-settings.ts:34, hasta línea 34. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## probeErrorMessage · línea 52

**Qué hace:** Realiza probe error message dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function probeErrorMessage(error: unknown): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| error | unknown | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** <texto>; error instanceof Error ? error.message : <texto>

**Llamadas directas observadas:** axios.isAxiosError

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/services/server-settings.ts:52, hasta línea 68. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


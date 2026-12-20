# frontend/apps/client-app/src/services/session.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/client-app/src/services/session.ts).

## serialize · línea 9

**Qué hace:** Realiza serialize dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function serialize<T>(work: () => Promise<T>): Promise<T>
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| work | () => Promise<T> | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Promise<T>

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** next

**Llamadas directas observadas:** pending.then, next.catch

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/services/session.ts:9, hasta línea 13. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L11 · línea 11

**Qué hace:** Callback anónimo utilizado en next.catch.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** undefined

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/services/session.ts:11, hasta línea 11. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## key · línea 14

**Qué hace:** Realiza key dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** <texto>

**Llamadas directas observadas:** encodeURIComponent, getServerAddress

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/services/session.ts:14, hasta línea 14. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## readSession · línea 15

**Qué hace:** Lee la sesión del ámbito actual y aplica expiración local; en nativo usa almacenamiento seguro.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```ts
function readSession(checkIdle = true): Promise<string | null>
```

**Entradas:** checkIdle: controla comprobación de inactividad; por defecto verdadero.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| checkIdle | No declarado explícitamente | Opcional · true | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Promise<string | null>

**Resultado:** Promise<string|null> con bearer o ausencia de sesión. No imprimir ni registrar su valor.

**Expresiones de retorno observadas:** serialize(async () => { if (!native) { const token = sessionStorage.getItem(sessionKey); if (token && checkIdle && sessionActivity.expired(token)) { sessionActivity.end(token); ses

**Llamadas directas observadas:** serialize

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/services/session.ts:15, hasta línea 48. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L16 · línea 16

**Qué hace:** Callback anónimo utilizado en serialize.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
async ()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** null; token; data.token

**Llamadas directas observadas:** sessionStorage.getItem, sessionActivity.expired, sessionActivity.end, sessionStorage.removeItem, window.dispatchEvent, new Event, SecureStorage.get, key, Date.now, SecureStorage.remove

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Lee o modifica almacenamiento local/seguro, según las llamadas listadas. Puede emitir eventos para otros componentes.

**Evidencia:** frontend/apps/client-app/src/services/session.ts:16, hasta línea 47. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## writeSession · línea 49

**Qué hace:** Realiza write session dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function writeSession(token: string): Promise<void>
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| token | string | Requerido | Credencial de sesión; no registrar su contenido. |

**Salida declarada:** Promise<void>

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** serialize(async () => { if (native) { await SecureStorage.set( key(), { token, expiresAt: Date.now() + 8 * 60 * 60 * 1000 }, false, false, KeychainAccess.whenUnlockedThisDeviceOnly

**Llamadas directas observadas:** serialize

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/services/session.ts:49, hasta línea 63. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L50 · línea 50

**Qué hace:** Callback anónimo utilizado en serialize.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
async ()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** SecureStorage.set, key, Date.now, sessionStorage.removeItem, sessionStorage.setItem, sessionActivity.begin

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Lee o modifica almacenamiento local/seguro, según las llamadas listadas.

**Evidencia:** frontend/apps/client-app/src/services/session.ts:50, hasta línea 62. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## removeSession · línea 64

**Qué hace:** Realiza remove session dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function removeSession(expected?: string): Promise<boolean>
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| expected | string | Opcional | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Promise<boolean>

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** serialize(async () => { if (native) { const data = (await SecureStorage.get(key(), false, false)) as { token?: string } | null; if (expected && data?.token !== expected) return fal

**Llamadas directas observadas:** serialize

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/services/session.ts:64, hasta línea 79. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L65 · línea 65

**Qué hace:** Callback anónimo utilizado en serialize.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
async ()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** false; true

**Llamadas directas observadas:** SecureStorage.get, key, sessionActivity.end, SecureStorage.remove, sessionStorage.getItem, sessionStorage.removeItem

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Lee o modifica almacenamiento local/seguro, según las llamadas listadas.

**Evidencia:** frontend/apps/client-app/src/services/session.ts:65, hasta línea 78. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


# frontend/apps/client-app/src/services/device-access.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/client-app/src/services/device-access.ts).

## key · línea 11

**Qué hace:** Realiza key dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
(kind: string)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| kind | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** <texto>

**Llamadas directas observadas:** encodeURIComponent, getServerAddress

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/services/device-access.ts:11, hasta línea 11. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## native · línea 12

**Qué hace:** Realiza native dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Capacitor.isNativePlatform()

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/services/device-access.ts:12, hasta línea 12. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## rememberedIdentifier · línea 18

**Qué hace:** Realiza remembered identifier dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function rememberedIdentifier(): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** localStorage.getItem(key(<texto>)) || <texto>; <texto>

**Llamadas directas observadas:** localStorage.getItem, key

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Lee o modifica almacenamiento local/seguro, según las llamadas listadas.

**Evidencia:** frontend/apps/client-app/src/services/device-access.ts:18, hasta línea 24. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## rememberIdentifier · línea 25

**Qué hace:** Realiza remember identifier dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function rememberIdentifier(identifier: string, enabled: boolean): void
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| identifier | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| enabled | boolean | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** void

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** localStorage.setItem, key, localStorage.removeItem

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Lee o modifica almacenamiento local/seguro, según las llamadas listadas.

**Evidencia:** frontend/apps/client-app/src/services/device-access.ts:25, hasta línea 28. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## biometricAvailability · línea 29

**Qué hace:** Realiza biometric availability dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function biometricAvailability()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** { available: false, label: <texto> }; { available: info.strongBiometryIsAvailable, label }

**Llamadas directas observadas:** native, BiometricAuth.checkBiometry

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/services/device-access.ts:29, hasta línea 41. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## hasBiometricAccess · línea 42

**Qué hace:** Realiza has biometric access dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function hasBiometricAccess(): boolean
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** boolean

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** native() && localStorage.getItem(key(<texto>)) === <texto>

**Llamadas directas observadas:** native, localStorage.getItem, key

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Lee o modifica almacenamiento local/seguro, según las llamadas listadas.

**Evidencia:** frontend/apps/client-app/src/services/device-access.ts:42, hasta línea 44. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## identifierHash · línea 45

**Qué hace:** Realiza identifier hash dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function identifierHash(identifier: string): Promise<string>
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| identifier | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Promise<string>

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Array.from(new Uint8Array(hash), (byte) => byte.toString(16).padStart(2, <texto>)).join(<texto>)

**Llamadas directas observadas:** crypto.subtle.digest, new TextEncoder().encode, new TextEncoder, identifier.trim().toLowerCase, identifier.trim, Array.from(new Uint8Array(hash), (byte) => byte.toString(16).padStart(2, <texto>)).join, Array.from, new Uint8Array

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/services/device-access.ts:45, hasta línea 51. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L50 · línea 50

**Qué hace:** Callback anónimo utilizado en Array.from.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(byte)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| byte | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** byte.toString(16).padStart(2, <texto>)

**Llamadas directas observadas:** byte.toString

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/services/device-access.ts:50, hasta línea 50. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## biometricAccountMatches · línea 52

**Qué hace:** Realiza biometric account matches dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function biometricAccountMatches(identifier: string): Promise<boolean>
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| identifier | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Promise<boolean>

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** localStorage.getItem(key(<texto>)) === (await identifierHash(identifier))

**Llamadas directas observadas:** localStorage.getItem, key, identifierHash

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Lee o modifica almacenamiento local/seguro, según las llamadas listadas.

**Evidencia:** frontend/apps/client-app/src/services/device-access.ts:52, hasta línea 54. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## removeBiometricAccess · línea 55

**Qué hace:** Realiza remove biometric access dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function removeBiometricAccess(): Promise<void>
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** Promise<void>

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** localStorage.removeItem, key, native, SecureStorage.remove

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Lee o modifica almacenamiento local/seguro, según las llamadas listadas.

**Evidencia:** frontend/apps/client-app/src/services/device-access.ts:55, hasta línea 59. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## authenticate · línea 60

**Qué hace:** Realiza authenticate dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function authenticate(): Promise<void>
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** Promise<void>

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** biometricAvailability, new Error, BiometricAuth.authenticate

**Validaciones/errores:** new Error

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/services/device-access.ts:60, hasta línea 71. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## enableBiometricAccess · línea 72

**Qué hace:** Guarda acceso protegido después del consentimiento y comprobación biométrica del dispositivo.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```ts
async function enableBiometricAccess(identifier: string, password: string): Promise<void>
```

**Entradas:** identifier: correo/folio según app; password: credencial de la cuenta ya autenticada.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| identifier | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| password | string | Requerido | Credencial sensible; nunca registrar su valor. |

**Salida declarada:** Promise<void>

**Resultado:** Promise<void>; escribe en almacenamiento seguro. No debe copiarse contraseña a logs o documentación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** authenticate, SecureStorage.set, key, getServerAddress, localStorage.setItem, identifierHash, localStorage.removeItem, SecureStorage.remove

**Validaciones/errores:** Excepción propagada por throw

**Efectos y dependencias:** Lee o modifica almacenamiento local/seguro, según las llamadas listadas.

**Evidencia:** frontend/apps/client-app/src/services/device-access.ts:72, hasta línea 91. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## biometricCredential · línea 92

**Qué hace:** Realiza biometric credential dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function biometricCredential(): Promise<DeviceCredential>
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** Promise<DeviceCredential>

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** value

**Llamadas directas observadas:** hasBiometricAccess, new Error, getServerAddress, authenticate, SecureStorage.get, key, removeBiometricAccess

**Validaciones/errores:** new Error

**Efectos y dependencias:** Lee o modifica almacenamiento local/seguro, según las llamadas listadas.

**Evidencia:** frontend/apps/client-app/src/services/device-access.ts:92, hasta línea 114. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


# frontend/apps/staff-app/src/services/offline-vault.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/staff-app/src/services/offline-vault.ts).

## scopeFor · línea 52

**Qué hace:** Realiza scope for dentro de staff-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
(user: StaffUser)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| user | StaffUser | Requerido | Cuenta o perfil utilizado como contexto de autorización. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** <texto>

**Llamadas directas observadas:** getServerAddress

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:52, hasta línea 53. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## database · línea 54

**Qué hace:** Realiza database dentro de staff-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function database()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** new Promise<IDBDatabase>((resolve, reject) => { const r = indexedDB.open(<texto>, 1); r.onupgradeneeded = () => r.result.createObjectStore(<texto>, { keyPath: <texto> }); r.onsucce

**Llamadas directas observadas:** new Error, new Promise<IDBDatabase>

**Validaciones/errores:** new Error

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:54, hasta línea 65. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L59 · línea 59

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(resolve, reject)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| resolve | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| reject | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** indexedDB.open

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Lee o modifica almacenamiento local/seguro, según las llamadas listadas.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:59, hasta línea 64. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L61 · línea 61

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** r.result.createObjectStore(<texto>, { keyPath: <texto> })

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:61, hasta línea 61. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L62 · línea 62

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** resolve(r.result)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:62, hasta línea 62. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L63 · línea 63

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** reject(new Error(<texto>))

**Llamadas directas observadas:** new Error

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:63, hasta línea 63. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## envelopes · línea 66

**Qué hace:** Realiza envelopes dentro de staff-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function envelopes(): Promise<Envelope[]>
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** Promise<Envelope[]>

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** await new Promise((resolve, reject) => { const r = db.transaction(<texto>).objectStore(<texto>).getAll(); r.onsuccess = () => resolve(r.result as Envelope[]); r.onerror = () => rej

**Llamadas directas observadas:** database, new Promise, db.close

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:66, hasta línea 77. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L69 · línea 69

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(resolve, reject)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| resolve | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| reject | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** db.transaction(<texto>).objectStore(<texto>).getAll, db.transaction(<texto>).objectStore, db.transaction

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:69, hasta línea 73. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L71 · línea 71

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** resolve(r.result as Envelope[])

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:71, hasta línea 71. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L72 · línea 72

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** reject(r.error || new Error(<texto>))

**Llamadas directas observadas:** new Error

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:72, hasta línea 72. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## localSpaces · línea 78

**Qué hace:** Realiza local spaces dentro de staff-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function localSpaces()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** (await envelopes()) .map((x) => x.id) .filter((id) => id.startsWith(getServerAddress() + <texto>))

**Llamadas directas observadas:** (await envelopes()) .map((x) => x.id) .filter, (await envelopes()) .map, envelopes

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:78, hasta línea 82. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L80 · línea 80

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(x)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| x | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** x.id

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:80, hasta línea 80. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L81 · línea 81

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(id)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| id | No declarado explícitamente | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** id.startsWith(getServerAddress() + <texto>)

**Llamadas directas observadas:** getServerAddress

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:81, hasta línea 81. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## unlockVault · línea 83

**Qué hace:** Abre o prepara el almacén offline cifrado con clave derivada PBKDF2/AES-GCM.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```ts
async function unlockVault( id: string, passphrase: string, user?: StaffUser, ): Promise<Vault>
```

**Entradas:** id: ámbito servidor/usuario/sucursal; passphrase: clave local; user: identidad opcional al crear.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |
| passphrase | string | Requerido | Clave local de cifrado; no persistirla en texto plano. |
| user | StaffUser | Opcional | Cuenta o perfil utilizado como contexto de autorización. |

**Salida declarada:** Promise<Vault>

**Resultado:** Promise<Vault> con datos descifrados y clave en memoria; no retorna contraseña del servidor.

**Expresiones de retorno observadas:** { id, revision: row?.revision || 0, salt, key, data }

**Llamadas directas observadas:** (await envelopes()).find, envelopes, scopeFor, new Error, crypto.getRandomValues, new Uint8Array, crypto.subtle.importKey, new TextEncoder().encode, new TextEncoder, crypto.subtle.deriveKey, JSON.parse, new TextDecoder().decode, new TextDecoder, crypto.subtle.decrypt, getServerAddress

**Validaciones/errores:** new Error

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:83, hasta línea 133. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L88 · línea 88

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(x)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| x | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** x.id === id

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:88, hasta línea 88. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## persistVault · línea 134

**Qué hace:** Cifra y guarda el almacén offline con revisión optimista en IndexedDB.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```ts
async function persistVault(vault: Vault)
```

**Entradas:** vault: contenedor abierto con datos, clave y revisión vigente.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| vault | Vault | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Promise<void> o rechazo por conflicto/almacenamiento. La persistencia local no significa sincronización remota.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** crypto.getRandomValues, new Uint8Array, crypto.subtle.encrypt, new TextEncoder().encode, new TextEncoder, JSON.stringify, database, new Promise<void>, db.close

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:134, hasta línea 173. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L144 · línea 144

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(resolve, reject)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| resolve | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| reject | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** db.transaction, tx.objectStore, store.get

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:144, hasta línea 168. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L148 · línea 148

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** return sin valor

**Llamadas directas observadas:** tx.abort, store.put

**Validaciones/errores:** tx.abort

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:148, hasta línea 154. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L155 · línea 155

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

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

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:155, hasta línea 155. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L156 · línea 156

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** reject( new Error( <texto>, ), )

**Llamadas directas observadas:** new Error

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:156, hasta línea 161. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L162 · línea 162

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** reject( new Error( <texto>, ), )

**Llamadas directas observadas:** new Error

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:162, hasta línea 167. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## prepareRecord · línea 174

**Qué hace:** Realiza prepare record dentro de staff-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function prepareRecord(vault: Vault, team: Team, curp: string)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| vault | Vault | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| team | Team | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| curp | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** intakeService.lookup, new Error, vault.data.records.some, new Date().toISOString, new Date, Object.fromEntries, Object.entries(app.fields).filter, Object.entries, vault.data.records.push, persistVault, vault.data.records.pop

**Validaciones/errores:** new Error, Excepción propagada por throw

**Efectos y dependencias:** Lee o modifica almacenamiento local/seguro, según las llamadas listadas.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:174, hasta línea 213. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L181 · línea 181

**Qué hace:** Callback anónimo utilizado en vault.data.records.some.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(x)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| x | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** x.id === app.id

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:181, hasta línea 181. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L202 · línea 202

**Qué hace:** Callback anónimo utilizado en Object.entries.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
([k])
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| [k] | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** ![<texto>, <texto>].includes(k)

**Llamadas directas observadas:** [<texto>, <texto>].includes

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:202, hasta línea 202. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## prepareContext · línea 215

**Qué hace:** Realiza prepare context dentro de staff-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function prepareContext(vault: Vault, user: StaffUser)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| vault | Vault | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| user | StaffUser | Requerido | Cuenta o perfil utilizado como contexto de autorización. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** scopeFor, new Error, intakeService.options, new Date().toISOString, new Date, persistVault

**Validaciones/errores:** new Error, Excepción propagada por throw

**Efectos y dependencias:** Lee o modifica almacenamiento local/seguro, según las llamadas listadas.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:215, hasta línea 232. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## createLocalGroup · línea 233

**Qué hace:** Realiza create local group dentro de staff-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function createLocalGroup( vault: Vault, name: string, branch: string, promoter: string, )
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| vault | Vault | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| name | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| branch | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| promoter | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** name.trim, context?.branches.some, context.promoters.some, new Error, crypto.randomUUID, vault.data.groups.push, persistVault, vault.data.groups.pop

**Validaciones/errores:** new Error, Excepción propagada por throw

**Efectos y dependencias:** Lee o modifica almacenamiento local/seguro, según las llamadas listadas.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:233, hasta línea 265. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L243 · línea 243

**Qué hace:** Callback anónimo utilizado en context?.branches.some.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(b)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| b | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** b.id === branch

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:243, hasta línea 243. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L244 · línea 244

**Qué hace:** Callback anónimo utilizado en context.promoters.some.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(p)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| p | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** p.id === promoter && p.branch_id === branch

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:244, hasta línea 244. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## createLocalClient · línea 267

**Qué hace:** Realiza create local client dentro de staff-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function createLocalClient( vault: Vault, groupId: string, curpInput: string, firstName: string, lastName: string, )
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| vault | Vault | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| groupId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| curpInput | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| firstName | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| lastName | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** vault.data.groups?.find, curpInput.trim().toUpperCase, curpInput.trim, /^[A-Z][AEIOUX][A-Z]{2}[0-9]{6}[HM][A-Z]{5}[A-Z0-9][0-9]$/.test, firstName.trim, lastName.trim, new Error, vault.data.records.some, crypto.randomUUID, new Date().toISOString, new Date, vault.data.records.push, persistVault, vault.data.records.pop

**Validaciones/errores:** new Error, Excepción propagada por throw

**Efectos y dependencias:** Lee o modifica almacenamiento local/seguro, según las llamadas listadas.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:267, hasta línea 315. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L274 · línea 274

**Qué hace:** Callback anónimo utilizado en vault.data.groups?.find.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(g)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| g | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** g.id === groupId

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:274, hasta línea 274. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L285 · línea 285

**Qué hace:** Callback anónimo utilizado en vault.data.records.some.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(r)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| r | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** r.payload.curp === curp

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/offline-vault.ts:285, hasta línea 285. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


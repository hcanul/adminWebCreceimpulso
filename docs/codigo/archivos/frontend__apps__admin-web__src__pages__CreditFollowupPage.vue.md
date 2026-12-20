# frontend/apps/admin-web/src/pages/CreditFollowupPage.vue

Referencia estática; código fuente: [archivo](../../../frontend/apps/admin-web/src/pages/CreditFollowupPage.vue).

## callback@L231 · línea 231

**Qué hace:** Callback anónimo utilizado en computed.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** String((route.params as { id?: string }).id ?? <texto>)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/pages/CreditFollowupPage.vue:231, hasta línea 231. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L232 · línea 232

**Qué hace:** Callback anónimo utilizado en computed.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Math.max(1, Math.floor(Number(route.query.page) || 1))

**Llamadas directas observadas:** Math.floor, Number

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/pages/CreditFollowupPage.vue:232, hasta línea 232. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L243 · línea 243

**Qué hace:** Callback anónimo utilizado en computed.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** data.value?.members.map((m) => ({ label: <texto>, value: m.client_id })) ?? []

**Llamadas directas observadas:** data.value?.members.map

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/pages/CreditFollowupPage.vue:243, hasta línea 244. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L244 · línea 244

**Qué hace:** Callback anónimo utilizado en data.value?.members.map.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(m)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| m | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** ({ label: <texto>, value: m.client_id })

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/pages/CreditFollowupPage.vue:244, hasta línea 244. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## memberName · línea 246

**Qué hace:** Realiza member name dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
(client: string)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| client | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** data.value?.members.find((m) => m.client_id === client)?.name ?? client

**Llamadas directas observadas:** data.value?.members.find

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/pages/CreditFollowupPage.vue:246, hasta línea 247. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L247 · línea 247

**Qué hace:** Callback anónimo utilizado en data.value?.members.find.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(m)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| m | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** m.client_id === client

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/pages/CreditFollowupPage.vue:247, hasta línea 247. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## className · línea 248

**Qué hace:** Realiza class name dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
(value: string)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| value | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** value === <texto> ? <texto> : <texto>

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/pages/CreditFollowupPage.vue:248, hasta línea 249. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## date · línea 250

**Qué hace:** Realiza date dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
(value: string)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| value | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** new Intl.DateTimeFormat(<texto>, { dateStyle: <texto>, timeStyle: <texto>, timeZone: <texto>, }).format(new Date(value))

**Llamadas directas observadas:** new Intl.DateTimeFormat, new Date

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/pages/CreditFollowupPage.vue:250, hasta línea 255. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## load · línea 256

**Qué hace:** Realiza load dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function load()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** store.load(id.value, { page: page.value, client_id: filterClient.value || undefined, from: from.value || undefined, to: to.value || undefined, author: author.value || undefined, })

**Llamadas directas observadas:** store.load

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/pages/CreditFollowupPage.vue:256, hasta línea 264. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## applyFilters · línea 265

**Qué hace:** Realiza apply filters dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function applyFilters()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** router.replace, load

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/pages/CreditFollowupPage.vue:265, hasta línea 268. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## changePage · línea 269

**Qué hace:** Realiza change page dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function changePage(delta: number)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| delta | number | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** router.replace, String

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/pages/CreditFollowupPage.vue:269, hasta línea 271. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## append · línea 272

**Qué hace:** Coordina la operación append en admin-web. Revisar validaciones, llamadas y efectos listados antes de utilizarla.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function append()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** return sin valor

**Llamadas directas observadas:** observation.value.trim, crypto.randomUUID, followupService.append, load, alerts.success, axios.isAxiosError, alerts.error, administrationError

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/pages/CreditFollowupPage.vue:272, hasta línea 300. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## classify · línea 301

**Qué hace:** Coordina la operación classify en admin-web. Revisar validaciones, llamadas y efectos listados antes de utilizarla.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function classify()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** return sin valor

**Llamadas directas observadas:** Swal.fire, crypto.randomUUID, result.value.trim, followupService.classify, load, alerts.success, axios.isAxiosError, alerts.error, administrationError

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/pages/CreditFollowupPage.vue:301, hasta línea 351. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## inputValidator · línea 316

**Qué hace:** Realiza input validator dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
(v)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| v | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** v.trim().length >= 10 && v.trim().length <= 2000 ? undefined : <texto>

**Llamadas directas observadas:** v.trim

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/pages/CreditFollowupPage.vue:316, hasta línea 319. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## canLeave · línea 352

**Qué hace:** Realiza can leave dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function canLeave()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** false; true; alerts.confirm( <texto>, <texto>, )

**Llamadas directas observadas:** observation.value.trim, alerts.confirm

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/pages/CreditFollowupPage.vue:352, hasta línea 359. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L361 · línea 361

**Qué hace:** Callback anónimo utilizado en onBeforeRouteUpdate.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
async (target, current)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| target | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| current | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** false

**Llamadas directas observadas:** canLeave

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/pages/CreditFollowupPage.vue:361, hasta línea 373. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L375 · línea 375

**Qué hace:** Callback anónimo utilizado en watch.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** route.fullPath

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/pages/CreditFollowupPage.vue:375, hasta línea 375. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L376 · línea 376

**Qué hace:** Callback anónimo utilizado en watch.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** load

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/pages/CreditFollowupPage.vue:376, hasta línea 378. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L381 · línea 381

**Qué hace:** Callback anónimo utilizado en onBeforeUnmount.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** store.clear()

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/pages/CreditFollowupPage.vue:381, hasta línea 381. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


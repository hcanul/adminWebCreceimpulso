# frontend/apps/admin-web/src/router/index.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/admin-web/src/router/index.ts).

## callback@L11 · línea 11

**Qué hace:** Callback anónimo utilizado en defineRouter.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
({ store })
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| { store } | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** router

**Llamadas directas observadas:** createRouter, createHistory, router.beforeEach

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/router/index.ts:11, hasta línea 62. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## scrollBehavior · línea 20

**Qué hace:** Realiza scroll behavior dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** ({ left: 0, top: 0 })

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/router/index.ts:20, hasta línea 20. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L22 · línea 22

**Qué hace:** Callback anónimo utilizado en router.beforeEach.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
async (to)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| to | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** { path: <texto>, query: { redirect: to.fullPath } }; <texto>; true

**Llamadas directas observadas:** useAuthStore, auth.restoreSession, auth.roles.some, auth.can, auth.roles.includes

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/router/index.ts:22, hasta línea 60. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L36 · línea 36

**Qué hace:** Callback anónimo utilizado en auth.roles.some.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(role)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| role | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [<texto>, <texto>, <texto>].includes(role)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/router/index.ts:36, hasta línea 36. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L43 · línea 43

**Qué hace:** Callback anónimo utilizado en auth.roles.some.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(role)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| role | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [<texto>, <texto>].includes(role)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/router/index.ts:43, hasta línea 43. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


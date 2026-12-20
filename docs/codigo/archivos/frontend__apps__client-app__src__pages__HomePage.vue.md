# frontend/apps/client-app/src/pages/HomePage.vue

Referencia estática; código fuente: [archivo](../../../frontend/apps/client-app/src/pages/HomePage.vue).

## load · línea 67

**Qué hace:** Realiza load dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function load()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** loadStatement, loadClientDemo, example.schedule.map, personal.map, errorMessage

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/pages/HomePage.vue:67, hasta línea 128. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L78 · línea 78

**Qué hace:** Callback anónimo utilizado en example.schedule.map.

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

**Expresiones de retorno observadas:** ({ ...r, status: r.remaining === 0 ? (<texto> as const) : r.due_on < example.as_of ? (<texto> as const) : r.paid > 0 ? (<texto> as const) : r.due_on === example.as_of ? (<texto> as

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/pages/HomePage.vue:78, hasta línea 90. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L92 · línea 92

**Qué hace:** Callback anónimo utilizado en personal.map.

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

**Expresiones de retorno observadas:** { ...r, amount, paid, remaining: amount - paid, status: paid === amount ? (<texto> as const) : r.due_on < example.as_of ? (<texto> as const) : paid > 0 ? (<texto> as const) : r.due

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/pages/HomePage.vue:92, hasta línea 112. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## logout · línea 130

**Qué hace:** Realiza logout dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function logout()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** return sin valor

**Llamadas directas observadas:** auth.logout, router.replace, Swal.fire, errorMessage

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/pages/HomePage.vue:130, hasta línea 146. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


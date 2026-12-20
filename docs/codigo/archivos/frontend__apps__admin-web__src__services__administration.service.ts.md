# frontend/apps/admin-web/src/services/administration.service.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/admin-web/src/services/administration.service.ts).

## options · línea 26

**Qué hace:** Prepara una consulta o representación de datos para admin-web. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async options()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** ( await api.get<{ branches: { id: string; name: string }[]; roles: AdminRole[]; permissions: { id: number; name: string }[]; }>(<texto>) ).data

**Llamadas directas observadas:** await api.get

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/admin-web/src/services/administration.service.ts:26, hasta línea 34. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## users · línea 35

**Qué hace:** Realiza users dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async users(search = <texto>, page = 1)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| search | No declarado explícitamente | Opcional · <texto> | Significado contextual; ver explicación del método y tipo de entrada. |
| page | No declarado explícitamente | Opcional · 1 | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** ( await api.get<{ data: AdminUser[]; last_page: number; total: number }>( <texto>, { params: { search, page } }, ) ).data

**Llamadas directas observadas:** await api.get

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/admin-web/src/services/administration.service.ts:35, hasta línea 42. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## saveUser · línea 43

**Qué hace:** Realiza save user dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async saveUser(data: UserInput, id?: string)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| data | UserInput | Requerido | DTO o datos de entrada; las reglas autoritativas están en Request/Action. |
| id | string | Opcional | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** ( id ? await api.put<AdminUser>(<texto>, data) : await api.post<AdminUser>(<texto>, data) ).data

**Llamadas directas observadas:** await api.put, await api.post

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/admin-web/src/services/administration.service.ts:43, hasta línea 49. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## saveRole · línea 50

**Qué hace:** Realiza save role dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async saveRole(permissions: string[], id?: number, name?: string)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| permissions | string[] | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| id | number | Opcional | Identificador del recurso; su significado concreto depende del método. |
| name | string | Opcional | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** ( id ? await api.put<AdminRole>(<texto>, { permissions }) : await api.post<AdminRole>(<texto>, { name, permissions }) ).data

**Llamadas directas observadas:** await api.put, await api.post

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/admin-web/src/services/administration.service.ts:50, hasta línea 56. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## administrationError · línea 79

**Qué hace:** Realiza administration error dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function administrationError(error: unknown): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| error | unknown | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** messages.length ? messages.join(<texto>) : result.message

**Llamadas directas observadas:** intakeError, Object.values(result.fields).flat, Object.values, messages.join

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/services/administration.service.ts:79, hasta línea 83. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


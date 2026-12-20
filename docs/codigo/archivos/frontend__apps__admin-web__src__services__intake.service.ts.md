# frontend/apps/admin-web/src/services/intake.service.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/admin-web/src/services/intake.service.ts).

## options · línea 90

**Qué hace:** Prepara una consulta o representación de datos para admin-web. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async options()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** ( await api.get<{ branches: BranchOption[]; promoters: PromoterOption[]; promoter_candidates: PromoterOption[]; }>(<texto>) ).data

**Llamadas directas observadas:** await api.get

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/admin-web/src/services/intake.service.ts:90, hasta línea 98. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## registerPromoter · línea 99

**Qué hace:** Realiza register promoter dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async registerPromoter(user_id: string)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| user_id | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** (await api.post<PromoterOption>(<texto>, { user_id })).data

**Llamadas directas observadas:** await api.post

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/admin-web/src/services/intake.service.ts:99, hasta línea 101. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## teams · línea 102

**Qué hace:** Realiza teams dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async teams(page = 1, search = <texto>)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| page | No declarado explícitamente | Opcional · 1 | Significado contextual; ver explicación del método y tipo de entrada. |
| search | No declarado explícitamente | Opcional · <texto> | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** (await api.get<Page<Team>>(<texto>, { params: { page, search } })).data

**Llamadas directas observadas:** await api.get

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/admin-web/src/services/intake.service.ts:102, hasta línea 104. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## searchTeams · línea 105

**Qué hace:** Realiza search teams dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async searchTeams(search: string, branch_id: string, signal?: AbortSignal)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| search | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| branch_id | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| signal | AbortSignal | Opcional | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** ( await api.get<{ data: Team[]; has_more: boolean }>(<texto>, { params: { search, branch_id }, ...(signal ? { signal } : {}), }) ).data

**Llamadas directas observadas:** await api.get

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/admin-web/src/services/intake.service.ts:105, hasta línea 112. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## team · línea 113

**Qué hace:** Realiza team dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async team(id: string)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** (await api.get<Team>(<texto>)).data

**Llamadas directas observadas:** await api.get

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/admin-web/src/services/intake.service.ts:113, hasta línea 115. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## saveTeam · línea 116

**Qué hace:** Realiza save team dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async saveTeam(data: { name: string; branch_id: string; promoter_id: string }, id?: string)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| data | { name: string; branch_id: string; promoter_id: string } | Requerido | DTO o datos de entrada; las reglas autoritativas están en Request/Action. |
| id | string | Opcional | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** ( await api.request<Team>({ url: id ? <texto> : <texto>, method: id ? <texto> : <texto>, data, }) ).data

**Llamadas directas observadas:** await api.request

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/services/intake.service.ts:116, hasta línea 124. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## committee · línea 125

**Qué hace:** Realiza committee dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async committee(team: string, member: string, role: string)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| team | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| member | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| role | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** api.patch

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/admin-web/src/services/intake.service.ts:125, hasta línea 127. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## lookup · línea 128

**Qué hace:** Realiza lookup dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async lookup(curp: string, team_id: string)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| curp | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| team_id | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** (await api.post<Lookup>(<texto>, { curp, team_id })).data

**Llamadas directas observadas:** await api.post

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/admin-web/src/services/intake.service.ts:128, hasta línea 130. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## applications · línea 131

**Qué hace:** Realiza applications dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async applications(page = 1)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| page | No declarado explícitamente | Opcional · 1 | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** (await api.get<Page<Application>>(<texto>, { params: { page } })).data

**Llamadas directas observadas:** await api.get

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/admin-web/src/services/intake.service.ts:131, hasta línea 133. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## saveApplication · línea 134

**Qué hace:** Realiza save application dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async saveApplication(data: SaveApplication)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| data | SaveApplication | Requerido | DTO o datos de entrada; las reglas autoritativas están en Request/Action. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** (await api.post<Application>(<texto>, data)).data

**Llamadas directas observadas:** await api.post

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/admin-web/src/services/intake.service.ts:134, hasta línea 136. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## intakeError · línea 138

**Qué hace:** Realiza intake error dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function intakeError(error: unknown): { message: string; fields: Record<string, string[]> }
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| error | unknown | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** { message: string; fields: Record<string, string[]> }

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** { message: error.response.data.errors ? <texto> : error.response.data.message || <texto>, fields: error.response.data.errors ?? {}, }; { message: error.response.data.message || <texto>, fields: {}, }; { message: <texto>, fields: {} }; { message: apiErrorMessage(error), fields: {} }

**Llamadas directas observadas:** axios.isAxiosError, apiErrorMessage

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/services/intake.service.ts:138, hasta línea 157. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


# frontend/apps/admin-web/src/services/branches.service.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/admin-web/src/services/branches.service.ts).

## list · línea 24

**Qué hace:** Prepara una consulta o representación de datos para admin-web. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async list(params: { search: string; status: string; page: number }, signal: AbortSignal)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| params | { search: string; status: string; page: number } | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| signal | AbortSignal | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** (await api.get<Page<BranchRecord>>(<texto>, { params, signal })).data

**Llamadas directas observadas:** await api.get

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/admin-web/src/services/branches.service.ts:24, hasta línea 26. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## save · línea 27

**Qué hace:** Coordina la operación save en admin-web. Revisar validaciones, llamadas y efectos listados antes de utilizarla.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async save(data: BranchCommand, id: string | null)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| data | BranchCommand | Requerido | DTO o datos de entrada; las reglas autoritativas están en Request/Action. |
| id | string  /  null | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** ( id ? await api.put<BranchRecord>(<texto>, data) : await api.post<BranchRecord>(<texto>, data) ).data

**Llamadas directas observadas:** await api.put, await api.post

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/admin-web/src/services/branches.service.ts:27, hasta línea 33. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


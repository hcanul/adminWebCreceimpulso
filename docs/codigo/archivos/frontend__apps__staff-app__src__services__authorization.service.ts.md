# frontend/apps/staff-app/src/services/authorization.service.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/staff-app/src/services/authorization.service.ts).

## methodLabel · línea 65

**Qué hace:** Realiza method label dentro de staff-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
(value: string | null | undefined)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| value | string  /  null  /  undefined | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** value === <texto> ? <texto> : value === <texto> ? <texto> : value === <texto> ? <texto> : <texto>

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/services/authorization.service.ts:65, hasta línea 72. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## get · línea 74

**Qué hace:** Prepara una consulta o representación de datos para staff-app. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async get(id: string)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** (await api.get<AuthorizationData>(<texto>)).data

**Llamadas directas observadas:** await api.get

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/staff-app/src/services/authorization.service.ts:74, hasta línea 76. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## propose · línea 77

**Qué hace:** Coordina la operación propose en staff-app. Revisar validaciones, llamadas y efectos listados antes de utilizarla.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async propose(id: string, input: ProposalInput)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |
| input | ProposalInput | Requerido | Entrada de la función; revisar validaciones y tipo declarado. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** (await api.post(<texto>, input)).data as { status: AuthorizationStatus; version: number; }

**Llamadas directas observadas:** api.post

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/staff-app/src/services/authorization.service.ts:77, hasta línea 82. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## decide · línea 83

**Qué hace:** Coordina la operación decide en staff-app. Revisar validaciones, llamadas y efectos listados antes de utilizarla.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async decide( id: string, input: { version: number; decision: <texto> | <texto>; notes: string; first_due_on?: string; rate_id?: string; rate_signature?: string; participants?: AuthorizationConditions[<texto>]; disbursement_method?: PaymentMethod; repayment_method?: PaymentMethod; }, )
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |
| input | {
      version: number;
      decision: 'approve'  /  'return';
      notes: string;
      first_due_on?: string;
      rate_id?: string;
      rate_signature?: string;
      participants?: AuthorizationConditions['participants'];
      disbursement_method?: PaymentMethod;
      repayment_method?: PaymentMethod;
    } | Requerido | Entrada de la función; revisar validaciones y tipo declarado. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** (await api.post(<texto>, input)).data as { status: AuthorizationStatus; version: number; }

**Llamadas directas observadas:** api.post

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/staff-app/src/services/authorization.service.ts:83, hasta línea 101. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


# frontend/apps/client-app/src/services/auth.service.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/client-app/src/services/auth.service.ts).

## activate · línea 9

**Qué hace:** Realiza activate dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async activate(code: string, password: string, password_confirmation: string)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| code | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| password | string | Requerido | Credencial sensible; nunca registrar su valor. |
| password_confirmation | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** api.post

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/client-app/src/services/auth.service.ts:9, hasta línea 11. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## login · línea 12

**Qué hace:** Realiza login dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async login(identifier: string, password: string)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| identifier | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| password | string | Requerido | Credencial sensible; nunca registrar su valor. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** ( await api.post<{ token: string; expires_at: string }>(<texto>, { identifier, password, }) ).data

**Llamadas directas observadas:** await api.post

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/client-app/src/services/auth.service.ts:12, hasta línea 19. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## me · línea 20

**Qué hace:** Realiza me dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async me()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** (await api.get<ClientProfile>(<texto>)).data

**Llamadas directas observadas:** await api.get

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/client-app/src/services/auth.service.ts:20, hasta línea 22. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## changePassword · línea 23

**Qué hace:** Realiza change password dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async changePassword(current_password: string, password: string, password_confirmation: string)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| current_password | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| password | string | Requerido | Credencial sensible; nunca registrar su valor. |
| password_confirmation | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** api.post

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/client-app/src/services/auth.service.ts:23, hasta línea 25. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## logout · línea 26

**Qué hace:** Realiza logout dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async logout()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** api.post

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/client-app/src/services/auth.service.ts:26, hasta línea 28. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


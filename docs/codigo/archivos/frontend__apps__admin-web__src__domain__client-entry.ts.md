# frontend/apps/admin-web/src/domain/client-entry.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/admin-web/src/domain/client-entry.ts).

## clientEntryNotice · línea 2

**Qué hace:** Realiza client entry notice dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function clientEntryNotice(result: Lookup)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| result | Lookup | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** { allowed: true, title: <texto>, text: <texto>, confirmLabel: <texto>, }; { allowed: false, title: <texto>, text: <texto>, confirmLabel: <texto>, }; { allowed: true, title: <texto>, text: <texto>, confirmLabel: readOnly ? <texto> : <texto>, }

**Llamadas directas observadas:** [ result.client?.name || <texto>, <texto>, <texto>, active.length ? <texto>${credit.group || <texto>} (${credit.branch || <texto>})<texto> : <texto>, , active.map((credit) => <texto>).join, active.map, new Date(last.registered_at).toLocaleDateString, new Date

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/domain/client-entry.ts:2, hasta línea 37. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L17 · línea 17

**Qué hace:** Callback anónimo utilizado en active.map.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(credit)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| credit | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** <texto>

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/domain/client-entry.ts:17, hasta línea 17. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


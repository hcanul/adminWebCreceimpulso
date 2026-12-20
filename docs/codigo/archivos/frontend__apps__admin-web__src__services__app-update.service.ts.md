# frontend/apps/admin-web/src/services/app-update.service.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/admin-web/src/services/app-update.service.ts).

## deployedAppChanged · línea 2

**Qué hace:** Realiza deployed app changed dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function deployedAppChanged(fetcher: typeof fetch = fetch): Promise<boolean>
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| fetcher | typeof fetch | Opcional · fetch | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Promise<boolean>

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** false; !!next && new URL(next, response.url || url.href).href !== current

**Llamadas directas observadas:** /^https?:$/.test, document.querySelector, new URL, url.searchParams.set, String, Date.now, fetcher, response.headers.get(<texto>)?.includes, response.headers.get, new DOMParser().parseFromString, new DOMParser, response.text, html.querySelector(selector)?.getAttribute, html.querySelector

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/admin-web/src/services/app-update.service.ts:2, hasta línea 14. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


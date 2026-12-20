# frontend/apps/staff-app/src/services/portfolio.service.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/staff-app/src/services/portfolio.service.ts).

## get · línea 33

**Qué hace:** Prepara una consulta o representación de datos para staff-app. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async get(params: PortfolioFilters, signal: AbortSignal)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| params | PortfolioFilters | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| signal | AbortSignal | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** (await api.get<Portfolio>(<texto>, { params, signal })).data

**Llamadas directas observadas:** await api.get

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/staff-app/src/services/portfolio.service.ts:33, hasta línea 35. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


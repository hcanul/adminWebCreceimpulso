# frontend/apps/admin-web/src/services/http.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/admin-web/src/services/http.ts).

## apiErrorMessage · línea 17

**Qué hace:** Realiza api error message dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function apiErrorMessage(error: unknown): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| error | unknown | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** <texto>

**Llamadas directas observadas:** axios.isAxiosError

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/services/http.ts:17, hasta línea 27. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


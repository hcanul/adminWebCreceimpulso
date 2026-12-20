# frontend/apps/client-app/src/services/statement.service.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/client-app/src/services/statement.service.ts).

## loadStatement · línea 33

**Qué hace:** Realiza load statement dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function loadStatement(): Promise<ClientStatement | null>
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** Promise<ClientStatement | null>

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** data.active ? data : null

**Llamadas directas observadas:** await api.get

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/client-app/src/services/statement.service.ts:33, hasta línea 36. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


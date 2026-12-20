# frontend/apps/client-app/src/services/demo.service.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/client-app/src/services/demo.service.ts).

## loadClientDemo · línea 46

**Qué hace:** Realiza load client demo dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function loadClientDemo(): Promise<DemoData | null>
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** Promise<DemoData | null>

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** data.demo ? data : null

**Llamadas directas observadas:** await api.get

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.

**Evidencia:** frontend/apps/client-app/src/services/demo.service.ts:46, hasta línea 49. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


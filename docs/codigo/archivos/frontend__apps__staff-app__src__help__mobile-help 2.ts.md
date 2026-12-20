# frontend/apps/staff-app/src/help/mobile-help 2.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/staff-app/src/help/mobile-help 2.ts).

## mobileHelpFor · línea 83

**Qué hace:** Realiza mobile help for dentro de staff-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function mobileHelpFor(path: string): HelpGuide
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| path | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** HelpGuide

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** guides[path]; { ...guide, important: <texto> }; guide

**Llamadas directas observadas:** moduleHelpFor

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/staff-app/src/help/mobile-help 2.ts:83, hasta línea 97. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


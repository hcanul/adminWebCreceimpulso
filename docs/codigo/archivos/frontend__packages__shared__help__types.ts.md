# frontend/packages/shared/help/types.ts

Referencia estática; código fuente: [archivo](../../../frontend/packages/shared/help/types.ts).

## helpTourConfig · línea 18

**Qué hace:** Realiza help tour config dentro de Shared. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function helpTourConfig(steps: HelpStep[], onDestroyed: () => void)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| steps | HelpStep[] | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| onDestroyed | () => void | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** { steps, showProgress: true, progressText: <texto>, nextBtnText: <texto>, prevBtnText: <texto>, doneBtnText: <texto>, allowClose: true, allowKeyboardControl: true, disableActiveInt

**Llamadas directas observadas:** window.matchMedia

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/packages/shared/help/types.ts:18, hasta línea 38. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## onPopoverRender · línea 34

**Qué hace:** Realiza on popover render dentro de Shared. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
(popover: { closeButton: HTMLButtonElement })
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| popover | { closeButton: HTMLButtonElement } | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** popover.closeButton.setAttribute(<texto>, <texto>)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/packages/shared/help/types.ts:34, hasta línea 35. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


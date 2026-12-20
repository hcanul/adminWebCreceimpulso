# frontend/apps/admin-web/src/help/module-help 2.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/admin-web/src/help/module-help 2.ts).

## moduleHelpFor · línea 585

**Qué hace:** Realiza module help for dentro de admin-web. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
function moduleHelpFor(path: string): ModuleHelp
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| path | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** ModuleHelp

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** ( entries.find((entry) => entry.pattern.test(normalized))?.help ?? { id: <texto>, title: <texto>, purpose: <texto>, steps: [ <texto>, <texto>, ], important: <texto>, primaryLabel: 

**Llamadas directas observadas:** path.split(/[?#]/)[0]!.replace, path.split, entries.find

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/help/module-help 2.ts:585, hasta línea 600. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L588 · línea 588

**Qué hace:** Callback anónimo utilizado en entries.find.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
(entry)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| entry | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** entry.pattern.test(normalized)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/admin-web/src/help/module-help 2.ts:588, hasta línea 588. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


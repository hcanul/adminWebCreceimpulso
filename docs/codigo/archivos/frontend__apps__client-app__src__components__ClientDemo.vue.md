# frontend/apps/client-app/src/components/ClientDemo.vue

Referencia estática; código fuente: [archivo](../../../frontend/apps/client-app/src/components/ClientDemo.vue).

## money · línea 224

**Qué hace:** Realiza money dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
(value: number)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| value | number | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** new Intl.NumberFormat(<texto>, { style: <texto>, currency: <texto> }).format(value / 100)

**Llamadas directas observadas:** new Intl.NumberFormat

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/components/ClientDemo.vue:224, hasta línea 225. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## date · línea 226

**Qué hace:** Realiza date dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
(value: string)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| value | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** new Intl.DateTimeFormat(<texto>, { day: <texto>, month: <texto>, year: <texto> }).format( new Date(<texto>), )

**Llamadas directas observadas:** new Intl.DateTimeFormat, new Date

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/components/ClientDemo.vue:226, hasta línea 229. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L230 · línea 230

**Qué hace:** Callback anónimo utilizado en computed.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```ts
()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [ [<texto>, props.data.loan.folio], [<texto>, props.data.loan.group], [<texto>, props.data.loan.role], [<texto>, money(props.data.loan.principal)], [<texto>, money(props.data.loan.

**Llamadas directas observadas:** money, date

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/components/ClientDemo.vue:230, hasta línea 241. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## openReceipt · línea 242

**Qué hace:** Realiza open receipt dentro de client-app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```ts
async function openReceipt(receipt: DemoReceipt)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| receipt | DemoReceipt | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** QRCode.toDataURL, Swal.fire

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/components/ClientDemo.vue:242, hasta línea 254. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


# backend/app/Http/Controllers/Api/GuaranteeController.php

Referencia estática; código fuente: [archivo](../../../backend/app/Http/Controllers/Api/GuaranteeController.php).

## GuaranteeController::show · línea 13

**Qué hace:** Prepara una consulta o representación de datos para Backend / app. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function show(Request $r, GuaranteeBalance $service, string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $r | Request | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $service | GuaranteeBalance | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($service->payload($r->user(), $id))->header(<texto>, <texto>)

**Llamadas directas observadas:** response, $service->payload, $r->user

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/GuaranteeController.php:13, hasta línea 16. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## GuaranteeController::store · línea 18

**Qué hace:** Coordina la operación store en Backend / app. Revisar validaciones, llamadas y efectos listados antes de utilizarla.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function store(Request $r, ApplyGuaranteeAction $action, GuaranteeBalance $service, string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $r | Request | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $action | ApplyGuaranteeAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $service | GuaranteeBalance | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($service->payload($r->user(), $id))

**Llamadas directas observadas:** $r->validate, $action->execute, $r->user, response, $service->payload

**Validaciones/errores:** $r->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/GuaranteeController.php:18, hasta línea 30. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## GuaranteeController::reverse · línea 32

**Qué hace:** Coordina la operación reverse en Backend / app. Revisar validaciones, llamadas y efectos listados antes de utilizarla.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function reverse(Request $r, ApplyGuaranteeAction $action, string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $r | Request | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $action | ApplyGuaranteeAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => true])

**Llamadas directas observadas:** $r->validate, $action->reverse, $r->user, response

**Validaciones/errores:** $r->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/GuaranteeController.php:32, hasta línea 40. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


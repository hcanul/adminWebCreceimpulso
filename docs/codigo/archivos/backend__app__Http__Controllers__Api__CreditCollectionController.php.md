# backend/app/Http/Controllers/Api/CreditCollectionController.php

Referencia estática; código fuente: [archivo](../../../backend/app/Http/Controllers/Api/CreditCollectionController.php).

## CreditCollectionController::show · línea 15

**Qué hace:** Prepara una consulta o representación de datos para Backend / app. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function show(Request $request, CreditAccess $access, CreditCollections $service, string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $access | CreditAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $service | CreditCollections | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($service->payload($request->user(), $access->query($request->user())->findOrFail($id), (int) $request->input(<texto>, 1)))

**Llamadas directas observadas:** $request->validate, CreditCollections::authorizeRead, $request->user, response, $service->payload, $access->query, $request->input

**Validaciones/errores:** $request->validate, CreditCollections::authorizeRead

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/CreditCollectionController.php:15, hasta línea 21. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditCollectionController::store · línea 23

**Qué hace:** Coordina la operación store en Backend / app. Revisar validaciones, llamadas y efectos listados antes de utilizarla.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function store(CollectCreditRequest $request, CollectCreditAction $action, CreditCollections $service, string $id)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | CollectCreditRequest | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $action | CollectCreditAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $service | CreditCollections | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($service->payload($request->user(), $loan))

**Llamadas directas observadas:** $action->execute, $request->user, CollectCreditData::fromArray, $request->validated, response, $service->payload

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/CreditCollectionController.php:23, hasta línea 28. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


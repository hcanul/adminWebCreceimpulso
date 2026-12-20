# backend/app/Http/Controllers/Api/DocumentProfileController.php

Referencia estática; código fuente: [archivo](../../../backend/app/Http/Controllers/Api/DocumentProfileController.php).

## DocumentProfileController::show · línea 13

**Qué hace:** Prepara una consulta o representación de datos para Backend / app. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function show(string $scope, DocumentProfiles $profiles)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $scope | string | Requerido | Ámbito de datos: general o sucursal, según método. |
| $profiles | DocumentProfiles | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => $profiles->read($scope), <texto> => $profiles->resolved($scope)])->header(<texto>, <texto>)

**Llamadas directas observadas:** Branch::findOrFail, response, $profiles->read, $profiles->resolved

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/DocumentProfileController.php:13, hasta línea 20. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## DocumentProfileController::save · línea 22

**Qué hace:** Coordina la operación save en Backend / app. Revisar validaciones, llamadas y efectos listados antes de utilizarla.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function save(Request $request, string $scope, SaveDocumentProfileAction $action)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |
| $scope | string | Requerido | Ámbito de datos: general o sucursal, según método. |
| $action | SaveDocumentProfileAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $this->show($scope, app(DocumentProfiles::class))

**Llamadas directas observadas:** $request->validate, $action->execute, $request->user, $this->show

**Validaciones/errores:** $request->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/DocumentProfileController.php:22, hasta línea 43. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


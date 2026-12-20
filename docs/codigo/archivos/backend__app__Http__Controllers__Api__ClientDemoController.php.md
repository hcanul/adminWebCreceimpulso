# backend/app/Http/Controllers/Api/ClientDemoController.php

Referencia estática; código fuente: [archivo](../../../backend/app/Http/Controllers/Api/ClientDemoController.php).

## ClientDemoController::show · línea 12

**Qué hace:** Prepara una consulta o representación de datos para Backend / app. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function show(Request $request)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $request | Request | Requerido | Petición HTTP con usuario autenticado, parámetros y datos validados. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json([<texto> => false])->header(<texto>, <texto>); response()->json([<texto> => true, <texto> => <texto>, <texto> => [<texto> => <texto>, <texto> => <texto>, <texto> => <texto>, <texto> => 1000000, <texto> => 280000, <texto> => 128

**Llamadas directas observadas:** $request->user, app, response, CarbonImmutable::parse, $start->addWeeks, $date->toDateString, $date->lt, $date->eq, URL::signedRoute

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/ClientDemoController.php:12, hasta línea 32. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ClientDemoController::receipt · línea 34

**Qué hace:** Realiza receipt dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function receipt(string $receipt)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $receipt | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response(<texto>.e($receipt).<texto>)->header(<texto>, <texto>)

**Llamadas directas observadas:** app, response

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/ClientDemoController.php:34, hasta línea 39. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


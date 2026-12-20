# backend/app/Http/Controllers/Api/BranchController.php

Referencia estática; código fuente: [archivo](../../../backend/app/Http/Controllers/Api/BranchController.php).

## BranchController::authorizeActor · línea 13

**Qué hace:** Comprueba condiciones de autorización y detiene la operación cuando no se cumplen.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
private function authorizeActor(Request $r): void
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $r | Request | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** void

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** $r->user, $u->hasAnyRole

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/BranchController.php:13, hasta línea 17. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## BranchController::index · línea 19

**Qué hace:** Prepara una consulta o representación de datos para Backend / app. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function index(Request $r)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $r | Request | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($query->orderBy(<texto>)->orderBy(<texto>)->paginate(20))->header(<texto>, <texto>)

**Llamadas directas observadas:** $this->authorizeActor, $r->validate, Branch::query, $query->where, response, $query->orderBy

**Validaciones/errores:** $this->authorizeActor, $r->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/BranchController.php:19, hasta línea 33. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## BranchController::callback@L26 · línea 26

**Qué hace:** Callback anónimo utilizado en $query->where.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($q)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $q | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $q->whereRaw(<texto>, [$term])->orWhereRaw(<texto>, [$term])->orWhereRaw(<texto>, [$term])

**Llamadas directas observadas:** $q->whereRaw

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/BranchController.php:26, hasta línea 26. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## BranchController::save · línea 35

**Qué hace:** Coordina la operación save en Backend / app. Revisar validaciones, llamadas y efectos listados antes de utilizarla.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function save(Request $r, SaveBranchAction $action, ?string $id = null)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $r | Request | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $action | SaveBranchAction | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | ?string | Opcional · null | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** response()->json($action->execute($r->user(), new BranchData($v), $id), $id ? 200 : 201)->header(<texto>, <texto>)

**Llamadas directas observadas:** $this->authorizeActor, $r->input, $r->merge, $r->validate, response, $action->execute, $r->user, new BranchData

**Validaciones/errores:** $this->authorizeActor, $r->validate

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Controllers/Api/BranchController.php:35, hasta línea 51. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


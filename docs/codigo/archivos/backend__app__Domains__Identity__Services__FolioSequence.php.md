# backend/app/Domains/Identity/Services/FolioSequence.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Identity/Services/FolioSequence.php).

## FolioSequence::next · línea 10

**Qué hace:** Realiza next dentro de Backend / Identity. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function next(string $scope, string $kind): int
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $scope | string | Requerido | Ámbito de datos: general o sucursal, según método. |
| $kind | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** int

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::transaction(function () use ($scope, $kind) { DB::table(<texto>)->insertOrIgnore([<texto> => (string) Str::uuid(), <texto> => $scope, <texto> => $kind, <texto> => 0]); $row = D

**Llamadas directas observadas:** DB::transaction

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Identity/Services/FolioSequence.php:10, hasta línea 20. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## FolioSequence::callback@L12 · línea 12

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($scope, $kind)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $next

**Llamadas directas observadas:** DB::table, Str::uuid

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Identity/Services/FolioSequence.php:12, hasta línea 19. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## FolioSequence::branchCode · línea 22

**Qué hace:** Realiza branch code dentro de Backend / Identity. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function branchCode(): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** <texto>.str_pad((string) $this->next(<texto>, <texto>), 3, <texto>, STR_PAD_LEFT)

**Llamadas directas observadas:** $this->next

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Identity/Services/FolioSequence.php:22, hasta línea 25. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## FolioSequence::issue · línea 27

**Qué hace:** Realiza issue dentro de Backend / Identity. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function issue(string $branchId, string $kind): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $branchId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $kind | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $prefix.<texto>.$code.<texto>.str_pad((string) $this->next($branchId, $kind), 6, <texto>, STR_PAD_LEFT)

**Llamadas directas observadas:** DB::table, new \LogicException, new \InvalidArgumentException, $this->next

**Validaciones/errores:** new \LogicException, new \InvalidArgumentException

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Identity/Services/FolioSequence.php:27, hasta línea 38. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


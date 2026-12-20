# backend/app/Domains/LegacyMigration/Actions/BuildConsolidationPlanAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/LegacyMigration/Actions/BuildConsolidationPlanAction.php).

**Extracción parcial:** el parser señala errores en líneas 12, 30, 37, 160, 169. Revisar el código antes de utilizar esta ficha como contrato completo.

## candidateId · línea 30

**Qué hace:** Realiza candidate id dentro de Backend / LegacyMigration. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
function candidateId(string $source, string $table, string $id): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $source | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $table | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Uuid::uuid5(self::NAMESPACE, json_encode([$source, $table, $id], JSON_THROW_ON_ERROR))->toString()

**Llamadas directas observadas:** Uuid::uuid5

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LegacyMigration/Actions/BuildConsolidationPlanAction.php:30, hasta línea 34. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## execute · línea 37

**Qué hace:** Realiza execute dentro de Backend / LegacyMigration. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
function execute(array $sources): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $sources | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => 1, <texto> => <texto>, <texto> => false, <texto> => $issues === [] && $duplicates === [], <texto> => $counts, <texto> => $identities, <texto> => $issues, <texto> => $du

**Llamadas directas observadas:** new InvalidArgumentException, $this->candidateId, $this->cents

**Validaciones/errores:** new InvalidArgumentException

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LegacyMigration/Actions/BuildConsolidationPlanAction.php:37, hasta línea 158. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L50 · línea 50

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
static function (string $code, string $table, string $id = <texto>, ?string $field = null) use (&$issues, $sid): void
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $code | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $table | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $id | string | Opcional · <texto> | Identificador del recurso; su significado concreto depende del método. |
| $field | ?string | Opcional · null | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** void

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LegacyMigration/Actions/BuildConsolidationPlanAction.php:50, hasta línea 52. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L51 · línea 51

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
static fn ($v)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $v | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $v !== null

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LegacyMigration/Actions/BuildConsolidationPlanAction.php:51, hasta línea 51. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L151 · línea 151

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
static fn ($refs)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $refs | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** count($refs) > 1

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LegacyMigration/Actions/BuildConsolidationPlanAction.php:151, hasta línea 151. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## cents · línea 160

**Qué hace:** Valida una cadena decimal monetaria y la convierte a centavos BigInt.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```php
function cents(mixed $value): ?int
```

**Entradas:** value: cadena no negativa con hasta 12 dígitos enteros y dos decimales; sin comas.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $value | mixed | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** ?int

**Resultado:** bigint. Por ejemplo cents("800.25") representa 80025n.

**Expresiones de retorno observadas:** null; ((int) $m[1]) * 100 + (int) str_pad($m[2] ?? <texto>, 2, <texto>)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LegacyMigration/Actions/BuildConsolidationPlanAction.php:160, hasta línea 168. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


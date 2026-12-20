# backend/app/Domains/LegacyMigration/Actions/ReconcileLegacyPaymentsAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/LegacyMigration/Actions/ReconcileLegacyPaymentsAction.php).

## ReconcileLegacyPaymentsAction::execute · línea 12

**Qué hace:** Realiza execute dentro de Backend / LegacyMigration. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function execute(array $tables): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $tables | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => false, <texto> => array_map($this->decimal(...), $totals), <texto> => $matched, <texto> => $mismatched, <texto> => $blocked, <texto> => $archived, <texto> => $reference

**Llamadas directas observadas:** $this->cents, $this->decimal

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LegacyMigration/Actions/ReconcileLegacyPaymentsAction.php:12, hasta línea 98. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ReconcileLegacyPaymentsAction::callback@L19 · línea 19

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
static function (int &$total, int $amount): void
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $total | int | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $amount | int | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** void

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** new OverflowException

**Validaciones/errores:** new OverflowException

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LegacyMigration/Actions/ReconcileLegacyPaymentsAction.php:19, hasta línea 24. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ReconcileLegacyPaymentsAction::cents · línea 100

**Qué hace:** Realiza cents dentro de Backend / LegacyMigration. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
private function cents(mixed $value): ?int
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $value | mixed | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** ?int

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** null; (int) $match[1] * 100 + (int) str_pad($match[2] ?? <texto>, 2, <texto>)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LegacyMigration/Actions/ReconcileLegacyPaymentsAction.php:100, hasta línea 107. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ReconcileLegacyPaymentsAction::decimal · línea 109

**Qué hace:** Realiza decimal dentro de Backend / LegacyMigration. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
private function decimal(int $value): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $value | int | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** ($value < 0 ? <texto> : <texto>).intdiv(abs($value), 100).<texto>.str_pad((string) (abs($value) % 100), 2, <texto>, STR_PAD_LEFT)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LegacyMigration/Actions/ReconcileLegacyPaymentsAction.php:109, hasta línea 112. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


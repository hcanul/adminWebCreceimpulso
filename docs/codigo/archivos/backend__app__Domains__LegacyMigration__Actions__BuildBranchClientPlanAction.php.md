# backend/app/Domains/LegacyMigration/Actions/BuildBranchClientPlanAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/LegacyMigration/Actions/BuildBranchClientPlanAction.php).

## BuildBranchClientPlanAction::execute · línea 15

**Qué hace:** Realiza execute dentro de Backend / LegacyMigration. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function execute(array $snapshot): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $snapshot | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => 1, <texto> => <texto>, <texto> => false, <texto> => $sid, <texto> => $branch, <texto> => $zone->getName(), <texto> => count($rows), <texto> => hash(<texto>, json_encode

**Llamadas directas observadas:** Uuid::isValid, new InvalidArgumentException, new DateTimeZone, new PlanTrialClientsAction, new DateTimeImmutable, $zone->getName

**Validaciones/errores:** new InvalidArgumentException

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LegacyMigration/Actions/BuildBranchClientPlanAction.php:15, hasta línea 58. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## BuildBranchClientPlanAction::callback@L42 · línea 42

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($row)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $row | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [<texto> => $sid, <texto> => $row]

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LegacyMigration/Actions/BuildBranchClientPlanAction.php:42, hasta línea 42. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


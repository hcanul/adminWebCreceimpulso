# backend/app/Domains/LegacyMigration/Actions/RehearseRawImportAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/LegacyMigration/Actions/RehearseRawImportAction.php).

## RehearseRawImportAction::createSchema · línea 13

**Qué hace:** Realiza create schema dentro de Backend / LegacyMigration. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function createSchema(PDO $db): void
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $db | PDO | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** void

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** $db->exec

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LegacyMigration/Actions/RehearseRawImportAction.php:13, hasta línea 16. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## RehearseRawImportAction::execute · línea 18

**Qué hace:** Realiza execute dentro de Backend / LegacyMigration. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function execute(PDO $db, string $directory): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $db | PDO | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $directory | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $report

**Llamadas directas observadas:** new RuntimeException, $db->beginTransaction, $db->prepare, $existingQuery->execute, $existingQuery->fetchAll, $insert->execute, new BuildConsolidationPlanAction, $read->execute, $read->fetch, $db->commit, $db->rollBack

**Validaciones/errores:** new RuntimeException, Excepción propagada por throw

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LegacyMigration/Actions/RehearseRawImportAction.php:18, hasta línea 112. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


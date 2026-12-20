# backend/app/Domains/LegacyMigration/Actions/StageConsolidationAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/LegacyMigration/Actions/StageConsolidationAction.php).

## StageConsolidationAction::execute · línea 13

**Qué hace:** Realiza execute dentro de Backend / LegacyMigration. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function execute(array $sources, string $destination, array $sourceMetadata = []): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $sources | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $destination | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $sourceMetadata | array | Opcional · [] | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => $plan[<texto>], <texto> => false, <texto> => count($sources), <texto> => count($manifest[<texto>])]

**Llamadas directas observadas:** new BuildConsolidationPlanAction, new RuntimeException, new \RecursiveIteratorIterator, new \RecursiveDirectoryIterator, $entry->isDir, $entry->getPathname

**Validaciones/errores:** new RuntimeException, Excepción propagada por throw

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LegacyMigration/Actions/StageConsolidationAction.php:13, hasta línea 73. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


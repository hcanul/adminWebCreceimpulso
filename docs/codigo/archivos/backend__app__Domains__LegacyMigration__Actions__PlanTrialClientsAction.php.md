# backend/app/Domains/LegacyMigration/Actions/PlanTrialClientsAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/LegacyMigration/Actions/PlanTrialClientsAction.php).

## PlanTrialClientsAction::execute · línea 10

**Qué hace:** Realiza execute dentro de Backend / LegacyMigration. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function execute(array $records, array $sources, array $primaryCities): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $records | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $sources | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $primaryCities | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => $accepted, <texto> => $quarantine]

**Llamadas directas observadas:** \DateTimeImmutable::createFromFormat, $parsed->format, new BuildConsolidationPlanAction

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LegacyMigration/Actions/PlanTrialClientsAction.php:10, hasta línea 66. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


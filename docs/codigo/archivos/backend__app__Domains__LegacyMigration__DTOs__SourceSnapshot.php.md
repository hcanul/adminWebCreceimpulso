# backend/app/Domains/LegacyMigration/DTOs/SourceSnapshot.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/LegacyMigration/DTOs/SourceSnapshot.php).

## SourceSnapshot::__construct · línea 12

**Qué hace:** Inicializa las dependencias y propiedades del objeto con los parámetros declarados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function __construct(public string $sourceId, public array $branches, public array $tables)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $sourceId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $branches | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $tables | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** new InvalidArgumentException, Uuid::isValid

**Validaciones/errores:** new InvalidArgumentException

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LegacyMigration/DTOs/SourceSnapshot.php:12, hasta línea 33. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


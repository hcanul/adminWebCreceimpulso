# backend/app/Domains/Intake/Services/ApplicationFields.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Intake/Services/ApplicationFields.php).

## ApplicationFields::schema · línea 11

**Qué hace:** Devuelve las reglas o el esquema que validan los datos del módulo.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function schema(): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** json_decode(file_get_contents(resource_path(<texto>)), true, flags: JSON_THROW_ON_ERROR)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Intake/Services/ApplicationFields.php:11, hasta línea 14. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ApplicationFields::validate · línea 16

**Qué hace:** Realiza validate dentro de Backend / Intake. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function validate(array $fields, bool $submit): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $fields | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $submit | bool | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $validated

**Llamadas directas observadas:** $this->schema, Rule::in, new Curp, Validator::make

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Intake/Services/ApplicationFields.php:16, hasta línea 63. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


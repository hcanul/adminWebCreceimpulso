# backend/app/Domains/Intake/DTOs/SaveApplicationData.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Intake/DTOs/SaveApplicationData.php).

## SaveApplicationData::__construct · línea 8

**Qué hace:** Inicializa las dependencias y propiedades del objeto con los parámetros declarados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function __construct( public string $id, public int $version, public string $teamId, public string $curp, public ?string $clientId, public ?int $clientVersion, public bool $confirmExisting, public bool $submit, public array $fields, )
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |
| $version | int | Requerido | Versión de concurrencia; evita sobrescribir información desactualizada. |
| $teamId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $curp | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $clientId | ?string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $clientVersion | ?int | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $confirmExisting | bool | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $submit | bool | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $fields | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Intake/DTOs/SaveApplicationData.php:8, hasta línea 12. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## SaveApplicationData::fromArray · línea 14

**Qué hace:** Transforma datos entre el contrato de entrada y la representación del objeto.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public static function fromArray(array $data): self
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $data | array | Requerido | DTO o datos de entrada; las reglas autoritativas están en Request/Action. |

**Salida declarada:** self

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** new self($data[<texto>], (int) $data[<texto>], $data[<texto>], $data[<texto>], $data[<texto>] ?? null, isset($data[<texto>]) ? (int) $data[<texto>] : null, (bool) $data[<texto>], (

**Llamadas directas observadas:** new self

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Intake/DTOs/SaveApplicationData.php:14, hasta línea 19. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## SaveApplicationData::toArray · línea 21

**Qué hace:** Transforma datos entre el contrato de entrada y la representación del objeto.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function toArray(): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => $this->id, <texto> => $this->version, <texto> => $this->teamId, <texto> => $this->curp, <texto> => $this->clientId, <texto> => $this->clientVersion, <texto> => $this->c

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Intake/DTOs/SaveApplicationData.php:21, hasta línea 26. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


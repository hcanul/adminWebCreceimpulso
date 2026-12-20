# backend/app/Domains/Administration/DTOs/UserData.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Administration/DTOs/UserData.php).

## UserData::__construct · línea 7

**Qué hace:** Inicializa las dependencias y propiedades del objeto con los parámetros declarados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function __construct(public string $name, public string $email, public ?string $password, public bool $active, public ?string $branchId, public array $roles)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $name | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $email | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $password | ?string | Requerido | Credencial sensible; nunca registrar su valor. |
| $active | bool | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $branchId | ?string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $roles | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Administration/DTOs/UserData.php:7, hasta línea 7. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## UserData::fromArray · línea 9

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

**Expresiones de retorno observadas:** new self($data[<texto>], $data[<texto>], $data[<texto>] ?? null, (bool) $data[<texto>], $data[<texto>] ?? null, $data[<texto>])

**Llamadas directas observadas:** new self

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Administration/DTOs/UserData.php:9, hasta línea 12. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


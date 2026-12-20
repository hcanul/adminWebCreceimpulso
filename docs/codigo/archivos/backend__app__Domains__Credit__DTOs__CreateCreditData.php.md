# backend/app/Domains/Credit/DTOs/CreateCreditData.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Credit/DTOs/CreateCreditData.php).

## CreateCreditData::__construct · línea 9

**Qué hace:** Inicializa las dependencias y propiedades del objeto con los parámetros declarados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function __construct(public string $id, public string $teamId, public ?string $rateId, public ?string $rateSignature, public ?string $memberLimit, public array $participants, public ?array $preparation = null)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |
| $teamId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $rateId | ?string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $rateSignature | ?string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $memberLimit | ?string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $participants | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $preparation | ?array | Opcional · null | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/DTOs/CreateCreditData.php:9, hasta línea 9. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreateCreditData::fromArray · línea 11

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

**Expresiones de retorno observadas:** new self($data[<texto>], $data[<texto>], $data[<texto>] ?? null, $data[<texto>] ?? null, isset($data[<texto>]) ? CreditCalculator::money(CreditCalculator::scaled($data[<texto>])) :

**Llamadas directas observadas:** new self, CreditCalculator::money, CreditCalculator::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/DTOs/CreateCreditData.php:11, hasta línea 17. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreateCreditData::callback@L13 · línea 13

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

**Expresiones de retorno observadas:** [<texto> => $row[<texto>], <texto> => CreditCalculator::money(CreditCalculator::scaled($row[<texto>]))]

**Llamadas directas observadas:** CreditCalculator::money, CreditCalculator::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/DTOs/CreateCreditData.php:13, hasta línea 13. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreateCreditData::callback@L14 · línea 14

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($a, $b)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $a | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $b | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** strcmp($a[<texto>], $b[<texto>])

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/DTOs/CreateCreditData.php:14, hasta línea 14. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreateCreditData::fingerprint · línea 19

**Qué hace:** Construye una huella o versión para comparar identidad de operación y estado de datos.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function fingerprint(): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** hash(<texto>, json_encode($values, JSON_THROW_ON_ERROR))

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/DTOs/CreateCreditData.php:19, hasta línea 27. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


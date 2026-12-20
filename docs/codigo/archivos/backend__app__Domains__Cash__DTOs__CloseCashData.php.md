# backend/app/Domains/Cash/DTOs/CloseCashData.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Cash/DTOs/CloseCashData.php).

## CloseCashData::__construct · línea 9

**Qué hace:** Inicializa las dependencias y propiedades del objeto con los parámetros declarados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function __construct(public array $values)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $values | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/DTOs/CloseCashData.php:9, hasta línea 9. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CloseCashData::fromArray · línea 11

**Qué hace:** Transforma datos entre el contrato de entrada y la representación del objeto.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public static function fromArray(array $v): self
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $v | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** self

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** new self([<texto> => $v[<texto>], <texto> => $v[<texto>], <texto> => $v[<texto>], <texto> => $v[<texto>], <texto> => CreditCalculator::money(CreditCalculator::scaled($v[<texto>])),

**Llamadas directas observadas:** new self, CreditCalculator::money, CreditCalculator::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/DTOs/CloseCashData.php:11, hasta línea 14. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CloseCashData::fingerprint · línea 16

**Qué hace:** Construye una huella o versión para comparar identidad de operación y estado de datos.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function fingerprint(): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** hash(<texto>, json_encode($this->values, JSON_THROW_ON_ERROR))

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/DTOs/CloseCashData.php:16, hasta línea 19. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


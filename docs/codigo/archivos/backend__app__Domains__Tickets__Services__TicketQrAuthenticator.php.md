# backend/app/Domains/Tickets/Services/TicketQrAuthenticator.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Tickets/Services/TicketQrAuthenticator.php).

## TicketQrAuthenticator::__construct · línea 13

**Qué hace:** Inicializa las dependencias y propiedades del objeto con los parámetros declarados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function __construct(private string $key, private string $keyId)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $key | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $keyId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** new InvalidArgumentException

**Validaciones/errores:** new InvalidArgumentException

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Tickets/Services/TicketQrAuthenticator.php:13, hasta línea 18. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## TicketQrAuthenticator::issue · línea 20

**Qué hace:** Realiza issue dentro de Backend / Tickets. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function issue(string $ticketId, string $purpose, int $issuedAt, int $expiresAt): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $ticketId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $purpose | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $issuedAt | int | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $expiresAt | int | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $body.<texto>.$this->encode(hash_hmac(<texto>, $body, $this->key, true))

**Llamadas directas observadas:** Uuid::isValid, new InvalidArgumentException, $this->encode

**Validaciones/errores:** new InvalidArgumentException

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Tickets/Services/TicketQrAuthenticator.php:20, hasta línea 28. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## TicketQrAuthenticator::verify · línea 30

**Qué hace:** Realiza verify dentro de Backend / Tickets. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function verify(string $token, string $expectedPurpose, int $now): ?array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $token | string | Requerido | Credencial de sesión; no registrar su contenido. |
| $expectedPurpose | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $now | int | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** ?array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** null; $c

**Llamadas directas observadas:** $this->encode, Uuid::isValid

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Tickets/Services/TicketQrAuthenticator.php:30, hasta línea 59. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## TicketQrAuthenticator::encode · línea 61

**Qué hace:** Realiza encode dentro de Backend / Tickets. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
private function encode(string $value): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $value | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** rtrim(strtr(base64_encode($value), <texto>, <texto>), <texto>)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Tickets/Services/TicketQrAuthenticator.php:61, hasta línea 64. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


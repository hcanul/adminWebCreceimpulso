# backend/app/Domains/Push/Services/PushSender.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Push/Services/PushSender.php).

## PushSender::ready · línea 11

**Qué hace:** Realiza ready dentro de Backend / Push. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function ready(string $platform): bool
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $platform | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** bool

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** false; is_readable((string) config(<texto>)); $platform === <texto> && is_readable((string) config(<texto>)) && config(<texto>) && config(<texto>) && config(<texto>)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Push/Services/PushSender.php:11, hasta línea 21. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## PushSender::send · línea 23

**Qué hace:** Coordina la operación send en Backend / Push. Revisar validaciones, llamadas y efectos listados antes de utilizarla.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function send(string $platform, string $token, string $dedup): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $platform | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $token | string | Requerido | Credencial de sesión; no registrar su contenido. |
| $dedup | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $this->sendMessage($platform, $token, $dedup, <texto>, <texto>)

**Llamadas directas observadas:** $this->sendMessage

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Push/Services/PushSender.php:23, hasta línea 26. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## PushSender::sendMessage · línea 28

**Qué hace:** Realiza send message dentro de Backend / Push. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function sendMessage(string $platform, string $token, string $dedup, string $title, string $body, string $audience = <texto>, int $ttl = 43200): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $platform | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $token | string | Requerido | Credencial de sesión; no registrar su contenido. |
| $dedup | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $title | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $body | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $audience | string | Opcional · <texto> | Significado contextual; ver explicación del método y tipo de entrada. |
| $ttl | int | Opcional · 43200 | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => $response->successful() ? <texto> : ($invalid ? <texto> : <texto>), <texto> => $response->successful() ? $response->json(<texto>) : null]; [<texto> => $response->successful() ? <texto> : ($invalid ? <texto> : <texto>), <texto> => $response->successful() ? $response->header(<texto>) : null]

**Llamadas directas observadas:** $this->ready, new RuntimeException, $this->fcmCredentials, $this->fcmAccessToken, Http::timeout, collect, $response->json, $response->successful, Cache::remember, $response->header

**Validaciones/errores:** new RuntimeException

**Efectos y dependencias:** Contiene llamadas que pueden realizar intercambio externo; confirmar receptor/configuración.

**Evidencia:** backend/app/Domains/Push/Services/PushSender.php:28, hasta línea 55. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## PushSender::callback@L42 · línea 42

**Qué hace:** Callback anónimo utilizado en collect.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($d)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $d | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** ($d[<texto>] ?? null) === <texto>

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Push/Services/PushSender.php:42, hasta línea 42. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## PushSender::callback@L46 · línea 46

**Qué hace:** Callback anónimo utilizado en Cache::remember.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ()
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $this->jwt([<texto> => <texto>, <texto> => config(<texto>)], [<texto> => config(<texto>), <texto> => time()], file_get_contents(config(<texto>)), true)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Push/Services/PushSender.php:46, hasta línea 46. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## PushSender::verifyAndroid · línea 58

**Qué hace:** Realiza verify android dentro de Backend / Push. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function verifyAndroid(): bool
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** bool

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $response->successful()

**Llamadas directas observadas:** $this->fcmCredentials, Http::timeout, $this->fcmAccessToken, $response->successful

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Contiene llamadas que pueden realizar intercambio externo; confirmar receptor/configuración.

**Evidencia:** backend/app/Domains/Push/Services/PushSender.php:58, hasta línea 68. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## PushSender::fcmCredentials · línea 70

**Qué hace:** Realiza fcm credentials dentro de Backend / Push. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
private function fcmCredentials(): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $credentials

**Llamadas directas observadas:** new RuntimeException

**Validaciones/errores:** new RuntimeException

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Push/Services/PushSender.php:70, hasta línea 85. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## PushSender::fcmAccessToken · línea 87

**Qué hace:** Realiza fcm access token dentro de Backend / Push. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
private function fcmAccessToken(array $credentials): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $credentials | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Cache::remember(<texto>.hash(<texto>, $credentials[<texto>]), 3000, function () use ($credentials) { $jwt = $this->jwt([<texto> => <texto>, <texto> => <texto>], [<texto> => $creden

**Llamadas directas observadas:** Cache::remember

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Push/Services/PushSender.php:87, hasta línea 98. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## PushSender::callback@L89 · línea 89

**Qué hace:** Callback anónimo utilizado en Cache::remember.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($credentials)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $result->json(<texto>)

**Llamadas directas observadas:** $this->jwt, Http::timeout, $result->successful, $result->json, new RuntimeException

**Validaciones/errores:** new RuntimeException

**Efectos y dependencias:** Contiene llamadas que pueden realizar intercambio externo; confirmar receptor/configuración.

**Evidencia:** backend/app/Domains/Push/Services/PushSender.php:89, hasta línea 97. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## PushSender::jwt · línea 100

**Qué hace:** Realiza jwt dentro de Backend / Push. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
private function jwt(array $header, array $claims, string $key, bool $ec = false): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $header | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $claims | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $key | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $ec | bool | Opcional · false | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $input.<texto>.$b64($signature)

**Llamadas directas observadas:** new RuntimeException

**Validaciones/errores:** new RuntimeException

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Push/Services/PushSender.php:100, hasta línea 128. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## PushSender::callback@L102 · línea 102

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($s)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $s | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** rtrim(strtr(base64_encode($s), <texto>, <texto>), <texto>)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Push/Services/PushSender.php:102, hasta línea 102. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


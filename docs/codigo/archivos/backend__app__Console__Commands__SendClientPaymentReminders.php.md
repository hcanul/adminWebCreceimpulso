# backend/app/Console/Commands/SendClientPaymentReminders.php

Referencia estática; código fuente: [archivo](../../../backend/app/Console/Commands/SendClientPaymentReminders.php).

## SendClientPaymentReminders::handle · línea 17

**Qué hace:** Realiza handle dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function handle(PushSender $sender): int
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $sender | PushSender | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** int

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** self::SUCCESS

**Llamadas directas observadas:** $this->info, now, DB::table, $devices->chunkById

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Console/Commands/SendClientPaymentReminders.php:17, hasta línea 62. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## SendClientPaymentReminders::callback@L28 · línea 28

**Qué hace:** Callback anónimo utilizado en $devices->chunkById.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($batch) use ($sender, $tomorrow, &$accepted, &$other)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $batch | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** $sender->ready, $this->eligible, Str::uuid, DB::table, $sender->send, Crypt::decryptString

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Contiene llamadas que pueden realizar intercambio externo; confirmar receptor/configuración.

**Evidencia:** backend/app/Console/Commands/SendClientPaymentReminders.php:28, hasta línea 58. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## SendClientPaymentReminders::eligible · línea 64

**Qué hace:** Realiza eligible dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
private function eligible(object $device, string $date): bool
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $device | object | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $date | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** bool

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** false; DB::table(<texto>) ->join(<texto>, <texto>, <texto>, <texto>) ->join(<texto>, <texto>, <texto>, <texto>) ->join(<texto>, <texto>, <texto>, <texto>) ->where(<texto>, $device->id)->w

**Llamadas directas observadas:** DB::table

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Console/Commands/SendClientPaymentReminders.php:64, hasta línea 85. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## SendClientPaymentReminders::callback@L80 · línea 80

**Qué hace:** Callback anónimo utilizado en DB::table.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($q)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $q | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $q->selectRaw(<texto>)->from(<texto>) ->join(<texto>, <texto>, <texto>, <texto>) ->whereColumn(<texto>, <texto>)->where(<texto>, $date) ->whereColumn(<texto>, <texto>, <texto>)->wh

**Llamadas directas observadas:** $q->selectRaw

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Console/Commands/SendClientPaymentReminders.php:80, hasta línea 83. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


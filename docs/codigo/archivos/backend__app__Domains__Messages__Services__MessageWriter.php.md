# backend/app/Domains/Messages/Services/MessageWriter.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Messages/Services/MessageWriter.php).

## MessageWriter::create · línea 12

**Qué hace:** Coordina la operación create en Backend / Messages. Revisar validaciones, llamadas y efectos listados antes de utilizarla.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function create(string $type, string $recipient, ?string $branch, string $event, string $kind, string $title, string $body, ?string $installment = null, ?string $payment = null, ?string $sender = null, $expires = null): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $type | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $recipient | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $branch | ?string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $event | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $kind | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $title | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $body | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $installment | ?string | Opcional · null | Significado contextual; ver explicación del método y tipo de entrada. |
| $payment | ?string | Opcional · null | Significado contextual; ver explicación del método y tipo de entrada. |
| $sender | ?string | Opcional · null | Significado contextual; ver explicación del método y tipo de entrada. |
| $expires | No declarado explícitamente | Opcional · null | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::table(<texto>)->where(<texto>, $key)->value(<texto>)

**Llamadas directas observadas:** Str::uuid, DB::table, Crypt::encryptString, now

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Messages/Services/MessageWriter.php:12, hasta línea 19. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## MessageWriter::payment · línea 21

**Qué hace:** Realiza payment dentro de Backend / Messages. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function payment(string $id): void
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** void

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** DB::table, $beneficiaries->merge, $fee->pluck, $this->create

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Domains/Messages/Services/MessageWriter.php:21, hasta línea 31. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## MessageWriter::stillRelevant · línea 33

**Qué hace:** Realiza still relevant dentro de Backend / Messages. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function stillRelevant(object $m): bool
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $m | object | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** bool

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** ! DB::table(<texto>)->where(<texto>, $m->payment_id)->exists(); true; false; $m->kind === <texto> ? $paid : ! $paid

**Llamadas directas observadas:** DB::table, CreditCalculator::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Messages/Services/MessageWriter.php:33, hasta línea 47. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


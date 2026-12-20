# backend/app/Domains/Tickets/Services/PaymentReceipt.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Tickets/Services/PaymentReceipt.php).

## PaymentReceipt::payload · línea 14

**Qué hace:** Consulta el movimiento real, sus importes y estado. Genera QR y copia imprimible con desglose de cuotas y mora.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function payload(string $id, bool $private = false): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |
| $private | bool | Opcional · false | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $data

**Llamadas directas observadas:** DB::table, LoanApplication::withTrashed, CreditCalculator::money, CreditCalculator::scaled, collect, app, $feeParts->sum, URL::signedRoute

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Tickets/Services/PaymentReceipt.php:14, hasta línea 54. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## PaymentReceipt::callback@L35 · línea 35

**Qué hace:** Callback anónimo utilizado en $feeParts->sum.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($r)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $r | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** CreditCalculator::scaled($r->amount)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Tickets/Services/PaymentReceipt.php:35, hasta línea 35. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## PaymentReceipt::callback@L50 · línea 50

**Qué hace:** Callback anónimo utilizado en DB::table.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($r)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $r | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [<texto> => $r->kind ?? <texto>, <texto> => $r->charged_on ?? null, <texto> => $members[$r->client_id][<texto>] ?? <texto>, <texto> => $members[$r->payer_client_id][<texto>] ?? <te

**Llamadas directas observadas:** CreditCalculator::money, CreditCalculator::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Tickets/Services/PaymentReceipt.php:50, hasta línea 50. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


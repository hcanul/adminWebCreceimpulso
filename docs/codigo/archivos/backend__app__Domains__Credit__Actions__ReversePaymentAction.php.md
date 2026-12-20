# backend/app/Domains/Credit/Actions/ReversePaymentAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Credit/Actions/ReversePaymentAction.php).

## ReversePaymentAction::execute · línea 18

**Qué hace:** Registra reverso completo, restituye saldos/aplicaciones y conserva pago, recibo y corte original.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function execute(User $actor, string $paymentId, ReversePaymentData $data): void
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $paymentId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $data | ReversePaymentData | Requerido | DTO o datos de entrada; las reglas autoritativas están en Request/Action. |

**Salida declarada:** void

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** $access->authorize, DB::table, $access->query, DB::transaction

**Validaciones/errores:** $access->authorize

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Credit/Actions/ReversePaymentAction.php:18, hasta línea 73. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ReversePaymentAction::callback@L26 · línea 26

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $payment, $visible, $data)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** return sin valor

**Llamadas directas observadas:** DB::table, Team::whereKey, LoanApplication::whereKey, $data->fingerprint, $service->rows, $service->version, app, $feeAllocations->sum, $allocations->groupBy, $rows->firstWhere, $parts->sum, Money::scaled, Money::money, now, $loan->save

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Domains/Credit/Actions/ReversePaymentAction.php:26, hasta línea 69. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ReversePaymentAction::callback@L45 · línea 45

**Qué hace:** Callback anónimo utilizado en $feeAllocations->sum.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($a)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $a | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Money::scaled((string) $a->amount)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Actions/ReversePaymentAction.php:45, hasta línea 45. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ReversePaymentAction::callback@L50 · línea 50

**Qué hace:** Callback anónimo utilizado en $parts->sum.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($p)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $p | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Money::scaled((string) $p->amount)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Actions/ReversePaymentAction.php:50, hasta línea 50. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


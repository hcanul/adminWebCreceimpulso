# backend/app/Domains/Guarantees/Actions/ApplyGuaranteeAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Guarantees/Actions/ApplyGuaranteeAction.php).

## ApplyGuaranteeAction::execute · línea 18

**Qué hace:** Aplica la garantía disponible a cuotas pendientes a partir del vencimiento de la semana 16, con control de versión, idempotencia y registro de aplicaciones.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```php
public function execute(User $actor, string $id, array $input): void
```

**Entradas:** actor: cuenta con guarantee.apply y alcance; id: UUID del crédito; input: id de operación, version y reason.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |
| $input | array | Requerido | Entrada de la función; revisar validaciones y tipo declarado. |

**Salida declarada:** void

**Resultado:** void. Actualiza cuotas y registra garantía aplicada. Solo marca pagado si todas las cuotas y mora están cubiertas; no devuelve dinero ni aplica automáticamente el remanente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** $access->authorize, $access->query, DB::transaction

**Validaciones/errores:** $access->authorize

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Guarantees/Actions/ApplyGuaranteeAction.php:18, hasta línea 67. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ApplyGuaranteeAction::callback@L23 · línea 23

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $visible, $input)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** return sin valor

**Llamadas directas observadas:** Team::whereKey, LoanApplication::whereKey, DB::table, app, Money::scaled, $rows->where, Str::uuid, Money::money, now, $rows->every, $loan->save

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Domains/Guarantees/Actions/ApplyGuaranteeAction.php:23, hasta línea 66. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ApplyGuaranteeAction::callback@L62 · línea 62

**Qué hace:** Callback anónimo utilizado en $rows->every.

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

**Expresiones de retorno observadas:** Money::scaled((string) $r->amount_due) === Money::scaled((string) $r->amount_paid)

**Llamadas directas observadas:** Money::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Guarantees/Actions/ApplyGuaranteeAction.php:62, hasta línea 62. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ApplyGuaranteeAction::reverse · línea 69

**Qué hace:** Revierte una aplicación de garantía conservando su evento original, verifica la integridad del detalle y resta sus aplicaciones de las cuotas.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```php
public function reverse(User $actor, string $applicationId, string $reason): void
```

**Entradas:** actor: cuenta con guarantee.apply; applicationId: UUID de la aplicación; reason: motivo que se registra.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $applicationId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $reason | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** void

**Resultado:** void. Inserta guarantee_reversals y vuelve el crédito a entregado. Rechaza una segunda reversión o saldos inconsistentes; no realiza un movimiento bancario.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** $access->authorize, DB::table, $access->query, DB::transaction

**Validaciones/errores:** $access->authorize

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Guarantees/Actions/ApplyGuaranteeAction.php:69, hasta línea 96. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ApplyGuaranteeAction::callback@L76 · línea 76

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $visible, $event, $reason)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** Team::whereKey, LoanApplication::whereKey, DB::table, app, $allocations->sum, Money::scaled, $rows->get, Money::money, Str::uuid, now, $loan->save

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Domains/Guarantees/Actions/ApplyGuaranteeAction.php:76, hasta línea 95. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ApplyGuaranteeAction::callback@L83 · línea 83

**Qué hace:** Callback anónimo utilizado en $allocations->sum.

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

**Evidencia:** backend/app/Domains/Guarantees/Actions/ApplyGuaranteeAction.php:83, hasta línea 83. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


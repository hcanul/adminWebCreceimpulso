# backend/app/Domains/Credit/Actions/AuthorizeCreditAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Credit/Actions/AuthorizeCreditAction.php).

## AuthorizeCreditAction::execute · línea 16

**Qué hace:** Autoriza o devuelve un crédito. Bloquea y valida su versión, calcula condiciones directas o revisa la propuesta; al aprobar conserva el monto solicitado y guarda montos aprobados, fecha inicial y condiciones congeladas.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```php
public function execute(User $actor, string $id, AuthorizeCreditData $data): LoanApplication
```

**Entradas:** actor: cuenta con credit.authorize y alcance; id: UUID del crédito; data: AuthorizeCreditData con decisión, versión, firstDueOn, notas y condiciones cuando es autorización directa.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |
| $data | AuthorizeCreditData | Requerido | DTO o datos de entrada; las reglas autoritativas están en Request/Action. |

**Salida declarada:** LoanApplication

**Resultado:** LoanApplication actualizado en una transacción. Guarda estado y auditoría; conflictos de versión o integrantes detienen la operación. La forma de operación procede del cálculo de autorización.

**Expresiones de retorno observadas:** DB::transaction(function () use ($actor, $visible, $data) { $service = app(CreditAuthorization::class); $loan = $service->lock($visible, $data->version, requireReview: $data->condi

**Llamadas directas observadas:** $access->authorize, $access->query, DB::transaction

**Validaciones/errores:** $access->authorize

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Credit/Actions/AuthorizeCreditAction.php:16, hasta línea 65. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AuthorizeCreditAction::callback@L22 · línea 22

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $visible, $data)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $loan

**Llamadas directas observadas:** $service->lock, $service->validateEligibility, $service->calculateAuthorization, now, $loan->participations, $participations->count, $participations->get, $participation->update, LateFeeLedger::policy, $loan->forceFill, $service->record

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Domains/Credit/Actions/AuthorizeCreditAction.php:22, hasta línea 64. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AuthorizeCreditAction::callback@L52 · línea 52

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($member)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $member | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $member

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Actions/AuthorizeCreditAction.php:52, hasta línea 57. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


# backend/app/Domains/Credit/Actions/DisburseCreditAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Credit/Actions/DisburseCreditAction.php).

## DisburseCreditAction::execute · línea 20

**Qué hace:** Registra una entrega autorizada de forma idempotente, valida firmas y referencia bancaria según modalidad, genera las 16 cuotas por integrante y activa a las prestatarias.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```php
public function execute(User $actor, string $id, DisburseCreditData $data): LoanApplication
```

**Entradas:** actor: cuenta con credit.disburse; id: UUID del crédito; data: DisburseCreditData con UUID de operación, versión autorizada, fechas, datos bancarios cuando correspondan y confirmación de firmas en flujo directo.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |
| $data | DisburseCreditData | Requerido | DTO o datos de entrada; las reglas autoritativas están en Request/Action. |

**Salida declarada:** LoanApplication

**Resultado:** LoanApplication con estado entregado, desembolso y calendario persistidos en una transacción. No ejecuta una transferencia bancaria real; un UUID ya usado con otros datos produce conflicto.

**Expresiones de retorno observadas:** DB::transaction(function () use ($actor, $visible, $data) { Team::whereKey($visible->team_id)->lockForUpdate()->firstOrFail(); $loan = LoanApplication::lockForUpdate()->findOrFail(

**Llamadas directas observadas:** $access->authorize, $access->query, DB::transaction

**Validaciones/errores:** $access->authorize

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Credit/Actions/DisburseCreditAction.php:20, hasta línea 84. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## DisburseCreditAction::callback@L26 · línea 26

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

**Llamadas directas observadas:** Team::whereKey, LoanApplication::lockForUpdate, DB::table, $data->fingerprint, $loan->approved_at->timezone, ValidationException::withMessages, app, $loan->participations, $parts->count, Str::uuid, $loan->save

**Validaciones/errores:** Excepción propagada por throw

**Efectos y dependencias:** Solicita bloqueo de filas; su efecto depende del motor/transacción. Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Domains/Credit/Actions/DisburseCreditAction.php:26, hasta línea 80. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


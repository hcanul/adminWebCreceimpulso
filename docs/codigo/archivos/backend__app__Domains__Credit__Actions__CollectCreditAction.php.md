# backend/app/Domains/Credit/Actions/CollectCreditAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Credit/Actions/CollectCreditAction.php).

## CollectCreditAction::execute · línea 20

**Qué hace:** Registra un cobro idempotente y sus aplicaciones por integrante. Verifica modalidad, folio bancario y versión de saldos; aplica cuotas vencidas, mora y adelantos, o registra la mora indicada por separado, incluido el excedente manual.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```php
public function execute(User $actor, string $id, CollectCreditData $data): LoanApplication
```

**Entradas:** actor: cuenta con credit.collect; id: UUID del crédito entregado; data: CollectCreditData con UUID, balance_version, method, datos bancarios si corresponden y contributions (beneficiaria, aportante, importe y mora separada cuando se habilita).

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |
| $data | CollectCreditData | Requerido | DTO o datos de entrada; las reglas autoritativas están en Request/Action. |

**Salida declarada:** LoanApplication

**Resultado:** LoanApplication actualizado y registros financieros persistidos bajo bloqueos/transacción. No imprime por sí mismo: la impresión del recibo corresponde al frontend. La repetición idéntica no crea otro cobro.

**Expresiones de retorno observadas:** DB::transaction(function () use ($actor, $visible, $data) { User::whereKey($actor->id)->lockForUpdate()->firstOrFail(); Team::whereKey($visible->team_id)->lockForUpdate()->firstOrF

**Llamadas directas observadas:** $access->authorize, $access->query, DB::transaction

**Validaciones/errores:** $access->authorize

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Credit/Actions/CollectCreditAction.php:20, hasta línea 184. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CollectCreditAction::callback@L26 · línea 26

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

**Llamadas directas observadas:** User::whereKey, Team::whereKey, LoanApplication::whereKey, DB::table, $data->fingerprint, $this->invalid, $service->rows, $rows->isNotEmpty, $service->version, $loan->participations, $ledger->state, now, Money::scaled, Str::uuid, Money::money, $rows->firstWhere, $rows->where, $rows->every, collect, $loan->save, app

**Validaciones/errores:** $this->invalid

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Domains/Credit/Actions/CollectCreditAction.php:26, hasta línea 180. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CollectCreditAction::callback@L172 · línea 172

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

**Expresiones de retorno observadas:** Money::scaled((string) $r->amount_paid) === Money::scaled((string) $r->amount_due)

**Llamadas directas observadas:** Money::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Actions/CollectCreditAction.php:172, hasta línea 172. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CollectCreditAction::callback@L172 · línea 172

**Qué hace:** Callback anónimo utilizado en collect.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($fee)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $fee | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Money::scaled($fee[<texto>]) === 0

**Llamadas directas observadas:** Money::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Actions/CollectCreditAction.php:172, hasta línea 172. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CollectCreditAction::invalid · línea 186

**Qué hace:** Realiza invalid dentro de Backend / Credit. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
private function invalid(string $field, string $message): never
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $field | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $message | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** never

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** ValidationException::withMessages

**Validaciones/errores:** Excepción propagada por throw

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Actions/CollectCreditAction.php:186, hasta línea 189. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


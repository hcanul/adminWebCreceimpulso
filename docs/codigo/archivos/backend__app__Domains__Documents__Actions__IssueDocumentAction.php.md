# backend/app/Domains/Documents/Actions/IssueDocumentAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Documents/Actions/IssueDocumentAction.php).

## IssueDocumentAction::execute · línea 20

**Qué hace:** Autoriza acceso, toma datos del origen, genera HTML, guarda snapshot/versiones y hash.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function execute(User $actor, string $type, string $sourceId, string $kind): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $type | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $sourceId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $kind | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::transaction(function () use ($actor, $type, $sourceId, $kind) { $source = app(DocumentAccess::class)->source($actor, $type, $sourceId, true); abort_unless(in_array($kind, $type

**Llamadas directas observadas:** DB::transaction

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Documents/Actions/IssueDocumentAction.php:20, hasta línea 124. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IssueDocumentAction::callback@L22 · línea 22

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $type, $sourceId, $kind)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** app(IssuePaymentControlAction::class)->execute($actor, $source); app(IssueAuthorizationFormAction::class)->execute($actor, $type, $source); $existing; $id

**Llamadas directas observadas:** app, DB::table, Team::withTrashed, $source->approved_at->timezone, $source->requested_at?->timezone, CreditCalculator::scaled, CreditCalculator::money, Client::withTrashed, Str::uuid, now, view

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Documents/Actions/IssueDocumentAction.php:22, hasta línea 123. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


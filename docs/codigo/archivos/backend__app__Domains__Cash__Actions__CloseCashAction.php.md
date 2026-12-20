# backend/app/Domains/Cash/Actions/CloseCashAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Cash/Actions/CloseCashAction.php).

## CloseCashAction::execute · línea 17

**Qué hace:** Reúne cobros pendientes del propio cajero, separa efectivo/depósitos, compara efectivo contado y registrado y guarda detalle.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function execute(User $actor, CloseCashData $data): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $data | CloseCashData | Requerido | DTO o datos de entrada; las reglas autoritativas están en Request/Action. |

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::transaction(function () use ($actor, $data, $v, $service) { $currentActor = User::whereKey($actor->id)->lockForUpdate()->firstOrFail(); $service->authorize($currentActor, <text

**Llamadas directas observadas:** $service->authorize, $service->authorizeBranch, DB::transaction

**Validaciones/errores:** $service->authorize, $service->authorizeBranch

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Cash/Actions/CloseCashAction.php:17, hasta línea 61. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CloseCashAction::callback@L25 · línea 25

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $data, $v, $service)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $existing->id; $v[<texto>]

**Llamadas directas observadas:** User::whereKey, $service->authorize, $service->authorizeBranch, DB::table, $data->fingerprint, $service->pending, DB::raw, $rows->isEmpty, $service->summary, Money::scaled, ValidationException::withMessages, app, Money::money, Str::uuid

**Validaciones/errores:** $service->authorize, $service->authorizeBranch, Excepción propagada por throw

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Cash/Actions/CloseCashAction.php:25, hasta línea 57. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


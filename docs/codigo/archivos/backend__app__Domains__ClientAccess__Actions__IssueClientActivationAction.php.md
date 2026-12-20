# backend/app/Domains/ClientAccess/Actions/IssueClientActivationAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/ClientAccess/Actions/IssueClientActivationAction.php).

## IssueClientActivationAction::execute · línea 13

**Qué hace:** Emite código de activación/recuperación de 30 minutos. Al canjear, establece acceso; recuperación conserva verificación presencial.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function execute(User $actor, string $clientId, bool $recovery = false): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $clientId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $recovery | bool | Opcional · false | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::transaction(function () use ($actor, $clientId, $recovery) { $access = app(ClientAccess::class); $client = $access->clients($actor)->whereKey($clientId)->lockForUpdate()->first

**Llamadas directas observadas:** DB::transaction

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/ClientAccess/Actions/IssueClientActivationAction.php:13, hasta línea 33. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IssueClientActivationAction::callback@L15 · línea 15

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $clientId, $recovery)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [<texto> => $code, <texto> => $expires->toIso8601String()]

**Llamadas directas observadas:** $access->clients, ClientAccount::where, DB::table, Str::uuid, now, $access->audit, $expires->toIso8601String

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/ClientAccess/Actions/IssueClientActivationAction.php:15, hasta línea 32. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


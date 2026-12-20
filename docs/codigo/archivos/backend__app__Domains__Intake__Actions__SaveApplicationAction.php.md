# backend/app/Domains/Intake/Actions/SaveApplicationAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Intake/Actions/SaveApplicationAction.php).

## SaveApplicationAction::execute · línea 20

**Qué hace:** Asigna sucursal y promotor desde el grupo, valida los campos, controla versiones, guarda cliente/expediente y una revisión.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function execute(User $actor, SaveApplicationData $dto, ?string $proposedClientId = null): ClientApplication
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $dto | SaveApplicationData | Requerido | Objeto de transferencia tipado de entrada. |
| $proposedClientId | ?string | Opcional · null | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** ClientApplication

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::transaction(function () use ($actor, $data, $access, $team, $fields, $proposedClientId) { Team::whereKey($team->id)->lockForUpdate()->firstOrFail(); $client = Client::withTrash

**Llamadas directas observadas:** $dto->toArray, $actor->hasRole, $actor->can, $access->team, Promoter::assignable, app, DB::transaction

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Intake/Actions/SaveApplicationAction.php:20, hasta línea 77. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## SaveApplicationAction::callback@L36 · línea 36

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $data, $access, $team, $fields, $proposedClientId)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $application->load(<texto>)

**Llamadas directas observadas:** Team::whereKey, Client::withTrashed, $access->client, new Client, ClientApplication::whereKey, ClientApplication::where, new ClientApplication, $client->fill, $client->save, TeamMembership::firstOrCreate, $application->fill, $application->save, ApplicationRevision::create, $application->only, $application->load

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Domains/Intake/Actions/SaveApplicationAction.php:36, hasta línea 73. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


# backend/app/Domains/Intake/Actions/SaveTeamAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Intake/Actions/SaveTeamAction.php).

## SaveTeamAction::execute · línea 15

**Qué hace:** Valida sucursal/promotor y conserva identificador. La búsqueda filtra opciones disponibles.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function execute(User $actor, SaveTeamData $dto, ?Team $team = null, ?string $creationId = null): Team
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $dto | SaveTeamData | Requerido | Objeto de transferencia tipado de entrada. |
| $team | ?Team | Opcional · null | Significado contextual; ver explicación del método y tipo de entrada. |
| $creationId | ?string | Opcional · null | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Team

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::transaction(function () use ($team, $data, $actor, $access, $creationId) { // Share the user lock with account edits so eligibility cannot change during assignment. User::where

**Llamadas directas observadas:** $dto->toArray, $access->allowed, $access->global, Branch::whereKey, DB::transaction

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Intake/Actions/SaveTeamAction.php:15, hasta línea 44. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## SaveTeamAction::callback@L23 · línea 23

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($team, $data, $actor, $access, $creationId)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $team->load([<texto>, <texto>])->loadCount(<texto>)

**Llamadas directas observadas:** User::whereKey, Promoter::assignable, $access->field, $actor->hasRole, Team::whereKey, $team->update, new Team, $team->save, $team->load

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Domains/Intake/Actions/SaveTeamAction.php:23, hasta línea 43. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


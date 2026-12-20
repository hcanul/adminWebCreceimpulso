# backend/app/Domains/Intake/Actions/CreateOfflineTeamAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Intake/Actions/CreateOfflineTeamAction.php).

## CreateOfflineTeamAction::execute · línea 13

**Qué hace:** Realiza execute dentro de Backend / Intake. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function execute(User $actor, string $id, SaveTeamData $dto): Team
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |
| $dto | SaveTeamData | Requerido | Objeto de transferencia tipado de entrada. |

**Salida declarada:** Team

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::transaction(function () use ($actor, $id, $dto, $hash) { User::whereKey($actor->id)->lockForUpdate()->firstOrFail(); $access = app(IntakeAccess::class); abort_unless($access->a

**Llamadas directas observadas:** $dto->toArray, DB::transaction

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Intake/Actions/CreateOfflineTeamAction.php:13, hasta línea 33. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreateOfflineTeamAction::callback@L17 · línea 17

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $id, $dto, $hash)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $access->team($actor, $id)->load([<texto>, <texto>]); $team

**Llamadas directas observadas:** User::whereKey, $access->allowed, DB::table, $access->team, Team::withTrashed, app

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Intake/Actions/CreateOfflineTeamAction.php:17, hasta línea 32. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


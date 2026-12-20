# backend/app/Domains/Administration/Actions/SaveUserAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Administration/Actions/SaveUserAction.php).

## SaveUserAction::execute · línea 17

**Qué hace:** Valida roles existentes, alcance y datos; guarda usuario y cambios auditables.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function execute(User $actor, UserData $data, ?string $id): User
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $data | UserData | Requerido | DTO o datos de entrada; las reglas autoritativas están en Request/Action. |
| $id | ?string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** User

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::transaction(function () use ($actor, $data, $id) { // Serialize administrator edits to prevent concurrent removal of all administrators. $admins = User::role(<texto>)->where(<t

**Llamadas directas observadas:** DB::transaction

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Administration/Actions/SaveUserAction.php:17, hasta línea 63. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## SaveUserAction::callback@L19 · línea 19

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $data, $id)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $user->load(<texto>)

**Llamadas directas observadas:** User::role, User::whereNull, new User, ValidationException::withMessages, $user->hasRole, $admins->where, Branch::whereKey, $user->getRoleNames, Team::where, $user->forceFill, Hash::check, $user->save, $user->syncRoles, Promoter::updateOrCreate, Promoter::whereKey, $user->tokens, DB::table, Str::uuid, $user->load

**Validaciones/errores:** Excepción propagada por throw

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Domains/Administration/Actions/SaveUserAction.php:19, hasta línea 62. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


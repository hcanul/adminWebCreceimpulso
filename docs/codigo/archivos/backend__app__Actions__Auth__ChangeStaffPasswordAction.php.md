# backend/app/Actions/Auth/ChangeStaffPasswordAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Actions/Auth/ChangeStaffPasswordAction.php).

## ChangeStaffPasswordAction::execute · línea 13

**Qué hace:** Renueva la contraseña dentro de una transacción: verifica la actual, impide reutilizar la actual/anterior y reemplaza los tokens. Conserva la visita del tour vinculada a la sesión.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```php
public function execute(User $actor, string $current, string $password): array
```

**Entradas:** actor: usuario autenticado; current: contraseña actual; password: nueva contraseña. Las reglas de formato se revisan además en la petición HTTP.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $current | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $password | string | Requerido | Credencial sensible; nunca registrar su valor. |

**Salida declarada:** array

**Resultado:** Array token, user y roles con la sesión renovada; escribe auditoría sin guardar la contraseña en ella. Puede lanzar ValidationException o denegar cuenta inactiva.

**Expresiones de retorno observadas:** DB::transaction(function () use ($actor, $current, $password) { $user = User::lockForUpdate()->findOrFail($actor->id); abort_unless($user->is_active && ! $user->deleted_at, 403); i

**Llamadas directas observadas:** DB::transaction

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Actions/Auth/ChangeStaffPasswordAction.php:13, hasta línea 48. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ChangeStaffPasswordAction::callback@L15 · línea 15

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $current, $password)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [<texto> => $token->plainTextToken, <texto> => $profile, <texto> => $user->getRoleNames()]

**Llamadas directas observadas:** User::lockForUpdate, Hash::check, ValidationException::withMessages, $user->save, $actor->currentAccessToken, DB::table, $user->tokens, Str::uuid, $user->createToken, now, $user->load, $user->getAllPermissions, $user->getRoleNames

**Validaciones/errores:** Excepción propagada por throw

**Efectos y dependencias:** Solicita bloqueo de filas; su efecto depende del motor/transacción. Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Actions/Auth/ChangeStaffPasswordAction.php:15, hasta línea 47. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


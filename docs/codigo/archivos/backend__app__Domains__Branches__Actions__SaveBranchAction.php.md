# backend/app/Domains/Branches/Actions/SaveBranchAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Branches/Actions/SaveBranchAction.php).

## SaveBranchAction::execute · línea 13

**Qué hace:** Asigna código permanente al alta, verifica versión en edición y comprueba bloqueos antes de desactivar.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function execute(User $actor, BranchData $data, ?string $id): Branch
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $data | BranchData | Requerido | DTO o datos de entrada; las reglas autoritativas están en Request/Action. |
| $id | ?string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** Branch

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::transaction(function () use ($actor, $data, $id) { $actor = User::whereKey($actor->id)->lockForUpdate()->firstOrFail(); abort_unless($actor->is_active && ! $actor->deleted_at &

**Llamadas directas observadas:** DB::transaction

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Branches/Actions/SaveBranchAction.php:13, hasta línea 55. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## SaveBranchAction::callback@L15 · línea 15

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $data, $id)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $branch

**Llamadas directas observadas:** User::whereKey, $actor->hasAnyRole, $data->fields, Branch::withTrashed, $data->fingerprint, new Branch, DB::table, User::where, $branch->only, $branch->forceFill, $branch->save, Str::uuid

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Domains/Branches/Actions/SaveBranchAction.php:15, hasta línea 54. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


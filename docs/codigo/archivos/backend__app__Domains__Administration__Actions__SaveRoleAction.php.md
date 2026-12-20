# backend/app/Domains/Administration/Actions/SaveRoleAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Administration/Actions/SaveRoleAction.php).

## SaveRoleAction::execute · línea 14

**Qué hace:** Verifica dependencias entre permisos y conserva auditoría de la asignación.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function execute(User $actor, array $data, ?string $id): Role
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $data | array | Requerido | DTO o datos de entrada; las reglas autoritativas están en Request/Action. |
| $id | ?string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** Role

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $role

**Llamadas directas observadas:** DB::transaction, app

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Administration/Actions/SaveRoleAction.php:14, hasta línea 39. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## SaveRoleAction::callback@L16 · línea 16

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $data, $id)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $role->load(<texto>)

**Llamadas directas observadas:** Role::where, Role::create, ValidationException::withMessages, $role->permissions, $role->syncPermissions, DB::table, Str::uuid, $role->load

**Validaciones/errores:** Excepción propagada por throw

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Domains/Administration/Actions/SaveRoleAction.php:16, hasta línea 35. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


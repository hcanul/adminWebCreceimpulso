# backend/app/Domains/ClientAccess/Actions/PrintContractAccessAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/ClientAccess/Actions/PrintContractAccessAction.php).

## PrintContractAccessAction::execute · línea 15

**Qué hace:** Imprime la versión permitida del contrato y agrega accesos temporales únicamente para cuentas que aún no existen.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```php
public function execute(User $actor, string $id): string
```

**Entradas:** actor: personal autorizado; id: UUID de versión documental.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** string

**Resultado:** HTML de impresión. Puede crear ClientAccount con clave temporal de ocho caracteres y auditoría; reimprimir no revela contraseñas existentes.

**Expresiones de retorno observadas:** DB::transaction(function () use ($actor, $id) { $access = app(DocumentAccess::class); $document = $access->document($actor, $id); abort_unless(hash_equals($document->sha256, hash(<

**Llamadas directas observadas:** DB::transaction

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/ClientAccess/Actions/PrintContractAccessAction.php:15, hasta línea 51. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## PrintContractAccessAction::callback@L17 · línea 17

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $id)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $document->html; str_replace(<texto>, $sheet.<texto>, $document->html)

**Llamadas directas observadas:** $access->document, $access->source, $actor->hasAnyRole, $actor->can, app, Client::whereIn, ClientAccount::where, ClientAccount::create, now, DB::table, $account->temporary_password_expires_at->timezone, view

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Domains/ClientAccess/Actions/PrintContractAccessAction.php:17, hasta línea 50. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## PrintContractAccessAction::callback@L34 · línea 34

**Qué hace:** Callback anónimo utilizado en Client::whereIn.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($query)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $query | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $query->where(<texto>, true)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/ClientAccess/Actions/PrintContractAccessAction.php:34, hasta línea 34. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


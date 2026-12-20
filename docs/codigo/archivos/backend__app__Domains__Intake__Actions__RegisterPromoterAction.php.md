# backend/app/Domains/Intake/Actions/RegisterPromoterAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Intake/Actions/RegisterPromoterAction.php).

## RegisterPromoterAction::execute · línea 12

**Qué hace:** Comprueba que la cuenta puede actuar como promotor y la vincula al catálogo específico.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function execute(User $actor, string $userId): Promoter
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $userId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Promoter

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::transaction(function () use ($userId, $actor) { $user = User::whereKey($userId)->where(<texto>, true)->whereNull(<texto>)->lockForUpdate()->firstOrFail(); abort_unless($actor->

**Llamadas directas observadas:** $actor->hasRole, $actor->can, DB::transaction

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Intake/Actions/RegisterPromoterAction.php:12, hasta línea 24. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## RegisterPromoterAction::callback@L16 · línea 16

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($userId, $actor)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Promoter::firstOrCreate([<texto> => $user->id], [<texto> => $user->branch_id, <texto> => true])

**Llamadas directas observadas:** User::whereKey, $actor->hasAnyRole, $user->hasRole, Branch::whereKey, Promoter::firstOrCreate

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Domains/Intake/Actions/RegisterPromoterAction.php:16, hasta línea 23. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


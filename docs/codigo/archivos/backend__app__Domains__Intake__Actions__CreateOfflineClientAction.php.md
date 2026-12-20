# backend/app/Domains/Intake/Actions/CreateOfflineClientAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Intake/Actions/CreateOfflineClientAction.php).

## CreateOfflineClientAction::execute · línea 14

**Qué hace:** Realiza execute dentro de Backend / Intake. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function execute(User $actor, SaveApplicationData $dto, string $proposed): ClientApplication
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $dto | SaveApplicationData | Requerido | Objeto de transferencia tipado de entrada. |
| $proposed | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** ClientApplication

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::transaction(function () use ($actor, $dto, $proposed, $hash) { User::whereKey($actor->id)->lockForUpdate()->firstOrFail(); Team::whereKey($dto->teamId)->lockForUpdate()->firstO

**Llamadas directas observadas:** $dto->toArray, DB::transaction

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Intake/Actions/CreateOfflineClientAction.php:14, hasta línea 42. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreateOfflineClientAction::callback@L22 · línea 22

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $dto, $proposed, $hash)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $application; $saved

**Llamadas directas observadas:** User::whereKey, Team::whereKey, $access->team, DB::table, ClientApplication::with, $access->client, app

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Intake/Actions/CreateOfflineClientAction.php:22, hasta línea 41. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


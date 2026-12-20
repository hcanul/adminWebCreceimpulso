# backend/app/Domains/Intake/Actions/LookupClientAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Intake/Actions/LookupClientAction.php).

## LookupClientAction::execute · línea 13

**Qué hace:** Valida formato/consistencia y busca identidad. Devuelve información de existencia y posibilidad de editar, con datos de relación crediticia según alcance.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function execute(User $actor, string $curp, string $teamId): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $curp | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $teamId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => false]; [ <texto> => true, <texto> => $canEdit, <texto> => [<texto> => $client->id, <texto> => $client->folio, <texto> => $client->branch?->name, <texto> => $client->trashed() ? <texto> : 

**Llamadas directas observadas:** $access->team, Client::withTrashed, $access->client, LoanApplication::with, ClientApplication::where, $access->teams, $client->trashed

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Intake/Actions/LookupClientAction.php:13, hasta línea 50. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LookupClientAction::callback@L22 · línea 22

**Qué hace:** Callback anónimo utilizado en LoanApplication::with.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($q)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $q | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $q->where(<texto>, $client->id)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Intake/Actions/LookupClientAction.php:22, hasta línea 22. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LookupClientAction::callback@L23 · línea 23

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($loan)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $loan | No declarado explícitamente | Requerido | Crédito y su contexto financiero. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $loan ? [ <texto> => $loan->id, <texto> => $loan->folio, <texto> => $loan->status, <texto> => $loan->branch?->name, <texto> => $loan->team?->name, <texto> => $loan->created_at?->to

**Llamadas directas observadas:** $loan->created_at?->toISOString, $loan->pacted_date?->toDateString

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Intake/Actions/LookupClientAction.php:23, hasta línea 27. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


# backend/app/Domains/Intake/Actions/AssignCommitteeAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Intake/Actions/AssignCommitteeAction.php).

## AssignCommitteeAction::execute · línea 11

**Qué hace:** Comprueba pertenencia y actualiza el comité base utilizado en la próxima solicitud.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function execute(Team $team, string $membershipId, string $role): TeamMembership
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $team | Team | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $membershipId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $role | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** TeamMembership

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::transaction(function () use ($team, $membershipId, $role) { Team::whereKey($team->id)->lockForUpdate()->firstOrFail(); $member = TeamMembership::where(<texto>, $team->id)->wher

**Llamadas directas observadas:** DB::transaction

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Intake/Actions/AssignCommitteeAction.php:11, hasta línea 21. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AssignCommitteeAction::callback@L13 · línea 13

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($team, $membershipId, $role)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $member

**Llamadas directas observadas:** Team::whereKey, TeamMembership::where, $member->update

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Domains/Intake/Actions/AssignCommitteeAction.php:13, hasta línea 20. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


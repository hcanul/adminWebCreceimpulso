# backend/app/Domains/LegacyMigration/Actions/ApplyBranchClientsTrialAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/LegacyMigration/Actions/ApplyBranchClientsTrialAction.php).

## ApplyBranchClientsTrialAction::execute · línea 15

**Qué hace:** Analiza identidad/estructura, detecta conflictos, prepara mapeos UUID y cuarentena; aplica clientes solo en base marcada de ensayo y verifica repetición.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function execute(array $plan, string $marker): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $plan | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $marker | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::transaction(function () use ($plan, $marker) { $lab = DB::table(<texto>)->lockForUpdate()->first(); if (! $lab || ! hash_equals($lab->id, $marker)) { throw new RuntimeException

**Llamadas directas observadas:** new RuntimeException, DB::transaction

**Validaciones/errores:** new RuntimeException

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/LegacyMigration/Actions/ApplyBranchClientsTrialAction.php:15, hasta línea 83. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ApplyBranchClientsTrialAction::callback@L21 · línea 21

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($plan, $marker)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $report

**Llamadas directas observadas:** DB::table, new RuntimeException, Branch::withTrashed, new Branch, $branch->fill, app

**Validaciones/errores:** new RuntimeException

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/LegacyMigration/Actions/ApplyBranchClientsTrialAction.php:21, hasta línea 82. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


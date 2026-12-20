# backend/app/Domains/Credit/Actions/ProposeCreditAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Credit/Actions/ProposeCreditAction.php).

## ProposeCreditAction::execute · línea 15

**Qué hace:** Registra revisión, devolución o propuesta versionadas antes de decisión comercial.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function execute(User $actor, string $id, ProposeCreditData $data): LoanApplication
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |
| $data | ProposeCreditData | Requerido | DTO o datos de entrada; las reglas autoritativas están en Request/Action. |

**Salida declarada:** LoanApplication

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::transaction(function () use ($actor, $visible, $data) { $service = app(CreditAuthorization::class); $loan = $service->lock($visible, $data->version, requireReview: false); abor

**Llamadas directas observadas:** $access->authorize, $access->query, DB::transaction

**Validaciones/errores:** $access->authorize

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Credit/Actions/ProposeCreditAction.php:15, hasta línea 41. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ProposeCreditAction::callback@L21 · línea 21

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $visible, $data)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $loan

**Llamadas directas observadas:** $service->lock, $service->validateEligibility, $service->calculate, now, $loan->forceFill, $service->record

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Domains/Credit/Actions/ProposeCreditAction.php:21, hasta línea 40. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


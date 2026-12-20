# backend/app/Domains/Portfolio/Actions/AppendFollowupAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Portfolio/Actions/AppendFollowupAction.php).

## AppendFollowupAction::execute · línea 13

**Qué hace:** Comprueba alcance y pertenencia, agrega entrada con autor y fecha.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function execute(User $actor, string $loanId, PortfolioCommand $data): void
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $loanId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $data | PortfolioCommand | Requerido | DTO o datos de entrada; las reglas autoritativas están en Request/Action. |

**Salida declarada:** void

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** DB::transaction

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Portfolio/Actions/AppendFollowupAction.php:13, hasta línea 34. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## AppendFollowupAction::callback@L15 · línea 15

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $loanId, $data)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** return sin valor

**Llamadas directas observadas:** User::whereKey, app, CreditFollowupEntry::find, $data->fingerprint, $loan->participations, CreditFollowupEntry::where, CreditFollowupEntry::create

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Domains/Portfolio/Actions/AppendFollowupAction.php:15, hasta línea 33. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


# backend/app/Domains/Portfolio/Actions/ReclassifyPortfolioAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Portfolio/Actions/ReclassifyPortfolioAction.php).

## ReclassifyPortfolioAction::execute · línea 16

**Qué hace:** Verifica crédito vigente y atraso para trasladar; registra cambio y conserva saldo/seguimiento.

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

**Evidencia:** backend/app/Domains/Portfolio/Actions/ReclassifyPortfolioAction.php:16, hasta línea 46. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ReclassifyPortfolioAction::callback@L18 · línea 18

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

**Llamadas directas observadas:** User::whereKey, app, $actor->hasAnyRole, PortfolioEvent::find, $data->fingerprint, PortfolioClass::from, DB::table, now, Money::scaled, PortfolioEvent::create, $loan->forceFill

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Domains/Portfolio/Actions/ReclassifyPortfolioAction.php:18, hasta línea 45. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


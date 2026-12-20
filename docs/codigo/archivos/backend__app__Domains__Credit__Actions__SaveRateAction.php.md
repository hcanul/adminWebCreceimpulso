# backend/app/Domains/Credit/Actions/SaveRateAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Credit/Actions/SaveRateAction.php).

## SaveRateAction::execute · línea 15

**Qué hace:** Valida importes y condiciones del catálogo; prepara firma de condiciones para detectar cambios.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function execute(User $actor, array $data, ?string $id): Rate
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $data | array | Requerido | DTO o datos de entrada; las reglas autoritativas están en Request/Action. |
| $id | ?string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** Rate

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::transaction(function () use ($actor, $data, $id) { $rate = $id ? Rate::lockForUpdate()->findOrFail($id) : new Rate; $before = $rate->exists ? $rate->only([<texto>, <texto>, <te

**Llamadas directas observadas:** app, CreditCalculator::scaled, ValidationException::withMessages, DB::transaction

**Validaciones/errores:** Excepción propagada por throw

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Credit/Actions/SaveRateAction.php:15, hasta línea 36. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## SaveRateAction::callback@L28 · línea 28

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($actor, $data, $id)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $rate

**Llamadas directas observadas:** Rate::lockForUpdate, new Rate, $rate->only, $rate->fill, DB::table, Str::uuid

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Solicita bloqueo de filas; su efecto depende del motor/transacción.

**Evidencia:** backend/app/Domains/Credit/Actions/SaveRateAction.php:28, hasta línea 35. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


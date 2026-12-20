# backend/app/Domains/Credit/Services/CreditReview.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Credit/Services/CreditReview.php).

## CreditReview::files · línea 14

**Qué hace:** Realiza files dentro de Backend / Credit. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function files(LoanApplication $loan, bool $lock = false)
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $loan | LoanApplication | Requerido | Crédito y su contexto financiero. |
| $lock | bool | Opcional · false | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $query->get()->unique(<texto>)->values()

**Llamadas directas observadas:** ClientApplication::where, $query->lockForUpdate, $query->get

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Solicita bloqueo de filas; su efecto depende del motor/transacción.

**Evidencia:** backend/app/Domains/Credit/Services/CreditReview.php:14, hasta línea 24. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditReview::payload · línea 26

**Qué hace:** Prepara una consulta o representación de datos para Backend / Credit. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function payload(User $actor, LoanApplication $loan): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $loan | LoanApplication | Requerido | Crédito y su contexto financiero. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [ <texto> => $loan->review_status, <texto> => $loan->review_version, <texto> => $loan->review_checks ?? [], <texto> => $this->files($loan), <texto> => DB::table(<texto>)->where(<te

**Llamadas directas observadas:** app, $actor->hasRole, $actor->can, $this->files, DB::table

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditReview.php:26, hasta línea 41. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditReview::callback@L34 · línea 34

**Qué hace:** Callback anónimo utilizado en DB::table.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($event)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $event | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $event

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditReview.php:34, hasta línea 39. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


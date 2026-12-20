# backend/app/Domains/Credit/Services/CreditDisbursement.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Credit/Services/CreditDisbursement.php).

## CreditDisbursement::schedule · línea 12

**Qué hace:** Realiza schedule dentro de Backend / Credit. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function schedule(array $snapshot, string $firstDue): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $snapshot | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $firstDue | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $rows

**Llamadas directas observadas:** CarbonImmutable::createFromFormat, $first->addWeeks

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditDisbursement.php:12, hasta línea 23. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditDisbursement::payload · línea 25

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

**Expresiones de retorno observadas:** [<texto> => $record, <texto> => DB::table(<texto>)->where(<texto>, $loan->id)->orderBy(<texto>)->orderBy(<texto>)->get()->map(function ($row) { foreach ([<texto>, <texto>] as $key)

**Llamadas directas observadas:** DB::table, CreditCalculator::money, CreditCalculator::scaled, $actor->hasRole, $actor->can

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditDisbursement.php:25, hasta línea 46. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditDisbursement::callback@L39 · línea 39

**Qué hace:** Callback anónimo utilizado en DB::table.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($row)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $row | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $row

**Llamadas directas observadas:** CreditCalculator::money, CreditCalculator::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditDisbursement.php:39, hasta línea 45. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


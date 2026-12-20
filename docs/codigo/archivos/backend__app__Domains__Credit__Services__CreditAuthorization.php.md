# backend/app/Domains/Credit/Services/CreditAuthorization.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Credit/Services/CreditAuthorization.php).

## CreditAuthorization::payload · línea 17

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

**Expresiones de retorno observadas:** [ <texto> => $loan->authorization_status, <texto> => $loan->authorization_version, <texto> => $loan->authorization_proposal, <texto> => $loan->approved_at ? ($loan->approved_snapsh

**Llamadas directas observadas:** $this->authorizeRead, LateFeeLedger::policy, DB::table

**Validaciones/errores:** $this->authorizeRead

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditAuthorization.php:17, hasta línea 31. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditAuthorization::callback@L25 · línea 25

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

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditAuthorization.php:25, hasta línea 29. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditAuthorization::authorizeRead · línea 33

**Qué hace:** Comprueba condiciones de autorización y detiene la operación cuando no se cumplen.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function authorizeRead(User $actor): void
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |

**Salida declarada:** void

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** app, $actor->hasRole, $actor->can

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditAuthorization.php:33, hasta línea 37. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditAuthorization::lock · línea 39

**Qué hace:** Realiza lock dentro de Backend / Credit. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function lock(LoanApplication $visible, int $version, bool $requireReview = true): LoanApplication
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $visible | LoanApplication | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $version | int | Requerido | Versión de concurrencia; evita sobrescribir información desactualizada. |
| $requireReview | bool | Opcional · true | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** LoanApplication

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $loan

**Llamadas directas observadas:** Team::whereKey, LoanApplication::lockForUpdate

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Solicita bloqueo de filas; su efecto depende del motor/transacción.

**Evidencia:** backend/app/Domains/Credit/Services/CreditAuthorization.php:39, hasta línea 48. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditAuthorization::validateEligibility · línea 50

**Qué hace:** Realiza validate eligibility dentro de Backend / Credit. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function validateEligibility(LoanApplication $loan, bool $requireReview = true): void
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $loan | LoanApplication | Requerido | Crédito y su contexto financiero. |
| $requireReview | bool | Opcional · true | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** void

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** return sin valor

**Llamadas directas observadas:** Client::withTrashed, Team::with, app, $context[<texto>]->keyBy, $members->get, ValidationException::withMessages, DB::table, collect, $files->count, $reviewedFiles->get

**Validaciones/errores:** Excepción propagada por throw

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditAuthorization.php:50, hasta línea 93. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditAuthorization::callback@L69 · línea 69

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($row)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $row | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $row[<texto>] === $role

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditAuthorization.php:69, hasta línea 69. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditAuthorization::calculate · línea 95

**Qué hace:** Realiza calculate dentro de Backend / Credit. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function calculate(LoanApplication $loan, ProposeCreditData $data): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $loan | LoanApplication | Requerido | Crédito y su contexto financiero. |
| $data | ProposeCreditData | Requerido | DTO o datos de entrada; las reglas autoritativas están en Request/Action. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => $loan->review_version, <texto> => 16, <texto> => 10, <texto> => $original[<texto>], <texto> => $rows, <texto> => array_map(fn ($value) => CreditCalculator::money($value

**Llamadas directas observadas:** ValidationException::withMessages, collect, CreditCalculator::scaled, CreditCalculator::money, app

**Validaciones/errores:** Excepción propagada por throw

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditAuthorization.php:95, hasta línea 126. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditAuthorization::callback@L125 · línea 125

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($value)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $value | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** CreditCalculator::money($value)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditAuthorization.php:125, hasta línea 125. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditAuthorization::calculateAuthorization · línea 128

**Qué hace:** Realiza calculate authorization dentro de Backend / Credit. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function calculateAuthorization(LoanApplication $loan, array $conditions): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $loan | LoanApplication | Requerido | Crédito y su contexto financiero. |
| $conditions | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $terms

**Llamadas directas observadas:** ValidationException::withMessages, \App\Models\Rate::where, $this->calculate, new ProposeCreditData

**Validaciones/errores:** Excepción propagada por throw

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditAuthorization.php:128, hasta línea 152. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditAuthorization::callback@L146 · línea 146

**Qué hace:** Callback anónimo utilizado en $this->calculate.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($row)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $row | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [<texto> => $row[<texto>], <texto> => $row[<texto>]]

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditAuthorization.php:146, hasta línea 146. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditAuthorization::record · línea 154

**Qué hace:** Realiza record dentro de Backend / Credit. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function record(User $actor, LoanApplication $loan, string $action, string $before, string $notes): void
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $loan | LoanApplication | Requerido | Crédito y su contexto financiero. |
| $action | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $before | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $notes | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** void

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** DB::table, Str::uuid

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditAuthorization.php:154, hasta línea 162. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


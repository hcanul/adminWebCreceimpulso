# backend/app/Domains/Credit/Services/CreditEligibility.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Credit/Services/CreditEligibility.php).

## CreditEligibility::context · línea 14

**Qué hace:** Realiza context dentro de Backend / Credit. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function context(User $actor, string $teamId): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $teamId | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $this->forTeam($team, requireReviewedFiles: false)

**Llamadas directas observadas:** app, $this->forTeam

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditEligibility.php:14, hasta línea 20. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditEligibility::forTeam · línea 22

**Qué hace:** Realiza for team dentro de Backend / Credit. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function forTeam(Team $team, ?string $exceptLoanId = null, bool $requireReviewedFiles = true): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $team | Team | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $exceptLoanId | ?string | Opcional · null | Significado contextual; ver explicación del método y tipo de entrada. |
| $requireReviewedFiles | bool | Opcional · true | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => [<texto> => $team->id, <texto> => $team->name, <texto> => $team->branch?->name, <texto> => $team->promoter?->name], <texto> => $reasons, <texto> => $members]

**Llamadas directas observadas:** LoanParticipation::whereIn, $team->memberships->pluck, ClientApplication::where, $team->promoter, LoanApplication::where, $team->memberships->contains, $team->memberships->map

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditEligibility.php:22, hasta línea 56. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditEligibility::callback@L24 · línea 24

**Qué hace:** Callback anónimo utilizado en LoanParticipation::whereIn.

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

**Expresiones de retorno observadas:** $q->whereIn(<texto>, [<texto>, <texto>, <texto>])->when($exceptLoanId, fn ($q) => $q->where(<texto>, <texto>, $exceptLoanId))

**Llamadas directas observadas:** $q->whereIn

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditEligibility.php:24, hasta línea 24. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditEligibility::callback@L24 · línea 24

**Qué hace:** Callback anónimo utilizado en $q->whereIn.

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

**Expresiones de retorno observadas:** $q->where(<texto>, <texto>, $exceptLoanId)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditEligibility.php:24, hasta línea 24. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditEligibility::callback@L30 · línea 30

**Qué hace:** Callback anónimo utilizado en $team->promoter.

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

**Expresiones de retorno observadas:** $q->assignable()

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditEligibility.php:30, hasta línea 30. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditEligibility::callback@L33 · línea 33

**Qué hace:** Callback anónimo utilizado en LoanApplication::where.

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

**Expresiones de retorno observadas:** $q->where(<texto>, <texto>, $exceptLoanId)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditEligibility.php:33, hasta línea 33. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditEligibility::callback@L36 · línea 36

**Qué hace:** Callback anónimo utilizado en $team->memberships->contains.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($member)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $member | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $member->client?->status === <texto>

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditEligibility.php:36, hasta línea 36. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditEligibility::callback@L39 · línea 39

**Qué hace:** Callback anónimo utilizado en $team->memberships->map.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($membership) use ($blocked, $files, $requireReviewedFiles)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $membership | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [<texto> => $membership->client_id, <texto> => $client?->folio, <texto> => $client ? trim($client->first_name.<texto>.$client->last_name) : <texto>, <texto> => $membership->role_in

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditEligibility.php:39, hasta línea 53. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


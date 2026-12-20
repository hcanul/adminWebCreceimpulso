# backend/app/Domains/Credit/Services/CreditCollections.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Credit/Services/CreditCollections.php).

## CreditCollections::authorizeRead · línea 14

**Qué hace:** Comprueba condiciones de autorización y detiene la operación cuando no se cumplen.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public static function authorizeRead(User $actor): void
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |

**Salida declarada:** void

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** app, $actor->can

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditCollections.php:14, hasta línea 17. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditCollections::version · línea 19

**Qué hace:** Construye una huella o versión para comparar identidad de operación y estado de datos.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function version(Collection $rows): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $rows | Collection | Requerido | Colección o lista de registros de trabajo; revisar tipo declarado. |

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** hash(<texto>, $base)

**Llamadas directas observadas:** $rows->map, $rows->isNotEmpty, LoanApplication::find, $rows->first, $ledger->enabled, now, $ledger->state

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditCollections.php:19, hasta línea 29. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditCollections::callback@L21 · línea 21

**Qué hace:** Callback anónimo utilizado en $rows->map.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($r)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $r | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [$r->id, (string) $r->amount_due, (string) $r->amount_paid]

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditCollections.php:21, hasta línea 21. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditCollections::rows · línea 31

**Qué hace:** Prepara una consulta o representación de datos para Backend / Credit. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function rows(string $id, bool $lock = false): Collection
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |
| $lock | bool | Opcional · false | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Collection

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** ($lock ? $query->lockForUpdate() : $query)->get()

**Llamadas directas observadas:** DB::table, $query->lockForUpdate

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Solicita bloqueo de filas; su efecto depende del motor/transacción.

**Evidencia:** backend/app/Domains/Credit/Services/CreditCollections.php:31, hasta línea 36. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditCollections::memberBalances · línea 38

**Qué hace:** Realiza member balances dentro de Backend / Credit. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function memberBalances(Collection $rows, array $members, string $today): Collection
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $rows | Collection | Requerido | Colección o lista de registros de trabajo; revisar tipo declarado. |
| $members | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $today | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** Collection

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** collect($members)->map(function ($m) use ($rows, $today) { $balance = $overdue = $due = 0; $oldest = null; foreach ($rows->where(<texto>, $m[<texto>]) as $r) { $left = CreditCalcul

**Llamadas directas observadas:** collect

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditCollections.php:38, hasta línea 57. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditCollections::callback@L40 · línea 40

**Qué hace:** Callback anónimo utilizado en collect.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($m) use ($rows, $today)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $m | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [<texto> => $m[<texto>], <texto> => $m[<texto>], <texto> => $m[<texto>], <texto> => CreditCalculator::money($balance), <texto> => CreditCalculator::money($due), <texto> => CreditCa

**Llamadas directas observadas:** $rows->where, CreditCalculator::scaled, CreditCalculator::money, CarbonImmutable::parse

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditCollections.php:40, hasta línea 56. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditCollections::payload · línea 59

**Qué hace:** Obtiene cuota sugerida, cuotas exigibles, mora calculada, saldo e historial. La interfaz permite editar cuota y mora y recalcula el total.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function payload(User $actor, LoanApplication $loan, int $page = 1): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $loan | LoanApplication | Requerido | Crédito y su contexto financiero. |
| $page | int | Opcional · 1 | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** DB::transaction(function () use ($loan, $page) { $locked = LoanApplication::whereKey($loan->id)->lockForUpdate()->firstOrFail(); $rows = $this->rows($loan->id); $today = now(<texto

**Llamadas directas observadas:** self::authorizeRead, DB::transaction

**Validaciones/errores:** self::authorizeRead

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Credit/Services/CreditCollections.php:59, hasta línea 99. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditCollections::callback@L64 · línea 64

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($loan, $page)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** [<texto> => $this->version($rows), <texto> => $locked->status, <texto> => $today, <texto> => $fees, <texto> => $members, <texto> => $payments]

**Llamadas directas observadas:** LoanApplication::whereKey, $this->rows, now, app, $this->memberBalances, collect, $members->map, DB::table, $payments->items, $payments->through, $this->version

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditCollections.php:64, hasta línea 98. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditCollections::callback@L71 · línea 71

**Qué hace:** Callback anónimo utilizado en $members->map.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($member) use ($rows, $approvedMembers)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $member | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $member

**Llamadas directas observadas:** $rows->first, CreditCalculator::scaled, $approvedMembers->get, CreditCalculator::money

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditCollections.php:71, hasta línea 81. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditCollections::callback@L72 · línea 72

**Qué hace:** Callback anónimo utilizado en $rows->first.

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

**Expresiones de retorno observadas:** $row->client_id === $member[<texto>] && CreditCalculator::scaled((string) $row->amount_due) > CreditCalculator::scaled((string) $row->amount_paid)

**Llamadas directas observadas:** CreditCalculator::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditCollections.php:72, hasta línea 73. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditCollections::callback@L85 · línea 85

**Qué hace:** Callback anónimo utilizado en $payments->through.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($p) use ($allocations, $reversals)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $p | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $p

**Llamadas directas observadas:** CreditCalculator::money, CreditCalculator::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditCollections.php:85, hasta línea 95. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditCollections::callback@L88 · línea 88

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($a)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $a | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $a

**Llamadas directas observadas:** CreditCalculator::money, CreditCalculator::scaled

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditCollections.php:88, hasta línea 92. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


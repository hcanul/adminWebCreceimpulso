# backend/app/Domains/Intake/Services/IntakeAccess.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Intake/Services/IntakeAccess.php).

## IntakeAccess::allowed · línea 12

**Qué hace:** Realiza allowed dentro de Backend / Intake. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function allowed(User $user): bool
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $user | User | Requerido | Cuenta o perfil utilizado como contexto de autorización. |

**Salida declarada:** bool

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $user->is_active && ! $user->deleted_at && ($user->hasRole(<texto>) || $user->can(<texto>))

**Llamadas directas observadas:** $user->hasRole, $user->can

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Intake/Services/IntakeAccess.php:12, hasta línea 15. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeAccess::global · línea 17

**Qué hace:** Realiza global dentro de Backend / Intake. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function global(User $user): bool
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $user | User | Requerido | Cuenta o perfil utilizado como contexto de autorización. |

**Salida declarada:** bool

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $user->hasAnyRole([<texto>, <texto>])

**Llamadas directas observadas:** $user->hasAnyRole

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Intake/Services/IntakeAccess.php:17, hasta línea 20. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeAccess::field · línea 22

**Qué hace:** Realiza field dentro de Backend / Intake. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function field(User $user): bool
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $user | User | Requerido | Cuenta o perfil utilizado como contexto de autorización. |

**Salida declarada:** bool

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** ! $user->hasAnyRole([<texto>, <texto>, <texto>])

**Llamadas directas observadas:** $user->hasAnyRole

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Intake/Services/IntakeAccess.php:22, hasta línea 25. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeAccess::teams · línea 27

**Qué hace:** Construye consulta de grupos visibles por sucursal y, en campo, asignación o creador.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```php
public function teams(User $user): Builder
```

**Entradas:** user: usuario activo y con acceso a expedientes.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $user | User | Requerido | Cuenta o perfil utilizado como contexto de autorización. |

**Salida declarada:** Builder

**Resultado:** Builder de Team. Super Admin y Gerente General tienen regla global; Promotor requiere asignación habilitada.

**Expresiones de retorno observadas:** $query

**Llamadas directas observadas:** $this->allowed, Team::query, $this->global, $query->where, $this->field, $user->hasRole

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Intake/Services/IntakeAccess.php:27, hasta línea 43. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeAccess::callback@L36 · línea 36

**Qué hace:** Callback anónimo utilizado en $query->where.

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

**Evidencia:** backend/app/Domains/Intake/Services/IntakeAccess.php:36, hasta línea 36. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeAccess::team · línea 45

**Qué hace:** Realiza team dentro de Backend / Intake. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function team(User $user, string $id): Team
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $user | User | Requerido | Cuenta o perfil utilizado como contexto de autorización. |
| $id | string | Requerido | Identificador del recurso; su significado concreto depende del método. |

**Salida declarada:** Team

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $this->teams($user)->whereKey($id)->firstOrFail()

**Llamadas directas observadas:** $this->teams

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Intake/Services/IntakeAccess.php:45, hasta línea 48. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeAccess::client · línea 50

**Qué hace:** Realiza client dentro de Backend / Intake. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function client(User $user, Client $client): bool
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $user | User | Requerido | Cuenta o perfil utilizado como contexto de autorización. |
| $client | Client | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** bool

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** false; true; $this->teams($user)->whereHas(<texto>, fn ($q) => $q->where(<texto>, $client->id))->exists()

**Llamadas directas observadas:** $client->trashed, $this->global, $this->field, $this->teams

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Intake/Services/IntakeAccess.php:50, hasta línea 66. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## IntakeAccess::callback@L65 · línea 65

**Qué hace:** Callback anónimo utilizado en $this->teams.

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

**Expresiones de retorno observadas:** $q->where(<texto>, $client->id)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Intake/Services/IntakeAccess.php:65, hasta línea 65. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


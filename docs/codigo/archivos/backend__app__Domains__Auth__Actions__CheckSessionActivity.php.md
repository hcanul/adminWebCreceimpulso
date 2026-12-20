# backend/app/Domains/Auth/Actions/CheckSessionActivity.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Auth/Actions/CheckSessionActivity.php).

## CheckSessionActivity::execute · línea 13

**Qué hace:** Verifica inactividad del token bajo bloqueo y elimina tokens que cumplen 30 minutos sin actividad.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```php
public function execute(PersonalAccessToken $token, ?int $idleSeconds = null): bool
```

**Entradas:** token: PersonalAccessToken; idleSeconds: antigüedad de actividad reportada opcional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $token | PersonalAccessToken | Requerido | Credencial de sesión; no registrar su contenido. |
| $idleSeconds | ?int | Opcional · null | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** bool

**Resultado:** bool: verdadero si continúa vigente; falso si falta o expiró. Puede actualizar last_activity_at o eliminar el token.

**Expresiones de retorno observadas:** DB::transaction(function () use ($token, $idleSeconds) { $row = DB::table(<texto>)->where(<texto>, $token->getKey())->lockForUpdate()->first(); if (! $row) { return false; } $last 

**Llamadas directas observadas:** DB::transaction

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Auth/Actions/CheckSessionActivity.php:13, hasta línea 35. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CheckSessionActivity::callback@L15 · línea 15

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($token, $idleSeconds)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** false; true

**Llamadas directas observadas:** DB::table, $token->getKey, CarbonImmutable::parse, $last->lessThanOrEqualTo, now, CarbonImmutable::now, $activity->greaterThan

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Auth/Actions/CheckSessionActivity.php:15, hasta línea 34. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


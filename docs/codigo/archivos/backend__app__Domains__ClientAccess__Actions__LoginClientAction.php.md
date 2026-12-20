# backend/app/Domains/ClientAccess/Actions/LoginClientAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/ClientAccess/Actions/LoginClientAction.php).

## LoginClientAction::execute · línea 11

**Qué hace:** Realiza execute dentro de Backend / ClientAccess. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function execute(string $identifier, string $password): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $identifier | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $password | string | Requerido | Credencial sensible; nunca registrar su valor. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => $account->must_change_password, <texto> => $token, <texto> => $expires->toIso8601String()]

**Llamadas directas observadas:** ClientAccount::whereHas, Hash::check, now, ValidationException::withMessages, $account->createToken, $expires->toIso8601String

**Validaciones/errores:** Excepción propagada por throw

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/ClientAccess/Actions/LoginClientAction.php:11, hasta línea 23. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LoginClientAction::callback@L13 · línea 13

**Qué hace:** Callback anónimo utilizado en ClientAccount::whereHas.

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

**Expresiones de retorno observadas:** $q->where(<texto>, mb_strtoupper(trim($identifier)))

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/ClientAccess/Actions/LoginClientAction.php:13, hasta línea 13. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


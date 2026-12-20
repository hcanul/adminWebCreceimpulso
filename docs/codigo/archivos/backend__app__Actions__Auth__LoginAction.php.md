# backend/app/Actions/Auth/LoginAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Actions/Auth/LoginAction.php).

## LoginAction::execute · línea 12

**Qué hace:** Autentica al personal, comprueba que la cuenta esté activa y crea un token Sanctum de ocho horas. Si exige cambio de clave, limita las capacidades del token.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```php
public function execute(LoginDTO $dto, ?string $app = null): array
```

**Entradas:** dto: LoginDTO con email, password y deviceName; app: aplicación opcional para registrar visita del tour.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $dto | LoginDTO | Requerido | Objeto de transferencia tipado de entrada. |
| $app | ?string | Opcional · null | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** Array con user, token y roles. El perfil incorpora permisos efectivos. Lanza ValidationException ante cuenta o contraseña no admitida; no registrar el token.

**Expresiones de retorno observadas:** [ <texto> => (clone $user)->setAttribute(<texto>, $user->getAllPermissions()->pluck(<texto>)), // Clonamos para evitar mutar el original accidentalmente <texto> => $token->plainTex

**Llamadas directas observadas:** User::where, Hash::check, ValidationException::withMessages, $user->createToken, now, app, $user->getAllPermissions, $user->getRoleNames

**Validaciones/errores:** Excepción propagada por throw

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Actions/Auth/LoginAction.php:12, hasta línea 40. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


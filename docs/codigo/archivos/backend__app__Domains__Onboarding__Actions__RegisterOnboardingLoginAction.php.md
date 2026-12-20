# backend/app/Domains/Onboarding/Actions/RegisterOnboardingLoginAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Onboarding/Actions/RegisterOnboardingLoginAction.php).

## RegisterOnboardingLoginAction::execute · línea 13

**Qué hace:** Driver.js ofrece guía y botón de ayuda. Admin registra hasta los dos primeros logins del tour cuando está habilitado. El aviso de actualización compara el módulo publicado sin recargar automáticamente.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function execute(User $user, int $tokenId): void
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $user | User | Requerido | Cuenta o perfil utilizado como contexto de autorización. |
| $tokenId | int | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** void

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** DB::transaction

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/Onboarding/Actions/RegisterOnboardingLoginAction.php:13, hasta línea 25. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## RegisterOnboardingLoginAction::callback@L15 · línea 15

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($user, $tokenId)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** return sin valor

**Llamadas directas observadas:** User::whereKey, DB::table, Str::uuid

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Onboarding/Actions/RegisterOnboardingLoginAction.php:15, hasta línea 24. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


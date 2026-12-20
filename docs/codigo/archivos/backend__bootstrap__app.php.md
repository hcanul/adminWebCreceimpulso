# backend/bootstrap/app.php

Referencia estática; código fuente: [archivo](../../../backend/bootstrap/app.php).

## callback@L14 · línea 14

**Qué hace:** Callback anónimo utilizado en Application::configure.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function (Middleware $middleware): void
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $middleware | Middleware | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** void

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/bootstrap/app.php:14, hasta línea 16. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## callback@L17 · línea 17

**Qué hace:** Callback anónimo utilizado en Application::configure.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function (Exceptions $exceptions): void
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $exceptions | Exceptions | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** void

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/bootstrap/app.php:17, hasta línea 19. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


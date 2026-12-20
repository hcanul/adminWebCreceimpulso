# backend/app/Domains/ClientAccess/Actions/ActivateClientAccountAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/ClientAccess/Actions/ActivateClientAccountAction.php).

## ActivateClientAccountAction::execute · línea 15

**Qué hace:** Realiza execute dentro de Backend / ClientAccess. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function execute(string $code, string $password): void
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $code | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $password | string | Requerido | Credencial sensible; nunca registrar su valor. |

**Salida declarada:** void

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** DB::transaction

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Domains/ClientAccess/Actions/ActivateClientAccountAction.php:15, hasta línea 52. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ActivateClientAccountAction::callback@L17 · línea 17

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($code, $password)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** DB::table, $this->invalid, Client::whereKey, now, ClientAccount::where, Hash::check, ValidationException::withMessages, $account->update, $account->tokens, app, ClientAccount::create

**Validaciones/errores:** $this->invalid, Excepción propagada por throw

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Domains/ClientAccess/Actions/ActivateClientAccountAction.php:17, hasta línea 51. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ActivateClientAccountAction::invalid · línea 54

**Qué hace:** Realiza invalid dentro de Backend / ClientAccess. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
private function invalid(): never
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** never

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** ValidationException::withMessages

**Validaciones/errores:** Excepción propagada por throw

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/ClientAccess/Actions/ActivateClientAccountAction.php:54, hasta línea 57. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


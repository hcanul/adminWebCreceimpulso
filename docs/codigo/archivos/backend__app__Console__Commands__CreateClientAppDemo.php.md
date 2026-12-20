# backend/app/Console/Commands/CreateClientAppDemo.php

Referencia estática; código fuente: [archivo](../../../backend/app/Console/Commands/CreateClientAppDemo.php).

## CreateClientAppDemo::handle · línea 17

**Qué hace:** Realiza handle dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function handle(): int
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** int

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** self::FAILURE; self::SUCCESS

**Llamadas directas observadas:** app, $this->error, DB::transaction, $this->info, $this->line

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Abre o utiliza una transacción de base de datos.

**Evidencia:** backend/app/Console/Commands/CreateClientAppDemo.php:17, hasta línea 43. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreateClientAppDemo::callback@L31 · línea 31

**Qué hace:** Callback anónimo utilizado en DB::transaction.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function () use ($password)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** $client

**Llamadas directas observadas:** Branch::create, Client::create, ClientAccount::create

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Console/Commands/CreateClientAppDemo.php:31, hasta línea 37. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


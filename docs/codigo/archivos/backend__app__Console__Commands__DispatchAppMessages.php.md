# backend/app/Console/Commands/DispatchAppMessages.php

Referencia estática; código fuente: [archivo](../../../backend/app/Console/Commands/DispatchAppMessages.php).

## DispatchAppMessages::handle · línea 20

**Qué hace:** Realiza handle dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function handle(PushSender $sender, MessageAccess $access, MessageWriter $writer): int
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $sender | PushSender | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $access | MessageAccess | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $writer | MessageWriter | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** int

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** self::SUCCESS

**Llamadas directas observadas:** $this->info, DB::table

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Console/Commands/DispatchAppMessages.php:20, hasta línea 69. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## DispatchAppMessages::callback@L28 · línea 28

**Qué hace:** Callback anónimo utilizado en DB::table.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($messages) use ($sender, $access, $writer, &$count)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $messages | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** $access->active, $writer->stillRelevant, DB::table, $sender->ready, Str::uuid, Crypt::decryptString, now, CarbonImmutable::parse, $sender->sendMessage

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Console/Commands/DispatchAppMessages.php:28, hasta línea 65. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


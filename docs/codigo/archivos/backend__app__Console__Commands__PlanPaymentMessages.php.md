# backend/app/Console/Commands/PlanPaymentMessages.php

Referencia estática; código fuente: [archivo](../../../backend/app/Console/Commands/PlanPaymentMessages.php).

## PlanPaymentMessages::handle · línea 16

**Qué hace:** Realiza handle dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function handle(MessageWriter $writer): int
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $writer | MessageWriter | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** int

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** self::SUCCESS

**Llamadas directas observadas:** now, $today->copy, DB::table, $this->info

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Console/Commands/PlanPaymentMessages.php:16, hasta línea 38. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## PlanPaymentMessages::callback@L22 · línea 22

**Qué hace:** Callback anónimo utilizado en DB::table.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function ($rows) use ($writer, $offset, $today, &$count)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $rows | No declarado explícitamente | Requerido | Colección o lista de registros de trabajo; revisar tipo declarado. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** CreditCalculator::scaled, $writer->create, $today->copy

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Console/Commands/PlanPaymentMessages.php:22, hasta línea 34. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


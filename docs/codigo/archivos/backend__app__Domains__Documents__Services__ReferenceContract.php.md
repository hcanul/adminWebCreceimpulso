# backend/app/Domains/Documents/Services/ReferenceContract.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Documents/Services/ReferenceContract.php).

## ReferenceContract::payload · línea 12

**Qué hace:** Prepara una consulta o representación de datos para Backend / Documents. Las llamadas y la salida observadas delimitan su contenido.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function payload(array $snapshot): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $snapshot | array | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $reference + [<texto> => $replace[<texto>]]

**Llamadas directas observadas:** CreditCalculator::scaled, new NumberFormatter, $formatter->format, CarbonImmutable::parse, $date->translatedFormat

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Documents/Services/ReferenceContract.php:12, hasta línea 39. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ReferenceContract::callback@L36 · línea 36

**Qué hace:** Callback anónimo utilizado en el bloque contenedor.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
fn ($text)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $text | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** strtr($text, $replace)

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Documents/Services/ReferenceContract.php:36, hasta línea 36. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


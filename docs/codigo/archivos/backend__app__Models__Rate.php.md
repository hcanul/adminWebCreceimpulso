# backend/app/Models/Rate.php

Referencia estática; código fuente: [archivo](../../../backend/app/Models/Rate.php).

## Rate::getTermsHashAttribute · línea 15

**Qué hace:** Realiza get terms hash attribute dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function getTermsHashAttribute(): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** hash(<texto>, json_encode($this->only([<texto>, <texto>, <texto>, <texto>, <texto>, <texto>, <texto>]), JSON_THROW_ON_ERROR))

**Llamadas directas observadas:** $this->only

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Models/Rate.php:15, hasta línea 18. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## Rate::casts · línea 22

**Qué hace:** Define metadatos de conversión o exposición del modelo; no ejecuta por sí solo una operación de negocio.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
protected function casts(): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => <texto>, <texto> => <texto>, <texto> => <texto>, <texto> => <texto>, <texto> => <texto>]

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Models/Rate.php:22, hasta línea 25. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


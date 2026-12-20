# backend/app/Http/Requests/Credit/ProposeCreditRequest.php

Referencia estática; código fuente: [archivo](../../../backend/app/Http/Requests/Credit/ProposeCreditRequest.php).

## ProposeCreditRequest::authorize · línea 9

**Qué hace:** Comprueba condiciones de autorización y detiene la operación cuando no se cumplen.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function authorize(): bool
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** bool

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** true

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Requests/Credit/ProposeCreditRequest.php:9, hasta línea 12. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ProposeCreditRequest::rules · línea 14

**Qué hace:** Devuelve las reglas o el esquema que validan los datos del módulo.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function rules(): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [ <texto> => <texto>, <texto> => <texto>, <texto> => <texto>, <texto> => <texto>, <texto> => <texto>, <texto> => <texto>, <texto> => <texto>, <texto> => [<texto>, <texto>, <texto>]

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Requests/Credit/ProposeCreditRequest.php:14, hasta línea 26. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


# backend/app/Http/Requests/Credit/ReviewCreditRequest.php

Referencia estática; código fuente: [archivo](../../../backend/app/Http/Requests/Credit/ReviewCreditRequest.php).

## ReviewCreditRequest::authorize · línea 11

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

**Evidencia:** backend/app/Http/Requests/Credit/ReviewCreditRequest.php:11, hasta línea 14. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## ReviewCreditRequest::rules · línea 16

**Qué hace:** Devuelve las reglas o el esquema que validan los datos del módulo.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function rules(): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [ <texto> => [<texto>, <texto>, <texto>], <texto> => [<texto>, Rule::in([<texto>, <texto>, <texto>, <texto>])], <texto> => [<texto>, <texto>, <texto>, <texto>], <texto> => [<texto>

**Llamadas directas observadas:** Rule::in

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Http/Requests/Credit/ReviewCreditRequest.php:16, hasta línea 29. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


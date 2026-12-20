# backend/app/Models/LoanApplication.php

Referencia estática; código fuente: [archivo](../../../backend/app/Models/LoanApplication.php).

## LoanApplication::folioKind · línea 14

**Qué hace:** Realiza folio kind dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
protected function folioKind(): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** <texto>

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Models/LoanApplication.php:14, hasta línea 17. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LoanApplication::casts · línea 23

**Qué hace:** Define metadatos de conversión o exposición del modelo; no ejecuta por sí solo una operación de negocio.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
protected function casts(): array
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** array

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** [<texto> => <texto>, <texto> => <texto>, <texto> => <texto>, <texto> => <texto>, <texto> => <texto>, <texto> => <texto>, <texto> => <texto>, <texto> => <texto>, <texto> => <texto>,

**Llamadas directas observadas:** No identificadas

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Models/LoanApplication.php:23, hasta línea 26. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LoanApplication::booted · línea 28

**Qué hace:** Registra protección Eloquent contra cambios a solicitud original o condiciones previamente autorizadas.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```php
protected static function booted(): void
```

**Entradas:** Sin parámetros. Usa hooks de actualización del modelo.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** void

**Resultado:** Sin retorno de negocio. Puede generar LogicException al intentar modificar campos congelados.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** static::updating

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Models/LoanApplication.php:28, hasta línea 38. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LoanApplication::callback@L30 · línea 30

**Qué hace:** Callback anónimo utilizado en static::updating.

**Base de la explicación:** Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.

```php
function (self $loan)
```

**Entradas:** Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $loan | self | Requerido | Crédito y su contexto financiero. |

**Salida declarada:** No declarado explícitamente

**Resultado:** Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** $loan->getRawOriginal, $loan->isDirty, new \LogicException

**Validaciones/errores:** new \LogicException

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Models/LoanApplication.php:30, hasta línea 37. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LoanApplication::team · línea 40

**Qué hace:** Realiza team dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function team()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $this->belongsTo(Team::class)

**Llamadas directas observadas:** $this->belongsTo

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Models/LoanApplication.php:40, hasta línea 43. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LoanApplication::branch · línea 45

**Qué hace:** Realiza branch dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function branch()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $this->belongsTo(Branch::class)

**Llamadas directas observadas:** $this->belongsTo

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Models/LoanApplication.php:45, hasta línea 48. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## LoanApplication::participations · línea 50

**Qué hace:** Realiza participations dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function participations()
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.

**Salida declarada:** No declarado explícitamente

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $this->hasMany(LoanParticipation::class)

**Llamadas directas observadas:** $this->hasMany

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Models/LoanApplication.php:50, hasta línea 53. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


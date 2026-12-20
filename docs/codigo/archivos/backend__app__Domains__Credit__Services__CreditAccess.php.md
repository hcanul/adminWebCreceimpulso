# backend/app/Domains/Credit/Services/CreditAccess.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Credit/Services/CreditAccess.php).

## CreditAccess::authorize · línea 12

**Qué hace:** Comprueba condiciones de autorización y detiene la operación cuando no se cumplen.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function authorize(User $actor, string $permission = <texto>): void
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $permission | string | Opcional · <texto> | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** void

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** $actor->hasRole, $actor->can

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditAccess.php:12, hasta línea 15. Resolución dinámica e inferencia de tipos completa pendientes de revisión.

## CreditAccess::query · línea 17

**Qué hace:** Construye la consulta de créditos visibles para la cuenta, aplicando capacidad y alcance.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```php
public function query(User $actor): Builder
```

**Entradas:** actor: usuario activo del personal.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |

**Salida declarada:** Builder

**Resultado:** Eloquent Builder limitado por sucursal o grupos visibles; no ejecuta por sí solo un listado completo.

**Expresiones de retorno observadas:** LoanApplication::where(<texto>, $actor->branch_id ?? <texto>); LoanApplication::whereIn(<texto>, app(IntakeAccess::class)->teams($actor)->select(<texto>))

**Llamadas directas observadas:** $this->authorize, app, $actor->can, LoanApplication::where, LoanApplication::whereIn

**Validaciones/errores:** $this->authorize

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Credit/Services/CreditAccess.php:17, hasta línea 26. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


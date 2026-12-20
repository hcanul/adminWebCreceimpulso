# backend/app/Domains/Documents/Actions/IssueAuthorizationFormAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Documents/Actions/IssueAuthorizationFormAction.php).

## IssueAuthorizationFormAction::execute · línea 14

**Qué hace:** Para grupo nuevo muestra ciclo anterior cero y nuevo uno. Para renovación recupera tasa y préstamos anteriores; deja nuevas condiciones en blanco.

**Base de la explicación:** Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.

```php
public function execute(User $actor, string $type, $source): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $type | string | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |
| $source | No declarado explícitamente | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $last->id; $id

**Llamadas directas observadas:** Team::whereKey, app, DB::table, Str::uuid, now, view

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Documents/Actions/IssueAuthorizationFormAction.php:14, hasta línea 39. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


# backend/app/Domains/Documents/Actions/IssuePaymentControlAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Documents/Actions/IssuePaymentControlAction.php).

## IssuePaymentControlAction::execute · línea 14

**Qué hace:** Realiza execute dentro de Backend / Documents. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function execute(User $actor, LoanApplication $loan): string
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $loan | LoanApplication | Requerido | Crédito y su contexto financiero. |

**Salida declarada:** string

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** $last->id; $id

**Llamadas directas observadas:** app, DB::table, Str::uuid, now, view

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Domains/Documents/Actions/IssuePaymentControlAction.php:14, hasta línea 35. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


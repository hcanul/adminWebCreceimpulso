# backend/app/Actions/Auth/LogoutAction.php

Referencia estática; código fuente: [archivo](../../../backend/app/Actions/Auth/LogoutAction.php).

## LogoutAction::execute · línea 9

**Qué hace:** Realiza execute dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function execute(User $user): void
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $user | User | Requerido | Cuenta o perfil utilizado como contexto de autorización. |

**Salida declarada:** void

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** \Illuminate\Support\Facades\DB::table, $user->currentAccessToken

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Actions/Auth/LogoutAction.php:9, hasta línea 13. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


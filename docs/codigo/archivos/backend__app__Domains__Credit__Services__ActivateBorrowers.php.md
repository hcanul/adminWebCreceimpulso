# backend/app/Domains/Credit/Services/ActivateBorrowers.php

Referencia estática; código fuente: [archivo](../../../backend/app/Domains/Credit/Services/ActivateBorrowers.php).

## ActivateBorrowers::execute · línea 14

**Qué hace:** Realiza execute dentro de Backend / Credit. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function execute(User $actor, LoanApplication $loan): void
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $actor | User | Requerido | Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario. |
| $loan | LoanApplication | Requerido | Crédito y su contexto financiero. |

**Salida declarada:** void

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.

**Llamadas directas observadas:** Client::whereIn, $client->forceFill, DB::table, Str::uuid

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.

**Evidencia:** backend/app/Domains/Credit/Services/ActivateBorrowers.php:14, hasta línea 29. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


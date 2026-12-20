# backend/app/Console/Commands/CheckPushConfiguration.php

Referencia estática; código fuente: [archivo](../../../backend/app/Console/Commands/CheckPushConfiguration.php).

## CheckPushConfiguration::handle · línea 14

**Qué hace:** Realiza handle dentro de Backend / app. La interpretación específica se apoya en la firma, llamadas y retornos documentados.

**Base de la explicación:** Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.

```php
public function handle(PushSender $sender): int
```

**Entradas:** Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| $sender | PushSender | Requerido | Significado contextual; ver explicación del método y tipo de entrada. |

**Salida declarada:** int

**Resultado:** El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.

**Expresiones de retorno observadas:** self::FAILURE; self::SUCCESS

**Llamadas directas observadas:** $this->table, $sender->ready, $this->option, $sender->verifyAndroid, $this->error, $this->info

**Validaciones/errores:** No identificados directamente; revisar funciones llamadas.

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** backend/app/Console/Commands/CheckPushConfiguration.php:14, hasta línea 38. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


# frontend/apps/client-app/src/services/server-address.ts

Referencia estática; código fuente: [archivo](../../../frontend/apps/client-app/src/services/server-address.ts).

## normalizeServerAddress · línea 2

**Qué hace:** Normaliza una IP/dominio como base API y rechaza esquemas/datos no admitidos.

**Base de la explicación:** Revisión manual del contrato y cuerpo de la función.

```ts
function normalizeServerAddress(input: string): string
```

**Entradas:** input: dirección introducida; sin credenciales, query o fragmento.

| Parámetro | Tipo declarado | Opcional/default | Significado |
|---|---|---|---|
| input | string | Requerido | Entrada de la función; revisar validaciones y tipo declarado. |

**Salida declarada:** string

**Resultado:** URL normalizada terminada en /api. HTTP solo en red local; dominios públicos requieren HTTPS; rechaza localhost.

**Expresiones de retorno observadas:** url.toString().replace(/\/$/, <texto>)

**Llamadas directas observadas:** input.trim, /\s/.test, new Error, value.includes, /^(10\.|192\.168\.|172\.(1[6-9]|2\d|3[01])\.)/.test, /^[\w-]+\.local(?::\d+)?(?:\/|$)/i.test, new URL, [<texto>, <texto>].includes, url.hostname.toLowerCase, [<texto>, <texto>, <texto>, <texto>].includes, host.startsWith, host.endsWith, url.pathname.replace, path.endsWith, url.toString().replace, url.toString

**Validaciones/errores:** new Error

**Efectos y dependencias:** No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.

**Evidencia:** frontend/apps/client-app/src/services/server-address.ts:2, hasta línea 22. Resolución dinámica e inferencia de tipos completa pendientes de revisión.


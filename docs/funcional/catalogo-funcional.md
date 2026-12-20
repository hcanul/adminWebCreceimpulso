# Catálogo funcional de CreceImpulso

Fecha: 2 de diciembre de 2026. Código de referencia: b56ea5bdf605cf895e4b57cd5588904c6155aebf.

Esta guía explica qué hace cada capacidad, qué necesita y qué entrega. Describe funciones de negocio y servicios que las soportan; no enumera cada función auxiliar interna. Las rutas y referencias se verificaron por lectura de código. **No se ejecutaron pruebas de negocio, bases, servicios ni despliegues al elaborar esta edición.** Implementado no equivale a probado ni a publicado.

## Ruta principal

1. Crear grupo y asignar promotor; incorporar/verificar clientas por CURP y comité.
2. Guardar/actualizar expedientes, sin monto de préstamo en el alta personal.
3. Capturar los montos solicitados por integrante.
4. Autorizar montos otorgados, tasa, modalidad y fecha del primer pago.
5. Generar documentos, recabar firmas y registrar entrega real.
6. Cobrar cuotas/mora, emitir recibos, consultar saldos y cerrar caja.
7. Dar seguimiento, aplicar garantía desde semana 16 y preparar siguiente ciclo cuando termine.

Las verificaciones físicas de identidad y firmas se hacen en operación; el software registra decisiones y comprobaciones disponibles, no certifica por sí mismo la autenticidad de un documento físico.

## Conceptos y límites transversales

- Cliente: persona/expediente. Cuenta de cliente: credencial para la app. Usuario: cuenta de colaborador. Promotor: registro asignable ligado a usuario con ese rol.
- Grupo: unidad solidaria. Sus integrantes y cargos de un crédito quedan conservados en participaciones históricas.
- UUID: identidad inmutable. Folio: número legible de operación por sucursal. Dos grupos pueden llamarse igual.
- branch_id: sucursal. El backend limita por rol, sucursal y asignación; los menús no son una barrera de seguridad.
- Versiones: impiden guardar contra información desactualizada. Conflicto 409 exige recargar y revisar.
- UUID de operación: reintento de la misma escritura. Debe conservarse si la respuesta se perdió; un UUID distinto puede crear una operación nueva.
- Importes monetarios: decimales de MXN, hasta dos decimales en captura. API usa cadenas como 800.00; cálculos financieros centrales usan enteros en centavos.
- Documento emitido: snapshot histórico. Reimpresión no modifica registro ni constituye un cobro.
- Migración, reinstalación, publicación y envío push reales son operaciones separadas; aquí solo se documentan.

## Roles: capacidad y alcance

| Perfil | Uso principal | Límite relevante |
|---|---|---|
| Super Admin | Configuración, usuarios/roles y operación | Acceso amplio; sigue las validaciones financieras |
| Gerente General | Supervisión multisucursal y cartera | No administra roles/usuarios técnicos por ese rol |
| Gerente | Captura/seguimiento de sucursal según permisos | No se convierte en coordinador comercial por capturar |
| Gestión | Revisión en flujos que la utilizan | Revisión no equivale a desembolso |
| Coordinación Comercial | Autorizar y gestionar garantía según capacidades | Debe validar estado, versión y alcance |
| Caja | Entregar, cobrar, imprimir y cerrar caja según permisos | Caja central sin cash.audit muestra sus movimientos propios |
| Promotor/Coordinador | Grupos/clientes autorizados y trabajo de campo | No se le atribuyen cobros offline |
| Cliente | Consultar crédito activo, calendario, recibos y mensajes | No realiza asientos financieros ni ve expedientes ajenos |

Los permisos se pueden personalizar, pero algunas reglas comprueban también nombres de rol. Esta tabla describe capacidades generales; la API es la autoridad para cada acción.

## Ejemplo financiero ficticio

Capital aprobado $10,000; factor semanal $80 por $1,000; plazo 16 semanas: cuota $800, total $12,800, interés $2,800. Retención de garantía $1,000 y neto a entregar $9,000. La garantía no se resta de las cuotas automáticamente al entregar. No hay reducción del interés pactado por adelantos. El cálculo ilustrado no interpreta cláusulas legales ni añade deducciones al contrato.

## Cómo leer cada ficha

Entrada: información capturada o contexto requerido. Proceso: comportamiento observado. Resultado: cambio o consulta devuelta. Validaciones: rechazos y límites. Estado: código observado; las comprobaciones de ejecución pendientes se indican expresamente.

## Acceso y seguridad

### F01 · Iniciar sesión del personal

**Qué hace / cómo funciona:** Verifica la contraseña y la actividad de la cuenta. Emite un token; si la clave venció, exige renovarla antes de operar.

**Quién lo utiliza:** Toda cuenta de personal activa.

**Información que necesita:** Correo, contraseña y nombre del dispositivo. Admin Web identifica además su aplicación.

**Resultado que entrega:** Sesión, perfil, roles y permisos efectivos.

**Validaciones y límites:** Token de ocho horas; no equivale a ocho horas de inactividad permitida. Una cuenta inactiva no puede operar.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Actions/Auth/LoginAction.php:12](../../backend/app/Actions/Auth/LoginAction.php#L12).

### F02 · Renovar contraseña del personal

**Qué hace / cómo funciona:** Comprueba la clave actual, impide reutilizar la actual y la inmediatamente anterior, registra el cambio y revoca otras sesiones.

**Quién lo utiliza:** Personal, incluido Super Admin.

**Información que necesita:** Contraseña actual, nueva contraseña y confirmación.

**Resultado que entrega:** Nueva contraseña vigente y sesión renovada.

**Validaciones y límites:** Vence cada 15 días. El formulario de cambio exige al menos 12 caracteres con letras y números; el alta administrativa tiene validaciones propias.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Actions/Auth/ChangeStaffPasswordAction.php:13](../../backend/app/Actions/Auth/ChangeStaffPasswordAction.php#L13).

### F03 · Controlar inactividad y cerrar sesión

**Qué hace / cómo funciona:** El servidor verifica 30 minutos de inactividad. Las apps controlan actividad local y permiten salir; no se confía solo en el reloj del teléfono.

**Quién lo utiliza:** Personal y clientes autenticados.

**Información que necesita:** Token y actividad reportada por la aplicación; al salir, sesión actual.

**Resultado que entrega:** Acceso conservado mientras corresponda o respuesta de sesión vencida; al salir se revoca el token.

**Validaciones y límites:** Cerrar sesión no equivale a eliminar datos offline ya guardados. Sin conexión no se comprueban revocaciones nuevas del servidor.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Auth/Actions/CheckSessionActivity.php:13](../../backend/app/Domains/Auth/Actions/CheckSessionActivity.php#L13).

## Administración

### F04 · Crear y editar usuarios

**Qué hace / cómo funciona:** Valida roles existentes, alcance y datos; guarda usuario y cambios auditables.

**Quién lo utiliza:** Super Admin.

**Información que necesita:** Nombre, correo único, roles, estado activo, sucursal cuando corresponda; contraseña confirmada para alta y opcional en edición.

**Resultado que entrega:** Cuenta de colaborador y roles asignados.

**Validaciones y límites:** Alta: contraseña de al menos 12 caracteres, mayúsculas/minúsculas y números. Tener rol Promotor no sustituye su registro como promotor asignable.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Administration/Actions/SaveUserAction.php:17](../../backend/app/Domains/Administration/Actions/SaveUserAction.php#L17).

### F05 · Administrar roles y permisos

**Qué hace / cómo funciona:** Verifica dependencias entre permisos y conserva auditoría de la asignación.

**Quién lo utiliza:** Super Admin.

**Información que necesita:** Nombre para nuevo rol o identificador de rol existente; lista de permisos permitidos.

**Resultado que entrega:** Rol y capacidades disponibles para usuarios con ese rol.

**Validaciones y límites:** Super Admin está protegido. Varias reglas también comprueban el nombre del rol; añadir un permiso no siempre concede alcance global. Gerente General no administra roles por ser gerente.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Administration/Actions/SaveRoleAction.php:14](../../backend/app/Domains/Administration/Actions/SaveRoleAction.php#L14).

### F06 · Crear, editar y consultar sucursales

**Qué hace / cómo funciona:** Asigna código permanente al alta, verifica versión en edición y comprueba bloqueos antes de desactivar.

**Quién lo utiliza:** Super Admin y Gerente General.

**Información que necesita:** Nombre, localidad, teléfono, correo, domicilio operativo y estado; UUID al crear y versión al editar.

**Resultado que entrega:** Sucursal identificada por UUID y código de folios.

**Validaciones y límites:** No eliminar historia. Desactivar exige resolver operaciones abiertas y usuarios activos según las reglas del servicio.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Branches/Actions/SaveBranchAction.php:13](../../backend/app/Domains/Branches/Actions/SaveBranchAction.php#L13).

### F07 · Configurar datos documentales, teléfonos y cuentas

**Qué hace / cómo funciona:** Guarda configuración versionada y auditada. Resuelve herencia general o datos propios para generar nuevos documentos.

**Quién lo utiliza:** Super Admin; acceso desde Datos documentales o desde la tarjeta de la sucursal.

**Información que necesita:** Perfil general o sucursal, versión, uso de datos generales; domicilio legal, representante/cargo, lugar de pago y firma; teléfonos de quejas, asesor, gerencia y regional; cuentas con banco, titular, número y CLABE.

**Resultado que entrega:** Datos para contrato, pagaré y control de pagos.

**Validaciones y límites:** Hasta diez cuentas. CLABE de 18 dígitos cuando se captura. Los documentos ya emitidos no se sobrescriben. Las cuentas solo aparecen en el control si el pago semanal es bancario.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Documents/Actions/SaveDocumentProfileAction.php:13](../../backend/app/Domains/Documents/Actions/SaveDocumentProfileAction.php#L13).

### F08 · Asignar folios de clientes y créditos

**Qué hace / cómo funciona:** Genera folio legible por sucursal sin cambiar el UUID del registro.

**Quién lo utiliza:** Automático en backend.

**Información que necesita:** Tipo de entidad y sucursal; secuencia interna.

**Resultado que entrega:** Número de cliente o crédito para identificarlo en operación y documentos.

**Validaciones y límites:** No se captura manualmente el número de cliente en el expediente. Nombre del grupo no es clave única.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Identity/Services/FolioSequence.php:10](../../backend/app/Domains/Identity/Services/FolioSequence.php#L10).

## Clientes y grupos

### F09 · Registrar promotores

**Qué hace / cómo funciona:** Comprueba que la cuenta puede actuar como promotor y la vincula al catálogo específico.

**Quién lo utiliza:** Perfil autorizado para registrar promotores.

**Información que necesita:** UUID de una cuenta de usuario con rol Promotor y sucursal válida.

**Resultado que entrega:** Promotor asignable a grupos de su sucursal.

**Validaciones y límites:** No convierte al usuario capturista en promotor. Si quien captura no es Promotor, debe seleccionar al responsable; el superusuario no se autoasigna.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Intake/Actions/RegisterPromoterAction.php:12](../../backend/app/Domains/Intake/Actions/RegisterPromoterAction.php#L12).

### F10 · Crear, editar y buscar grupos

**Qué hace / cómo funciona:** Valida sucursal/promotor y conserva identificador. La búsqueda filtra opciones disponibles.

**Quién lo utiliza:** Personal con acceso a expedientes, dentro de su sucursal y asignación.

**Información que necesita:** Nombre del grupo, sucursal y promotor responsable; UUID del grupo para edición.

**Resultado que entrega:** Grupo listo para incorporar integrantes y preparar comité.

**Validaciones y límites:** El orden operativo es grupo primero e integrantes después. Los nombres pueden repetirse. La búsqueda de grupos exige al menos dos caracteres en el endpoint actual.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Intake/Actions/SaveTeamAction.php:15](../../backend/app/Domains/Intake/Actions/SaveTeamAction.php#L15).

### F11 · Comprobar CURP antes de capturar

**Qué hace / cómo funciona:** Valida formato/consistencia y busca identidad. Devuelve información de existencia y posibilidad de editar, con datos de relación crediticia según alcance.

**Quién lo utiliza:** Personal con acceso al grupo.

**Información que necesita:** CURP y UUID del grupo de destino.

**Resultado que entrega:** Decisión entre alta nueva o edición confirmada del cliente existente.

**Validaciones y límites:** No crear otro cliente para eludir una CURP existente. El UUID identifica el registro; el nombre de persona no sustituye la CURP.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Intake/Actions/LookupClientAction.php:13](../../backend/app/Domains/Intake/Actions/LookupClientAction.php#L13).

### F12 · Dar de alta o corregir el expediente

**Qué hace / cómo funciona:** Asigna sucursal y promotor desde el grupo, valida los campos, controla versiones, guarda cliente/expediente y una revisión.

**Quién lo utiliza:** Personal con permiso y alcance; envío formal requiere la capacidad correspondiente.

**Información que necesita:** UUID y versión del expediente, grupo, CURP, identidad/versión del cliente si existe, confirmación de edición, campos de captura y decisión guardar/enviar.

**Resultado que entrega:** Expediente en borrador o enviado, cliente con folio y pertenencia al grupo.

**Validaciones y límites:** No incluye monto solicitado del crédito. En borrador se exigen al menos CURP, primer nombre y apellido paterno; al enviar se exigen los campos marcados y condiciones adicionales. Una versión enviada no se sobrescribe.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Intake/Actions/SaveApplicationAction.php:20](../../backend/app/Domains/Intake/Actions/SaveApplicationAction.php#L20).

### F13 · Asignar presidenta, tesorera e integrantes

**Qué hace / cómo funciona:** Comprueba pertenencia y actualiza el comité base utilizado en la próxima solicitud.

**Quién lo utiliza:** Personal autorizado para modificar el grupo.

**Información que necesita:** Grupo, membresía existente y cargo: presidenta, tesorera o integrante.

**Resultado que entrega:** Roles del grupo listos para proponer el crédito.

**Validaciones y límites:** La autorización requiere exactamente una presidenta, una tesorera y al menos tres integrantes. Los roles congelados en un crédito no cambian al editar el grupo. No se documenta un máximo de 20 como regla obligatoria.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Intake/Actions/AssignCommitteeAction.php:11](../../backend/app/Domains/Intake/Actions/AssignCommitteeAction.php#L11).

## Crédito

### F14 · Configurar tasas de interés

**Qué hace / cómo funciona:** Valida importes y condiciones del catálogo; prepara firma de condiciones para detectar cambios.

**Quién lo utiliza:** Perfil con credit.rates.

**Información que necesita:** Nombre de tasa, factor semanal por cada $1,000, límites mínimo/máximo opcionales y estado activo.

**Resultado que entrega:** Tasa seleccionable en la autorización.

**Validaciones y límites:** El grupo comparte tasa; cada integrante puede tener monto distinto. Cambiar catálogo no reescribe créditos autorizados. Cobre 80 es un ejemplo, no una tasa única.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Credit/Actions/SaveRateAction.php:15](../../backend/app/Domains/Credit/Actions/SaveRateAction.php#L15).

### F15 · Capturar montos solicitados

**Qué hace / cómo funciona:** Comprueba grupo, comité, integrantes y elegibilidad. Conserva la solicitud original y separa montos pedidos de aprobados.

**Quién lo utiliza:** Gerencia o perfil con credit.create y acceso al grupo.

**Información que necesita:** UUID de operación, grupo y al menos tres participantes con client_id y amount_requested. El contrato histórico admite tasa y preparación opcionales.

**Resultado que entrega:** Solicitud de crédito pendiente con folio y snapshot de lo solicitado.

**Validaciones y límites:** No permite enviar total_approved ni monto aprobado como si fuera parte de la solicitud. Reintentar el mismo UUID no debe crear otro crédito.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Credit/Actions/CreateCreditAction.php:24](../../backend/app/Domains/Credit/Actions/CreateCreditAction.php#L24).

### F16 · Revisar o proponer condiciones del flujo histórico

**Qué hace / cómo funciona:** Registra revisión, devolución o propuesta versionadas antes de decisión comercial.

**Quién lo utiliza:** Gestión o perfiles credit.review/credit.propose según acción.

**Información que necesita:** Versión del trámite, comprobaciones, notas y, para propuesta, importes por integrante y modalidades.

**Resultado que entrega:** Historial de revisión/propuesta y estado de autorización actualizado.

**Validaciones y límites:** Existe para compatibilidad. El flujo esencial actual permite autorización directa y no exige a toda solicitud pasar otra vez por todos los pasos del flujo histórico.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Credit/Actions/ProposeCreditAction.php:15](../../backend/app/Domains/Credit/Actions/ProposeCreditAction.php#L15).

### F17 · Autorizar o devolver el crédito

**Qué hace / cómo funciona:** Verifica elegibilidad, calcula condiciones y conserva snapshot aprobado, fecha, autor y versión.

**Quién lo utiliza:** Coordinación Comercial o perfil con credit.authorize; Super Admin según reglas.

**Información que necesita:** Versión, decisión; para autorización directa: montos otorgados de cada integrante, tasa y firma vigente, forma de pago/desembolso y fecha del primer pago. Motivo al devolver.

**Resultado que entrega:** Crédito aprobado o devuelto con historial; calendario pactado preparado.

**Validaciones y límites:** La fecha del primer pago debe ser futura. El flujo directo vincula efectivo con desembolso efectivo y bancario con bancario. No sobrescribe lo que se solicitó; las condiciones autorizadas son inmutables.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Credit/Actions/AuthorizeCreditAction.php:16](../../backend/app/Domains/Credit/Actions/AuthorizeCreditAction.php#L16).

### F18 · Calcular las 16 cuotas y la garantía

**Qué hace / cómo funciona:** Calcula cuota en centavos, multiplica por 16, obtiene interés y retiene 10% de garantía. Cada vencimiento sucede siete días después del anterior.

**Quién lo utiliza:** Automático al estimar/autorizar.

**Información que necesita:** Capital aprobado y factor semanal por $1,000; primer vencimiento para calendario.

**Resultado que entrega:** Cuota individual/grupal, interés, total pactado, garantía y neto de entrega.

**Validaciones y límites:** Ejemplo: $10,000 y factor $80 generan cuota $800, total $12,800, interés $2,800, garantía $1,000 y neto $9,000. Se conserva interés pactado al adelantar.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Credit/Services/CreditCalculator.php:26](../../backend/app/Domains/Credit/Services/CreditCalculator.php#L26).

## Documentos

### F19 · Generar expediente, acta, calendario, contrato y pagaré

**Qué hace / cómo funciona:** Autoriza acceso, toma datos del origen, genera HTML, guarda snapshot/versiones y hash.

**Quién lo utiliza:** Personal con acceso al origen documental; Caja puede imprimir en el alcance concedido.

**Información que necesita:** Tipo y UUID de origen, tipo documental. Expediente usa file; crédito usa credit; acta para nueva solicitud también usa team.

**Resultado que entrega:** Documento consultable e imprimible, con versiones anteriores conservadas.

**Validaciones y límites:** Contrato/calendario requieren autorización. Ciudad del contrato usa localidad de sucursal; aval solidario usa presidenta. No se modifica el texto contractual al documentarlo. Firmantes/lugares pendientes deben configurarse.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Documents/Actions/IssueDocumentAction.php:20](../../backend/app/Domains/Documents/Actions/IssueDocumentAction.php#L20).

### F20 · Imprimir acta para nueva solicitud o renovación

**Qué hace / cómo funciona:** Para grupo nuevo muestra ciclo anterior cero y nuevo uno. Para renovación recupera tasa y préstamos anteriores; deja nuevas condiciones en blanco.

**Quién lo utiliza:** Personal con acceso documental al grupo/crédito.

**Información que necesita:** Grupo con integrantes; historial de créditos terminados cuando exista.

**Resultado que entrega:** Hoja para preparar la siguiente solicitud: nombres, historial y espacios de nueva captura.

**Validaciones y límites:** Primer crédito: préstamos anteriores en cero. Solicitud, promotor, inicio propuesto, tasa autorizada, autorizado e importes nuevos quedan vacíos; no lleva primer pago pactado. Un crédito entregado vigente bloquea emisión del siguiente ciclo. Ciclo depende de historia disponible; validar al migrar.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Documents/Actions/IssueAuthorizationFormAction.php:14](../../backend/app/Domains/Documents/Actions/IssueAuthorizationFormAction.php#L14).

### F21 · Generar control de pagos semanales

**Qué hace / cómo funciona:** Prepara hoja carta horizontal, filas de integrantes, casillas semanales vacías, total y firmas. Pagina grupos grandes.

**Quién lo utiliza:** Personal con acceso al crédito autorizado.

**Información que necesita:** Crédito, integrantes autorizados, garantía/cuota, 16 fechas, sucursal/promotor y datos documentales de la oficina.

**Resultado que entrega:** Control manual con BASE=garantía retenida del 10%, PAGO=cuota semanal y referencia del crédito.

**Validaciones y límites:** Cuentas solo para pago semanal bancario. Antes de entregar, inicio puede estar en blanco; después usa la fecha real de entrega. No es comprobante de pagos ni reemplaza el estado de cuenta.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Documents/Services/PaymentControl.php:15](../../backend/app/Domains/Documents/Services/PaymentControl.php#L15).

### F22 · Imprimir accesos temporales y adjuntar firmados

**Qué hace / cómo funciona:** Al imprimir crea acceso temporal solo si aún no existe cuenta. Para anexar, valida PDF e integridad y conserva archivos previos.

**Quién lo utiliza:** Impresión del contrato por perfil autorizado; adjuntos según acceso al documento.

**Información que necesita:** Versión del contrato; para firmado, PDF de hasta 10 MB.

**Resultado que entrega:** Hoja final de usuarios/clientes y claves temporales nuevas; o archivo firmado asociado a una versión.

**Validaciones y límites:** Claves nuevas de ocho caracteres, vigencia de siete días y cambio obligatorio. Reimprimir no revela ni regenera claves existentes. Contrato y pagaré marcados para revisión no admiten adjunto firmado en el endpoint actual.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/ClientAccess/Actions/PrintContractAccessAction.php:15](../../backend/app/Domains/ClientAccess/Actions/PrintContractAccessAction.php#L15).

## Desembolso

### F23 · Registrar entrega del crédito

**Qué hace / cómo funciona:** Comprueba condiciones vigentes y firmas, retención/neto, calendario y pertenencia; registra entrega única y 16 cuotas por integrante.

**Quién lo utiliza:** Caja/oficina con credit.disburse.

**Información que necesita:** UUID, versión de autorización, fecha real de entrega, primer vencimiento pactado, confirmación de entrega/firmas; banco y referencia si es bancario; observaciones opcionales.

**Resultado que entrega:** Crédito entregado, calendario persistido y clientes activados según reglas.

**Validaciones y límites:** La pantalla no envía capital, neto o calendario como valores libres. La entrega no puede cambiar la modalidad autorizada ni el primer pago ya pactado. No se descuenta otra comisión del desembolso en este cálculo.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Credit/Actions/DisburseCreditAction.php:20](../../backend/app/Domains/Credit/Actions/DisburseCreditAction.php#L20).

## Cobros y mora

### F24 · Consultar importes a cobrar por integrante

**Qué hace / cómo funciona:** Obtiene cuota sugerida, cuotas exigibles, mora calculada, saldo e historial. La interfaz permite editar cuota y mora y recalcula el total.

**Quién lo utiliza:** Caja o perfil con credit.collect; consulta de reversos según permisos.

**Información que necesita:** Crédito entregado.

**Resultado que entrega:** Lista de nombres/importes y versión de saldo para registrar el cobro.

**Validaciones y límites:** Cuota no puede superar deuda de cuotas. Mora calculada es sugerencia: la captura puede ser mayor o menor, sin valores negativos. No hay casilla de recibido ni distribución manual en el formulario simple.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Credit/Services/CreditCollections.php:19](../../backend/app/Domains/Credit/Services/CreditCollections.php#L19).

### F25 · Confirmar cobro y emitir comprobante

**Qué hace / cómo funciona:** Valida suma, pertenencia y referencia; aplica cuotas desde la más antigua, registra mora separada, guarda el pago y genera evento de mensaje.

**Quién lo utiliza:** Caja o perfil con credit.collect dentro del crédito visible.

**Información que necesita:** UUID estable, versión de saldo, importe total y modalidad; por integrante: cuota y mora. Para depósito: banco, folio del ticket y fecha.

**Resultado que entrega:** Pago inmutable, saldos actualizados y comprobante por UUID. Admin Web intenta abrir impresión tras guardar.

**Validaciones y límites:** Folio bancario se exige solo en modalidad bancaria. Cancelar impresión no cancela pago. Si no se confirmó la respuesta, reintentar mismo UUID; no capturar otro cobro por la misma entrega de dinero.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Pendiente reproducir impresión automática en Electron: su política deniega ventanas nuevas. No interpretar una falla de impresión como un pago no registrado.

**Referencia:** [backend/app/Domains/Credit/Actions/CollectCreditAction.php:20](../../backend/app/Domains/Credit/Actions/CollectCreditAction.php#L20).

### F26 · Calcular y cobrar mora

**Qué hace / cómo funciona:** El cargo calculado es 10% del saldo de cuota al inicio de cada semana de atraso, desde el día siguiente al vencimiento. El excedente capturado queda como mora manual cobrada.

**Quién lo utiliza:** Cálculo automático; importe recibido editable por Caja.

**Información que necesita:** Vencimiento, saldo de cuota y fecha; al cobrar, mora capturada por integrante.

**Resultado que entrega:** Mora calculada pendiente y control de mora cobrada por clienta; detalle en comprobante.

**Validaciones y límites:** Ejemplo: $800 pendientes generan $80 al primer día de atraso; sin abono, otro cargo al comenzar la siguiente semana. Con $300 pendientes, el nuevo cargo es $30. No confundir cálculo con cobro ni capitalizar mora. En nuevos cobros simples, mora queda fuera del corte ordinario.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Pendiente cubrir de extremo a extremo los cobros de solo mora manual en la app de clientes; el filtro del listado no contempla su tabla.

**Referencia:** [backend/app/Domains/LateFees/Services/LateFeeLedger.php:21](../../backend/app/Domains/LateFees/Services/LateFeeLedger.php#L21).

### F27 · Verificar y reimprimir un recibo QR

**Qué hace / cómo funciona:** Consulta el movimiento real, sus importes y estado. Genera QR y copia imprimible con desglose de cuotas y mora.

**Quién lo utiliza:** Consulta privada del personal; verificación pública mediante enlace firmado.

**Información que necesita:** UUID/folio del pago y enlace firmado incluido en QR; preferencia de carta o ticket al imprimir.

**Resultado que entrega:** Recibo carta con dos copias o ticket de 80/58 mm; verificación del estado registrado o revertido.

**Validaciones y límites:** El QR permite comprobar integridad y consultar el registro; puede copiarse físicamente y no garantiza por sí mismo autenticidad del papel. Reimprimir no crea un nuevo pago. Impresora se elige en el diálogo del sistema.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Tickets/Services/PaymentReceipt.php:14](../../backend/app/Domains/Tickets/Services/PaymentReceipt.php#L14).

### F28 · Revertir un pago capturado por error

**Qué hace / cómo funciona:** Registra reverso completo, restituye saldos/aplicaciones y conserva pago, recibo y corte original.

**Quién lo utiliza:** Gerente, Gerente General o Super Admin según permisos asignados.

**Información que necesita:** UUID de reverso, pago, versión de saldo, motivo y confirmación.

**Resultado que entrega:** Pago marcado revertido y ajuste consultable; posible reapertura del crédito.

**Validaciones y límites:** No borra ni edita el original. Si ya estaba en corte, conserva ese corte y registra ajuste separado. No representa devolución automática de dinero.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Credit/Actions/ReversePaymentAction.php:18](../../backend/app/Domains/Credit/Actions/ReversePaymentAction.php#L18).

## Garantías

### F29 · Consultar y aplicar garantía al final

**Qué hace / cómo funciona:** Desde el vencimiento de semana 16, calcula garantía disponible por integrante y aplica lo que corresponda a sus cuotas pendientes.

**Quién lo utiliza:** Perfil con guarantee.apply, operativamente encargado comercial; acceso según permisos.

**Información que necesita:** Crédito, versión del saldo, UUID de aplicación y motivo de al menos diez caracteres.

**Resultado que entrega:** Aplicación auditada, menor saldo de cuotas y garantía remanente identificada.

**Validaciones y límites:** No se aplica automáticamente antes del plazo. No es ingreso de Caja. Esta función no implementa por sí sola devolución del remanente ni distribución libre entre integrantes.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Guarantees/Actions/ApplyGuaranteeAction.php:18](../../backend/app/Domains/Guarantees/Actions/ApplyGuaranteeAction.php#L18).

### F30 · Revertir aplicación de garantía

**Qué hace / cómo funciona:** Comprueba que no exista reverso previo y restituye las aplicaciones originales manteniendo historial.

**Quién lo utiliza:** Perfil autorizado para aplicar garantía.

**Información que necesita:** UUID de aplicación y motivo.

**Resultado que entrega:** Garantía y saldos corregidos con evento de reverso.

**Validaciones y límites:** No borra la aplicación original; revisa el efecto en estado pagado/entregado.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Guarantees/Actions/ApplyGuaranteeAction.php:18](../../backend/app/Domains/Guarantees/Actions/ApplyGuaranteeAction.php#L18).

## Cartera y seguimiento

### F31 · Consultar cartera y estado de cuenta

**Qué hace / cómo funciona:** Cruza 16 cuotas, pagos, reversos, mora y garantías para mostrar saldo y vencimientos.

**Quién lo utiliza:** Personal con credit.view y alcance operativo.

**Información que necesita:** Sucursal/grupo/búsqueda y situación; para detalle, UUID del crédito entregado/pagado.

**Resultado que entrega:** Cartera ordinaria/recuperación/consolidada; estado individual y grupal con historial.

**Validaciones y límites:** Vencimiento de hoy no equivale a atraso de ayer. Un crédito liquidado solo queda pagado al cubrir cuotas y cargos exigidos según sus condiciones.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Credit/Services/CreditStatement.php:13](../../backend/app/Domains/Credit/Services/CreditStatement.php#L13).

### F32 · Trasladar a recuperación o reincorporar

**Qué hace / cómo funciona:** Verifica crédito vigente y atraso para trasladar; registra cambio y conserva saldo/seguimiento.

**Quién lo utiliza:** Gerente General y Super Admin; no basta asignar el permiso a un gerente local.

**Información que necesita:** Crédito, versión de cartera, UUID de operación, clasificación y motivo.

**Resultado que entrega:** Crédito separado de cartera ordinaria, visible en recuperación y consolidado.

**Validaciones y límites:** Puede recibir abonos sin volver automáticamente a ordinaria. Traslado no liquida ni elimina la deuda.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Portfolio/Actions/ReclassifyPortfolioAction.php:16](../../backend/app/Domains/Portfolio/Actions/ReclassifyPortfolioAction.php#L16).

### F33 · Registrar observaciones de cobranza

**Qué hace / cómo funciona:** Comprueba alcance y pertenencia, agrega entrada con autor y fecha.

**Quién lo utiliza:** Perfil con credit.followup.

**Información que necesita:** Crédito, integrante y observación; UUID de operación según contrato.

**Resultado que entrega:** Bitácora por integrante y listado por fechas, sucursal, autor o búsqueda.

**Validaciones y límites:** Una observación no modifica la deuda, no registra pago ni sustituye una autorización.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Portfolio/Actions/AppendFollowupAction.php:13](../../backend/app/Domains/Portfolio/Actions/AppendFollowupAction.php#L13).

## Caja

### F34 · Preparar y cerrar corte de caja

**Qué hace / cómo funciona:** Reúne cobros pendientes del propio cajero, separa efectivo/depósitos, compara efectivo contado y registrado y guarda detalle.

**Quién lo utiliza:** Caja con cash.close; supervisión con cash.audit.

**Información que necesita:** Sucursal, día, UUID, versión de vista previa, efectivo contado, notas y confirmación.

**Resultado que entrega:** Corte inmutable con totales separados y diferencia explicada.

**Validaciones y límites:** No modifica pagos para cuadrar. No incluye mora de nuevos cobros simples. Pagos históricos conservan su tratamiento original. Si hay diferencia se requiere explicación según la acción.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Cash/Actions/CloseCashAction.php:17](../../backend/app/Domains/Cash/Actions/CloseCashAction.php#L17).

### F35 · Consultar Caja central y cobros/depósitos

**Qué hace / cómo funciona:** Agrupa movimientos y reversos, identifica cajero y relación con cortes; permite CSV.

**Quién lo utiliza:** cash.view; auditoría ampliada con cash.audit y alcance de sucursal.

**Información que necesita:** Fechas inicial/final, sucursal opcional, método, búsqueda y página.

**Resultado que entrega:** Totales y detalle de movimientos.

**Validaciones y límites:** Caja sin cash.audit ve sus propios movimientos de su sucursal aunque el menú se llame Caja central. Gerencia no recibe alcance global salvo rol/regla correspondiente. Consulta no cierra caja ni confirma conciliación bancaria.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Cash/Services/CentralCashReport.php:13](../../backend/app/Domains/Cash/Services/CentralCashReport.php#L13).

## Reportes e indicadores

### F36 · Imprimir reportes operativos

**Qué hace / cómo funciona:** Genera HTML con datos permitidos y condiciones del reporte.

**Quién lo utiliza:** Personal con consulta de crédito y permisos adicionales según reporte.

**Información que necesita:** Tipo de reporte; sucursal/fecha/búsqueda/cartera. Estado, depósitos y cobranza individual requieren crédito; cobranza requiere integrante.

**Resultado que entrega:** Cartera, estado de cuenta, depósitos, ficha de cobranza y agenda imprimibles; CSV en consultas que lo ofrecen.

**Validaciones y límites:** Cartera ordinaria excluye recuperación cuando se solicita ordinary. El reporte de depósitos presenta referencias bancarias a perfiles permitidos. No todos los reportes son documentos versionados ni prueban un cobro.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Documents/Services/OperationalReports.php:15](../../backend/app/Domains/Documents/Services/OperationalReports.php#L15).

### F37 · Consultar Dashboard

**Qué hace / cómo funciona:** Calcula indicadores e identifica tareas visibles del alcance del usuario.

**Quién lo utiliza:** Personal activo; datos según capacidades.

**Información que necesita:** Cuenta autenticada, roles, permisos y fecha del servidor.

**Resultado que entrega:** Resumen operativo con accesos a pendientes, grupos, cartera y crédito.

**Validaciones y límites:** Un indicador no concede permiso sobre el detalle. No garantiza un cálculo contable consolidado ni reporta datos de sucursales ajenas al alcance.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Dashboard/Services/DashboardSummary.php:14](../../backend/app/Domains/Dashboard/Services/DashboardSummary.php#L14).

## App de clientes

### F38 · Activar o recuperar acceso presencial

**Qué hace / cómo funciona:** Emite código de activación/recuperación de 30 minutos. Al canjear, establece acceso; recuperación conserva verificación presencial.

**Quién lo utiliza:** Sucursal autorizada para comprobar identidad; cliente para canjear código.

**Información que necesita:** Identificador exacto CURP/folio para búsqueda; confirmación de identidad; código de un uso y nueva contraseña confirmada.

**Resultado que entrega:** Cuenta configurada o recuperada.

**Validaciones y límites:** No se pide al cliente publicar CURP/monto como contraseña. El camino de claves temporales impresas de contrato es distinto; exige cambio al primer uso y vence a siete días.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/ClientAccess/Actions/IssueClientActivationAction.php:13](../../backend/app/Domains/ClientAccess/Actions/IssueClientActivationAction.php#L13).

### F39 · Consultar crédito y estados personal/grupal

**Qué hace / cómo funciona:** Busca el crédito activo del titular, muestra su calendario y el agregado grupal. Colorea pagos conforme a estado.

**Quién lo utiliza:** Titular con cuenta activa y permiso de token client:read.

**Información que necesita:** Número de cliente y contraseña para entrar; después token.

**Resultado que entrega:** Importes, vencimientos, atrasos y tablas personal/grupal; bandeja y recibos disponibles.

**Validaciones y límites:** Solo lectura. No crea solicitudes, desembolsos ni cobros. Sin crédito activo puede responder active=false; no ofrece un portal general de todos los créditos cerrados. Pagado verde; incompleto no vencido amarillo; vencido rojo.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Http/Controllers/Api/ClientStatementController.php:16](../../backend/app/Http/Controllers/Api/ClientStatementController.php#L16).

## Móvil y offline

### F40 · Configurar servidor y acceso biométrico

**Qué hace / cómo funciona:** Normaliza servidor, guarda preferencia local y prueba conexión. Usa almacenamiento seguro y capacidades biométricas del dispositivo para acceso guardado.

**Quién lo utiliza:** Usuario del dispositivo, tras autenticación para habilitar biometría.

**Información que necesita:** IP/dominio API, opción de recordar identificador y consentimiento para Face ID/Touch ID/huella.

**Resultado que entrega:** Conexión al servidor elegido y acceso local biométrico opcional; posibilidad de eliminarlo.

**Validaciones y límites:** HTTP solo para red privada/local; dominios públicos requieren HTTPS. Probar conexión no prueba credenciales. Biometría no da permisos nuevos ni sustituye la autorización del servidor.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [frontend/apps/staff-app/src/services/device-access.ts:18](../../frontend/apps/staff-app/src/services/device-access.ts#L18).

### F41 · Preparar, capturar y sincronizar información sin red

**Qué hace / cómo funciona:** Cifra datos en IndexedDB, guarda versiones/UUID y cola; al conectar valida en servidor cada grupo, alta o corrección y maneja conflictos.

**Quién lo utiliza:** Colaboradores autorizados a expedientes y grupos.

**Información que necesita:** Contexto descargado, clave local de al menos ocho caracteres, grupo/cliente y cambios; para sincronizar cuenta/sucursal/servidor coincidentes.

**Resultado que entrega:** Captura durable pendiente o registro sincronizado, con errores recuperables visibles.

**Validaciones y límites:** No cobra en campo ni genera documentos de oficina. Guardado local no significa aceptación del servidor. Se requiere preparar contexto; correcciones existentes se descargan antes. No es un motor bulk/pull universal ni SQLite nativo.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [frontend/apps/staff-app/src/pages/OfflineCorrectionsPage.vue:387](../../frontend/apps/staff-app/src/pages/OfflineCorrectionsPage.vue#L387).

## Mensajes y ayuda

### F42 · Enviar mensajes personalizados y consultar bandeja

**Qué hace / cómo funciona:** Valida destinatario y alcance, cifra cuerpo, deduplica operación y guarda en bandeja/outbox. El destinatario marca leído.

**Quién lo utiliza:** Super Admin o messages.send, con alcance; destinatarios clientes o personal activos.

**Información que necesita:** Tipo de destinatario, sucursal/búsqueda, destinatario, UUID de envío, título hasta 100 caracteres y texto hasta 1,000.

**Resultado que entrega:** Mensaje encolado y bandeja con contador de no leídos.

**Validaciones y límites:** Un mensaje guardado no certifica entrega push. El selector busca y limita resultados. El permiso de envío no permite ver bandejas ajenas.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Http/Controllers/Api/AppMessageController.php:16](../../backend/app/Http/Controllers/Api/AppMessageController.php#L16).

### F43 · Planificar recordatorios y notificar pagos

**Qué hace / cómo funciona:** Genera recordatorio previo y del día; al día siguiente agradece cuota cubierta o recuerda saldo; el cobro crea aviso de pago recibido. Despacho registra aceptación/rechazo del proveedor.

**Quién lo utiliza:** Proceso automático configurado por administración técnica.

**Información que necesita:** Cuotas/vencimientos, pagos confirmados, cuentas/dispositivos activos; configuración de FCM/APNs y scheduler.

**Resultado que entrega:** Mensajes en bandeja y avisos push si servicio y permisos están configurados.

**Validaciones y límites:** No se verificaron credenciales ni scheduler. accepted significa aceptación del proveedor, no lectura. Android usa FCM; iOS APNs. No se dispara un envío real al consultar esta guía.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Console/Commands/PlanPaymentMessages.php:16](../../backend/app/Console/Commands/PlanPaymentMessages.php#L16).

### F44 · Mostrar ayuda y avisar nueva versión

**Qué hace / cómo funciona:** Driver.js ofrece guía y botón de ayuda. Admin registra hasta los dos primeros logins del tour cuando está habilitado. El aviso de actualización compara el módulo publicado sin recargar automáticamente.

**Quién lo utiliza:** Usuarios según aplicación/pantalla.

**Información que necesita:** Módulo visible, historial de visitas y versión publicada.

**Resultado que entrega:** Explicación del módulo y opción de cargar versión nueva cuando el usuario termine su captura.

**Validaciones y límites:** Un tour se filtra por permisos y elementos disponibles; móvil tiene ayuda compartida. Antes de actualizar, guardar la captura. Esta guía no certifica versión del servidor.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/Onboarding/Actions/RegisterOnboardingLoginAction.php:13](../../backend/app/Domains/Onboarding/Actions/RegisterOnboardingLoginAction.php#L13).

## Consolidación y operación

### F45 · Planificar y ensayar migración por sucursal

**Qué hace / cómo funciona:** Analiza identidad/estructura, detecta conflictos, prepara mapeos UUID y cuarentena; aplica clientes solo en base marcada de ensayo y verifica repetición.

**Quién lo utiliza:** Equipo técnico autorizado; no es operación cotidiana de Caja.

**Información que necesita:** Fuente legacy identificada por sucursal, plan, correspondencias y marcador de BD de ensayo.

**Resultado que entrega:** Plan y reporte de aceptados/rechazados/duplicados; ensayo conciliable.

**Validaciones y límites:** No es permiso para importar producción. La acción declara ready_for_production=false. Unificar siete fuentes exige validar identidades, saldos, ciclos y cierre de cada sucursal antes del corte.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [backend/app/Domains/LegacyMigration/Actions/ApplyBranchClientsTrialAction.php:15](../../backend/app/Domains/LegacyMigration/Actions/ApplyBranchClientsTrialAction.php#L15).

### F46 · Construir, publicar y mantener la plataforma

**Qué hace / cómo funciona:** CI define pruebas backend y tipos/lint/build Admin; el despliegue prepara release, copia pública, respaldo, migraciones y activación.

**Quién lo utiliza:** Equipo técnico autorizado.

**Información que necesita:** Commit, dependencias fijadas, configuración del entorno, artefacto y autorización de despliegue.

**Resultado que entrega:** Versión publicada y comprobación técnica si el procedimiento se ejecuta correctamente.

**Validaciones y límites:** No se ejecutó aquí. El pipeline observado no valida todas las apps ni sus pruebas de navegador. Las migraciones y respaldos requieren autorización; no tomar documentación como constancia de publicación.

**Estado observado:** Implementado en código; no ejecutado para esta documentación.

**Pendiente de validar:** Validación funcional en ejecución pendiente en esta edición documental.

**Referencia:** [Jenkinsfile:1](../../Jenkinsfile#L1).

## Situaciones habituales y respuesta

| Situación | Qué significa | Qué hacer |
|---|---|---|
| CURP existente | La identidad ya está registrada | Consultar alcance e historial y confirmar edición; no duplicar |
| Cambió la versión / 409 | Otro cambio afectó la operación | Recargar y revisar antes de reenviar |
| No se sabe si se guardó un cobro | La respuesta pudo perderse | Consultar historial o reintentar mismo UUID; no duplicar el pago |
| No abrió impresión | Puede ser bloqueo de ventana o compatibilidad | Revisar pago guardado y reimprimir; no cobrar otra vez |
| No ve botón nuevo después de publicar | La pestaña puede seguir con código anterior | Guardar captura y cargar nueva versión |
| Contraseña vencida | Caducidad de clave, no necesariamente credencial errónea | Completar cambio con la cuenta correcta |
| Sesión vencida | Inactividad o token no válido | Ingresar de nuevo; conservar datos offline guardados |
| Permiso insuficiente / 403 | Cuenta sin capacidad o sin alcance | Revisar rol/sucursal; no usar otra identidad de cliente |
| Pago en recuperación | Deuda en clasificación de recuperación | Registrar abono permitido; no reincorporar automáticamente |
| Push no recibido | Depende de proveedor, equipo, scheduler y permisos | Consultar bandeja y revisar configuración con soporte |

## Límites conocidos de esta edición

- Listado de recibos de cliente: la auditoría estática detectó omisión de pagos compuestos solo de mora manual; se requiere caso de integración y corrección autorizada.
- Impresión automática Electron: la política bloquea ventanas nuevas; falta adaptar/probar ese recorrido.
- Ciclos: se derivan de historia disponible; importaciones parciales pueden afectar el número mostrado.
- Push y publicación: integración escrita no significa servicio activo. No se leyeron credenciales ni se verificaron cron/servicios.
- Pruebas: las pruebas escritas y anteriores del chat no se presentan como aprobadas en esta edición. Ver auditoría local para priorización.

## Documentos complementarios

- [Diccionario de 72 campos](campos-expediente.md).
- [Índice de endpoints](indice-api.md).
- [Visor HTML completo](index.html).
- [Manuales por puesto](../manual/README.md).

# Índice de API y rutas públicas

Inventario estático de rutas declaradas; no se ejecutó artisan route:list. Los middleware de grupo y las acciones aplican autenticación, permisos y alcance. Este índice no sustituye las reglas de Request ni garantiza servicios desplegados. Parámetros entre llaves son UUID salvo restricciones específicas, por ejemplo roleId numérico.

| Método | Ruta | Destino declarado | Fuente |
|---|---|---|---|
| POST | /api/login | [AuthController::class, 'login'] | backend/routes/api.php:42 |
| POST | /api/session/activity | SessionActivityController::class | backend/routes/api.php:43 |
| GET | /api/branches | [BranchController::class, 'index'] | backend/routes/api.php:45 |
| POST | /api/branches | [BranchController::class, 'save'] | backend/routes/api.php:46 |
| PUT | /api/branches/{id} | [BranchController::class, 'save'] | backend/routes/api.php:47 |
| POST | /api/onboarding/admin-web/start | OnboardingController::class | backend/routes/api.php:52 |
| GET | /api/dashboard | DashboardController::class | backend/routes/api.php:53 |
| GET | /api/me | [AuthController::class, 'me'] | backend/routes/api.php:54 |
| POST | /api/logout | [AuthController::class, 'logout'] | backend/routes/api.php:55 |
| POST | /api/password | [AuthController::class, 'changePassword'] | backend/routes/api.php:56 |
| GET | /api/intake/options | [IntakeController::class, 'options'] | backend/routes/api.php:65 |
| POST | /api/intake/offline/clients | [IntakeController::class, 'createOfflineClient'] | backend/routes/api.php:66 |
| POST | /api/intake/offline/teams | [IntakeController::class, 'createOfflineTeam'] | backend/routes/api.php:67 |
| POST | /api/intake/offline/corrections | [IntakeController::class, 'syncCorrection'] | backend/routes/api.php:68 |
| POST | /api/intake/promoters | [IntakeController::class, 'registerPromoter'] | backend/routes/api.php:69 |
| GET | /api/intake/team-search | [IntakeController::class, 'searchTeams'] | backend/routes/api.php:70 |
| GET | /api/intake/teams | [IntakeController::class, 'teams'] | backend/routes/api.php:71 |
| POST | /api/intake/teams | [IntakeController::class, 'saveTeam'] | backend/routes/api.php:72 |
| GET | /api/intake/teams/{teamId} | [IntakeController::class, 'team'] | backend/routes/api.php:73 |
| PUT | /api/intake/teams/{teamId} | [IntakeController::class, 'saveTeam'] | backend/routes/api.php:74 |
| PATCH | /api/intake/teams/{teamId}/members/{membershipId} | [IntakeController::class, 'committee'] | backend/routes/api.php:75 |
| POST | /api/intake/clients/lookup | [IntakeController::class, 'lookup'] | backend/routes/api.php:76 |
| GET | /api/intake/client-files | [IntakeController::class, 'applications'] | backend/routes/api.php:77 |
| POST | /api/intake/client-files | [IntakeController::class, 'saveApplication'] | backend/routes/api.php:78 |
| GET | /api/intake/applications | [IntakeController::class, 'applications'] | backend/routes/api.php:79 |
| POST | /api/intake/applications | [IntakeController::class, 'saveApplication'] | backend/routes/api.php:80 |
| GET | /api/administration/document-profiles/{scope} | [DocumentProfileController::class, 'show'] | backend/routes/api.php:84 |
| PUT | /api/administration/document-profiles/{scope} | [DocumentProfileController::class, 'save'] | backend/routes/api.php:85 |
| GET | /api/administration/options | [AdministrationController::class, 'options'] | backend/routes/api.php:87 |
| GET | /api/administration/users | [AdministrationController::class, 'users'] | backend/routes/api.php:88 |
| POST | /api/administration/users | [AdministrationController::class, 'saveUser'] | backend/routes/api.php:89 |
| PUT | /api/administration/users/{userId} | [AdministrationController::class, 'saveUser'] | backend/routes/api.php:90 |
| POST | /api/administration/roles | [AdministrationController::class, 'saveRole'] | backend/routes/api.php:91 |
| PUT | /api/administration/roles/{roleId} | [AdministrationController::class, 'saveRole'] | backend/routes/api.php:92 |
| GET | /api/credit/reports/{kind} | OperationalReportController::class | backend/routes/api.php:97 |
| GET | /api/credit/portfolio/export | [CreditPortfolioController::class, 'export'] | backend/routes/api.php:98 |
| GET | /api/credit/followup | [PortfolioFollowupController::class, 'index'] | backend/routes/api.php:99 |
| GET | /api/credit/portfolio | CreditPortfolioController::class | backend/routes/api.php:100 |
| GET | /api/credit/applications/{id}/followup | [PortfolioFollowupController::class, 'show'] | backend/routes/api.php:101 |
| POST | /api/credit/applications/{id}/followup | [PortfolioFollowupController::class, 'append'] | backend/routes/api.php:102 |
| POST | /api/credit/applications/{id}/portfolio | [PortfolioFollowupController::class, 'classify'] | backend/routes/api.php:103 |
| POST | /api/credit/receipts/{id}/reverse | PaymentReversalController::class | backend/routes/api.php:104 |
| GET | /api/credit/receipts/{id} | [PaymentReceiptController::class, 'show'] | backend/routes/api.php:105 |
| GET | /api/credit/applications | [CreditController::class, 'index'] | backend/routes/api.php:106 |
| POST | /api/credit/applications | [CreditController::class, 'store'] | backend/routes/api.php:107 |
| GET | /api/credit/applications/{id} | [CreditController::class, 'show'] | backend/routes/api.php:108 |
| GET | /api/credit/applications/{id}/statement | CreditStatementController::class | backend/routes/api.php:109 |
| GET | /api/credit/applications/{id}/payments | [CreditCollectionController::class, 'show'] | backend/routes/api.php:110 |
| POST | /api/credit/applications/{id}/payments | [CreditCollectionController::class, 'store'] | backend/routes/api.php:111 |
| GET | /api/credit/applications/{id}/disbursement | [CreditDisbursementController::class, 'show'] | backend/routes/api.php:112 |
| POST | /api/credit/applications/{id}/disbursement | [CreditDisbursementController::class, 'store'] | backend/routes/api.php:113 |
| GET | /api/credit/applications/{id}/authorization | [CreditAuthorizationController::class, 'show'] | backend/routes/api.php:114 |
| POST | /api/credit/applications/{id}/proposal | [CreditAuthorizationController::class, 'propose'] | backend/routes/api.php:115 |
| POST | /api/credit/applications/{id}/authorization | [CreditAuthorizationController::class, 'decide'] | backend/routes/api.php:116 |
| GET | /api/credit/applications/{id}/review | [CreditController::class, 'review'] | backend/routes/api.php:117 |
| POST | /api/credit/applications/{id}/review | [CreditController::class, 'updateReview'] | backend/routes/api.php:118 |
| GET | /api/credit/teams/{teamId}/context | [CreditController::class, 'context'] | backend/routes/api.php:119 |
| GET | /api/credit/rates | [CreditController::class, 'rates'] | backend/routes/api.php:120 |
| POST | /api/credit/rates | [CreditController::class, 'saveRate'] | backend/routes/api.php:121 |
| PUT | /api/credit/rates/{id} | [CreditController::class, 'saveRate'] | backend/routes/api.php:122 |
| GET | /api/cash/options | [CashClosingController::class, 'options'] | backend/routes/api.php:127 |
| GET | /api/cash/central/options | [CentralCashController::class, 'options'] | backend/routes/api.php:128 |
| GET | /api/cash/central/export | [CentralCashController::class, 'export'] | backend/routes/api.php:129 |
| GET | /api/cash/central | [CentralCashController::class, 'show'] | backend/routes/api.php:130 |
| GET | /api/cash/closings | [CashClosingController::class, 'index'] | backend/routes/api.php:131 |
| GET | /api/cash/preview | [CashClosingController::class, 'preview'] | backend/routes/api.php:132 |
| POST | /api/cash/closings | [CashClosingController::class, 'store'] | backend/routes/api.php:133 |
| GET | /api/cash/closings/{id} | [CashClosingController::class, 'show'] | backend/routes/api.php:134 |
| GET | /api/cash/closings/{id}/report | [CashClosingController::class, 'report'] | backend/routes/api.php:135 |
| GET | /api/documents/sources/{type}/{source} | [DocumentController::class, 'index'] | backend/routes/api.php:140 |
| POST | /api/documents/sources/{type}/{source} | [DocumentController::class, 'issue'] | backend/routes/api.php:141 |
| GET | /api/documents/versions/{id} | [DocumentController::class, 'show'] | backend/routes/api.php:142 |
| POST | /api/documents/versions/{id}/print | [DocumentController::class, 'print'] | backend/routes/api.php:143 |
| POST | /api/documents/versions/{id}/signed | [DocumentController::class, 'attach'] | backend/routes/api.php:144 |
| GET | /api/documents/signed/{id} | [DocumentController::class, 'download'] | backend/routes/api.php:145 |
| GET | /api/credit/applications/{id}/guarantee | [GuaranteeController::class, 'show'] | backend/routes/api.php:149 |
| POST | /api/credit/applications/{id}/guarantee | [GuaranteeController::class, 'store'] | backend/routes/api.php:150 |
| POST | /api/guarantees/{id}/reverse | [GuaranteeController::class, 'reverse'] | backend/routes/api.php:151 |
| POST | /api/client-access/search | [ClientActivationController::class, 'search'] | backend/routes/api.php:155 |
| POST | /api/client-access/clients/{client}/recovery | [ClientActivationController::class, 'recover'] | backend/routes/api.php:156 |
| POST | /api/client-access/clients/{client}/activation | [ClientActivationController::class, 'issue'] | backend/routes/api.php:157 |
| POST | /api/client/activate | [ClientActivationController::class, 'activate'] | backend/routes/api.php:159 |
| POST | /api/client/login | [ClientSessionController::class, 'login'] | backend/routes/api.php:161 |
| GET | /api/client/me | [ClientSessionController::class, 'me'] | backend/routes/api.php:163 |
| GET | /api/client/push-device | [ClientPushController::class, 'show'] | backend/routes/api.php:164 |
| POST | /api/client/push-device | [ClientPushController::class, 'store'] | backend/routes/api.php:165 |
| DELETE | /api/client/push-device | [ClientPushController::class, 'destroy'] | backend/routes/api.php:166 |
| POST | /api/client/password | [ClientSessionController::class, 'password'] | backend/routes/api.php:167 |
| GET | /api/client/payments | ClientPaymentsController::class | backend/routes/api.php:168 |
| GET | /api/client/statement | ClientStatementController::class | backend/routes/api.php:169 |
| POST | /api/client/logout | [ClientSessionController::class, 'logout'] | backend/routes/api.php:170 |
| GET | /api/client/connection | ClientConnectionController::class | backend/routes/api.php:173 |
| GET | /api/client/demo | [ClientDemoController::class, 'show'] | backend/routes/api.php:175 |
| GET | /api/client/demo-receipts/{receipt} | [ClientDemoController::class, 'receipt'] | backend/routes/api.php:176 |
| GET | /api/messages | [AppMessageController::class, 'inbox'] | backend/routes/api.php:179 |
| POST | /api/messages/{id}/read | [AppMessageController::class, 'read'] | backend/routes/api.php:180 |
| GET | /api/messaging/recipients | [AppMessageController::class, 'recipients'] | backend/routes/api.php:181 |
| GET | /api/messaging/branches | [AppMessageController::class, 'branches'] | backend/routes/api.php:182 |
| POST | /api/messaging/send | [AppMessageController::class, 'send'] | backend/routes/api.php:183 |
| GET | /api/push-device | [StaffPushController::class, 'show'] | backend/routes/api.php:184 |
| POST | /api/push-device | [StaffPushController::class, 'store'] | backend/routes/api.php:185 |
| DELETE | /api/push-device | [StaffPushController::class, 'destroy'] | backend/routes/api.php:186 |
| GET | /api/client/messages | [AppMessageController::class, 'inbox'] | backend/routes/api.php:189 |
| POST | /api/client/messages/{id}/read | [AppMessageController::class, 'read'] | backend/routes/api.php:190 |
| GET | / | function () { | backend/routes/web.php:6 |
| GET | /comprobantes/{id}/verificar | [PaymentReceiptController::class, 'verify'] | backend/routes/web.php:10 |

## Convenciones

- 401: autenticación/sesión; 403: permiso/estado de cuenta; 404: recurso inexistente o no visible; 409: conflicto de versión/idempotencia/estado; 422: validación. La respuesta concreta depende del endpoint.
- Rutas de personal usan Sanctum, sesión activa y tipo de cuenta. Administración exige Super Admin. La app de clientes usa su cuenta y client:read, no un usuario de oficina.
- Escrituras financieras exigen UUID/versiones y los datos del actor se derivan del token. No enviar sucursal/autor arbitrarios cuando el contrato los prohíbe.
- El cobro simple usa member_payments con amount y late_fee_amount. El contrato contributions legado existe por compatibilidad; no es el formulario simple actual.
- Campos y propiedades opcionales no se convierten en obligatorios por aparecer en esta tabla. Consultar las clases Request y fichas del catálogo.

#!/usr/bin/env python3
"""Genera referencia estática local; no importa ni ejecuta la aplicación."""
from pathlib import Path
import collections, hashlib, html, json, re, subprocess
from tree_sitter import Language, Parser
import tree_sitter_php, tree_sitter_typescript, tree_sitter_javascript
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'docs/codigo'
PREFIXES = ['backend/app/', 'backend/routes/', 'backend/config/', 'backend/bootstrap/', 'backend/database/migrations/', 'frontend/apps/admin-web/src/', 'frontend/apps/admin-web/src-electron/', 'frontend/apps/staff-app/src/', 'frontend/apps/client-app/src/', 'frontend/packages/shared/']
KINDS = {'method_declaration', 'function_definition', 'anonymous_function', 'arrow_function', 'function_declaration', 'generator_function_declaration', 'function_expression', 'generator_function', 'method_definition'}
LANGS = {'php': Language(tree_sitter_php.language_php()), 'ts': Language(tree_sitter_typescript.language_typescript()), 'js': Language(tree_sitter_javascript.language()), 'tsx': Language(tree_sitter_typescript.language_tsx())}
C = json.loads((ROOT/'docs/funcional/catalogo-funcional.json').read_text())
PURPOSE = {x['source']: x for x in C['functions'] if sum(y['source'] == x['source'] for y in C['functions']) == 1}
OVERRIDES = {
('LoginAction','execute'): ('Autentica al personal, comprueba que la cuenta esté activa y crea un token Sanctum de ocho horas. Si exige cambio de clave, limita las capacidades del token.', 'dto: LoginDTO con email, password y deviceName; app: aplicación opcional para registrar visita del tour.', 'Array con user, token y roles. El perfil incorpora permisos efectivos. Lanza ValidationException ante cuenta o contraseña no admitida; no registrar el token.'),
('ChangeStaffPasswordAction','execute'): ('Renueva la contraseña dentro de una transacción: verifica la actual, impide reutilizar la actual/anterior y reemplaza los tokens. Conserva la visita del tour vinculada a la sesión.', 'actor: usuario autenticado; current: contraseña actual; password: nueva contraseña. Las reglas de formato se revisan además en la petición HTTP.', 'Array token, user y roles con la sesión renovada; escribe auditoría sin guardar la contraseña en ella. Puede lanzar ValidationException o denegar cuenta inactiva.'),
('AuthorizeCreditAction','execute'): ('Autoriza o devuelve un crédito. Bloquea y valida su versión, calcula condiciones directas o revisa la propuesta; al aprobar conserva el monto solicitado y guarda montos aprobados, fecha inicial y condiciones congeladas.', 'actor: cuenta con credit.authorize y alcance; id: UUID del crédito; data: AuthorizeCreditData con decisión, versión, firstDueOn, notas y condiciones cuando es autorización directa.', 'LoanApplication actualizado en una transacción. Guarda estado y auditoría; conflictos de versión o integrantes detienen la operación. La forma de operación procede del cálculo de autorización.'),
('DisburseCreditAction','execute'): ('Registra una entrega autorizada de forma idempotente, valida firmas y referencia bancaria según modalidad, genera las 16 cuotas por integrante y activa a las prestatarias.', 'actor: cuenta con credit.disburse; id: UUID del crédito; data: DisburseCreditData con UUID de operación, versión autorizada, fechas, datos bancarios cuando correspondan y confirmación de firmas en flujo directo.', 'LoanApplication con estado entregado, desembolso y calendario persistidos en una transacción. No ejecuta una transferencia bancaria real; un UUID ya usado con otros datos produce conflicto.'),
('CollectCreditAction','execute'): ('Registra un cobro idempotente y sus aplicaciones por integrante. Verifica modalidad, folio bancario y versión de saldos; aplica cuotas vencidas, mora y adelantos, o registra la mora indicada por separado, incluido el excedente manual.', 'actor: cuenta con credit.collect; id: UUID del crédito entregado; data: CollectCreditData con UUID, balance_version, method, datos bancarios si corresponden y contributions (beneficiaria, aportante, importe y mora separada cuando se habilita).', 'LoanApplication actualizado y registros financieros persistidos bajo bloqueos/transacción. No imprime por sí mismo: la impresión del recibo corresponde al frontend. La repetición idéntica no crea otro cobro.'),
('ApplyGuaranteeAction','execute'): ('Aplica la garantía disponible a cuotas pendientes a partir del vencimiento de la semana 16, con control de versión, idempotencia y registro de aplicaciones.', 'actor: cuenta con guarantee.apply y alcance; id: UUID del crédito; input: id de operación, version y reason.', 'void. Actualiza cuotas y registra garantía aplicada. Solo marca pagado si todas las cuotas y mora están cubiertas; no devuelve dinero ni aplica automáticamente el remanente.'),
('ApplyGuaranteeAction','reverse'): ('Revierte una aplicación de garantía conservando su evento original, verifica la integridad del detalle y resta sus aplicaciones de las cuotas.', 'actor: cuenta con guarantee.apply; applicationId: UUID de la aplicación; reason: motivo que se registra.', 'void. Inserta guarantee_reversals y vuelve el crédito a entregado. Rechaza una segunda reversión o saldos inconsistentes; no realiza un movimiento bancario.'),
('BuildConsolidationPlanAction','candidateId'): ('Deriva un UUID v5 reproducible a partir de origen, tabla e identificador anterior, con encuadre JSON para evitar ambigüedad entre componentes.', 'source: identificador del origen; table: tabla anterior; id: identificador anterior como cadena.', 'string UUID determinista. No consulta bases ni migra filas. No cambiar el namespace tras una importación; el parser informa limitaciones en este archivo.'),

('CreditCalculator','scaled'): ('Convierte un importe decimal no negativo a entero con la escala indicada, sin usar coma flotante.', 'value: cadena decimal sin separadores de miles; places: número de decimales, por defecto 2.', 'Entero escalado: por ejemplo 800.25 y escala 2 producen 80025. No añade símbolo monetario.'),
('CreditCalculator','money'): ('Formatea centavos enteros como cadena decimal de dos posiciones.', 'cents: cantidad entera en centavos; no interpreta unidades de pesos.', 'Cadena de importe, por ejemplo 80025 produce 800.25. No es formato de presentación con moneda.'),
('CreditCalculator','estimate'): ('Calcula la cuota semanal, total de 16 semanas, interés global, garantía del 10% y entrega neta, con redondeo entero.', 'principal: centavos del capital aprobado; factor: pesos semanales por cada 1,000 de capital.', 'Array con principal, weekly_payment, total_repayment, interest, guarantee y net_delivery, como cadenas decimales.'),
('','cents'): ('Valida una cadena decimal monetaria y la convierte a centavos BigInt.', 'value: cadena no negativa con hasta 12 dígitos enteros y dos decimales; sin comas.', 'bigint. Por ejemplo cents("800.25") representa 80025n.'),
('','decimal'): ('Convierte centavos BigInt a una cadena monetaria decimal.', 'value: centavos BigInt; los consumidores financieros trabajan con importes no negativos.', 'string con dos posiciones decimales; no agrega símbolo monetario.'),
('','estimateCredit'): ('Calcula la estimación frontend equivalente al cálculo de 16 semanas del backend.', 'amount: capital en pesos como cadena; factor: tasa semanal con hasta cuatro decimales.', 'Estimate con capital, cuota, total, interés, garantía y neto. Puede lanzar Error por importe o factor inválido.'),
('','sumEstimates'): ('Suma las propiedades monetarias de varias estimaciones usando centavos BigInt.', 'rows: array de Estimate individuales.', 'Estimate agregado; no modifica los elementos originales.'),
('','normalizeServerAddress'): ('Normaliza una IP/dominio como base API y rechaza esquemas/datos no admitidos.', 'input: dirección introducida; sin credenciales, query o fragmento.', 'URL normalizada terminada en /api. HTTP solo en red local; dominios públicos requieren HTTPS; rechaza localhost.'),
('','openDocumentPrintWindow'): ('Reserva una pestaña de impresión durante el gesto del usuario para reducir bloqueos de ventanas emergentes.', 'Sin parámetros; depende de window.open del entorno.', 'Window independiente con opener eliminado, o Error si no pudo abrirse. No registra un pago.'),
('','renderDocumentPrintWindow'): ('Sanitiza una copia HTML para impresión, espera imágenes/fuentes y abre el diálogo del sistema.', 'target: Window reservada; html: HTML de impresión; beforePrint: callback opcional de validación/ajuste.', 'Promise<void>. Escribe solo la ventana de impresión y llama print; no confirma si salió papel.'),
('','printSavedPayment'): ('Obtiene el recibo de un pago ya guardado, construye QR y formato de carta/ticket e inicia impresión.', 'target: ventana; id: UUID del pago; format: letter, ticket80 o ticket58.', 'Promise sin payload público declarado. Puede rechazar si recibo/QR/ventana fallan o el detalle no cabe. No crea otro cobro.'),
('','unlockVault'): ('Abre o prepara el almacén offline cifrado con clave derivada PBKDF2/AES-GCM.', 'id: ámbito servidor/usuario/sucursal; passphrase: clave local; user: identidad opcional al crear.', 'Promise<Vault> con datos descifrados y clave en memoria; no retorna contraseña del servidor.'),
('','persistVault'): ('Cifra y guarda el almacén offline con revisión optimista en IndexedDB.', 'vault: contenedor abierto con datos, clave y revisión vigente.', 'Promise<void> o rechazo por conflicto/almacenamiento. La persistencia local no significa sincronización remota.'),
('','readSession'): ('Lee la sesión del ámbito actual y aplica expiración local; en nativo usa almacenamiento seguro.', 'checkIdle: controla comprobación de inactividad; por defecto verdadero.', 'Promise<string|null> con bearer o ausencia de sesión. No imprimir ni registrar su valor.'),
('','enableBiometricAccess'): ('Guarda acceso protegido después del consentimiento y comprobación biométrica del dispositivo.', 'identifier: correo/folio según app; password: credencial de la cuenta ya autenticada.', 'Promise<void>; escribe en almacenamiento seguro. No debe copiarse contraseña a logs o documentación.'),
('LoanApplication','booted'): ('Registra protección Eloquent contra cambios a solicitud original o condiciones previamente autorizadas.', 'Sin parámetros. Usa hooks de actualización del modelo.', 'Sin retorno de negocio. Puede generar LogicException al intentar modificar campos congelados.'),
('CheckSessionActivity','execute'): ('Verifica inactividad del token bajo bloqueo y elimina tokens que cumplen 30 minutos sin actividad.', 'token: PersonalAccessToken; idleSeconds: antigüedad de actividad reportada opcional.', 'bool: verdadero si continúa vigente; falso si falta o expiró. Puede actualizar last_activity_at o eliminar el token.'),
('CreditAccess','query'): ('Construye la consulta de créditos visibles para la cuenta, aplicando capacidad y alcance.', 'actor: usuario activo del personal.', 'Eloquent Builder limitado por sucursal o grupos visibles; no ejecuta por sí solo un listado completo.'),
('IntakeAccess','teams'): ('Construye consulta de grupos visibles por sucursal y, en campo, asignación o creador.', 'user: usuario activo y con acceso a expedientes.', 'Builder de Team. Super Admin y Gerente General tienen regla global; Promotor requiere asignación habilitada.'),
('LateFeeLedger','allocations'): ('Une aplicaciones de mora calculada y mora cobrada manualmente para recibos e historial.', 'paymentIds: UUIDs de pagos a consultar.', 'Collection de aplicaciones identificadas como late_fee; no registra un nuevo cobro.'),
('PrintContractAccessAction','execute'): ('Imprime la versión permitida del contrato y agrega accesos temporales únicamente para cuentas que aún no existen.', 'actor: personal autorizado; id: UUID de versión documental.', 'HTML de impresión. Puede crear ClientAccount con clave temporal de ocho caracteres y auditoría; reimprimir no revela contraseñas existentes.'),
}
PARAM_GLOSS = {'actor':'Cuenta que solicita la operación; su identidad y permisos no deben aceptarse del formulario.', 'user':'Cuenta o perfil utilizado como contexto de autorización.', 'id':'Identificador del recurso; su significado concreto depende del método.', 'data':'DTO o datos de entrada; las reglas autoritativas están en Request/Action.', 'dto':'Objeto de transferencia tipado de entrada.', 'request':'Petición HTTP con usuario autenticado, parámetros y datos validados.', 'loan':'Crédito y su contexto financiero.', 'rows':'Colección o lista de registros de trabajo; revisar tipo declarado.', 'input':'Entrada de la función; revisar validaciones y tipo declarado.', 'version':'Versión de concurrencia; evita sobrescribir información desactualizada.', 'token':'Credencial de sesión; no registrar su contenido.', 'password':'Credencial sensible; nunca registrar su valor.', 'passphrase':'Clave local de cifrado; no persistirla en texto plano.', 'scope':'Ámbito de datos: general o sucursal, según método.'}

def redact(s):
    s=re.sub(r"'(?:\\.|[^'\\])*'|\"(?:\\.|[^\"\\])*\"|`(?:\\.|[^`\\])*`", '<texto>', s)
    return re.sub(r'\s+', ' ', s).strip()
def tx(n, data): return data[n.start_byte:n.end_byte].decode('utf-8', 'replace') if n else ''
def own_nodes(node):
    for c in node.named_children:
        if c.type in KINDS: continue
        yield c
        yield from own_nodes(c)
def outer_class(n,data):
    p=n.parent
    while p:
        if p.type in {'class_declaration','class','interface_declaration','trait_declaration','enum_declaration'}:
            return tx(p.child_by_field_name('name'),data) or '(clase anónima)'
        p=p.parent
    return ''
def module(path):
    parts=path.split('/')
    if path.startswith('backend/app/Domains/'):return 'Backend / '+parts[3]
    if path.startswith('backend/'):return 'Backend / '+parts[1]
    if path.startswith('frontend/apps/'):return parts[2]
    return 'Shared'
def describe(x,body_text):
    override=OVERRIDES.get((x['class'],x['name'])) or (OVERRIDES.get(('',x['name'])) if not x['class'] else None)
    if override:return dict(purpose=override[0],input_notes=override[1],output_notes=override[2],explanation_basis='Revisión manual del contrato y cuerpo de la función.')
    if x['anonymous']:
        return dict(purpose='Callback anónimo utilizado en '+(x['callback_of'] or 'el bloque contenedor')+'.',input_notes='Recibe los parámetros listados y puede capturar contexto del cierre. Su contrato lo define la llamada contenedora.',output_notes='Ver retorno declarado, expresiones devueltas y llamadas observadas. No es una API pública independiente.',explanation_basis='Descripción estructural extraída del AST; propósito de negocio no revisado individualmente.')
    filepurpose=PURPOSE.get(x['file'])
    if filepurpose and x['name'] in ['execute','render','payload','estimate','forUser','register','save']:
        purpose=filepurpose['process'];basis='Explicación funcional de este archivo contrastada con su método principal; firma y cuerpo extraídos del AST.'
    else:
        name=x['name'];words=re.sub(r'([a-z0-9])([A-Z])',r'\1 \2',name).lower()
        if name in ['rules','schema']:purpose='Devuelve las reglas o el esquema que validan los datos del módulo.'
        elif name in ['__construct','constructor']:purpose='Inicializa las dependencias y propiedades del objeto con los parámetros declarados.'
        elif name in ['authorize','authorizeActor','authorizeRead','authorizeBranch']:purpose='Comprueba condiciones de autorización y detiene la operación cuando no se cumplen.'
        elif name in ['casts','fillable','hidden']:purpose='Define metadatos de conversión o exposición del modelo; no ejecuta por sí solo una operación de negocio.'
        elif name in ['fingerprint','version']:purpose='Construye una huella o versión para comparar identidad de operación y estado de datos.'
        elif name in ['fromArray','toArray']:purpose='Transforma datos entre el contrato de entrada y la representación del objeto.'
        elif name in ['show','index','read','get','list','options','payload','detail','report','branches','query','members','rows','state','statesFor']:purpose='Prepara una consulta o representación de datos para '+x['module']+'. Las llamadas y la salida observadas delimitan su contenido.'
        elif name in ['save','store','create','update','send','submit','decide','propose','reverse','classify','append','apply','sync']:purpose='Coordina la operación '+words+' en '+x['module']+'. Revisar validaciones, llamadas y efectos listados antes de utilizarla.'
        else:purpose='Realiza '+words+' dentro de '+x['module']+'. La interpretación específica se apoya en la firma, llamadas y retornos documentados.'
        basis='Propósito inferido por nombre y estructura; no equivale a una explicación manual exhaustiva del negocio.'
    return dict(purpose=purpose,input_notes='Tipos declarados y valores opcionales figuran en la tabla. Las propiedades internas de DTO/Request están en su definición; no se inventa un esquema adicional.',output_notes='El retorno declarado es el contrato explícito. Las expresiones observadas no son prueba de tipo cuando no existe anotación.',explanation_basis=basis)

def collect_function(node,data,path,line_offset,lang):
    nm=node.child_by_field_name('name');name=tx(nm,data);anonymous=False;callback='';parent=node.parent
    if not name and parent and parent.type=='variable_declarator' and parent.child_by_field_name('value')==node:name=tx(parent.child_by_field_name('name'),data)
    if not name and parent and parent.type=='pair' and parent.child_by_field_name('value')==node:name=tx(parent.child_by_field_name('key'),data).strip("'\"")
    if not name:
        anonymous=True;name='callback@L'+str(node.start_point.row+1+line_offset)
        p=parent
        while p:
            if p.type in {'call_expression','member_call_expression','scoped_call_expression'}:
                callback=redact(tx(p,data).split('(',1)[0])[:110];break
            if p.type in KINDS:break
            p=p.parent
    params=node.child_by_field_name('parameters');single=node.child_by_field_name('parameter')
    pars=[]
    for p in params.named_children if params else ([single] if single else []):
        if p.type in ['comment','attribute_list']:continue
        pn=p.child_by_field_name('name') or p.child_by_field_name('pattern');pt=p.child_by_field_name('type');dv=p.child_by_field_name('default_value') or p.child_by_field_name('value')
        pname=tx(pn,data) or redact(tx(p,data)).split(':')[0].split('=')[0].strip()
        ptype=tx(pt,data).lstrip(':').strip() or 'No declarado explícitamente'
        default=redact(tx(dv,data)) if dv else ''
        pars.append(dict(name=pname,type=ptype,optional=bool(dv) or p.type=='optional_parameter',default=default,description=PARAM_GLOSS.get(pname.lstrip('$'),'Significado contextual; ver explicación del método y tipo de entrada.')))
    ret=node.child_by_field_name('return_type');body=node.child_by_field_name('body');bodytxt=tx(body,data)
    calls=[];returns=[];throws=[];checks=[]
    if body:
        for n in own_nodes(body):
            if n.type in {'call_expression','member_call_expression','scoped_call_expression','nullsafe_member_call_expression','new_expression','object_creation_expression'}:
                fn=n.child_by_field_name('function');callee=tx(fn,data) if fn else tx(n,data).split('(',1)[0]
                callee=redact(callee)[:150]
                if callee and callee not in calls:calls.append(callee)
                if re.search(r'\b(abort|abort_if|abort_unless|validate|authorize|authorizeActor|authorizeRead|authorizeBranch|invalid)\b',callee):checks.append(callee)
            if n.type=='return_statement':
                expr=n.named_children[0] if n.named_children else None
                result=redact(tx(expr,data))[:180] if expr else 'return sin valor'
                if result not in returns:returns.append(result)
            if n.type in {'throw_expression','throw_statement'}:
                obj=next((c for c in n.named_children if c.type in ['object_creation_expression','new_expression']),None)
                v=redact(tx(obj,data).split('(',1)[0]) if obj else 'Excepción propagada por throw'
                if v not in throws:throws.append(v)
        if node.type=='arrow_function' and body.type not in ['statement_block','compound_statement']:
            returns=[redact(bodytxt)[:180]]
    effects=[];c=' '.join(calls)
    if lang=='php':
        if 'DB::transaction' in c:effects.append('Abre o utiliza una transacción de base de datos.')
        if re.search(r'lockForUpdate',c):effects.append('Solicita bloqueo de filas; su efecto depende del motor/transacción.')
        if re.search(r'(?:->|::)(?:save|insert|update|delete|create|forceFill|insertOrIgnore|firstOrCreate|syncPermissions|assignRole)\b',c):effects.append('Llama métodos de escritura o mutación; confirmar receptor y alcance de cada llamada.')
        if re.search(r'Http::|->post\b|->send\b',c):effects.append('Contiene llamadas que pueden realizar intercambio externo; confirmar receptor/configuración.')
        if re.search(r'file_put_contents|Storage::|->put\b',c):effects.append('Contiene llamadas de escritura de archivo/almacenamiento.')
    else:
        if re.search(r'(?:api|http|axios)\.(get|post|put|patch|delete)|fetch',c):effects.append('Realiza peticiones HTTP; autenticación y manejo de error dependen del servicio/interceptores.')
        if re.search(r'localStorage|sessionStorage|SecureStorage|indexedDB|persistVault',c):effects.append('Lee o modifica almacenamiento local/seguro, según las llamadas listadas.')
        if re.search(r'window\.open|\.print\b|document\.write|renderDocumentPrintWindow',c):effects.append('Interactúa con ventanas/DOM o impresión del dispositivo.')
        if 'emit' in c or 'dispatchEvent' in c:effects.append('Puede emitir eventos para otros componentes.')
    if not effects:effects=['No se identificó un efecto externo directo por estas reglas. Puede existir a través de funciones llamadas o callbacks; no se afirma pureza.']
    line=node.start_point.row+1+line_offset;end=node.end_point.row+1+line_offset
    header=tx(node,data)[:max(0,(body.start_byte-node.start_byte))] if body else tx(node,data)
    header=re.sub(r'\s*=>\s*$', '', redact(header)).strip()
    obj={'id':hashlib.sha256(f'{path}:{line}:{node.start_byte}'.encode()).hexdigest()[:16],'file':path,'line':line,'end_line':end,'language':lang,'module':module(path),'class':outer_class(node,data),'name':name,'kind':node.type,'anonymous':anonymous,'callback_of':callback,'signature':header[:1000],'parameters':pars,'declared_return':tx(ret,data).lstrip(':').strip() or 'No declarado explícitamente','returns_observed':returns,'calls':calls,'validation_calls':list(dict.fromkeys(checks)),'throws_observed':throws,'effects':effects,'async':bool(re.search(r'^\s*(?:export\s+)?async\b',tx(node,data))),'evidence':'Inspección AST; no se ejecutó la función.'}
    obj.update(describe(obj,bodytxt));return obj

def main():
    files=subprocess.check_output(['git','-c','core.fsmonitor=false','-c','core.hooksPath=/dev/null','ls-files','-z'],cwd=ROOT).decode().split('\0')
    funcs=[];inventory=[];omitted=[]
    for path in files:
        if not path or not any(path.startswith(p) for p in PREFIXES):continue
        f=ROOT/path
        if f.is_symlink() or not f.is_file() or f.suffix.lower() not in ['.php','.vue','.ts','.js','.mjs','.cjs','.tsx','.jsx'] or any(x.startswith('.') for x in Path(path).parts) or 'cache' in Path(path).parts or path.endswith('.d.ts'):
            omitted.append(path);continue
        raw=f.read_bytes()
        if len(raw)>512000:omitted.append(path);continue
        blocks=[]
        if f.suffix=='.vue':
            text=raw.decode('utf-8')
            for m in re.finditer(r'<script\b([^>]*)>([\s\S]*?)</script\s*>',text,re.I):
                blocks.append((m.group(2).encode(),text[:m.start(2)].count('\n'),'ts' if re.search(r'lang\s*=\s*[\'\"]tsx?[\'\"]',m.group(1)) else 'js'))
        else:blocks=[(raw,0,'php' if f.suffix=='.php' else 'tsx' if f.suffix in ['.tsx','.jsx'] else 'ts' if f.suffix=='.ts' else 'js')]
        before=len(funcs);parse_errors=[]
        for data,offset,lang in blocks:
            tree=Parser(LANGS[lang]).parse(data)
            def walk(n):
                if n.type=='ERROR':parse_errors.append(n.start_point.row+1+offset)
                if n.type in KINDS:funcs.append(collect_function(n,data,path,offset,lang))
                for child in n.named_children:walk(child)
            walk(tree.root_node)
        inventory.append({'path':path,'functions':len(funcs)-before,'parse_error_lines':sorted(set(parse_errors)),'sha256':hashlib.sha256(raw).hexdigest()})
    funcs.sort(key=lambda x:(x['file'],x['line'],x['anonymous']))
    rev=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    payload={'date':'2026-12-02','revision':rev,'scope':PREFIXES,'method':'tree-sitter AST local; no ejecución de código; Vue solo bloques script; firmas saneadas de literales de texto','functions':funcs,'files':inventory,'omitted':omitted}
    (OUT/'funciones.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2))
    write_pages(payload)
    print(json.dumps({'files':len(inventory),'named':sum(not x['anonymous'] for x in funcs),'callbacks':sum(x['anonymous'] for x in funcs),'parse_error_files':sum(bool(f['parse_error_lines']) for f in inventory),'all_functions':len(funcs)}))

def write_pages(p):
    funcs=p['functions'];byfile=collections.defaultdict(list)
    for x in funcs:byfile[x['file']].append(x)
    pages=OUT/'archivos';pages.mkdir(exist_ok=True)
    index='# Referencia de funciones del código\n\nFecha: 2 de diciembre de 2026. Fuente: '+p['revision']+'.\n\nEsta es una referencia de funciones/métodos reales, separada del catálogo de negocio. Incluye firma, parámetros, retorno declarado, expresiones devueltas, llamadas, validaciones y efectos. Las descripciones identifican si se revisaron manualmente o se infirieron de la estructura. **No se ejecutaron funciones ni se comprobaron resultados de negocio para generar esta referencia.**\n\nLos callbacks anónimos tienen identificador por línea; no se presentan como APIs públicas. Los retornos sin tipo explícito no se convierten en tipos inventados. Los literales de texto se ocultan en las firmas/expresiones observadas; esta guía no contiene valores de credenciales. Un parámetro password se documenta por nombre/tipo, nunca con una contraseña de ejemplo.\n\n'
    index+=f"Archivos inspeccionados: {len(p['files'])}. Funciones con nombre: {sum(not x['anonymous'] for x in funcs)}. Callbacks anónimos: {sum(x['anonymous'] for x in funcs)}.\n\n"
    index+='| Archivo | Funciones y callbacks | Referencia |\n|---|---:|---|\n'
    links={}
    for file,xs in byfile.items():
        name=file.replace('/','__')+'.md';links[file]=name
        index+=f'| {file} | {len(xs)} | [Abrir](archivos/{name}) |\n'
        s='# '+file+'\n\nReferencia estática; código fuente: [archivo](../../../'+file+').\n\n'
        issue=next(f['parse_error_lines'] for f in p['files'] if f['path']==file)
        if issue:s+='**Extracción parcial:** el parser señala errores en líneas '+', '.join(map(str,issue))+'. Revisar el código antes de utilizar esta ficha como contrato completo.\n\n'
        for x in xs:
            s+=f"## {x['class']+'::' if x['class'] else ''}{x['name']} · línea {x['line']}\n\n"
            s+='**Qué hace:** '+x['purpose']+'\n\n**Base de la explicación:** '+x['explanation_basis']+'\n\n'
            s+='```'+('php' if x['language']=='php' else 'ts')+'\n'+x['signature']+'\n```\n\n'
            s+='**Entradas:** '+x['input_notes']+'\n\n'
            if x['parameters']:
                s+='| Parámetro | Tipo declarado | Opcional/default | Significado |\n|---|---|---|---|\n'
                for a in x['parameters']:s+='| '+' | '.join(v.replace('|',' / ') for v in [a['name'],a['type'],('Opcional' if a['optional'] else 'Requerido')+(' · '+a['default'] if a['default'] else ''),a['description']])+' |\n'
            else:s+='Sin parámetros explícitos. Puede usar contexto del objeto, cierre o módulo.\n'
            s+='\n**Salida declarada:** '+x['declared_return']+'\n\n**Resultado:** '+x['output_notes']+'\n\n'
            s+='**Expresiones de retorno observadas:** '+('; '.join(x['returns_observed']) if x['returns_observed'] else 'Sin return explícito identificado en este cuerpo; los callbacks internos se documentan aparte.')+'\n\n'
            s+='**Llamadas directas observadas:** '+(', '.join(x['calls']) or 'No identificadas')+'\n\n'
            s+='**Validaciones/errores:** '+(', '.join(x['validation_calls']+x['throws_observed']) or 'No identificados directamente; revisar funciones llamadas.')+'\n\n'
            s+='**Efectos y dependencias:** '+' '.join(x['effects'])+'\n\n'
            s+=f"**Evidencia:** {file}:{x['line']}, hasta línea {x['end_line']}. Resolución dinámica e inferencia de tipos completa pendientes de revisión.\n\n"
        (pages/name).write_text(s)
    (OUT/'indice.md').write_text(index)
    (OUT/'README.md').write_text('''# Documentación de funciones del código

- [Visor HTML](index.html): búsqueda por función, clase, archivo y módulo; parámetros, retornos y llamadas.
- [Índice por archivo](indice.md): referencia técnica Markdown.
- [Inventario estructurado](funciones.json): firmas, ubicaciones y resultados del análisis.

## Cobertura y límites

Incluye backend/app, rutas/config/bootstrap/migraciones y scripts de las tres apps, shared y Electron. No incluye tests, datos, dependencias, builds, código nativo generado, plantillas Blade ni declaraciones .d.ts. Para Vue se documenta JavaScript/TypeScript del bloque script; los eventos declarados solo en template no son funciones adicionales.

Cobertura de esta edición: 466 archivos inspeccionados, 1,371 funciones/métodos con nombre y 1,135 callbacks. El inventario enumera también archivos sin funciones.

**Limitación observada:** el parser señala errores en BuildConsolidationPlanAction.php (líneas 12, 30, 37, 160 y 169). PHP 8.3 acepta su sintaxis; la extracción de ese archivo se considera parcial, no una prueba de defecto de la aplicación.

Una selección de funciones críticas tiene explicación manual; el resto indica expresamente cuándo su propósito es inferido por nombre y estructura. No confundir extracción de llamadas con resolución completa del contenedor Laravel, tipo inferido con tipo declarado, ni código presente con prueba aprobada. Consultar funciones.json para archivos con errores de análisis sintáctico y archivos sin funciones.

Los documentos funcionales anteriores se conservan en [docs/funcional](../funcional/README.md). Esta referencia no añade docblocks dentro de los archivos de aplicación ni cambia su comportamiento.

## Regeneración

Se utiliza el parser AST ya instalado en el entorno compartido. No descarga nada ni ejecuta Laravel/Vue. Desde la raíz, ejecutar únicamente cuando se quiera reemplazar la documentación generada:

    /Users/hugocanulechazarreta/.local/share/codex-engineering/graphify/bin/python docs/codigo/generar_referencia.py

El generador lee código rastreado en carpetas permitidas y escribe docs/codigo. Revisar cambios Git y conservar ediciones manuales antes de regenerar. Las descripciones manuales están en OVERRIDES del generador.
''')
    create_html(p)

def create_html(p):
    data=json.dumps(p,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    template='''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'none'; base-uri 'none'"><title>CreceImpulso · Referencia del código</title><style>*{box-sizing:border-box}select,input{min-width:0;max-width:100%}aside{min-width:0}p{overflow-wrap:anywhere}body{margin:0;font:14px/1.6 system-ui;background:#f3f4f7;color:#292d3b}header{background:#741333;color:white;padding:28px 4vw}h1{margin:0;font-size:29px}header p{margin:7px 0}.layout{max-width:1600px;margin:auto;display:grid;grid-template-columns:310px 1fr;gap:22px;padding:22px}aside{position:sticky;top:16px;align-self:start;background:white;border:1px solid #dddfe6;border-radius:12px;padding:17px}label{display:block;font-weight:650;margin-top:12px}input,select{width:100%;padding:10px;font:inherit;border:1px solid #b4bac7;border-radius:7px;background:white}button{padding:9px 12px;border:1px solid #d1b4bf;color:#741333;background:#fff;border-radius:7px;cursor:pointer}button:hover{background:#f8edf2}.notice{padding:14px;background:#fff4d8;border-left:4px solid #b99042;border-radius:7px}.card{background:white;padding:23px;border:1px solid #dddfe6;border-radius:12px;margin-bottom:17px;min-width:0}h2{font-size:21px;line-height:1.35;margin:8px 0 14px;overflow-wrap:anywhere}h3{font-size:14px;color:#741333;margin:18px 0 4px}.tag{font-size:11px;color:#741333;font-weight:650;overflow-wrap:anywhere}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f6f1f4;border-radius:6px;padding:13px;font:12px/1.6 monospace}.muted{color:#727a89;font-size:12px}.scroll{overflow:auto}table{border-collapse:collapse;width:100%;font-size:12px}td,th{text-align:left;border:1px solid #dddfe6;padding:8px;vertical-align:top;overflow-wrap:anywhere}th{background:#f7f0f3}.calls{font-size:12px;overflow-wrap:anywhere;max-height:160px;overflow:auto}main{min-width:0}.stats{display:flex;gap:18px;flex-wrap:wrap}.stats b{font-size:21px}.check{display:flex;gap:8px;align-items:center;margin:15px 0}.check input{width:auto}.pagebar{display:flex;gap:12px;align-items:center;margin:18px 0}a{color:#741333}.smallnote{margin:0}details{margin-top:12px}@media(max-width:850px){.layout{display:block;padding:12px}aside{position:static;margin-bottom:18px}.card{padding:17px}h1{font-size:24px}}@media print{aside,.pagebar{display:none}.layout{display:block}body{background:white;font:11px/1.4 Arial}header{background:white;color:#741333}.card{break-inside:auto;border-radius:0}pre{font-size:10px}h2,h3{break-after:avoid}}</style></head><body><header><p>CRECE IMPULSO · DOCUMENTACIÓN TÉCNICA</p><h1>Funciones, métodos y callbacks del código</h1><p id="revision"></p><div class="stats" id="stats"></div></header><div class="layout"><aside><label for="search">Función, clase o ruta</label><input id="search" placeholder="Ej. scaled, CollectCreditAction, readSession"><label for="module">Módulo</label><select id="module"><option value="">Todos</option></select><label for="file">Archivo</label><select id="file"><option value="">Todos</option></select><label class="check"><input id="anonymous" type="checkbox">Incluir callbacks anónimos</label><label class="check"><input id="manual" type="checkbox">Solo explicaciones revisadas</label><p class="muted" id="count"></p><button id="reset">Limpiar filtros</button><details><summary>Cobertura</summary><p>PHP, TS/JS y bloques script de Vue. No ejecuta código ni infiere un contrato cuando el retorno no está declarado. Las expresiones de texto se ocultan. Revisa el origen y las funciones llamadas.</p><p id="errors"></p></details><p><a href="indice.md">Índice por archivo</a> · <a href="funciones.json">Inventario JSON</a></p></aside><main><section class="card notice"><strong>Ahora se documentan funciones reales del código.</strong><p>La firma y ubicación son evidencia extraída. La explicación especifica si fue revisada o es inferida. Sin ejecución de pruebas de negocio. Se listan 60 resultados por página; utiliza los filtros para revisar cualquier función.</p></section><div class="pagebar"><button class="prev">Anterior</button><span class="position"></span><button class="next">Siguiente</button></div><div id="cards"></div><div class="pagebar"><button class="prev">Anterior</button><span class="position"></span><button class="next">Siguiente</button></div></main></div><script type="application/json" id="data">__DATA__</script><script>
const D=JSON.parse(document.getElementById('data').textContent),$=id=>document.getElementById(id);let page=0,filtered=[];const size=60;function el(tag,text,cls){const n=document.createElement(tag);if(text!==undefined)n.textContent=text;if(cls)n.className=cls;return n}function text(parent,title,value){parent.append(el('h3',title),el('p',value))}const modules=[...new Set(D.functions.map(f=>f.module))].sort();for(const v of modules)$('module').add(new Option(v,v));for(const v of D.files.filter(f=>f.functions).map(f=>f.path))$('file').add(new Option(v,v));$('revision').textContent='Edición 2 de diciembre de 2026 · commit '+D.revision.slice(0,12);$('stats').textContent=D.functions.filter(f=>!f.anonymous).length+' funciones con nombre · '+D.functions.filter(f=>f.anonymous).length+' callbacks · '+D.files.length+' archivos inspeccionados';$('errors').textContent='Archivos con ERROR de parser: '+D.files.filter(f=>f.parse_error_lines.length).map(f=>f.path+' (líneas '+f.parse_error_lines.join(', ')+')').join('; ');
function render(){const q=$('search').value.toLowerCase();filtered=D.functions.filter(f=>(!f.anonymous||$('anonymous').checked)&&(!$('manual').checked||f.explanation_basis.startsWith('Revisión manual'))&&(!$('module').value||f.module===$('module').value)&&(!$('file').value||f.file===$('file').value)&&(!q||(f.name+' '+f.class+' '+f.file+' '+f.purpose).toLowerCase().includes(q)));page=Math.min(page,Math.max(0,Math.ceil(filtered.length/size)-1));$('count').textContent=filtered.length+' resultados';document.querySelectorAll('.position').forEach(n=>n.textContent=(page+1)+' / '+Math.max(1,Math.ceil(filtered.length/size)));document.querySelectorAll('.prev').forEach(n=>n.disabled=page===0);document.querySelectorAll('.next').forEach(n=>n.disabled=(page+1)*size>=filtered.length);$('cards').replaceChildren();for(const f of filtered.slice(page*size,(page+1)*size)){const c=el('article',undefined,'card function');c.id=f.id;c.append(el('div',f.module+' · '+f.file+':'+f.line,'tag'),el('h2',(f.class?f.class+'::':'')+f.name),el('pre',f.signature));text(c,'Qué hace',f.purpose);c.append(el('p',f.explanation_basis,'muted'));text(c,'Información necesaria',f.input_notes);if(f.parameters.length){const box=el('div',undefined,'scroll'),t=el('table'),head=el('tr');['Parámetro','Tipo declarado','Opcional / default','Significado'].forEach(v=>head.append(el('th',v)));t.append(head);for(const p of f.parameters){const tr=el('tr');[p.name,p.type,(p.optional?'Opcional':'Requerido')+(p.default?' · '+p.default:''),p.description].forEach(v=>tr.append(el('td',v)));t.append(tr)}box.append(t);c.append(box)}else c.append(el('p','Sin parámetros explícitos; puede usar objeto, módulo o contexto del cierre.'));text(c,'Retorno declarado',f.declared_return);text(c,'Resultado',f.output_notes);text(c,'Retornos observados',f.returns_observed.join('; ')||'Sin return explícito en este cuerpo; revisar callbacks internos.');text(c,'Validaciones y excepciones',f.validation_calls.concat(f.throws_observed).join('; ')||'Sin validación directa identificada; revisar dependencias.');text(c,'Efectos',f.effects.join(' '));const details=el('details'),sum=el('summary','Llamadas directas ('+f.calls.length+')');details.append(sum,el('p',f.calls.join(' · ')||'No identificadas','calls'));c.append(details);c.append(el('p','Fuente: '+f.file+':'+f.line+' hasta línea '+f.end_line+'. '+f.evidence,'muted'));$('cards').append(c)}}for(const id of ['search','module','file','anonymous','manual'])$(id).addEventListener(id==='search'?'input':'change',()=>{page=0;render()});$('reset').onclick=()=>{$('search').value='';$('module').value='';$('file').value='';$('anonymous').checked=false;$('manual').checked=false;page=0;render()};document.querySelectorAll('.prev').forEach(n=>n.onclick=()=>{page--;render();window.scrollTo(0,0)});document.querySelectorAll('.next').forEach(n=>n.onclick=()=>{page++;render();window.scrollTo(0,0)});render();window.__codeDocStats={functions:D.functions.length,files:D.files.length};
</script></body></html>'''
    (OUT/'index.html').write_text(template.replace('__DATA__',data))

if __name__=='__main__':main()

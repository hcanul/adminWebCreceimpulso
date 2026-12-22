const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
(async()=>{const browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_PATH?{executablePath:process.env.CHROMIUM_PATH}:{channel:'chrome'})});try{
for(const app of ['admin-web','staff-app'])for(const method of ['cash_branch','bank_deposit']){
 const context=await browser.newContext({viewport:{width:390,height:960}}),page=await context.newPage();page.setDefaultTimeout(15000);const errors=[];page.on('pageerror',e=>errors.push(e.message));let payment=null,decision=null,paymentPosts=0,receiptFailure=false; const popups=[]; page.on('popup', p=>popups.push(p));
 const members=['María López','Ana Pérez','Rosa Díaz'].map((name,i)=>({client_id:`client-${i}`,name,folio:`CLI-${i}`,balance:'12880.00',installment_balance:'12800.00',installment_due:'800.00',late_fee_balance:'80.00',late_fee_paid:'0.00',due:'880.00',overdue:'0.00',days_overdue:0,weekly_payment:'800.00',suggested_payment:'800.00'}));
 const rate={id:'rate',name:'Cobre',rate_factor:'80.0000',terms_hash:'a'.repeat(64),is_active:true,min_amount:null,max_amount:null};
 const loan={id:'loan',folio:'CRE-DEMO',status:'entregado',requested_at:'2026-11-27T16:00:00Z',authorization_version:0,total_requested:'30000.00',total_approved:'30000.00',repayment_method:method,disbursement_method:method,team:{name:'Grupo DEMO'},branch:{name:'Carrillo'},request_snapshot:{workflow:'direct',weeks:16,members:members.map(m=>({...m,role_in_group:'integrante',amount_requested:'10000.00'})),totals:{principal:'30000.00'}}};
 let data={status:'entregado',as_of:'2026-12-01',balance_version:'a'.repeat(64),members,payments:{data:[],current_page:1,last_page:2,total:21}};
 await context.addInitScript(()=>{window.print=()=>{window.printCalls=(window.printCalls||0)+1;};});
 await page.addInitScript(()=>{localStorage.setItem('access_token','__q_strn|999|fixture');sessionStorage.setItem('crece.staff.session','999|fixture');});
 const root=path.resolve(__dirname,`../../${app}/dist/spa`);
 await page.route('**/*',async route=>{const req=route.request(),url=new URL(req.url());if(url.pathname.includes('/api/')){
  if(req.method()==='OPTIONS')return route.fulfill({status:204,headers:{'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'*','Access-Control-Allow-Methods':'*'}});
  const p=url.pathname.split('/api/')[1];let body={show:false};
  if(p==='me')body={id:'user',name:'Caja DEMO',is_active:true,roles:[{name:'Super Admin'}],permissions:[],password_change_required:false};
  else if(p==='credit/applications/loan')body=loan;
  else if(p==='credit/rates')body={data:[rate]};
  else if(p.endsWith('/authorization')){if(req.method()==='POST'){decision=req.postDataJSON();loan.status='aprobado';loan.authorization_version++;}body={status:loan.status==='pendiente'?'pending_authorization':'authorized',version:loan.authorization_version,proposal:null,history:[]};}
  else if(p.startsWith('credit/receipts/')&&receiptFailure)return route.fulfill({status:503,contentType:'application/json',headers:{'Access-Control-Allow-Origin':'*'},body:JSON.stringify({message:'Servicio de comprobantes no disponible'})});
  else if(p.startsWith('credit/receipts/'))body={id:payment.id,folio:'REC-DEMO',credit_folio:'CRE-DEMO',amount:'1330.00',installment_amount:'1300.00',late_fee_amount:'30.00',received_on:'2026-12-01',method,status:'registered',actor_name:'Caja DEMO',verification_url:'https://pruebas.creceimpulso.com/verificar/demo',allocations:[{payer:'María López',beneficiary:'María López',number:1,due_on:'2026-12-01',amount:'500.00'}]};
  else if(p.endsWith('/payments')){
   if(req.method()==='POST'){paymentPosts++;payment=req.postDataJSON();data={...data,members:members.map(m=>({...m,suggested_payment:'0.00',late_fee_balance:'0.00'}))};}
   else {
    data.payments.current_page=Number(url.searchParams.get('page')||1);
    if(data.payments.current_page===2 && data.balance_version==='a'.repeat(64)){
     data.balance_version='b'.repeat(64);
     Object.assign(members[0],{late_fee_balance:'0.00',late_fee_paid:'80.00',balance:'12800.00',due:'800.00'});
    }else if(data.payments.current_page===2){
     data.balance_version='c'.repeat(64);
     Object.assign(members[0],{installment_balance:'12600.00',installment_due:'600.00',suggested_payment:'600.00',balance:'12600.00',due:'600.00'});
    }
   }
   body=data;
  }
  return route.fulfill({status:200,contentType:'application/json',headers:{'Access-Control-Allow-Origin':'*'},body:JSON.stringify(body)});
 }const f=path.join(root,url.pathname==='/'||url.pathname==='/admin/'?'index.html':url.pathname.replace(/^\/admin\//,''));if(fs.existsSync(f)&&fs.statSync(f).isFile())return route.fulfill({path:f});return route.abort();});
 await page.goto('http://127.0.0.1:9137/#/cobros/loan');
 await page.getByLabel('Importe de María López (MXN)',{exact:true}).waitFor().catch(async e=>{console.log('BODY',await page.locator('body').innerText());console.log('ERRORS',errors);throw e;});assert.equal(await page.getByLabel('Importe de María López (MXN)').inputValue(),'800.00');assert.equal(await page.getByLabel('Total por cobrar (MXN)').inputValue(),'2640.00');
 assert.equal(await page.getByLabel('Folio del ticket bancario').count(),method==='bank_deposit'?1:0);
 // Otra caja cubrió la mora mientras se consultaba el historial.
 const historyPage=async n=>{
  const response=page.waitForResponse(r=>r.url().includes('/payments?page='+n));
  await page.locator('.q-pagination').getByText(String(n),{exact:true}).click();
  await response;
  await page.locator('.q-linear-progress').waitFor({state:'hidden'});
 };
 await historyPage(2);
 assert.equal(await page.getByLabel('Mora de María López (MXN)').inputValue(),'0.00',app+' conserva una mora ya cubierta');
 assert.equal(await page.getByLabel('Total por cobrar (MXN)').inputValue(),'2560.00');
 await page.getByLabel('Importe de María López (MXN)').fill('500');
 await historyPage(1);
 assert.equal(await page.getByLabel('Importe de María López (MXN)').inputValue(),'500');
 await historyPage(2);
 assert.equal(await page.getByLabel('Importe de María López (MXN)').inputValue(),'500');
 const confirmPayment=page.getByRole('button',{name:'Confirmar cobro'});
 assert.ok(await confirmPayment.isDisabled());
 await page.getByRole('button',{name:'Actualizar importes'}).click();
 assert.equal(await page.getByLabel('Importe de María López (MXN)').inputValue(),'600.00');
 assert.ok(await confirmPayment.isEnabled());
 assert.equal(paymentPosts,0);
 await page.getByLabel('Importe de María López (MXN)').fill('500');await page.getByLabel('Importe de Rosa Díaz (MXN)').fill('0');await page.getByLabel('Mora de María López (MXN)').fill('30');await page.getByLabel('Mora de Ana Pérez (MXN)').fill('0');await page.getByLabel('Mora de Rosa Díaz (MXN)').fill('0');
 await page.waitForFunction(()=>document.querySelector('input[aria-label="Total por cobrar (MXN)"]').value==='1330.00');
 if(method==='bank_deposit'){await page.getByLabel('Banco del depósito o transferencia').fill('Banco DEMO');await page.getByLabel('Folio del ticket bancario').fill('FOLIO-001');await page.getByLabel('Fecha del depósito',{exact:true}).fill('2026-12-01');}
 if(app==='admin-web'&&method==='bank_deposit'){await page.getByLabel('Formato del comprobante',{exact:true}).click();await page.getByRole('option',{name:'Ticket · 80 mm',exact:true}).click();}
 await page.screenshot({path:`/tmp/crece-modalities-${app}-${method}.png`,fullPage:true});assert.equal(await page.getByRole('checkbox').count(),0);assert.equal(await page.getByLabel('Quién aporta',{exact:true}).count(),0);assert.equal(await page.getByRole('button',{name:'Agregar aportación',exact:true}).count(),0);
 const buttons=await page.getByRole('button').allTextContents();const submitName=buttons.find(t=>/Registrar cobro|Registrar pago|Confirmar cobro/.test(t));assert.ok(submitName,buttons.join(','));await page.getByRole('button',{name:/Confirmar cobro/}).click();await page.getByRole('button',{name:'Sí, registrar cobro',exact:true}).click();
 await page.waitForFunction(()=>document.querySelector('input[aria-label="Total por cobrar (MXN)"]').value==='0.00');
 if(app==='admin-web'){await page.waitForFunction(()=>!document.querySelector('button[type=submit]')?.disabled);const popup=popups[0];assert.ok(popup,'Confirmación abre impresión');await popup.waitForFunction(()=>window.printCalls===1);assert.match(await popup.locator('body').innerText(),/REC-DEMO/);assert.equal(await popup.locator('.copy').count(),method==='cash_branch'?2:1);assert.match(await popup.locator('style').allTextContents().then(x=>x.join('')),method==='cash_branch'?/letter portrait/:/80mm/);await popup.close();await page.getByLabel('Formato del comprobante',{exact:true}).click();await page.getByRole('option',{name:'Ticket · 58 mm',exact:true}).click();assert.equal(await page.evaluate(()=>localStorage.getItem('crece.receipts.print.format.v1')),'ticket58');await page.getByRole('button',{name:'Seleccionar impresora / reimprimir último comprobante',exact:true}).click();await page.waitForTimeout(500);const again=popups[1];await again.waitForFunction(()=>window.printCalls===1);assert.match(await again.locator('style').allTextContents().then(x=>x.join('')),/58mm/);assert.equal(paymentPosts,1,'Reimprimir no duplica cobro');await again.close();receiptFailure=true;await page.getByRole('button',{name:'Seleccionar impresora / reimprimir último comprobante',exact:true}).click();await page.getByText('El cobro ya está guardado; usa reimprimir sin registrar otro cobro.',{exact:false}).waitFor();assert.equal(paymentPosts,1,'Falla de impresión conserva un solo cobro');receiptFailure=false;}
 assert.equal(payment.balance_version,'c'.repeat(64));
 assert.equal(payment.amount,'1330.00');assert.equal(payment.method,method);assert.equal(payment.member_payments.length,2);assert.equal(payment.member_payments[0].amount,'500.00');assert.equal(payment.member_payments[0].late_fee_amount,'30.00');assert.equal(payment.confirmed,undefined);assert.equal(payment.contributions,undefined);assert.equal(payment.bank_reference,method==='bank_deposit'?'FOLIO-001':null);
 // Defaults are not unsaved user edits, so moving to the authorization screen needs no discard prompt.
 await page.locator('.swal2-toast').waitFor({state:'hidden'});loan.status='pendiente';loan.total_approved=null;
 await page.goto('http://127.0.0.1:9137/#/solicitudes-credito/loan');
 await page.getByLabel('Monto otorgado a María López (MXN)').waitFor().catch(async e=>{console.log('AUTH',await page.locator('body').innerText());throw e;});assert.match(await page.locator('body').innerText(),/27\/11\/2026/);
 const mode=page.getByLabel('Forma de pago semanal *',{exact:true});await mode.click();await page.getByRole('option',{name:method==='cash_branch'?'Efectivo en sucursal':'Depósito bancario',exact:true}).last().click();assert.equal(await page.getByLabel('Forma de desembolso',{exact:true}).inputValue(),method==='cash_branch'?'Efectivo en sucursal':'Depósito bancario');
 await mode.click();assert.equal(await page.getByRole('option',{name:'Transferencia bancaria',exact:true}).count(),0);await page.keyboard.press('Escape');
 await page.getByLabel('Tasa de interés común *',{exact:true}).click();await page.getByRole('option',{name:'Cobre',exact:true}).last().click();await page.getByLabel('Fecha del primer pago *',{exact:true}).fill(new Date(Date.now()+7*86400000).toISOString().slice(0,10));await page.getByRole('button',{name:'Autorizar crédito',exact:true}).click();await page.getByRole('button',{name:'Sí, autorizar',exact:true}).click();await page.getByRole('heading',{name:'Condiciones autorizadas',exact:true}).waitFor();assert.equal(decision.repayment_method,method);assert.equal(decision.disbursement_method,method);assert.deepEqual(errors,[]);
 console.log(`PASS ${app} ${method}: nombres/importes precargados, abono parcial/cero, total automático, folio condicional, fecha de solicitud y modalidades vinculadas.`);await context.close();
}}finally{await browser.close();}})().catch(e=>{console.error(e.stack);process.exitCode=1});

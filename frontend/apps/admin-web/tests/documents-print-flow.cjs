const {chromium}=require(process.env.PLAYWRIGHT_MODULE || 'playwright');const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
(async()=>{const browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_PATH ? {executablePath:process.env.CHROMIUM_PATH} : {channel:'chrome'})});try{
 const page=await browser.newPage();page.setDefaultTimeout(15000);const errors=[];page.on('pageerror',e=>errors.push(e.message));const root=path.resolve(__dirname,'../dist/spa');
 const id='11111111-1111-4111-8111-111111111111',doc='22222222-2222-4222-8222-222222222222';let prints=0,fail=false;
 const html='<html><head><title>Contrato DEMO</title><style>@page{size:letter}</style></head><body><h1>Contrato de prueba</h1><p id="clause">Texto contractual intacto.</p></body></html>';
 await page.addInitScript(()=>localStorage.setItem('access_token','__q_strn|999|test'));
 await page.route('**/*',async route=>{const req=route.request(),u=new URL(req.url());if(u.pathname.includes('/api/')){let body={};const p=u.pathname.split('/api/')[1];
  if(req.method()==='OPTIONS')return route.fulfill({status:204,headers:{'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'*','Access-Control-Allow-Methods':'*'}});
  if(p==='me')body={id:'staff',name:'Gerente DEMO',email:'demo@example.invalid',is_active:true,roles:[{name:'Super Admin'}],permissions:[]};
  else if(p==='onboarding/admin-web/start')body={show:false};
  else if(p.startsWith('documents/sources/'))body={source_version:1,can_issue:true,documents:[{id:doc,kind:'contract_reference',source_version:1,template_version:1,actor_name:'Gerente DEMO',created_at:'2026-12-01',signed_files:[]}]};
  else if(p===`documents/versions/${doc}`)body={html,sha256:'a'.repeat(64)};
  else if(p===`documents/versions/${doc}/print`){prints++;if(fail)return route.fulfill({status:404,contentType:'application/json',headers:{'Access-Control-Allow-Origin':'*'},body:JSON.stringify({message:'Documento no disponible'})});await new Promise(r=>setTimeout(r,80));body={html:html.replace('</body>','<section id="temporary">CLAVE FICTICIA PARA PRUEBA</section></body>')};}
  return route.fulfill({status:200,contentType:'application/json',headers:{'Access-Control-Allow-Origin':'*'},body:JSON.stringify(body)});
 }
 const file=path.join(root,u.pathname.replace(/^\/admin\//,'')||'index.html');if(fs.existsSync(file)&&fs.statSync(file).isFile())return route.fulfill({path:file});return route.abort();});
 await page.goto(`http://127.0.0.1:9139/admin/#/documentos/credit/${id}`);
 await page.getByRole('button',{name:'Ver e imprimir',exact:true}).click();await page.frameLocator('iframe').getByRole('heading',{name:'Contrato de prueba'}).waitFor();
 await page.evaluate(()=>{window.savedOpen=window.open;window.open=()=>null;});await page.getByRole('button',{name:'Imprimir o guardar PDF',exact:true}).click();await page.getByText(/Chrome bloqueó la pestaña/).waitFor();assert.equal(prints,0);await page.getByRole('button',{name:'Entendido',exact:true}).click();await page.evaluate(()=>{window.open=window.savedOpen;});
 for(let i=0;i<2;i++){const next=page.waitForEvent('popup');await page.getByRole('button',{name:'Imprimir o guardar PDF',exact:true}).click();const tab=await next;await tab.locator('#temporary').waitFor();assert.equal(await tab.locator('#clause').innerText(),'Texto contractual intacto.');assert.equal(prints,1);await tab.close();}
 assert.equal(await page.evaluate(()=>JSON.stringify({...localStorage,...sessionStorage}).includes('CLAVE FICTICIA')),false);
 await page.getByRole('button',{name:'Cerrar',exact:true}).click();await page.getByRole('button',{name:'Ver e imprimir',exact:true}).click();await page.frameLocator('iframe').getByRole('heading',{name:'Contrato de prueba'}).waitFor();
 fail=true;const next=page.waitForEvent('popup');await page.getByRole('button',{name:'Imprimir o guardar PDF',exact:true}).click();const tab=await next;await page.getByRole('button',{name:'Entendido',exact:true}).waitFor();await page.waitForTimeout(100);assert.equal(tab.isClosed(),true);assert.equal(prints,2);assert.deepEqual(errors,[]);
 console.log('PASS: ventana bloqueada no llama API, impresión preparada una vez, reimpresión sin regenerar claves, texto intacto, sin persistencia de secretos y cierre de pestaña al fallar API.');
}finally{await browser.close()}})().catch(e=>{console.error(e.stack);process.exitCode=1});

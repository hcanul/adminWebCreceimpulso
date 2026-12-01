const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const ts = require('../node_modules/typescript');
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const source = fs.readFileSync(path.join(__dirname, '../src/services/document-print.service.ts'), 'utf8');
const code = ts.transpileModule(source, {compilerOptions:{module:ts.ModuleKind.CommonJS,target:ts.ScriptTarget.ES2022}}).outputText;
(async()=>{
 const browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_PATH?{executablePath:process.env.CHROMIUM_PATH}:{channel:'chrome'})});
 try {
  const page=await browser.newPage();
  await page.route('https://print.example/**',route=>route.fulfill({contentType:'text/html',body:'<!doctype html><html><body>Origen</body></html>'}));
  await page.goto('https://print.example/');
  await page.addScriptTag({content:`window.printService=(()=>{const exports={};${code};return exports;})();`});
  const blocked=await page.evaluate(()=>{const open=window.open;window.open=()=>null;try{window.printService.openDocumentPrintWindow();return '';}catch(e){return e.message;}finally{window.open=open;}});
  assert.match(blocked,/bloqueó.*impresión/);
  const missing=await page.evaluate(async()=>{try{await window.printService.printDocumentFrame(null);return '';}catch(e){return e.message;}});
  assert.match(missing,/todavía no está listo/);
  const popupEvent=page.waitForEvent('popup');
  await page.evaluate(()=>{window.target=window.printService.openDocumentPrintWindow();window.rendering=window.printService.renderDocumentPrintWindow(window.target,'<!doctype html><html><head><title>Contrato</title><style>@page{size:letter}</style></head><body><h1>Contrato conservado</h1><p id="clause">Texto original: $10,000.00 y 16 semanas.</p><p id="access">ACCESO FICTICIO SOLO PARA PRUEBA</p><script>window.activeMarkup=true</script><img onerror="window.activeMarkup=true" src="javascript:alert(1)"><iframe src="https://untrusted.example"></iframe></body></html>');});
  const popup=await popupEvent;await page.evaluate(()=>window.rendering);
  assert.equal(await popup.locator('#clause').innerText(),'Texto original: $10,000.00 y 16 semanas.');
  assert.equal(await popup.locator('#access').innerText(),'ACCESO FICTICIO SOLO PARA PRUEBA');
  assert.equal(await popup.locator('script,iframe,base,[onerror]').count(),0);
  assert.equal(await popup.evaluate(()=>window.opener===null&&window.activeMarkup===undefined),true);
  assert.match(await popup.locator('meta[http-equiv="Content-Security-Policy"]').getAttribute('content'),/script-src 'none'/);
  await popup.evaluate(()=>{window.printEvents=0;window.addEventListener('beforeprint',()=>window.printEvents++);});
  await popup.getByRole('button',{name:'Imprimir o guardar PDF',exact:true}).click();
  assert.equal(await popup.evaluate(()=>window.printEvents),1);
  await popup.emulateMedia({media:'print'});
  assert.equal(await popup.locator('[role="toolbar"]').evaluate(n=>getComputedStyle(n).display),'none');
  const pdf=await popup.pdf({preferCSSPageSize:true,printBackground:true});assert.equal(pdf.subarray(0,5).toString(),'%PDF-');assert.ok(pdf.length>1000);
  await popup.close();
  console.log('PASS: pestaña bloqueada, documento pendiente, texto conservado, contenido activo eliminado, impresión real de Chromium y PDF válido.');
 } finally {await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});

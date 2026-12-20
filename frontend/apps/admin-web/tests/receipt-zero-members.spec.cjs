const { test, expect } = require('/Users/hugocanulechazarreta/.local/share/codex-engineering/playwright/node_modules/@playwright/test');
const fs = require('node:fs'), path = require('node:path');
const ts = require('../node_modules/typescript');
const source = fs.readFileSync(path.join(__dirname, '../src/services/receipt-print.service.ts'), 'utf8');
const code = ts.transpileModule(source, {compilerOptions:{module:ts.ModuleKind.CommonJS,target:ts.ScriptTarget.ES2022}}).outputText;
const exported = {};
new Function('exports', 'require', code)(exported, () => ({money: v => '$' + Number(v).toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2})}));
const fixture = {id:'demo',folio:'REC-DEMO',credit_folio:'CRE-DEMO',amount:'500.00',installment_amount:'500.00',late_fee_amount:'0.00',received_on:'2026-12-01',method:'cash_branch',status:'registered',actor_name:'Caja DEMO',allocations:[{beneficiary:'María DEMO',payer:'María DEMO',number:1,due_on:'2026-12-01',amount:'500.00'}],unpaid_members:[{name:'Ana <DEMO>',folio:'CLI-DEMO-2',amount:'0.00',label:'Sin abono'},{name:'Rosa DEMO',folio:'CLI-DEMO-3',amount:'0.00',label:'Sin abono'}]};
for(const format of ['letter','ticket80','ticket58']) test(`all members and zero abono ${format}`,async({page})=>{
 const html = exported.receiptPrintDocument(fixture,'data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///ywAAAAAAQABAAACAUwAOw==','data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///ywAAAAAAQABAAACAUwAOw==',format);
 await page.setContent(html);
 const copies=format==='letter'?2:1;
 await expect(page.locator('.no-payment')).toHaveCount(2*copies);
 for(const row of await page.locator('.no-payment').all()) {await expect(row).toContainText('Sin abono');await expect(row).toContainText('$0.00');}
 await expect(page.locator('.copy').first()).toContainText('Ana <DEMO>');
 await expect(page.locator('.copy').first()).toContainText('María DEMO');
 await expect(page.locator('.amount').first()).toContainText('$500.00');
 expect(await page.locator('demo').count()).toBe(0);
 if(format==='letter')expect(await page.locator('.copy').evaluateAll(es=>es.every(e=>e.scrollHeight<=e.clientHeight+2))).toBe(true);
 await page.screenshot({path:`/tmp/crece-zero-${format}.png`,fullPage:true});
 // Display rows paginate along with real allocations, retaining every name.
 const many={...fixture,unpaid_members:Array.from({length:20},(_,i)=>({name:`Sin abono DEMO ${i}`,folio:`CLI-${i}`,amount:'0.00',label:'Sin abono'}))};
 await page.setContent(exported.receiptPrintDocument(many,'','',format));
 await expect(page.locator('.no-payment')).toHaveCount(20*copies);
});

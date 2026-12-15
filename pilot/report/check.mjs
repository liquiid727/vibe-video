import {chromium} from 'playwright-core';
import {fileURLToPath} from 'node:url';
const browser=await chromium.launch({channel:'chrome',headless:true});
try{
const page=await browser.newPage({viewport:{width:1600,height:760}});
page.on('pageerror', console.error);page.on('console',m=>console.log(m.text()));
await page.goto(new URL('index.html',import.meta.url).href);
for (const [order,step] of [['360','before'],['480','after']]){
 if(step==='after'){await page.fill('#q4',order);await page.keyboard.press('Enter')}
 await page.waitForTimeout(500);
 console.log(await page.evaluate(()=> [typeof PptxGenJS,document.querySelector('#total').innerText,document.querySelector('#q4').getBoundingClientRect().toJSON(),document.querySelector('#export').getBoundingClientRect().toJSON()]));
 await page.screenshot({path:'acceptance/'+step+'.png'});
 if(!process.argv.includes('--screens')){
 const dl=page.waitForEvent('download',{timeout:7000});await page.click('#export');await (await dl).saveAs('exports/2026-orders-'+step+'.pptx');
 }
}
}finally{await browser.close()}

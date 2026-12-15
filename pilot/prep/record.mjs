import {chromium} from 'playwright-core';
import fs from 'node:fs';
import {spawn} from 'node:child_process';
import {once} from 'node:events';
const browser=await chromium.launch({channel:'chrome',headless:true});
const page=await browser.newPage({viewport:{width:1600,height:760}});
const dest='output/playwright/';
fs.mkdirSync(dest,{recursive:true});
try{
await page.goto(new URL('../report/index.html',import.meta.url).href);
await page.waitForTimeout(550);
await page.evaluate(()=>document.fonts.ready);
const input=page.getByRole('textbox',{name:'Q4 订单量'});
const btn=page.locator('#export');
const getxy=async el=>{const {x,y,width,height}=await el.boundingBox();return [x+width*.52,y+height*.53]};
const [field,button]=await Promise.all([getxy(input),getxy(btn)]);
console.log('locators',field,button);
const enc=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-vcodec','png','-i','-','-c:v','libx264','-preset','fast','-pix_fmt','yuv420p','-crf','11','-movflags','+faststart','scene/demo.mp4'],{stdio:['pipe','inherit','inherit']});
const ease=t=>.5-.5*Math.cos(Math.PI*Math.min(1,Math.max(0,t)));
let pos=[1230,460],got;
const track=[];
const action=async(f)=>{
 if(f===59){await input.click({clickCount:3});await input.selectText()}
 if(f===133){await page.keyboard.insertText('480');await page.keyboard.press('Enter')}
 if(f===180){
 const download=page.waitForEvent('download',{timeout:5000});
 await btn.click();got=await download;await got.saveAs(dest+'captured.pptx')
 }
};
const cdp=await page.context().newCDPSession(page);
for(let f=0;f<270;f++){
 let a=ease((f-11)/46),b=ease((f-150)/29);
 let x=1230+(field[0]-1230)*a+(button[0]-field[0])*b;
 let y=460+(field[1]-460)*a+(button[1]-field[1])*b-85*Math.sin(a*Math.PI)+30*Math.sin(b*Math.PI);
 if(f>62 && f<150){x+=63*ease((f-62)/11);y+=35*ease((f-62)/11)}
 if(f>=150){x+=63*(1-b);y+=35*(1-b)}
 track.push([x,y]);await page.mouse.move(x,y);
 await action(f);
 if(f>=133&&f<151)await page.evaluate(ms=>{for(const anim of document.getAnimations()){anim.pause();anim.currentTime=ms}},(f-133)*1000/30);
 const raw=await cdp.send('Page.captureScreenshot',{format:'png',fromSurface:true});
 const pic=Buffer.from(raw.data,'base64');
 if([0,59,135,145,190,255].includes(f))fs.writeFileSync(dest+'take-'+f+'.png',pic);
 if(!enc.stdin.write(pic))await once(enc.stdin,'drain')
}
enc.stdin.end();
const [code]=await once(enc,'exit'); if(code)throw Error(code);
if(!got||await page.locator('#total').textContent()!=='1,320')throw Error('Unexpected export');
fs.writeFileSync('scene/pointer.js','window.pointer='+JSON.stringify(track.map(a=>a.map(Math.round)))+';');
console.log('actual export',got.suggestedFilename(),'total',await page.locator('#total').textContent());
}finally{await browser.close()}

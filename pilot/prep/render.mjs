// Local frame renderer. Uses GSAP to seek each frame; the H.264 screen recording
// is decoded into frames by FFmpeg. This path does not need a managed browser download.
import {chromium} from 'playwright-core';
import {spawn,execFileSync} from 'node:child_process';
import {once} from 'node:events';
import {mkdirSync,writeFileSync} from 'node:fs';
const quick=process.argv.includes('--stills'),smoke=process.argv.includes('--smoke');
const outputIndex=process.argv.indexOf('--output');
const requestedOutput=outputIndex>=0?process.argv[outputIndex+1]:null;
if(outputIndex>=0&&!requestedOutput)throw Error('--output needs a file path');
const count=smoke?150:1500;
const sample=[.8,1.94,3.83,6.67,9.69,13.48,16.8,20.74,23.3,25.6,28.5,30.7,33.65,37.8,40.22,42.8,43.63,46.42,49.2];
const folder='output/playwright/';
mkdirSync(folder,{recursive:true});
const source=new URL('../work/clip/',import.meta.url);
if(!smoke){
 mkdirSync(source,{recursive:true});
 execFileSync('ffmpeg',['-v','error','-y','-i','scene/demo.mp4','-start_number','0','-compression_level','1','work/clip/take%d.png']);
}
const browser=await chromium.launch({channel:'chrome',headless:true,args:['--disable-background-timer-throttling']});
const page=await browser.newPage({viewport:{width:1920,height:1080}});
try{
page.on('pageerror',err=>{throw err});
const root=new URL('../scene/',import.meta.url);
await page.route("http://film.localhost/**",route=>{
 const file=new URL(route.request().url()).pathname.slice(1);
 if(!/^[a-zA-Z0-9_.-]+$/.test(file)||file.startsWith('.'))return route.abort();
 return route.fulfill({path:decodeURIComponent(new URL(file,file.startsWith('take')?source:root).pathname)});
});
await page.goto('http://film.localhost/index.html');
await page.waitForFunction(()=>window.__timelines?.review && document.getElementById('demo').readyState>=2);
await page.evaluate(async()=>{
 await document.fonts.ready;
 const can=document.getElementById('ink');
 const tmp=document.createElement("canvas");tmp.width=1920;tmp.height=1080;
 const ctx=tmp.getContext('2d',{alpha:false});
 const shot=new Image();window.capture=async t=>{
  if(t>=39&&t<48){
   shot.src='take'+Math.min(269,Math.round((t-39)*30))+'.png';
   await shot.decode();
  }
  window.__timelines.review.seek(t,false);
  ctx.fillStyle='#0C211E';ctx.fillRect(0,0,1920,1080);
  if(t>=39&&t<48)ctx.drawImage(shot,112,112,1696,806);
  ctx.drawImage(can,0,0);
  return tmp.toDataURL('image/png').split(',')[1]
 }
});
const frame=async t=>Buffer.from(await page.evaluate(t=>window.capture(t),t),'base64');
if(quick){
 for(const sec of sample){writeFileSync(folder+'f'+Math.round(sec*30)+'.png',await frame(Math.round(sec*30)/30))}
 for(const sec of [49.2,13.48,42.8,25.6,46.42,3.83]){
 const {readFileSync}=await import('node:fs');const i=Math.round(sec*30);
 if(!readFileSync(folder+'f'+i+'.png').equals(await frame(i/30)))throw Error('different seek '+i)
 }
 console.log('Seek verified across 6 frames');
}else{
  const dest=smoke?'work/five-seconds.mp4':(requestedOutput||'../previews/pilot.mp4');
 const ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate','30','-vcodec','png','-i','-','-i','scene/mix.wav','-map','0:v','-map','1:a','-t',String(count/30),'-vf','scale=out_color_matrix=bt709:in_range=full:out_range=tv,format=yuv420p','-c:v','libx264','-threads','5','-preset','fast','-crf','14','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart',dest],{stdio:['pipe','inherit','inherit']});
 for(let i=0;i<count;i++){
 const img=await frame(i/30);
 if(!ff.stdin.write(img))await once(ff.stdin,'drain');
 if(i%150===0)console.log(i,count)
 }
 ff.stdin.end();const [code]=await once(ff,'exit');if(code)throw Error('ffmpeg '+code);
 console.log('Saved',dest)
}
}finally{await browser.close()}

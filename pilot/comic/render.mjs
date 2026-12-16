// cd pilot && source env.sh && cd comic && node render.mjs
import {chromium} from 'playwright-core'
import {readFileSync,writeFileSync} from 'node:fs'
import {spawn} from 'node:child_process'
import {once} from 'node:events'
import {interpolate,Easing} from 'remotion'
const b=await chromium.launch({executablePath:process.env.PRODUCER_HEADLESS_SHELL_PATH})
const p=await b.newPage()
const audio=Buffer.alloc(48000*16*2)
for(let i=0;i<audio.length/2;i++){
 let t=i/48000,u=t%.5,h=t%.25,r=t%4,a=t%2
 let v=.44*Math.sin(320*u-5*Math.exp(-80*u))*Math.exp(-15*u)+.15*Math.sin(2*Math.PI*[55,55,82.41,65.4][Math.floor(t*2)%4]*u)*Math.exp(-6*u)
 let noise=Math.random()*2-1
 v+=noise*(.1*Math.exp(-60*h)+.24*Math.exp(-22*(t%1))*+(t%1>=0)+.26*Math.exp(-14*(4-r)))
 v+=.22*Math.sin(820*a)*Math.exp(-18*a)
 audio.writeInt16LE(Math.round(v*26000),2*i)
}
writeFileSync('../work/comic.raw',audio)
for(let mode of [0,1]){
 const name=mode?'volt':'scarlet',out='../../previews/'+name
 const col=mode?'#2543ff':'#f32832',hi=mode?'#e6ff26':'#fff8e9'
 const imgs=['art/lobster','icons/folder','icons/gear','icons/check'].map(k=>'data:image/svg+xml;base64,'+Buffer.from(readFileSync('../../assets/story/'+k+'.svg','utf8').replace(/#[a-f0-9]{6}/gi,x=>x==='#123F38'?'#090910':/F47850|DF523A/.test(x)?col:/FFD16C|43B99D|92DDC1/.test(x)?hi:'#fffaf2')).toString('base64'))
 await p.evaluate(async ([C,H,urls])=>{
 const I=await Promise.all(urls.map(async url=>{const im=new Image;im.src=url;await im.decode();return im}))
 const c=document.createElement('canvas');c.width=1280;c.height=720
 const g=c.getContext('2d'),K='#090910',W='#fffaf2'
 const box=(x,y,w,h,f)=>{g.fillStyle=f;g.fillRect(x,y,w,h)}
 const poly=(f,...a)=>{g.beginPath();for(let i=0;i<a.length;i+=2)g.lineTo(a[i],a[i+1]);g.closePath();g.fillStyle=f;g.fill()}
 function txt(s,x,y,n,f,b=0){g.font='1000 '+n+'px Arial,"PingFang SC",sans-serif';g.lineJoin='round';g.strokeStyle=K;g.lineWidth=b;if(b)g.strokeText(s,x,y);g.fillStyle=f;g.fillText(s,x,y)}
 const local=(x,y,r,z,fn)=>{g.save();g.translate(x,y);g.rotate(r);g.scale(z,z);fn();g.restore()}
 const dots=document.createElement('canvas');dots.width=dots.height=16
 const d=dots.getContext('2d');d.beginPath();d.arc(8,8,3,0,7);d.fill()
 const pat=g.createPattern(dots,'repeat')
 window.paint=([f,e])=>{
 let s=Math.floor(f/96),t=f%96
 box(0,0,1280,720,C)
 g.globalAlpha=.27;box(0,0,1280,720,pat);g.globalAlpha=1
 for(let j=0;j<65;j++)local(869,340,j*2.4+.0009*t,1,()=>poly(j%4?K:H,290+j*83%420,0,1200,-5-j%7*3,1200,7))
 if(s===0||s===3){
 const last=s===3
 local(933,370,-.12+.002*t,1.65-.65*e[0]+t*.0008,()=>{
 for(let j=0;j<16;j++)local(0,0,j*.393,1,()=>poly(H,0,-260,40,-385,80,-220,0,0))
 g.drawImage(I[0],-304,-304,608,608)})
 local(54-850*(1-e[0]),240,-.11,1,()=>{
 box(0,-110,426,76,K);txt(last?'THE  2026  INDEX':'AGENT   /   2026',21,-54,43,H)
 txt(last?'十大':'年度',0,121,188,W,28)
 local(0,0,.038,1,()=>txt(last?'关键词':'回顾',-720*(1-e[1]),320,last?156:193,H,26))
 if(t>=36){box(5,366,523,64,K);txt(last?'01   /   MCP    模型上下文协议':'AI  智能体   •   年度特辑',23,412,32,W)}
 })
 }else if(s===1){
 box(0,0,1280,720,K)
 for(let j=0;j<3;j++)local(0,(j%2?1:-1)*810*(1-e[j]),0,1,()=>{
 let x=155+j*439
 poly([W,C,H][j],x-65,-5,x+353,-5,x+173,725,x-245,725);g.clip()
 g.globalAlpha=.15;box(0,0,1280,720,pat);g.globalAlpha=1
 txt('0'+(j+1),x+4,180,212,j===1?W:K)
 local(x+58,345,.13*(j-1)+t*.001,1,()=>g.drawImage(I[j+1],-138,-138,276,276))
 local(x-127,557,-.1,1,()=>{box(0,0,350,93,K);txt(['读取文件','执行任务','验证结果'][j],36,69,65,W)})
 })
 }else{
 poly(K,0,0,1280,0,1280,112,0,340)
 poly(K,0,619,1280,393,1280,720,0,720)
 local(976,331,-.18,1.2+t*.003,()=>{g.beginPath();g.rect(-350,-135,700,270);g.clip();g.drawImage(I[0],-331,-260,662,662)})
 local(42,236,-.17,1,()=>{
 txt('AGENT  /  2026',0,-37,57,W)
 txt('AI 能做什么？',-1000*(1-e[0]),170,129,H,21)
 if(t>=24){box(3,253,750*e[2],110,H);if(t>31)txt('从回答问题，到执行任务',28,331,60,K)}
 })
 }
 if(t>=85){let x=(t-85)*178;poly(K,x-1850,0,x+220,0,x-180,720,x-2100,720);poly(H,x-70,0,x+90,0,x-310,720,x-470,720)}
 return c.toDataURL('image/jpeg',.95).split(',')[1]
 }
 }
 ,[col,hi,imgs])
 const proc=spawn('ffmpeg',('-loglevel error -y -f image2pipe -framerate 24 -vcodec mjpeg -i - -f s16le -ar 48000 -ac 1 -i ../work/comic.raw -c:v libx264 -crf 16 -preset veryfast -pix_fmt yuv420p -c:a aac -movflags +faststart '+out+'.mp4').split(' '),{stdio:['pipe','inherit','inherit']})
 for(let f=0;f<384;f++){
 const e=[0,12,24].map(k=>interpolate(f%96,[k,k+10],[0,1],{easing:Easing.out(Easing.cubic),extrapolateLeft:'clamp',extrapolateRight:'clamp'}))
 const buf=Buffer.from(await p.evaluate(x=>window.paint(x),[f,e]),'base64')
 if(!proc.stdin.write(buf))await once(proc.stdin,'drain')
 }
 proc.stdin.end();await once(proc,'close')
}
await b.close()

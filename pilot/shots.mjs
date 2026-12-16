// cd pilot && source env.sh && node shots.mjs
import {chromium} from 'playwright-core'
import {readFileSync} from 'node:fs'
import {spawn} from 'node:child_process'
import {once} from 'node:events'
const browser=await chromium.launch({executablePath:process.env.PRODUCER_HEADLESS_SHELL_PATH})
const page=await browser.newPage()
const read=name=>readFileSync('../assets/story/'+name+'.svg','utf8')
const open=read('00-open')
const assets=[open,open.replace('先排个队。',''),...'folder chat calendar mail cloud gear check clock wallet slides paper kitchen lamp'.split(' ').map(n=>read('icons/'+n))]
await page.evaluate(async urls=>{
 const imgs=await Promise.all(urls.map(async src=>{let i=new Image();i.src=src;await i.decode();return i}))
 const c=document.createElement('canvas'); c.width=1280;c.height=720
 const g=c.getContext('2d'),ink='#123f38',paper='#faf4e4',sun='#ffd16c',red='#f47850',white='#fffdf8'
 const box=(x,y,w,h,color,r=0)=>{g.fillStyle=color;g.beginPath();g.roundRect(x,y,w,h,r);g.fill()}
 const type=(s,x,y,size,color=ink,align='left')=>{g.fillStyle=color;g.font='bold '+size+'px Arial,"PingFang SC",sans-serif';g.textAlign=align;g.fillText(s,x,y)}
 const icon=(id,x,y,w)=>g.drawImage(imgs[id],x,y,w,w)
 const ease=x=>1-(1-Math.max(0,Math.min(1,x)))**3
 window.draw=T=>{
 const n=Math.floor(T/6),t=T%6,dark=n===4,bg=dark?ink:paper,fg=dark?paper:ink
 box(0,0,1280,720,bg)
 if(n<2){
 if(!n&&t<2.65){
 box(0,0,1280,720,ink);icon(9,548,130,184)
 type('为了省时间，',640,455,96,paper,'center')
 box(438,506,400*ease(t/2),9,sun,5)
 }else{
 g.drawImage(imgs[n],0,0,1280,720)
 if(n){g.globalAlpha=ease((t-2.65)/.65);g.drawImage(imgs[0],0,0,1280,720);g.globalAlpha=1}
 }
 box(1060,36,165,48,ink,24);type(n?'B   分层揭示':'A   硬切',1142,69,23,white,'center')
 }else{
 box(68,60,17,17,red,9);type('2026    /    AGENT 年度回顾',101,78,24,fg)
 type(['01    年度节点','03    六家公司','05    执行流程','07    生产力测试'][n-2],1208,78,24,fg,'right')
 box(68,103,1140,2,fg)
 if(n===2){
 const k=Math.floor(t/2),u=ease(t%2/.55)
 type('从文件夹，到深圳街头',68,194,56)
 box(70,513,1136,5,ink)
 for(let j=0;j<3;j++){
 let x=100+j*480
 box(x-13,500,31,31,j<=k?red:ink,16);type('0'+(j+1)+' 月',x-20,580,31)
 }
 box(87+480*(k? k-1+u:0),496,39,39,sun,20)
 g.globalAlpha=u;icon([2,3,4][k],90,259,185)
 type(['01','02','03'][k],325,413,155)
 type(['Cowork 推出','Codex 桌面应用上线','深圳现场安装 OpenClaw'][k],555,350,45)
 type(['选一个文件夹，交代任务','同时跟进几个项目','为了省时间，先排个队'][k],555,409,30)
 g.globalAlpha=1
 }else if(n===3){
 const k=Math.floor(t/2),u=t%2
 type(['去哪儿交代任务？','谁先知道你需要帮忙？','企业还得补齐什么？'][k],68,192,54)
 for(let j=0;j<2;j++){
 const i=k*2+j,p=ease((u-j*.16)/.56)
 g.save();g.translate(640+(j?280:-280)*p,425+350*(1-p));g.rotate((j?1:-1)*(.034+.18*(1-p)))
 box(-250,-170,516,362,ink,27);box(-256,-178,516,362,j?sun:white,27)
 icon([3,2,4,5,6,7][i],-211,-147,110)
 type(['OpenAI','Anthropic','Google','Meta','Microsoft','NVIDIA'][i],-211,46,58)
 type(['项目线程','共享文件夹','日程与邮件','社交场景','企业工作区','计算基础设施'][i],-207,118,33)
 g.restore()
 }
 }else if(n===4){
 type('再点一次，还是先查一眼？',68,196,56,paper)
 const k=Math.min(3,Math.floor(t/1.45))
 box(170,368,930,5,'#65958a')
 box(170,368,930*ease((t-k*1.45)/.8)/3*(k?1:0)+310*Math.max(0,k-1),5,sun)
 ;['提交','超时','查回执','已完成'].forEach((s,i)=>{
 let x=175+i*310,a=i===k,p=ease((t%1.45)/.4)
 if(a)box(x-104,266,208,208,'#36655a',104)
 box(x-82,288,164,164,a?sun:'#9cbcb0',82)
 icon([12,9,5,8][i],x-52,318,104)
 type(s,x,522,34,a?sun:paper,'center')
 })
 type(['发出申请','没收到回复，先别重复提交','用原来的单号查询','找到记录，停止重试'][k],640,636,43,sun,'center')
 }else{
 type('六道题，交付了几份？',68,193,54)
 box(873,140,335,63,sun,32);type('模拟数据 · 非实测',1040,182,30,ink,'center')
 ;[4,3,5].forEach((v,i)=>{
 let y=265+i*120,p=ease((t-.45*i)/2.3)
 type('样例 '+ 'ABC'[i],72,y+48,34)
 for(let j=0;j<6;j++){
 box(270+137*j,y,125,68,'#e5ddc9',12)
 let w=Math.min(1,Math.max(0,v*p-j))*125
 if(w)box(270+137*j,y,w,68,[ink,red,'#429381'][i],12)
 }
 type(Math.round(v*p)+' / 6',1110,y+48,32)
 })
 type('每格代表一份交付物   ·   共六份',270,640,26)
 }
 }
 return c.toDataURL('image/jpeg',.94).split(',')[1]
 }
},assets.map(s=>'data:image/svg+xml;base64,'+Buffer.from(s).toString('base64')))
const proc=spawn('ffmpeg','-loglevel error -y -f image2pipe -framerate 24 -vcodec mjpeg -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -movflags +faststart ../previews/shots.mp4'.split(' '),{stdio:['pipe','inherit','inherit']})
for(let i=0;i<864;i++)if(!proc.stdin.write(Buffer.from(await page.evaluate(t=>window.draw(t),i/24),'base64')))await once(proc.stdin,'drain')
proc.stdin.end();await once(proc,'close');await browser.close()

import sharp from 'sharp'
import {chromium} from 'playwright-core'
import {readFileSync as read} from 'node:fs'
import {spawn} from 'node:child_process'
import {once} from 'node:events'
const recut=process.env.CUT==="2"
const b=await chromium.launch({executablePath:process.env.PRODUCER_HEADLESS_SHELL_PATH}),p=await b.newPage()
const data=['art/lobster','icons/chat','icons/gear','icons/check','icons/bell','icons/coffee','icons/mail','icons/folder','icons/paper','icons/slides','icons/clock'].map(n=>'data:image/svg+xml;base64,'+read('../assets/story/'+n+'.svg').toString('base64'))
for(let i of [1,2]){
 const photo=await sharp('work/queue'+i+'.jpg').resize(2160).sharpen({sigma:1.25,m1:0.65,m2:1.15}).png().toBuffer()
 data.push('data:image/png;base64,'+photo.toString('base64'))
}
await p.evaluate(async ([data,lines,recut])=>{
const imgs=await Promise.all(data.map(async u=>{let i=new Image();i.src=u;await i.decode();return i}))
let c=document.createElement('canvas');c.width=1920;c.height=1080
const g=c.getContext('2d'),D='#103e36',Y='#ffcf67',P='#faf4e4',O='#ff784c',M='#90e0c2'
g.scale(1.5,1.5)
g.imageSmoothingQuality='high'
function box(x,y,w,h,f,r=0){g.fillStyle=f;g.beginPath();g.roundRect(x,y,w,h,r);g.fill()}
function txt(v,x,y,s,f=D,a='left'){g.font='bold '+s+'px Arial,"PingFang SC"';g.textAlign=a;g.fillStyle=f;g.fillText(v,x,y)}
function pic(i,x,y,w){g.drawImage(imgs[i],x-w/2,y-w/2,w,w)}
window.draw=t=>{
const voice=lines.filter(l=>t>=l[0]).length-1
const cuts={2:4.75,3:6.25,5:10.125,7:14.5,9:20.5,10:24,11:28.5,12:31.92,13:35.5,14:36.625,15:39,17:43.5,18:45,19:48,20:51,21:54.5,22:56.5,26:63,28:69,31:77.42,33:82.5}
const n=lines.filter((l,i)=>t>=(recut?(cuts[i]??l[0]):l[0]-.04)).length-1,e=(a,d=.52)=>1-Math.pow(1-Math.max(0,Math.min(1,(t-a)/d)),3),q=i=>recut?(cuts[i]??lines[i][0]):lines[i][0],dark=n>=12&&n<22||n>=33
box(0,0,1280,720,dark?D:P)
if(n<5){
let j=n<3?11:12,w=1280*(1.005+.006*(t-(j===11?0:6))),h=w*imgs[j].height/imgs[j].width
g.drawImage(imgs[j],640-w/2,360-h/2,w,h)
box(0,0,1280,720,'#02191114');box(55,46,422,64,D,10);txt('深圳   /   2026.03.06',80,90,34,P)
box(55,120,422,42,'#102722de',7);txt('深圳特区报   ·   3 月 9 日报道配图',76,149,22,P)
if(n===2) {box(0,0,1280,720,'#092b25ae');txt('排什么呢？',640,404,108,Y,'center')}
if(n===4)txt('OpenClaw',63,551,96,'white')
}else if(n<7){
pic(0,910,316,530*e(q(5)-.1));txt('为了省时间，',76,284,80)
if(t>(recut?12.79:12.72)){txt('先排个队。',74,424,106);box(80,460,520*e(recut?12.79:12.72),12,O,6)}
}else if(n<11){
txt('AGENT    /    时间倒带',75,94,32)
let j=Math.min(2,Math.max(0,n-8));box(109,350,1040,4,D)
for(let i=0;i<=j;i++){let x=240+i*400,f=e(q([7,9,10][i])-.05)
box(x-108,245,216,216,i===j?Y:M,108);pic(i+1,x,351,145*f)
txt(['2022–23','2024','2025'][i],x,201,54,D,'center');txt(['写诗、画画','写代码的搭档','交出整项任务'][i],x,548,42,D,'center')}
}else if(n<14){
pic(5,640,297+Math.sin(t*3)*8,300);txt(n===11?'先去泡杯咖啡。':'2026    /    喝完了。',640,546,69,dark?P:D,'center')
if(n===13)box(0,0,1280,720*e(q(13),recut?.55:1.15),'#081f1c')
}else if(n<18){
txt('翌日    /    收件箱',95,142,36,M)
let x=93+1120*(1-e(q(14)-.05,recut?.29:.52));box(x,208,1094,244,P,30);pic(6,x+144,332,172)
txt('会议通知',x+275,303,50);txt(n<15?'新邮件  ·  1':'周二的会改期了',x+275,392,56)
if(t>q(17)-.05){box(0,0,1280,720,D);txt('它还管吗？',640,396,116,Y,'center')}
}else if(n<22){
txt('2026   /   ANNUAL REVIEW',84,124,34,M);txt('Agent 的这一年',77,283,106,P)
box(85,335,1080*e(q(18),1),6,O)
if(n>=19)txt('01    谁来接着管？',86,443,56,P)
if(n>=20)txt('02    怎么知道管好了？',86,544,56,Y)
if(n===21){box(0,0,1280,720,Y);txt('01 月',640,406,150,D,'center')}
}else if(n<28){
txt('01    /    文件管理大师',80,109,40);pic(7,252,332,295)
for(let i=0;i<3;i++){let x=455+800*(1-e(recut?[58.54,59.375,60.5][i]:q(23+i)-.04,recut?.25:.3));box(x,170+i*129,749,106,i===2?Y:'white',15);pic(8,x+60,223+i*129,68);txt(['终稿','终稿改','终稿改完打死也不改'][i]+'.docx',x+114,241+i*129,40)}
if(n>=26)txt('新建文件夹',251,535,40,D,'center')
}else if(n<33){
txt('01 月    /    Anthropic',76,90,31);txt('Cowork',70,201,94);txt('流程示意',1184,89,24,D,'right')
for(let i=0;i<6;i++){let x=170+i*181,y=363+Math.sin(i*4+t)*44*(1-e(q(31)));let f=e(q(31)+i*.09,1)
pic(i%2?8:9,x+(i%2?882-x:368-x)*f,y,108)}
if(n>=31)for(let i=0;i<2;i++){pic(7,368+i*514,357,218*e(q(31)+.5));txt(['表格','文档'][i],368+i*514,553,40,D,'center')}
}else{
txt('OpenClaw',80,166,91,P);txt('聊天入口   /   流程示意',82,225,28,M)
pic(1,245,419,202);pic(0,1009,381,358)
box(381,416,427,4,M);let f=e(q(34),1.8);pic(6,394+397*f,416,95);if(t>88)pic(3,1145,262,104)
}
if(recut){
 for(const a of [14.5,45,54.5,69,82.5]){
  const p=(t-a)/.25
  if(Math.abs(p)<1)box(1280*Math.max(0,p),0,1280*(1-Math.abs(p)),720,a===54.5?Y:M)
 }
}
if(voice>=0&&t<lines[voice][1]+.045){let cap=lines[voice][2];if(voice===6&&t<12.79)cap='咱们先去…'
txt('',0,0,36);let w=g.measureText(cap).width+60;box(640-w/2,618,w,68,'#061e1bea',16);txt(cap,640,664,36,'white','center')}
if(t>89)box(0,0,1280,720,'rgba(0,0,0,'+(t-89)+')')
return c.toDataURL('image/png').split(',')[1]
}
},[data,JSON.parse(read('work/cues.json')),recut])
const args='-loglevel error -y -f image2pipe -framerate 24 -vcodec png -i - -i work/opmix.wav -c:v libx264 -preset veryfast -crf 15 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart ../previews/opening-hd.mp4'
let proc=spawn('ffmpeg',(recut?args.replace('opmix.wav','recut.wav').replace('opening-hd.mp4','opening-rhythm.mp4'):args).split(' '),{stdio:['pipe','inherit','inherit']})
for(let i=0;i<2160;i++)if(!proc.stdin.write(Buffer.from(await p.evaluate(t=>window.draw(t),i/24),'base64')))await once(proc.stdin,'drain')
proc.stdin.end();await once(proc,'close');await b.close()

// A frame is a pure function of time. Drawing units are 1920 × 1080.
(()=>{
const c=document.querySelector('#ink').getContext('2d'),PI=Math.PI,TAU=2*PI;
const W=1920,H=1080,B='#102421',P='#F6F6EF',A='#00866F',M='#80F4C1',G='#70857D',D='#0C211E',Y='#FF794B';
const sans='"Helvetica Neue",Arial,"PingFang SC",sans-serif', mono='Menlo,"PingFang SC",monospace', serif='Baskerville,"Songti SC",serif';
const sat=x=>Math.max(0,Math.min(1,x)),unit=(t,s,d)=>sat((t-s)/d),out=(t,s,d)=>1-(1-unit(t,s,d))**4,sm=(t,s,d)=>.5-.5*Math.cos(PI*unit(t,s,d));
function loc(x,y,angle,scale,fn){c.save();c.translate(x,y);c.rotate(angle);c.scale(scale,scale);fn();c.restore()}
function fade(a,fn){if(a<=0)return;c.save();c.globalAlpha*=sat(a);fn();c.restore()}
function rect(x,y,w,h,col){c.fillStyle=col;c.fillRect(x,y,w,h)}
function line(x,y,xx,yy,col,w=2){c.beginPath();c.moveTo(x,y);c.lineTo(xx,yy);stroke(col,w)}
function stroke(col,w=2){c.strokeStyle=col;c.lineWidth=w;c.stroke()}
function box(x,y,w,h,col,s=2){c.strokeStyle=col;c.lineWidth=s;c.strokeRect(x,y,w,h)}
function dot(x,y,r,col,sw=0){c.beginPath();c.arc(x,y,r,0,TAU);if(sw)stroke(col,sw);else{c.fillStyle=col;c.fill()}}
function txt(str,x,y,size,col=B,wt=600,align='left',font=sans,sp=0){
 c.fillStyle=col;c.font=wt+' '+size+'px '+font;c.textAlign=align;c.textBaseline='middle';
 c.letterSpacing=sp+'px';c.fillText(str,x,y);c.letterSpacing='0px';
}
function poly(arr,col,lw=0){c.beginPath();arr.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));c.closePath();if(lw)stroke(col,lw);else{c.fillStyle=col;c.fill()}}
function bg(col){rect(0,0,W,H,col)}
function clip(x,y,w,h,fn){c.save();c.beginPath();c.rect(x,y,w,h);c.clip();fn();c.restore()}
function reveal(t,a,x,y,w,h,fn,d=.63){let k=out(t,a,d);if(!k)return;clip(x,y,w,h,()=>loc(0,(1-k)*h,0,1,fn))}
function mark(x,y,col,k=1){
 loc(x,y,0,k,()=>{for(let i=0;i<4;i++){poly([[0,-21],[7,-21],[0,21],[-7,21]],col);c.rotate(PI/4)}})
}
function head(left,right,night=false){
 let col=night?P:B;mark(107,74,night?M:A,.87);txt(left,148,76,26,col,600,'left',mono,1.1);
 txt(right,1824,76,25,col,500,'right',mono,1.2);line(92,118,1828,118,night?'#56716A':'#9AA9A2',1.6)
}
function shapeCursor(x,y,k,col=B){
 loc(x,y,-.18,k,()=>{let p=[[0,0],[3,72],[20,56],[31,88],[46,82],[34,49],[59,48]];poly(p,P,7);poly(p,col)})
}
function cross(x,y,r,col){line(x-r,y,x+r,y,col,1.2);line(x,y-r,x,y+r,col,1.2)}
function wreath(t,x,y,r,night=false){
 loc(x,y,-t*.14,r/406,()=>{for(let i=0;i<76;i++){
 c.save();c.rotate(i*PI/40);c.translate(164,0);c.rotate(i*.0166+t*.22);
 c.beginPath();c.ellipse(0,0,216,100+14*Math.sin(t*.7),0,0,TAU);
 stroke(i<50?(night?M:A):(night?'#4C9E91':B),2.4);c.restore()
 }})
}
// 01. The deadline. Analog dial becomes a fanned stack of printed spreadsheets.
function intro(t){
 bg(P);head('2026   /   AGENT 年度回顾','01    ·    THE DEADLINE')
 const flip=sm(t,2.05,.55),mt=sm(t,0,5);
 loc(1357,534,-.09-.12*mt,1.00+mt*.055,()=>{
  fade(1-flip,()=>{
   dot(0,0,344,B);dot(0,0,326,B);dot(0,0,308,'#92b4a6',1.2);
   for(let i=0;i<120;i++)loc(0,0,i*TAU/120,1,()=>line(0,-306,0,-(i%10===0?271:i%2===0?289:299),i%10===0?M:'#94ada4',i%10===0?6:2));
   for(let i=0;i<12;i++){let a=i*TAU/12;txt(String(i||12),Math.sin(a)*227,-Math.cos(a)*227,42,P,500,'center')}
   let d=1-out(t,-.25,2.22);
   loc(0,0,-d*.8,1,()=>{line(0,0,-153,0,P,21)});loc(0,0,-d*TAU,1,()=>line(0,0,0,-237,P,13));
   loc(0,0,TAU*(.27+t/60),1,()=>line(0,50,0,-289,Y,5));dot(0,0,18,Y);dot(0,0,7,B)
  })
 })
 const a=1-out(t,0,.76);
 clip(70,270,932,552,()=>loc(0,-530*flip,0,1,()=>{
  txt('明早',99,321,74,A,650);txt('09',78,528+a*56,305,B,700,'left',sans,-12);
  txt(':',443,505,238,A,700,'center');txt('00',492,528+a*56,305,B,700,'left',sans,-12);
  fade(1-flip,()=>txt('年终汇报',102,746,78,B,600,'left',sans,5));
  txt('12 个月',91,911,141,B,700,'left',sans,-7);txt('一堆表格。',87,1093,150,A,700,'left',sans,-7);
  txt('2026.01    —    2026.12',103,1275,33,B,500,'left',mono,1);
 }))
 for(let i=0;i<5;i++){
  let k=out(t,2.06+.084*i,.83);if(!k)continue;
  loc(1346+(i-2)*55+970*(1-k),548+(i-2)*15,((i-2)*.144-.115)*k+.46*(1-k),.92+.03*mt,()=>{
   c.shadowColor='#021D1738';c.shadowBlur=27;c.shadowOffsetY=14;rect(-282,-313,564,626,'#fff');c.shadowColor='transparent';
   box(-282,-313,564,626,'#d3dcd5');txt('订单月表',-239,-252,36,B);txt('2026  /  Q4',243,-252,22,A,600,'right',mono);
   rect(-240,-201,480,68,A);txt('月份',-211,-166,27,'#fff');txt('订单量（单）',216,-166,27,'#fff',600,'right');
   for(let j=0;j<4;j++){let y=-88+j*84;if(j===3)rect(-240,y-46,480,88,M);txt(['10 月','11 月','12 月','季度合计'][j],-213,y,30,B,500);txt([100,120,140,360][j]+'',210,y,36,B,650,'right',mono);line(-240,y+40,240,y+40,'#bacbc3',1.4)}
   txt('演示用模拟数据',-235,252,23,G,500);mark(213,252,A,.6)
  })
 }
}
function news(t){
 const b=t>=8,u=b?t-8:t-5;bg(b?'#DBF2E5':P);
 head('2026   /   年度热点','2026.12.14     ·     0'+(b?2:1)+' / 02');
 const rise=out(u,0,.58);
 loc(0,25*(1-rise),0,1,()=>{
  txt(b?'DeepSeek':'OpenAI',102,291,52,A,600);
  reveal(u,0,78,336,1030,191,()=>txt(b?'V4.1 Flash':'Skydive',89,423,156,B,700,'left',sans,-7));
  txt(b?'长任务执行能力更新':'用语音操作电脑',99,609,74,B,600,'left',sans,-2);
  line(102,736,102+756*rise,736,A,3);
  txt(b?'来源    DeepSeek API 更新日志  /  1214':'来源    OpenAI  /  Meet Skydive',103,795,30,B,500);
 });
 if(!b){
  loc(1415,522,.06-.055*u,.9+.1*rise,()=>{
   rect(-345,-252,690,498,B);line(-345,-185,345,-185,'#54716a');for(let j=0;j<3;j++)dot(-306+j*29,-219,7,j===0?M:'#61847a');
   for(let j=0;j<61;j++){
    let p=j/60,h=6+Math.pow(Math.sin(p*PI),1.5)*(50+39*Math.sin(p*12+u*7)+29*Math.cos(p*18-u*10));
    line(-279+j*9.3,14-h,-279+j*9.3,14+h,M,5)
   }
   let v=out(u,.27,1);dot(140,35,100*sm(u,1,1),'#9ed6ac55',3);
   shapeCursor(320-v*180,229-v*194,2.45,A);
  })
 }else{
  loc(1412,533,0,1,()=>{
   for(let i=0;i<7;i++){
    let k=out(u,i*.1,.75),x=-326+i*96,y=223-i*66;
    rect(x,296-(296-y)*k,68,(296-y)*k,i===6?A:B);
    if(i<6)for(let j=0;j<5;j++)dot(x+40+j*10,y-72,2.3,B);
   }
   const v=sm(u,.24,1.64);line(-307,106,-307+574*v,106-396*v,A,5);
   loc(-307+574*v,106-396*v,-.60,1,()=>{line(-35,-32,1,0,A,6);line(-35,32,1,0,A,6)})
  })
  txt('任务进度示意',1797,877,24,G,500,'right')
 }
}
function title(t,final=false){
 bg(P);head('2026   /   年度技术回顾',final?'2027   /   OUTLOOK':'AI IN REVIEW');
 wreath(t*.6+1.5,1446,520,417);
 const k=out(t,-.11,.75);
 reveal(t,-.16,72,164,850,269,()=>txt('2026',86,301,223,A,750,'left',sans,-8));
 reveal(t,.02,72,438,1010,220,()=>txt('Agent 进化史',88,536,149,B,700,'left',sans,-3));
 txt('从回答问题，到交付工作',100,754,51,B,550,'left',sans,2);
 line(104,854,104+725*k,854,B,1.6);txt('MODEL     →     AGENT     →     HARNESS',104,896,26,A,600,'left',mono);
 if(final)txt('2027 展望  ↗',1816,897,32,B,600,'right')
}
// 02. The same interlocking loops from the cover become a model, then a system.
function machine(t){
 let u=t-15;bg(D);head('03   /   INSIDE THE AGENT','技术架构    ·    流程示意',true);
 for(let i=0;i<37;i++)for(let j=0;j<14;j++)dot(96+i*48,202+j*48,1.28,'#33554F');
 const expand=sm(u,2.15,.9),wrap=sm(u,8.99,.76);
 const x=960,y=499+wrap*8,r=1.5-.5*expand;
 loc(x,y,0,r,()=>{
  c.save();c.beginPath();c.arc(0,0,205,0,TAU);c.clip();
  wreath(u*.93,0,0,211,true);c.restore();
  dot(0,0,122,D);dot(0,0,120,M,2.4);
  txt('Model',0,-16,57,P,600,'center',sans,-2);
  txt('推理模型',0,46,25,M,500,'center',sans,2);
 })
 const pods=[['Context','读懂任务',420,301],['Tools','调用工具',420,667],['Environment','执行环境',1494,301],['Agent Loop','执行与检查',1494,667],['Guardrails','权限边界',960,813]];
 for(let i=0;i<5;i++){
  const [en,cn,px,py]=pods[i],k=out(u,2.85+i*.64,.8),side=px<x?1:-1;
  const x1=i===4?x:x-side*184,y1=i===4?y+168:y+(py<y?-70:70);
  const x2=i===4?x:px+side*181,y2=i===4?py-64:py;
  const here=z=>[x1+(x2-x1)*z,y1+(y2-y1)*z];
  let v=here(k);line(x1,y1,...v,'#599487',2.3);
  fade(k,()=>{
   dot(x1,y1,5,M);dot(x2,y2,5,M);
   loc(px,py+(1-k)*22,0,.94+.06*k,()=>{
    rect(-162,-61,324,122,D);const hot=u>6.25&&u<9&&(i===1||i===3);
    txt(en,0,-21,42,hot?M:P,550,'center',sans,-1);
    txt(cn,0,36,28,'#A8CDBE',500,'center',sans,3)
   })
   let q=unit(u,6.42+.17*i,1.75);
   if(q>0&&q<1){let pos=here(.5-.5*Math.cos(TAU*q));dot(...pos,19,'#76F5BE35');dot(...pos,9,M)}
  })
 }
 fade(1-expand,()=>txt('01    /    决策从这里开始',960,854,27,M,500,'center',mono,1))
 if(wrap>0)fade(wrap,()=>{
  const width=1540*wrap;let X=960-width/2;box(X,207,width,695,'#559789',2);
  [[X,207],[1920-X,207],[X,902],[1920-X,902]].forEach(([a,b])=>cross(a,b,15,M));
  rect(568,155,784,105,D);txt('Harness Engineering',960,206,60,M,600,'center',sans,-1.4);
  rect(757,881,406,48,D);txt('AGENT SYSTEM',960,901,27,P,550,'center',mono,5)
 })
}
function trace(t){
 let u=t-27;bg(P);head('03   /   回查原表','2026    ·    模拟订单数据');
 txt('第四季度有多少单？',91,235,84,B,700,'left',sans,-2);
 const phase=sm(u,3.7,.77);
 const vals=[100,120,140],amounts=[240,320,280,360];
 for(let i=0;i<3;i++){
  let k=out(u,i*.21,.84),x=110+i*281,y=413;
  let hi=sm(u,1.78+i*.41,.44);
  fade(k,()=>loc(x,y+(1-k)*61,0,1,()=>{
   txt((10+i)+' 月',0,-37,33,G,550);
   line(0,7,196,7,A,3);rect(-7,47,211*hi,96,'#BCF6DB');
   txt(String(vals[i]),-3,102,101,B,650,'left',sans,-5);
   if(i<2)txt('+',235,101,64,A,400,'center');
  }))
 }
 line(106,645,883,645,'#889B94',2);
 txt('Q4',100,784,57,B,500);txt('=',241,781,60,A,500);
 fade(1-phase,()=>txt('?',350,780,132,G,500));
 fade(phase,()=>{
  txt('360',330,780+(1-phase)*30,162,A,700,'left',sans,-4);
  txt('单',642,809,55,A,500)
 })
 line(982,326,982,867,'#B2C4B8');
 let baseline=787;
 for(let i=0;i<4;i++){
  const x=1108+i*185,n=amounts[i],k=i===3?out(u,4.69,.81):out(u,.24+i*.15,.92),h=n*.91*k;
  let valCol=i===3?A:B;
  rect(x,baseline-h,127,h,i===3?A:'#A8CABF');
  txt('Q'+(i+1),x+64,845,31,valCol,600,'center',mono);
  fade(k,()=>txt(String(n),x+62,baseline-h-46,51,valCol,600,'center'));
  if(i===3&&u<4.68){c.setLineDash([8,10]);box(x,baseline-325,127,325,'#8DAA9F');c.setLineDash([]);txt('?',x+64,baseline-175,70,G,500,'center')}
 }
 line(1062,baseline,1830,baseline,B,2.4);
 const v=out(u,5.4,.57);
 fade(v,()=>{loc(1651,264,0,.7+.3*v,()=>{dot(0,0,42,A);line(-20,0,-5,16,P,6);line(-6,16,23,-16,P,6);txt('一致',62,1,47,A,650)})})
}
function wish(t){
 const u=t-35; bg(M);head('05   /   许愿式生产力测试','WISH-TO-WORK    ·    01');
 let flow=out(u,0,.78);
 for(let i=0;i<22;i++){
  let v=out(u,.03*i,.77),y=278+i*23;
  c.beginPath();c.moveTo(820,y);c.bezierCurveTo(1170,y,1145,y+80*Math.sin(i/6+u),1521,y-165+9*i);stroke('#00846E',1.7*v+.1)
 }
 rect(0,170,932,710,M);
 reveal(u,0,80,177,1005,257,()=>txt('Wish',85,323,256,B,700,'left',sans,-16));
 reveal(u,.19,80,463,980,297,()=>txt('to Work',89,609,222,B,700,'left',sans,-9));
 const z=sm(u,1.2,.75);
 loc(1400+50*z,512,-.17+.24*z,.76+.24*flow,()=>{
  c.shadowColor='#006C5440';c.shadowBlur=24;c.shadowOffsetY=17;rect(-196,-253,392,506,P);c.shadowColor='transparent';
  txt('2026',-147,-154,73,B,700,'left',sans,-4);txt('年度汇报',-140,-64,48,B,600);
  line(-146,-7,146,-7,A,2);
  for(let i=0;i<4;i++)rect(-141+75*i,189-([80,126,102,158][i])*out(u,.65+i*.14,.75),55,([80,126,102,158][i])*out(u,.65+i*.14,.75),i===3?A:B);
  shapeCursor(66+90*(1-z),111+104*(1-z),1.8)
 })
 txt('第一关   /   年终汇报',104,854,44,B,580,'left',sans,2)
}
function report(t){
 bg(D);c.clearRect(112,112,1696,806);
 mark(130,64,M,.87);txt('本地试跑    /    网页改数与导出',178,66,29,P,550);
 txt('模拟数据    ·    非产品评分',1807,66,26,M,500,'right');
 const f=Math.min(269,Math.max(0,Math.round((t-39)*30))),pos=window.pointer[f],z=1.06,x=112+pos[0]*z,y=112+pos[1]*z;
 for(let click of [59,180]){let k=(f-click)/19;if(k>=0&&k<=1)fade(1-k,()=>dot(x,y,14+k*44,A,5))}
 let k=sm(f,95,15)*(1-sm(f,126,8));
 if(k){fade(k,()=>{rect(740,247,622,117,B);txt('360   →   480',1051,305,65,M,650,'center',mono,-3)})}
 shapeCursor(x,y,.76);
}
function captions(t,night){
 let l=window.lines.find(row=>row[0]<=t&&row[1]>t);
 if(!l)return;
 const text=l[2],col=night?P:B,accent=night?M:A;
 c.font='550 47px '+sans;
 const width=Math.min(1660,c.measureText(text).width+86),x=960-width/2,y=956;
 c.fillStyle=night?'#0C211EED':'#FFFFF2EE';
 c.beginPath();c.roundRect(x,y,width,74,16);c.fill();
 c.fillStyle=accent;c.fillRect(x,y,8,74);
 txt(text,960,993,47,col,550,'center',sans,1)
}
function wipe(t,at,col){
 let v=unit(t,at-.19,.38); if(v===0||v===1)return;
 let x=-2450+sm(v,0,1)*4810;
 poly([[x,0],[x+2440,0],[x+2160,1080],[x-280,1080]],col)
}
window.paintFrame=time=>{
 const t=Math.round(time*3000)/3000;c.save();c.clearRect(0,0,W,H);
 if(t<5)intro(t);else if(t<11)news(t);else if(t<15)title(t-11);
 else if(t<27)machine(t);else if(t<35)trace(t);
 else if(t<39)wish(t);else if(t<48)report(t);else title(t-48,true);
 captions(t,(t>=15&&t<27)||(t>=39&&t<48));
 for(const [at,col] of [[5,A],[11,M],[15,A],[27,M],[35,A],[39,B],[48,A]])wipe(t,at,col);
 c.restore()
}
})();

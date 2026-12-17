import {chromium} from 'playwright-core';
import {spawn, execFileSync} from 'node:child_process';
import {mkdirSync, readFileSync, writeFileSync} from 'node:fs';
import {once} from 'node:events';

const timeline = JSON.parse(readFileSync('long_timeline.json', 'utf8'));
const outDir = 'work/long-slides';
mkdirSync(outDir, {recursive:true});
const browser = await chromium.launch({channel:'chrome', headless:true});
const page = await browser.newPage({viewport:{width:1920,height:1080}});
await page.setContent(`<!doctype html><canvas width="1920" height="1080"></canvas>`);
await page.evaluate(() => {
  const c=document.querySelector('canvas'), g=c.getContext('2d');
  const paper='#F6F6EF', ink='#102421', green='#00866F', mint='#80F4C1', red='#FF794B', night='#0C211E';
  const sans='"Helvetica Neue",Arial,"PingFang SC",sans-serif', mono='Menlo,"PingFang SC",monospace';
  const esc=(v)=>String(v).replace(/\s+/g,' ').trim();
  function wrap(text,max){let out=[],line='';for(const ch of esc(text)){if(g.measureText(line+ch).width>max&&line){out.push(line);line=ch}else line+=ch}if(line)out.push(line);return out}
  function txt(s,x,y,size,col=ink,weight=600,font=sans,align='left'){g.fillStyle=col;g.font=`${weight} ${size}px ${font}`;g.textAlign=align;g.textBaseline='middle';g.fillText(s,x,y)}
  function box(x,y,w,h,col,r=0){g.fillStyle=col;g.beginPath();g.roundRect(x,y,w,h,r);g.fill()}
  function line(x,y,x2,y2,col,w=2){g.strokeStyle=col;g.lineWidth=w;g.beginPath();g.moveTo(x,y);g.lineTo(x2,y2);g.stroke()}
  function header(seg,chapter){const dark=['architecture','deepseek'].includes(seg.kind);g.fillStyle=dark?night:paper;g.fillRect(0,0,1920,1080);txt(`${chapter.number}   /   ${chapter.title}`,92,72,26,dark?mint:ink,600,mono);txt(`${Math.floor(seg.start/60).toString().padStart(2,'0')}:${Math.floor(seg.start%60).toString().padStart(2,'0')}`,1825,72,26,dark?mint:ink,500,mono,'right');line(92,118,1828,118,dark?'#47796e':'#9AA9A2',2);return dark}
  function draw(seg,chapter){const dark=header(seg,chapter), col=dark?paper:ink, accent=dark?mint:green, text=esc(seg.text); const p=seg.index;
    txt(chapter.title,94,188,64,accent,700); txt('2026 AGENT 技术年度回顾',94,245,25,dark?mint:green,600,mono);
    if(seg.kind==='intro'){box(90,330,920,420,night);box(1040,330,750,420,red);txt('排了个队',140,455,110,paper,750);txt('OpenClaw',140,570,68,mint,650,mono);txt('从回答问题，到交付工作',1080,486,60,ink,700);txt('深圳 · 2026.03.06',1080,590,40,ink,600,mono);}
    else if(seg.kind==='timeline'){line(150,500,1770,500,accent,8);for(let i=0;i<6;i++){const x=180+i*315;box(x-4,474,52,52,i<=p?accent:'#b8c8c0',26);txt(['2022','2023','2024','2025','2026','2027'][i],x-20,590,34,col,600,mono);txt(['写诗画画','内容生成','代码搭档','Claude/Codex','跨天跟进','待核验'][i],x-20,650,31,col,550);}}
    else if(seg.kind==='keywords'){const names=['MCP','Agent Skills','Computer Use','Context Engineering','Memory','Persistent Agent','Multi-Agent','Sandbox','Agent Identity','Evals'];for(let i=0;i<10;i++){const x=130+(i%5)*350,y=350+Math.floor(i/5)*180;box(x,y,300,104,i===p%10?accent:(dark?'#173b34':'#DDEBE3'),16);txt(String(i+1).padStart(2,'0'),x+24,y+30,24,dark?paper:green,600,mono);txt(names[i],x+24,y+72,29,i===p%10?ink:col,650);}}
    else if(seg.kind==='companies'){const names=['OpenAI','Anthropic','Google','Meta','Microsoft','NVIDIA'];for(let i=0;i<6;i++){const x=120+(i%3)*570,y=340+Math.floor(i/3)*230;box(x,y,500,170,i===p%6?accent:(dark?'#173b34':'#E5EEE8'),18);txt(names[i],x+28,y+58,42,i===p%6?ink:col,700);txt(['桌面开发','托管环境','云端跟踪','个人助手','企业治理','运行基础'][i],x+28,y+112,28,i===p%6?ink:accent,550);}}
    else if(seg.kind==='deepseek'){box(170,350,530,300,'#123F38',24);txt('DSH',435,470,100,mint,750,'center',mono);txt('工具与执行记录',435,555,32,paper,550,'center');for(let i=0;i<5;i++){line(780,415+i*68,1500,415+i*68,mint,4);box(760,395+i*68,36,36,i<=p%5?mint:'#416d62',18);txt(['Router','Worker','命令','工单','回查'][i],1530,415+i*68,29,col,600);}}
    else if(seg.kind==='architecture'){const cx=960,cy=520;box(cx-150,cy-100,300,200,accent,26);txt('Model',cx,cy-18,56,ink,700,'center');txt('推理模型',cx,cy+48,28,ink,550,'center');[['Context',430,325],['Tools',430,720],['Environment',1490,325],['Agent Loop',1490,720],['Guardrails',960,850]].forEach(([s,x,y],i)=>{line(cx,cy,x,y,dark?mint:green,3);box(x-160,y-52,320,104,dark?'#173b34':'#DDEBE3',16);txt(s,x,y,30,col,650,'center');});}
    else if(seg.kind==='cases'){const names=['Dots · 找房提醒','星布谷地 · 角色记忆','PUBG Ally · 语音队友'];for(let i=0;i<3;i++){const x=130+i*590;box(x,360,500,260,i===p%3?accent:(dark?'#173b34':'#E5EEE8'),22);txt(names[i],x+30,455,34,i===p%3?ink:col,700);txt(['持续跟踪','跨次对话','实时反应'][i],x+30,530,29,i===p%3?ink:accent,550);}}
    else if(seg.kind==='benchmark'){txt('六道题 · 三类交付',120,410,68,accent,700);for(let i=0;i<6;i++){const y=520+i*66;txt(`T0${i+1}`,150,y,28,col,650,mono);box(280,y-19,1040,38,'#DCE8E1',19);box(280,y-19,Math.max(80,(i<=p%7?0.9:0.35)*1040),38,i===p%6?accent:'#9BBFB1',19);txt(['小游戏','论文回查','改图表','账单去重','空间检查','广告核对'][i],1370,y,28,col,550);}}
    else if(seg.kind==='outlook'){box(120,350,760,330,accent,24);box(1040,350,760,330,dark?'#173b34':'#DDEBE3',24);txt('垂直智能体',500,455,48,ink,700,'center');txt('环境智能',1420,455,48,col,700,'center');txt('把问题交给该签字的人',500,560,30,ink,550,'center');txt('该提醒时开口，事情没变就安静',1420,560,30,col,550,'center');}
    const lines=wrap(text,1500).slice(0,4);box(150,820,1620,170,dark?'#102421EE':'#FFFFF2EE',18);g.fillStyle=accent;g.fillRect(150,820,10,170);lines.forEach((s,i)=>txt(s,205,858+i*35,30,col,550));
  }
  window.drawSlide=(seg,chapter)=>{draw(seg,chapter);return c.toDataURL('image/png').split(',')[1]}
});
for(const seg of timeline.segments){
 const chapter=timeline.chapters.find(x=>x.number===seg.chapter);
 const b=Buffer.from(await page.evaluate(([s,c])=>window.drawSlide(s,c),[seg,chapter]),'base64');
 writeFileSync(`${outDir}/slide-${String(seg.index).padStart(3,'0')}-${seg.chapter}.png`,b);
}
await browser.close();
const concat=[];
for(const seg of timeline.segments){const file=`${outDir}/slide-${String(seg.index).padStart(3,'0')}-${seg.chapter}.png`;concat.push(`file '${process.cwd()}/${file}'\nduration ${seg.end-seg.start}`)}
concat.push(`file '${process.cwd()}/${outDir}/slide-${String(timeline.segments.at(-1).index).padStart(3,'0')}-${timeline.segments.at(-1).chapter}.png'`);
writeFileSync('work/long-slides.txt',concat.join('\n')+'\n');
execFileSync('ffmpeg',['-v','error','-y','-f','concat','-safe','0','-i','work/long-slides.txt','-vsync','cfr','-r','30','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','work/long-video.mp4'],{stdio:'inherit'});
console.log('saved work/long-video.mp4');

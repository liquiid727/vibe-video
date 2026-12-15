import fs from "node:fs";
fs.mkdirSync("work",{recursive:true});
fs.mkdirSync("../previews",{recursive:true});
fs.copyFileSync("node_modules/gsap/dist/gsap.min.js","scene/gsap.min.js");
const lines=JSON.parse(fs.readFileSync("prep/lines.json","utf8"));
const time=t=>new Date(Math.round(t*1000)).toISOString().slice(11,23).replace(".",",");
const subs=lines.map(([a,b,text],i)=>{
 if(a<0||!(b>a)||b>50||(i&&a<lines[i-1][1]))throw Error("Subtitle timing error "+(i+1));
 return [i+1,time(a)+" --> "+time(b),text,""].join("\n")
});
fs.writeFileSync("scene/lines.js","window.lines="+JSON.stringify(lines)+";");
fs.writeFileSync("../previews/pilot.zh-CN.srt",subs.join("\n")+"\n");

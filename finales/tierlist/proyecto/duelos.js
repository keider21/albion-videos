const {chromium}=require('playwright-core');const fs=require('fs');
(async()=>{const D=JSON.parse(fs.readFileSync('data.json','utf8'));const b=await chromium.launch({channel:'msedge'});const p=await b.newPage({viewport:{width:1400,height:1200}});
const out=fs.existsSync('duelos.json')?JSON.parse(fs.readFileSync('duelos.json','utf8')):{};
for(const r of D){if(out[r.id])continue;const slug=r.en.toLowerCase().replace(/'/g,'').replace(/ /g,'-');
 for(let n=0;n<3;n++){try{await p.goto('https://albionfreemarket.com/builds/weapons/'+slug,{waitUntil:'networkidle',timeout:60000});await p.waitForTimeout(700);
  const t=await p.evaluate(()=>document.querySelector('main').innerText);
  if(!t.includes(r.en+' Builds'))throw new Error('titulo');
  const i=t.indexOf('Solo matchups'),j=t.indexOf('Community ',i);const seg=i<0?'':t.slice(i,j<0?i+1500:j);
  const am=seg.split(/\nAmericas\s*\n/)[1];const s=(am?am.split(/\nAsia\s*\n/)[0]:'').split('\n').map(x=>x.trim()).filter(Boolean);
  const list=(a,z)=>{const k=s.indexOf(a);if(k<0)return [];const e=s.indexOf(z,k+1);const g=s.slice(k+1,e<0?s.length:e),res=[];for(let m=0;m+1<g.length;m++)if(/^\d+%$/.test(g[m+1]))res.push([g[m],parseInt(g[m+1])]);return res;};
  out[r.id]={slug,strong:list('Strong against','Weak against'),weak:list('Weak against','Strong against'),block:seg.slice(0,600)};break;}
  catch(e){console.log('reintento',slug,e.message.split('\n')[0]);await p.waitForTimeout(5000);}}
 fs.writeFileSync('duelos.json',JSON.stringify(out,null,1));await p.waitForTimeout(400);}
await p.goto('https://albionfreemarket.com/pvp-tier-list/americas/solo',{waitUntil:'networkidle'});await p.waitForTimeout(3000);
fs.writeFileSync('metodo.txt',await p.evaluate(()=>document.querySelector('main').innerText));
console.log('OK',Object.keys(out).length,'de',D.length);await b.close();})();

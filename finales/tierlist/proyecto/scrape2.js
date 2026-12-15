const {chromium}=require('playwright-core');const fs=require('fs');
(async()=>{const b=await chromium.launch({channel:'msedge'});const p=await b.newPage({viewport:{width:1400,height:900}});
await p.goto('https://albionfreemarket.com/pvp-tier-list/americas/solo',{waitUntil:'networkidle'});await p.waitForTimeout(3000);
const rows=await p.evaluate(async()=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));const out=[];
for(const t of 'SABCDE'){const reg=document.querySelector(`[aria-label="${t} tier"]`);
for(const b of [...reg.querySelectorAll('button')].filter(b=>b.querySelector('img'))){const id=b.querySelector('img').src.match(/item\/([A-Z0-9_]+)\.png/)[1];const name=b.innerText.trim().split('\n')[0];
const get=()=>[...document.querySelectorAll('[aria-label^="Numbers of "]')].find(x=>x.getAttribute('aria-label')==='Numbers of '+name);
if(!get()){b.click();await sl(400);} if(!get()){b.click();await sl(900);}
const s=(get()?.innerText||'').split('\n').map(x=>x.trim()).filter(Boolean);
const g=k=>{const i=s.indexOf(k);return i>=0?s[i+1]:''};
const list=(a,z)=>{const i=s.indexOf(a);if(i<0)return [];const j=s.findIndex((x,n)=>n>i&&z.includes(x));const seg=s.slice(i+1,j<0?s.length:j);const r=[];for(let n=0;n+2<seg.length;n++)if(/%$/.test(seg[n+1]))r.push([seg[n],parseInt(seg[n+1]),parseInt(seg[n+2])]);return r;};
out.push({tier:t,name,id,en:name,rank:+((s.find(x=>x.startsWith('Rank '))||'').split(' ')[1]||0),kd_fair:+g('Fair K/D'),kd:+g('K/D'),pick:g('Pick rate'),fights:+g('Fights').replace(/,/g,''),used:g('Most used at'),strong:list('Strong against',['Weak against']),weak:list('Weak against',['Chance to win a solo fight at equal item power.','Player builds'])});}}
return out;});
fs.writeFileSync('data_nuevo.json',JSON.stringify(rows,null,1));console.log(rows.length,rows.filter(r=>!r.rank).map(r=>r.name));await b.close();})();

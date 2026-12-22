// node bajar_iconos.js <carpeta_arma>  -> baja los iconos de iconos.txt a <carpeta>/ico (render.albiononline.com)
const fs=require('fs'),path=require('path');
(async()=>{const H=path.resolve(process.argv[2]);fs.mkdirSync(H+'/ico',{recursive:true});
const sp=JSON.parse(fs.readFileSync(H+'/spell_sprites.json','utf8'));
const lines=fs.readFileSync(H+(fs.existsSync(H+'/iconos_faltan.txt')?'/iconos_faltan.txt':'/iconos.txt'),'utf8').split(/\r?\n/).filter(Boolean);let ok=0,bad=[];
for(const l of lines){let urls=[],out;
 if(l.startsWith('SPELL:')){const n=l.slice(6);out=`SPELL_${n.replace(/ /g,'_')}.png`;const c=sp[n]||[];urls=[`https://render.albiononline.com/v1/spell/${encodeURIComponent(n)}.png`,...[...new Set(c.map(x=>x[1]))].map(s=>`https://render.albiononline.com/v1/spell/${s}.png`)];}
 else{out=l+'.png';urls=[`https://render.albiononline.com/v1/item/${l}.png`];}
 if(fs.existsSync(H+'/ico/'+out)&&fs.statSync(H+'/ico/'+out).size>500){ok++;continue;}
 let done=false;for(const u of urls){try{const r=await fetch(u);if(r.ok){const b=Buffer.from(await r.arrayBuffer());if(b.length>500){fs.writeFileSync(H+'/ico/'+out,b);done=true;break;}}}catch(e){}}
 done?ok++:bad.push(l);}
console.log('ok',ok,'fallan',bad.length,bad.join(' | '));})();

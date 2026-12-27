// ancho estimado de los textos con fuente de título en el editor del PC (Perpetua Titling, todo mayúsculas)
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const F='/tmp/f/node_modules/@fontsource/cinzel/files/cinzel-latin-700-normal.woff2';
const b=await chromium.launch(),p=await b.newPage();await p.setContent(`<style>@font-face{font-family:T;src:url(data:font/woff2;base64,${fs.readFileSync(F).toString('base64')})}</style><canvas id=c></canvas><p style="font-family:T">a`);await p.evaluate(()=>document.fonts.load('20px T'));
for(const d of process.argv.slice(2)){const L=JSON.parse(fs.readFileSync(d+'/extras.json')).filter(l=>l.tipo=='texto'&&l.fuente=='titulo');
const r=await p.evaluate(L=>{const c=document.getElementById('c').getContext('2d');return L.map(l=>{c.font=l.tam+'px T';const m=f=>Math.max(...l.texto.split('\n').map(s=>c.measureText(f(s)).width));return [l.ini,l.texto,l.tam,l.w,Math.round(m(s=>s)),Math.round(m(s=>s.toUpperCase()))]})},L);
console.log(d);for(const x of r)if(x[5]>x[3]*.85)console.log(Math.floor(x[0]/60)+':'+(x[0]%60).toFixed(1),JSON.stringify(x.slice(1)),(x[5]/x[3]).toFixed(2))}await b.close()})()

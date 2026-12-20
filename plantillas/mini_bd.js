// uso (en el PC): node mini_bd.js <carpeta_trabajo con ico/ y ref/pvp_combate.jpg> <salida>
// renderiza mini_bd.html con cada entrada de mini_bd.json -> <salida>/miniatura_<n>.png (1080x1920)
const path=require('path'),fs=require('fs');let pw;try{pw=require('playwright-core')}catch(e){pw=require(path.join(__dirname,'..','render_mivoz','node_modules','playwright-core'))}
(async()=>{const H=path.resolve(process.argv[2]),O=path.resolve(process.argv[3]);fs.mkdirSync(O,{recursive:true});
const list=JSON.parse(fs.readFileSync(path.join(__dirname,'mini_bd.json'),'utf8'));
if(path.resolve(__dirname)!==H)fs.copyFileSync(path.join(__dirname,'mini_bd.html'),path.join(H,'mini_bd.html'));
const b=await pw.chromium.launch({channel:'msedge'});
for(const d of list){const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
await p.addInitScript(`window.D=${JSON.stringify(d)};`);await p.goto('file:///'+path.join(H,'mini_bd.html').replace(/\\/g,'/'));await p.waitForTimeout(1200);
const ok=await p.evaluate(()=>document.body.dataset.ok);if(ok!=='1')console.log('SOLAPE',d.n);await p.screenshot({path:path.join(O,'miniatura_'+d.n+'.png')});await p.close();console.log('ok',d.n)}
await b.close()})();

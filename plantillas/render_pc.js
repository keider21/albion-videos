// uso: node render_pc.js <carpeta> <html> [prev t1 t2 ...]   (Edge + playwright-core; ffmpeg en PATH)
const path=require('path'),fs=require('fs'),{spawn}=require('child_process');
let pw;try{pw=require('playwright-core');}catch(e){pw=require(path.join(__dirname,'..','render_mivoz','node_modules','playwright-core'));}
(async()=>{const H=path.resolve(process.argv[2]),HTML=process.argv[3],fps=30;const cfg=fs.readFileSync(path.join(H,'cfg.json'),'utf8');
const b=await pw.chromium.launch({channel:'msedge'});const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('requestfailed',r=>errs.push('fail '+r.url()));
await p.addInitScript(`window.CFG=${cfg};`);await p.goto('file:///'+path.join(H,HTML).replace(/\\/g,'/'));await p.waitForTimeout(1500);
if(errs.length)console.log('ERR',errs);
if(process.argv[4]==='prev'){for(const s of process.argv.slice(5)){await p.evaluate(x=>render(x),+s);await p.screenshot({path:path.join(H,`prev_${s}.jpg`),type:'jpeg',quality:70});}await b.close();console.log('prev ok');return;}
const total=await p.evaluate(()=>TOTAL);const out=path.join(H,'out.mp4');
const ff=spawn('ffmpeg',['-y','-f','image2pipe','-framerate',''+fps,'-i','-','-i',path.join(H,'voz.wav'),'-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-preset','medium','-c:a','aac','-b:a','160k','-ar','44100','-ac','2','-shortest','-movflags','+faststart',out],{stdio:['pipe','ignore','inherit']});
const N=Math.ceil(total*fps);
for(let i=0;i<N;i++){await p.evaluate(x=>render(x),i/fps);const buf=await p.screenshot({type:'jpeg',quality:90});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%300==0)console.log('frame',i,'/',N);}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('OK',out);})();

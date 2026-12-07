// node render.js <carpeta> [prev t1 t2 ...] | [desde hasta parte.mp4]
const path=require('path'),fs=require('fs'),{spawn}=require('child_process');const {chromium}=require('playwright');
(async()=>{const H=path.resolve(process.argv[2]);const cfg=fs.readFileSync(path.join(H,'cfg.json'),'utf8'),spec=fs.readFileSync(path.join(H,'spec.json'),'utf8');
const b=await chromium.launch();const p=await b.newPage({viewport:{width:960,height:540},deviceScaleFactor:2});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='warning'||m.type()==='error')errs.push(m.text())});p.on('requestfailed',r=>errs.push('fail '+r.url()));
await p.addInitScript(`window.CFG=${cfg};window.SPEC=${spec};`);await p.goto('file://'+path.join(H,'largo.html'));await p.waitForTimeout(1500);
if(errs.length)console.log('ERR',[...new Set(errs)].join('\n'));
if(process.argv[3]==='prev'){for(const s of process.argv.slice(4)){await p.evaluate(x=>render(x),+s);await p.screenshot({path:path.join(H,process.env.PREV||'prev',`p_${s}.jpg`),type:'jpeg',quality:70});}await b.close();return;}
const fps=30,a=+process.argv[3],z=Math.min(+process.argv[4],await p.evaluate(()=>TOTAL)),out=process.argv[5];
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',''+fps,'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-preset','veryfast',out],{stdio:['pipe','ignore','inherit']});
for(let i=Math.round(a*fps);i<Math.round(z*fps);i++){await p.evaluate(x=>render(x),i/fps);const buf=await p.screenshot({type:'jpeg',quality:88});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('OK',out);})();

// node render.js prev t1 t2 ...  |  node render.js <desde_frame> <hasta_frame> parte.mp4
const path=require('path'),fs=require('fs'),{spawn}=require('child_process');const {chromium}=require('playwright-core');
(async()=>{const H=__dirname,cfg=fs.readFileSync(path.join(H,'cfg.json'),'utf8'),spec=fs.readFileSync(path.join(H,'spec.json'),'utf8');
const b=await chromium.launch({channel:'msedge'});const p=await b.newPage({viewport:{width:960,height:540},deviceScaleFactor:2});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('requestfailed',r=>errs.push('fail '+r.url()));
await p.addInitScript(`window.CFG=${cfg};window.SPEC=${spec};`);await p.goto('file:///'+path.join(H,'tier.html').replace(/\\/g,'/'));await p.waitForTimeout(2500);
if(errs.length){console.log('ERR',[...new Set(errs)].join('\n'));process.exit(1);}
if(process.argv[2]==='prev'){fs.mkdirSync(path.join(H,'prev'),{recursive:true});for(const s of process.argv.slice(3)){await p.evaluate(x=>render(x),+s);await p.screenshot({path:path.join(H,'prev',`p_${s}.jpg`),type:'jpeg',quality:80});}await b.close();return;}
const fps=30,a=+process.argv[2],z=+process.argv[3],out=path.join(H,process.argv[4]);
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',''+fps,'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','28','-preset','veryfast',out],{stdio:['pipe','ignore','inherit']});
for(let i=a;i<z;i++){await p.evaluate(x=>render(x),i/fps);const buf=await p.screenshot({type:'jpeg',quality:88});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if((i-a)%900===0)console.log('frame',i-a,'/',z-a);}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('OK',out);})();

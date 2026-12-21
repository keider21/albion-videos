const path=require('path'),{spawn}=require('child_process');const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:1});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.goto('file://'+path.resolve(__dirname,'index.html'));await p.waitForTimeout(800);
if(errs.length)console.log('ERR',errs.join('\n'));
const TOTAL=await p.evaluate(()=>TOTAL);
if(process.argv[2]==='total'){console.log(TOTAL);await b.close();return;}
if(process.argv[2]==='prev'){for(const s of process.argv.slice(3)){await p.evaluate(x=>render(x),+s);await p.screenshot({path:`prev/p_${s}.jpg`,type:'jpeg',quality:70});}await b.close();return;}
const fps=30,a=+process.argv[2],z=Math.min(+process.argv[3],TOTAL),out=process.argv[4];
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',''+fps,'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-preset','veryfast',out],{stdio:['pipe','ignore','inherit']});
for(let i=Math.round(a*fps);i<Math.round(z*fps);i++){await p.evaluate(x=>render(x),i/fps);const buf=await p.screenshot({type:'jpeg',quality:88});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('OK',out);})();

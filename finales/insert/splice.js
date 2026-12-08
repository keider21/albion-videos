// node splice.js <carpeta_finales_clonada> <carpeta_salida>
// Inserta suscribete_insert.mp4 en cada largo, en el instante "corte" de cortes.json. No toca los originales.
const {execFileSync}=require('child_process'),fs=require('fs'),path=require('path');
const dir=process.argv[2],out=process.argv[3];fs.mkdirSync(out,{recursive:true});
const cortes=JSON.parse(fs.readFileSync(path.join(dir,'insert','cortes.json')));
const ins=path.join(dir,'insert','suscribete_insert.mp4');
const only=process.argv[4]; // opcional: un solo archivo (muestra)
for(const [f,c] of Object.entries(cortes)){
 if(only&&only!==f)continue;
 const src=path.join(dir,f),dst=path.join(out,f.replace('_largo.mp4','_largo_suscribete.mp4')),T=c.corte;
 const fc=`[0:v]trim=0:${T},setpts=PTS-STARTPTS,fps=30[v0];[0:a]atrim=0:${T},asetpts=PTS-STARTPTS,aresample=48000[a0];`+
 `[1:v]setpts=PTS-STARTPTS,fps=30,scale=1920:1080,setsar=1[v1];[1:a]asetpts=PTS-STARTPTS,aresample=48000[a1];`+
 `[0:v]trim=${T},setpts=PTS-STARTPTS,fps=30[v2];[0:a]atrim=${T},asetpts=PTS-STARTPTS,aresample=48000[a2];`+
 `[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][a]`;
 console.log('->',dst);
 execFileSync('ffmpeg',['-y','-loglevel','error','-i',src,'-i',ins,'-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',dst],{stdio:'inherit'});
}

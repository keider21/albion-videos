# hojas de contacto: hoja.py <proyecto> <tiempos.json> <cols> <w> <h> <por hoja> [escenas]
import json,subprocess,sys,glob,os,shutil
from PIL import Image
d,tj=sys.argv[1:3];cols,w,h,por=map(int,sys.argv[3:7]);only=sys.argv[7:]
T=json.load(open(tj));ts=[b-.4 for i,(a,b) in T.items() if not only or i in only]
shutil.rmtree('/tmp/pv',ignore_errors=True);os.makedirs('/tmp/pv')
subprocess.run(['node','prev.js',d,'/tmp/pv']+[f'{t:.2f}' for t in ts],check=True)
fs=sorted(glob.glob('/tmp/pv/*.jpg'))
for k in range(0,len(fs),por):
    g=fs[k:k+por];W=Image.new('RGB',(cols*w,h*-(-len(g)//cols)))
    for i,f in enumerate(g): W.paste(Image.open(f).resize((w,h)),(i%cols*w,i//cols*h))
    W.save(f'/tmp/h{k//por}.jpg',quality=88)
print(len(fs))

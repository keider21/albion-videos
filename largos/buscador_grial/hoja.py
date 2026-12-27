# fotogramas al final de cada escena, en hojas. uso: hoja.py carpeta tiempos.json salida ancho cols
import json,subprocess,sys,os,glob
from PIL import Image,ImageDraw
d,t,o,W,C=sys.argv[1:6];W=int(W);C=int(C);T=json.load(open(t));os.makedirs(o,exist_ok=True)
for f in glob.glob(o+'/*.jpg'): os.remove(f)
ts=[(i,round(v[1]-.15,2)) for i,v in T.items() if i!='miniatura']
if len(sys.argv)>6: ts=[x for x in ts if x[0] in sys.argv[6].split(',')]
n=4;ps=[subprocess.Popen(['node','prev.js',d,o]+[str(x[1]) for x in ts[k::n]]) for k in range(1)] if 0 else [subprocess.Popen(['node','prev.js',d,o]+[str(x[1]) for x in ts])]
[p.wait() for p in ps]
per=C*5
for p in range(0,len(ts),per):
    g=ts[p:p+per];ims=[Image.open(f'{o}/{round(x[1]*100):06d}.jpg') for x in g];h=round(W*ims[0].height/ims[0].width)
    s=Image.new('RGB',(W*C,(h+14)*((len(g)+C-1)//C)));q=ImageDraw.Draw(s)
    for k,(x,im) in enumerate(zip(g,ims)): s.paste(im.resize((W,h)),(k%C*W,k//C*(h+14)));q.text((k%C*W,k//C*(h+14)+h),x[0])
    s.save(f'/tmp/{o}_{p//per}.jpg',quality=88)

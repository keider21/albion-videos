# música de fondo original (síntesis), libre de derechos
import numpy as np,wave,sys,json
from scipy.signal import butter,lfilter
SR=44100;H=sys.argv[1];D=int(json.load(open(H+'/cfg.json'))['total'])+6;t=np.arange(int(SR*D))/SR
def f(n):return 440*2**((n-69)/12)
prog=[[45,52,57,60],[41,48,53,57],[43,50,55,59],[40,47,52,56]]  # Am F G E
bar=8.0;pad=np.zeros_like(t)
for i in range(int(D/bar)+1):
    a=int(i*bar*SR);b=min(int((i+1)*bar*SR)+SR,len(t))
    if a>=len(t):break
    tt=np.arange(b-a)/SR;env=np.minimum(1,tt/2.5)*np.minimum(1,np.maximum(0,(bar+1-tt))/2.5)
    for n in prog[i%4]:
        for det in(-0.08,0.08):
            pad[a:b]+=env*np.sin(2*np.pi*f(n+det)*tt+np.sin(2*np.pi*0.3*tt))*0.12
bb,ab=butter(2,900/(SR/2));pad=lfilter(bb,ab,pad)
# latido grave cada 0,75 s
beat=np.zeros_like(t);bl=int(0.35*SR);bt=np.arange(bl)/SR
k=np.sin(2*np.pi*(55+60*np.exp(-bt*25))*bt)*np.exp(-bt*9)
for s in np.arange(4,D-4,0.75):
    i=int(s*SR);g=1.0 if int(s/0.75)%4==0 else 0.55
    beat[i:i+bl]+=k[:len(beat[i:i+bl])]*g*0.5
x=pad+beat
fade=np.minimum(1,np.minimum(t/3,(D-t)/4));x*=fade
x/=np.max(np.abs(x))*1.05
st=np.stack([x,x],1)
w=wave.open(H+'/musica.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes());w.close()
print('ok')

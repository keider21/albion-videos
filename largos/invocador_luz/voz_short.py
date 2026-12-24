# Voz Cartesia Brandon por escena, con tiempos por palabra. Solo genera lo que falta o ha cambiado.
import json,base64,urllib.request,wave,os,sys,hashlib
from guion_short import G
from guion import hablado
from concurrent.futures import ThreadPoolExecutor
def una(x):
    i,s=x
    if not s: return
    t=hablado(s); h=hashlib.md5(t.encode()).hexdigest(); j=f'voz_s/{i}.json'
    if os.path.exists(j) and json.load(open(j))['h']==h: return
    b={"model_id":"sonic-3.6","transcript":t,"voice":{"mode":"id","id":"5cad89c9-d88a-4832-89fb-55f2f16d13d3"},"language":"es","output_format":{"container":"raw","encoding":"pcm_s16le","sample_rate":44100},"add_timestamps":True}
    r=urllib.request.urlopen(urllib.request.Request('https://api.cartesia.ai/tts/sse',json.dumps(b).encode(),{'Authorization':'Bearer x','Cartesia-Version':'2025-04-16','Content-Type':'application/json','User-Agent':'curl/8'}),timeout=180)
    a=b'';w=[]
    for l in r:
        if not l.startswith(b'data:'): continue
        d=json.loads(l[5:])
        if d['type']=='chunk': a+=base64.b64decode(d['data'])
        elif d['type']=='timestamps':
            k=d['word_timestamps']; w+=list(zip(k['words'],k['start'],k['end']))
        elif d['type']=='error': raise SystemExit(str(d))
    f=wave.open(f'voz_s/{i}.wav','wb');f.setnchannels(1);f.setsampwidth(2);f.setframerate(44100);f.writeframes(a);f.close()
    json.dump({'h':h,'dur':len(a)/88200,'w':w},open(j,'w'),ensure_ascii=False)
    return i
with ThreadPoolExecutor(2) as e: print([r for r in e.map(una,G) if r])

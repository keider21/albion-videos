import subprocess,json,re,difflib,unicodedata
from guion import hablado
from guion_short import G
from concurrent.futures import ThreadPoolExecutor
def f(x):
    i,s=x
    if not s:return
    r=subprocess.run(['curl','-sS','-m','120','https://api.cartesia.ai/stt','-H','Authorization: Bearer x','-H','Cartesia-Version: 2025-04-16','-F',f'file=@voz_s/{i}.wav','-F','model=ink-whisper','-F','language=es'],capture_output=True,text=True).stdout
    try:t=json.loads(r)['text']
    except Exception:return i,r[:200]
    n=lambda z:re.sub(r'[^a-z0-9 ]','',unicodedata.normalize('NFD',z.lower()).encode('ascii','ignore').decode()).split()
    a,b=n(hablado(s)),n(t);o=[(a[p:q],b[u:v]) for k,p,q,u,v in difflib.SequenceMatcher(None,a,b).get_opcodes() if k!='equal'];return i,o
with ThreadPoolExecutor(3) as e:
    for r in e.map(f,G):
        if r and r[1]:print(r)

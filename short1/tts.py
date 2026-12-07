import json,sys,requests,base64,re,os,struct
sys.path.insert(0,'.');from lineas import L
REP={'Q':['cu'],'W':['doble','u'],'E':['e'],'PvP':['pe','uve','pe'],'PvE':['pe','uve','e']}
def conv(text):
    out=[];m=[]
    for w in text.split():
        core=re.sub(r'[^\wÁÉÍÓÚáéíóúñÑ]','',w)
        pre=w[:w.find(core)] if core else ''; post=w[w.find(core)+len(core):] if core else ''
        if core in REP:
            r=REP[core][:]; r[0]=pre+r[0]; r[-1]=r[-1]+post
            out+=r; m.append(len(r))
        else: out.append(w); m.append(1)
    return ' '.join(out),m
def tts(text):
    body={"model_id":"sonic-3.6","transcript":text,"voice":{"mode":"id","id":"5cad89c9-d88a-4832-89fb-55f2f16d13d3"},"language":"es","output_format":{"container":"raw","encoding":"pcm_s16le","sample_rate":44100},"add_timestamps":True}
    r=requests.post("https://api.cartesia.ai/tts/sse",json=body,headers={"Authorization":"Bearer dummy","Cartesia-Version":"2025-04-16"},stream=True,timeout=120)
    r.raise_for_status()
    pcm=b'';words=[]
    for line in r.iter_lines():
        if not line or not line.startswith(b'data:'):continue
        d=json.loads(line[5:])
        if d.get('type')=='chunk' and d.get('data'):pcm+=base64.b64decode(d['data'])
        if d.get('type')=='timestamps':
            wt=d['word_timestamps'];words+=[{'text':a,'start':b,'end':c} for a,b,c in zip(wt['words'],wt['start'],wt['end'])]
        if d.get('type')=='error':print('ERR',d)
    return pcm,words
os.makedirs('lin',exist_ok=True)
idx=[int(x) for x in sys.argv[1:]] or range(len(L))
for i in idx:
    k,t=L[i]; tt,m=conv(t)
    pcm,w=tts(tt)
    open(f'lin/{i:02d}.pcm','wb').write(pcm)
    json.dump({'orig':t,'tts':tt,'map':m,'words':w},open(f'lin/{i:02d}.json','w'),ensure_ascii=False)
    print(i,k,round(len(pcm)/88200,2),'s',len(w),'w',sum(m),'exp')

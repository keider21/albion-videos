# python3 build.py <carpeta_arma> <paso>  paso: lineas | voz | junta | prev | todo
# Carpeta: spec.py (define LINES=[(clave,texto)], SCENES={clave:escena}, PANEL, SECTIONS, WEAPON)
import sys,os,json,re,importlib.util,wave,base64,shutil
H=os.path.abspath(sys.argv[1]);step=sys.argv[2];MOT=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,MOT)
sp=importlib.util.spec_from_file_location('spec',os.path.join(H,'spec.py'));S=importlib.util.module_from_spec(sp);sp.loader.exec_module(S)
L=S.LINES;SR=44100
def write_spec():
    json.dump({'scenes':S.SCENES,'sections':S.SECTIONS,'panel':S.PANEL,'brand':getattr(S,'BRAND',None)},open(f'{H}/spec.json','w'),ensure_ascii=False)
    shutil.copy(f'{MOT}/largo.html',f'{H}/largo.html')
    if not os.path.exists(f'{H}/ref'):shutil.copytree(f'{MOT}/../ref',f'{H}/ref')
def check():
    ks=[k for k,_ in L];assert len(ks)==len(set(ks)),'claves repetidas'
    for k in S.SCENES: assert k in ks,('escena sin línea',k)
    chars=sum(len(t) for _,t in L);print('líneas',len(L),'caracteres',chars)
    # iconos
    ids=set();sp_=set()
    def walk(n):
        if n['t'] in('row','col'):[walk(c) for c in n['c']]
        elif n['t'] in('item','vs'):ids.add(n['id'])
        elif n['t'] in('spell','bigsp'):sp_.add(n['n'])
        elif n['t']=='keys':[sp_.add(a[1]) for a in n['arr']]
    for n in S.SCENES.values():walk(n)
    for p in S.PANEL.values():
        for id,_l,*s in p['items']:(sp_ if s and s[0] else ids).add(id)
    for x in getattr(S,'EXTRA_ICONS',[]):ids.add(x)
    out=sorted(ids)+['SPELL:'+x for x in sorted(sp_)]
    open(f'{H}/iconos.txt','w').write('\n'.join(out)+'\n')
    import ao
    json.dump(ao.spell_map(sorted(sp_)),open(f'{H}/spell_sprites.json','w'),ensure_ascii=False)
    import glob
    os.makedirs(f'{H}/ico',exist_ok=True)
    fn=lambda x:x.replace('SPELL:','SPELL_').replace(' ','_')+'.png'
    for x in out:
        if not os.path.exists(f'{H}/ico/{fn(x)}'):
            for c in glob.glob(f'{MOT}/../*/ico/{fn(x)}')+glob.glob(f'{MOT}/../../largo1/ico/{fn(x)}')+glob.glob(f'{MOT}/../../short1/ico/{fn(x)}'):
                shutil.copy(c,f'{H}/ico/{fn(x)}');break
    miss=[x for x in out if not os.path.exists(f'{H}/ico/{fn(x)}')]
    open(f'{H}/iconos_faltan.txt','w').write('\n'.join(miss)+('\n' if miss else ''))
    print('iconos',len(out),'faltan',len(miss),miss)
REP={'Q':['cu'],'W':['doble','u'],'E':['e'],'PvP':['pe','uve','pe'],'PvE':['pe','uve','e'],'ZvZ':['zeta','uve','zeta'],'T8':['te','ocho'],'T4':['te','cuatro'],'T5':['te','cinco'],'T6':['te','seis'],'T7':['te','siete'],'IP':['i','pe'],'1v1':['uno','contra','uno'],'AoE':['a','o','e'],'CC':['ce','ce'],'DPS':['de','pe','ese']}
def conv(text):
    out=[];m=[]
    for w in text.split():
        core=re.sub(r'[^\wÁÉÍÓÚáéíóúñÑ]','',w)
        pre=w[:w.find(core)] if core else '';post=w[w.find(core)+len(core):] if core else ''
        if core in REP:
            r=REP[core][:];r[0]=pre+r[0];r[-1]=r[-1]+post;out+=r;m.append(len(r))
        else:out.append(w);m.append(1)
    return ' '.join(out),m
def tts(text):
    import requests
    body={"model_id":"sonic-3.6","transcript":text,"voice":{"mode":"id","id":"5cad89c9-d88a-4832-89fb-55f2f16d13d3"},"language":"es","output_format":{"container":"raw","encoding":"pcm_s16le","sample_rate":SR},"add_timestamps":True}
    r=requests.post("https://api.cartesia.ai/tts/sse",json=body,headers={"Authorization":"Bearer dummy","Cartesia-Version":"2025-04-16"},stream=True,timeout=180)
    r.raise_for_status();pcm=b'';words=[]
    for line in r.iter_lines():
        if not line or not line.startswith(b'data:'):continue
        d=json.loads(line[5:])
        if d.get('type')=='chunk' and d.get('data'):pcm+=base64.b64decode(d['data'])
        if d.get('type')=='timestamps':
            wt=d['word_timestamps'];words+=[{'text':a,'start':b,'end':c} for a,b,c in zip(wt['words'],wt['start'],wt['end'])]
        if d.get('type')=='error':print('ERR',d)
    return pcm,words
def voz(idx):
    os.makedirs(f'{H}/lin',exist_ok=True)
    for i in idx:
        k,t=L[i];tt,m=conv(t);pcm,w=tts(tt)
        open(f'{H}/lin/{i:02d}.pcm','wb').write(pcm)
        json.dump({'orig':t,'tts':tt,'map':m,'words':w},open(f'{H}/lin/{i:02d}.json','w'),ensure_ascii=False)
        print(i,k,round(len(pcm)/88200,2),'s')
def junta():
    t=0.4;out=b'\0\0'*int(SR*0.4);words=[];lines=[]
    for i,(k,txt) in enumerate(L):
        pcm=open(f'{H}/lin/{i:02d}.pcm','rb').read();d=json.load(open(f'{H}/lin/{i:02d}.json'))
        j=0
        for w,n in zip(d['orig'].split(),d['map']):
            seg=d['words'][j:j+n];j+=n
            if seg:words.append({'w':w,'s':round(t+seg[0]['start'],3),'e':round(t+seg[-1]['end'],3),'line':i})
        dur=len(pcm)/2/SR;lines.append({'k':k,'s':round(t,3),'e':round(t+dur,3)});out+=pcm;t+=dur
        nxt=L[i+1][0] if i+1<len(L) else ''
        gap=0.3 if nxt[:3]==k[:3] else 0.9
        if i==len(L)-1:gap=0.5      # cortar ~0,5 s tras la última palabra
        out+=b'\0\0'*int(SR*gap);t+=gap
    w=wave.open(f'{H}/voz.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(out);w.close()
    json.dump({'lines':lines,'words':words,'total':round(t,2)},open(f'{H}/cfg.json','w'),ensure_ascii=False)
    print('total',round(t,1),'s',round(t/60,2),'min')
    # capítulos
    cap=[]
    for sec in S.SECTIONS:
        ls=[l for l in lines if l['k'].startswith(sec[0])]
        if ls:cap.append((sec[0],ls[0]['s']))
    json.dump(cap,open(f'{H}/capitulos.json','w'))
if step in('lineas','todo'):write_spec();check()
if step in('voz','todo'):
    idx=[int(x) for x in sys.argv[3:]] or range(len(L));voz(idx)
if step in('junta','todo'):write_spec();junta()
if step=='prev':write_spec()

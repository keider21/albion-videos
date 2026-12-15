# Pone voz (Cartesia Brandon, sonic-3.6) al tier list: python3 retime.py <paso> [indices]  paso: voz | junta
# voz: genera lin/NN.pcm+json por linea del guion (lee cfg_lectura.json); junta: voz.wav + cfg.json + spec.json con tiempos nuevos
import sys,os,json,re,base64,wave,shutil
H=os.path.dirname(os.path.abspath(__file__));SR=44100
if not os.path.exists(f'{H}/cfg_lectura.json'): shutil.copy(f'{H}/cfg.json',f'{H}/cfg_lectura.json')
if not os.path.exists(f'{H}/spec_lectura.json'): shutil.copy(f'{H}/spec.json',f'{H}/spec_lectura.json')
C0=json.load(open(f'{H}/cfg_lectura.json'));S0=json.load(open(f'{H}/spec_lectura.json'))
n=len(C0['lines']);LT=[[w['w'] for w in C0['words'] if w['line']==i] for i in range(n)]
REP={'Q':['cu'],'W':['doble','u'],'E':['e'],'PvP':['pe','uve','pe'],'PvE':['pe','uve','e'],'ZvZ':['zeta','uve','zeta'],'IP':['i','pe'],'KD':['ka','de'],'tier':['tir'],'Tier':['Tir'],'T8':['te','ocho'],'T4':['te','cuatro'],'T5':['te','cinco'],'T6':['te','seis'],'T7':['te','siete'],'1v1':['uno','contra','uno']}
def conv(words):
    out=[];m=[]
    for w in words:
        core=re.sub(r'[^\wÁÉÍÓÚáéíóúñÑ]','',w);pre=w[:w.find(core)] if core else '';post=w[w.find(core)+len(core):] if core else ''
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
step=sys.argv[1]
if step=='chars':print(sum(len(conv(l)[0]) for l in LT),'caracteres',n,'lineas')
if step=='voz':
    os.makedirs(f'{H}/lin',exist_ok=True)
    idx=[int(x) for x in sys.argv[2:]] or range(n)
    for i in idx:
        if os.path.exists(f'{H}/lin/{i:03d}.json') and len(sys.argv)<3:continue
        t,m=conv(LT[i]);pcm,w=tts(t)
        open(f'{H}/lin/{i:03d}.pcm','wb').write(pcm);json.dump({'orig':LT[i],'tts':t,'map':m,'words':w},open(f'{H}/lin/{i:03d}.json','w',encoding='utf8'),ensure_ascii=False)
        print(i,round(len(pcm)/2/SR,2),'s',len(t),'car',flush=True)
if step=='junta':
    t=1.3;out=b'\0\0'*int(SR*t);words=[];lines=[];keys=[l['k'] for l in C0['lines']];bad=0
    for i in range(n):
        pcm=open(f'{H}/lin/{i:03d}.pcm','rb').read();d=json.load(open(f'{H}/lin/{i:03d}.json'));dur=len(pcm)/2/SR;orig=d['orig'];tw=d['words']
        if len(tw)==len(d['tts'].split()):
            j=0
            for w,m in zip(orig,d['map']):
                seg=tw[j:j+m];j+=m;words.append({'w':w,'s':round(t+seg[0]['start'],3),'e':round(t+seg[-1]['end'],3),'line':i})
        else:
            bad+=1;tot=sum(len(w)+2 for w in orig);a=0
            for w in orig:
                b=a+(len(w)+2)/tot*dur;words.append({'w':w,'s':round(t+a,3),'e':round(t+b,3),'line':i});a=b
        s=t;e=t+dur;t+=dur;out+=pcm
        ex=0
        sc=S0['scenes'][i];wc=sc.get('w')
        if wc:ex=0.6+0.3*(len(wc['win'])+len(wc['lose']))
        t+=ex;out+=b'\0\0'*int(SR*ex);lines.append({'k':keys[i],'s':round(s,3),'e':round(t if wc else e,3)})
        nxt=keys[i+1] if i+1<n else '';g=0.45 if nxt[:2]==keys[i][:2] else 0.9
        t+=g;out+=b'\0\0'*int(SR*g)
    total=round(t+2.5,2);out+=b'\0\0'*int(SR*2.5)
    w=wave.open(f'{H}/voz.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(out);w.close()
    S=json.loads(json.dumps(S0));board=[]
    for i,sc in enumerate(S['scenes']):
        c=sc.get('w')
        if not c:continue
        ws=[x for x in words if x['line']==i];land=round(lines[i]['e']-0.15,3);tt=min(ws[sc['tierAt']]['s'],land-1.25)
        sc['tt']=round(tt,3);sc['fly']=[round(land-0.8,3),land];board.append({'id':c['id'],'tier':c['tier'],'t':land})
    S['board']=board
    json.dump({'words':words,'lines':lines,'total':total},open(f'{H}/cfg.json','w',encoding='utf8'),ensure_ascii=False);json.dump(S,open(f'{H}/spec.json','w',encoding='utf8'),ensure_ascii=False)
    ts=lambda x:f'{int(x//3600)}:{int(x//60)%60:02d}:{int(x%60):02d}' if x>=3600 else f'{int(x//60)}:{int(x%60):02d}'
    ini={}
    for l in lines:k=l['k'];ini.setdefault(k.split('_')[0] if '_' in k else ('fin' if k.startswith('fin') else 'hook'),l['s'])
    import re as _re
    nm={sc[0]:_re.sub('<[^>]+>','',sc[1]).capitalize().replace(' A ',' a ') for sc in S0['sections']}
    nm['t5']='Último tramo: aquí salen las de la tier S'
    cap=[('0:00','Qué es el KD justo')]+[(ts(ini[f't{j}']),nm[f't{j}']) for j in range(1,6)]+[(ts(ini['fin']),'Resumen de la tier list')]
    json.dump(cap,open(f'{H}/capitulos.json','w',encoding='utf8'),ensure_ascii=False)
    open(f'{H}/guion.txt','w',encoding='utf8').write('\n'.join(f'[{ts(l["s"])}] {" ".join(LT[i])}' for i,l in enumerate(lines)))
    print('total',total,round(total/60,2),'min; lineas con tiempos de respaldo',bad);print(cap)

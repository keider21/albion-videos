import json,sys,struct,wave
sys.path.insert(0,'.');from lineas import L
SR=44100;out=b'';t=0.6;out=b'\0\0'*int(SR*0.6)
words=[];lines=[]
for i,(k,txt) in enumerate(L):
    pcm=open(f'lin/{i:02d}.pcm','rb').read(); d=json.load(open(f'lin/{i:02d}.json'))
    ow=d['orig'].split(); tw=d['words']; j=0
    for w,n in zip(ow,d['map']):
        seg=tw[j:j+n]; j+=n
        if seg: words.append({'w':w,'s':round(t+seg[0]['start'],3),'e':round(t+seg[-1]['end'],3),'line':i})
    dur=len(pcm)/2/SR
    lines.append({'k':k,'s':round(t,3),'e':round(t+dur,3)})
    out+=pcm; t+=dur
    nxt=L[i+1][0] if i+1<len(L) else ''
    gap=0.3 if nxt[:3]==k[:3] else 0.9
    if i==len(L)-1: gap=1.5
    out+=b'\0\0'*int(SR*gap); t+=gap
w=wave.open('voz.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(out);w.close()
json.dump({'lines':lines,'words':words,'total':round(t,2)},open('cfg.json','w'),ensure_ascii=False)
print('total',round(t,1),'s',len(words),'words')

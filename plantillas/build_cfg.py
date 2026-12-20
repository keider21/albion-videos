# uso: python build_cfg.py <carpeta>  (lee lineas.json + mark_g1_align.json, escribe cfg.json; offset 0.3 s)
import json,sys,os,re
d=sys.argv[1];OFF=0.3
L=json.load(open(os.path.join(d,'lineas.json'),encoding='utf-8'))
A=json.load(open(os.path.join(d,'mark_g1_align.json'),encoding='utf-8'))
aw=[w for w in A['words'] if re.search(r'\w',w['text'])]
sw=[(w,i) for i,l in enumerate(L) for w in l.split()]
words=[];j=0
norm=lambda s:re.sub(r'[^\w]','',s.lower())
for k,(w,li) in enumerate(sw):
    if j<len(aw):
        a=aw[j];j+=1
        words.append({"w":w,"s":round(a['start']+OFF,3),"e":round(a['end']+OFF,3),"line":li})
    else:
        p=words[-1];words.append({"w":w,"s":p['e'],"e":p['e']+0.2,"line":li})
if len(aw)!=len(sw):print('AVISO palabras alineadas',len(aw),'guion',len(sw))
lines=[{"s":min(w['s'] for w in words if w['line']==i),"e":max(w['e'] for w in words if w['line']==i)} for i in range(len(L))]
json.dump({"lines":lines,"words":words,"total":round(words[-1]['e']+1.2,2)},open(os.path.join(d,'cfg.json'),'w',encoding='utf-8'),ensure_ascii=False)
print('cfg ok',len(words),'palabras, total',words[-1]['e']+1.2)

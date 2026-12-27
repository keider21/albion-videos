import json,sys
from collections import Counter
def k(x):
    x=dict(x);x.pop('id',None)
    for t in('ini','fin'): x[t]=round(x[t]*30)
    return json.dumps(x,sort_keys=True)
A,B=[[k(x) for x in json.load(open(f))] for f in sys.argv[1:3]]
a,b=Counter(A),Counter(B);t=set()
for s,c in(('-',a-b),('+',b-a)):
    for x in c.elements():
        x=json.loads(x);print(s,x['ini']/30//.01/100,x['fin']/30//.01/100,x['tipo'],(x.get('texto') or x['src'])[:44])
        if x['tipo']!='audio': t|=set(range(int(x['ini']//900),int((x['fin']-1)//900)+1))
print('trozos',sorted(t))

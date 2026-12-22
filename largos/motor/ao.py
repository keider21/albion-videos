# Herramienta: python3 ao.py <ITEM_ID|texto> -> hechizos (nombre ES/EN, descripción) y búsqueda de ítems por nombre.
# Necesita en /tmp/ao: items.json, spells.json, localization.json de raw.githubusercontent.com/ao-data/ao-bin-dumps/master/
import json,sys,os,re
D='/tmp/ao'
def get():
    os.makedirs(D,exist_ok=True)
    for f in ('items.json','spells.json','localization.json'):
        if not os.path.exists(f'{D}/{f}'):
            os.system(f'curl -s -m 180 -o {D}/{f} https://raw.githubusercontent.com/ao-data/ao-bin-dumps/master/{f}')
get()
_loc=None
def loc():
    global _loc
    if _loc is None:
        _loc={}
        for t in json.load(open(f'{D}/localization.json'))['tmx']['body']['tu']:
            v=t.get('tuv',[]);v=v if isinstance(v,list) else [v]
            _loc[t['@tuid']]={x['@xml:lang']:x['seg'] for x in v}
    return _loc
_it=None
def items():
    global _it
    if _it is None:
        _it={}
        for sec,v in json.load(open(f'{D}/items.json'))['items'].items():
            if isinstance(v,dict):v=[v]
            if isinstance(v,list):
                for it in v:
                    if isinstance(it,dict) and '@uniquename' in it:_it[it['@uniquename']]=it
    return _it
_sp=None
def spells():
    global _sp
    if _sp is None:
        _sp={}
        d=json.load(open(f'{D}/spells.json'))
        def walk(n):
            if isinstance(n,dict):
                if '@uniquename' in n and '@uisprite' in n:_sp.setdefault(n['@uniquename'],n)
                for v in n.values():walk(v)
            elif isinstance(n,list):[walk(x) for x in n]
        walk(d);
    return _sp
def name(tag,lang='ES-ES'):
    l=loc().get(tag,{});return l.get(lang) or l.get('ES-ES') or l.get('EN-US')
def spell_list(uid,depth=0):
    it=items().get(uid)
    if not it:return []
    c=it.get('craftingspelllist');out=[]
    if not c:return out
    if '@reference' in c:out=spell_list(c['@reference'],depth+1)
    rm=c.get('removespell');rm=[rm] if isinstance(rm,dict) else (rm or [])
    for r in rm:out=[s for s in out if s[0]!=r['@uniquename']]
    cs=c.get('craftspell');cs=[cs] if isinstance(cs,dict) else (cs or [])
    for s in cs:out.append((s['@uniquename'],s.get('@slots'),s.get('@tag'),s.get('@namelocatag')))
    ps=c.get('passivespell');ps=[ps] if isinstance(ps,dict) else (ps or [])
    for s in ps:out.append((s['@uniquename'],'P',s.get('@tag'),None))
    return out
def show(uid):
    it=items().get(uid)
    if not it:print('no existe',uid);return
    print(uid,'|',name('@ITEMS_'+uid),'|',name('@ITEMS_'+uid,'EN-US'))
    for u,slot,tag,_ in spell_list(uid):
        sp=spells().get(u,{})
        nm=sp.get('@namelocatag') or '@SPELLS_'+u;ds=sp.get('@descriptionlocatag') or nm+'_DESC'
        print(' ',slot,u,'|',name(nm),'|',name(nm,'EN-US'),'|',(name(ds) or '')[:230].replace('\n',' '))
def find(txt):
    t=txt.lower()
    for k,v in loc().items():
        if k.startswith('@ITEMS_T4_') and not k.endswith('_DESC') and any(t in (s or '').lower() for s in (v.get('ES-ES'),v.get('EN-US'))):print(k[7:],'|',v.get('ES-ES'),'|',v.get('EN-US'))
if __name__=='__main__':
    for a in sys.argv[1:]:
        (show if re.match(r'^T\d_',a) else find)(a)

def spell_map(names):
    """nombres EN -> (uniquename, uisprite) para bajar iconos de render.albiononline.com/v1/spell/<uisprite>.png"""
    by={}
    for u,sp in spells().items():
        nm=name(sp.get('@namelocatag') or '@SPELLS_'+u,'EN-US')
        if nm:by.setdefault(nm,[]).append((u,sp['@uisprite']))
    return {n:by.get(n) for n in names}

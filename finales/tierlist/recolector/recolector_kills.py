# Recolector de kills 1 contra 1 de Albion Online (API oficial del juego). Solo stdlib.
# Uso: python recolector_kills.py [carpeta_datos]   (se ejecuta cada 20 min con el Programador de tareas)
# Guarda una línea JSON por kill en solitario en <carpeta>/solo_<servidor>.jsonl, sin repetir (por EventId).
import sys,os,json,time,urllib.request
D=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'datos_kills')
os.makedirs(D,exist_ok=True)
SERV={'eu':'https://gameinfo-ams.albiononline.com','us':'https://gameinfo.albiononline.com'}
def get(u):
    for n in range(3):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=40))
        except Exception: time.sleep(4)
    return None
def weapon(p):
    m=(p.get('Equipment') or {}).get('MainHand');return m['Type'] if m else None
tot={}
for srv,base in SERV.items():
    f=f'{D}/solo_{srv}.jsonl';seen=set()
    if os.path.exists(f):
        for l in open(f,encoding='utf8'):
            try:seen.add(json.loads(l)['id'])
            except Exception:pass
    new=0;pages=0
    with open(f,'a',encoding='utf8') as out:
        for off in range(0,1100,51):
            ev=get(f'{base}/api/gameinfo/events?limit=51&offset={off}')
            if not ev: break
            pages+=1
            for e in ev:
                i=e['EventId']
                if i in seen or e.get('numberOfParticipants')!=1 or e.get('groupMemberCount')!=1: continue
                k,v=e['Killer'],e['Victim'];kw,vw=weapon(k),weapon(v)
                if not kw or not vw: continue
                seen.add(i);new+=1
                out.write(json.dumps({'id':i,'t':e['TimeStamp'][:19],'kw':kw,'kip':round(k.get('AverageItemPower') or 0),'vw':vw,'vip':round(v.get('AverageItemPower') or 0)})+'\n')
            time.sleep(0.4)
    tot[srv]=(new,len(seen),pages)
open(f'{D}/recolector.log','a').write(time.strftime('%Y-%m-%d %H:%M:%S ')+json.dumps(tot)+'\n')
print(tot)

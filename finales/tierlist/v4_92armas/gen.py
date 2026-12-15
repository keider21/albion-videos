# Genera tier.html (formato de los largos) sin audio: subtítulos a ritmo de lectura.
import json,os,re,shutil,time,urllib.request,glob,random
H=os.path.dirname(os.path.abspath(__file__));ED=os.path.abspath(f'{H}/../..')
LIB=f'{ED}/videos de albion/recursos';ICO=f'{H}/ico';REF=f'{H}/ref'
D=json.load(open(f'{H}/data.json',encoding='utf8'));B=json.load(open(f'{H}/builds.json',encoding='utf8'))
ES={r['en']:r['es'] for r in D}
MIN=int(os.environ.get('MIN_PELEAS','0'));D=[r for r in D if r['fights']>=MIN]  # quita armas con pocas peleas
NOIC=os.environ.get('NOICONS')
os.makedirs(ICO,exist_ok=True);os.makedirs(REF,exist_ok=True)

def rama(i):
    for k,v in [('CURSEDSTAFF|DEMONICSTAFF|SKULLORB','bastones_maldicion'),('NATURESTAFF|WILDSTAFF','bastones_naturaleza'),('FIRESTAFF|INFERNOSTAFF|FIRE_RINGPAIR','bastones_fuego'),
      ('HOLYSTAFF|DIVINESTAFF','bastones_sagrados'),('ARCANE|ENIGMATIC','bastones_arcanos'),('FROSTSTAFF|GLACIAL|ICECRYSTAL|ICEGAUNTLETS','bastones_escarcha'),('SHAPESHIFTER','bastones_cambiaformas'),
      ('KNUCKLES','guantes'),('CROSSBOW','ballestas'),('BOW|WARBOW','arcos'),('SPEAR|GLAIVE|HARPOON|TRIDENT','lanzas'),('DAGGER|RAPIER|CLAWPAIR|SICKLE|TWINSCYTHE','dagas'),
      ('AXE|HALBERD|SCYTHE','hachas'),('HAMMER|POLEHAMMER','martillos'),('MACE|FLAIL|ROCKSTAFF|RAM_','mazas'),('SWORD|CLAYMORE|CLEAVER|SCIMITAR','espadas'),('QUARTERSTAFF|IRONCLAD|DOUBLEBLADED|COMBATSTAFF','lanzas')]:
        if re.search(k,i): return 'armas/'+v
    return 'armas/otras'
def carpeta(i):
    for p,c in [('_HEAD_','cabeza'),('_ARMOR_','pecho'),('_SHOES_','botas'),('_CAPEITEM','capas'),('_OFF_','otra_mano')]:
        if p in i: return c
    return rama(i)
def icono(i):
    dst=f'{ICO}/{i}.png'
    if os.path.exists(dst): return
    c=glob.glob(f'{LIB}/**/{i}.png',recursive=True)
    if c: shutil.copy(c[0],dst); return
    for n in range(4):
        try:
            data=urllib.request.urlopen(f'https://render.albiononline.com/v1/item/{i}.png?size=217',timeout=60).read()
            d=f'{LIB}/{carpeta(i)}';os.makedirs(d,exist_ok=True)
            open(f'{d}/{i}.png','wb').write(data);open(dst,'wb').write(data);return
        except Exception as e: time.sleep(3)
    raise SystemExit('sin icono '+i)

# builds de la tier S (equipo más usado en Américas)
SLOT={'_OFF_':'SECUNDARIA','_HEAD_':'CABEZA','_ARMOR_':'PECHO','_SHOES_':'PIES','_CAPEITEM':'CAPA'}
NAMES=json.load(open(f'{H}/build_names.json',encoding='utf8')) if os.path.exists(f'{H}/build_names.json') else {}
def build_of(wid):
    out=[];seen=set()
    for i,_ in B[wid]['imgs'][1:]:
        sl=next((v for k,v in SLOT.items() if k in i),None)
        if not sl or sl in seen: break
        seen.add(sl)
        if i not in NAMES:
            for n in range(8):
                try:
                    d=json.load(urllib.request.urlopen(urllib.request.Request(f'https://gameinfo.albiononline.com/api/gameinfo/items/{i}/data',headers={'User-Agent':'Mozilla/5.0'}),timeout=40))
                    NAMES[i]=re.sub(r'\s+del [Aa]nciano$','',d['localizedNames']['ES-ES']);break
                except Exception: time.sleep(10)
            time.sleep(1.2);json.dump(NAMES,open(f'{H}/build_names.json','w',encoding='utf8'),ensure_ascii=False)
        out.append((i,sl,NAMES[i]))
    return out

for r in D:
    if not NOIC: icono(r['id'])
BUILDS={r['id']:build_of(r['id']) for r in D if r['tier']=='S'}
for b in BUILDS.values():
    for i,_,_ in b:
        if not NOIC: icono(i)

# ---------- guion ----------
num=lambda x:f'{x:.2f}'.replace('.',',')
mil=lambda n:f'{n:,}'.replace(',','.')
def vsx(x): return ES.get(x[0],x[0]),x[1]
LINES=[]   # (clave, texto, escena)  escena: cartas con 'at' = índice de palabra
def line(k,parts,extra=None):
    text=[];cards=[]
    for t,card in parts:
        if card: cards.append(dict(card,at=len(text)))
        text+=t.split()
    LINES.append((k,' '.join(text),dict(extra or {},cards=cards)))
def say(k,text,sc=None): LINES.append((k,text,sc or {'cards':[]}))

def resumen(r,n):
    s,w=r['strong'],r['weak']
    if not s and not w: return ['La página no da ningún duelo claro.','Sin duelos claros en la página.'][n%2]
    if s and w:
        b,_=vsx(w[0]);return f'Gana {len(s)} y pierde {len(w)}; ojo con {b}.'
    if s:
        a,p=vsx(s[0]);return f'Solo aparecen victorias: {len(s)}. La mejor, {a}.'
    b,q=vsx(w[0]);return f'Solo aparecen derrotas: {len(w)}. La peor, {b}.'
def frase(r,n):
    kd=num(r['kd_fair']);name=r['es'];f=r['fights']
    open_=[f'{name}: KD justo de {kd}.',f'{name}, con {kd}.',f'Turno de {name}: {kd} de KD justo.',f'{name} se queda en {kd}.',f'Ahora, {name}: {kd}.'][n%5]
    extra=resumen(r,n)
    if f<700: extra+=[f' Ojo, solo {mil(f)} peleas.',f' Poca muestra: {mil(f)} peleas.'][n%2]
    va=[f'A la tier {r["tier"]}.',f'Va a la {r["tier"]}.',f'Tier {r["tier"]}.',f'Cae en la {r["tier"]}.'][n%4]
    return f'{open_} {extra}',va
IDEN={r['en']:r['id'] for r in D}
def duelos(l): return [{'n':ES.get(x[0],x[0]),'p':x[1],'id':IDEN.get(x[0])} for x in l[:5]]
def carta(r):
    return {'id':r['id'],'name':r['es'],'kd':num(r['kd_fair']),'tier':r['tier'],'win':duelos(r['strong']),'lose':duelos(r['weak']),'fights':mil(r['fights']),'rank':r['rank'],'raw':num(r['kd']),'pick':r['pick'].replace('.',',').replace('%',' %')}

# ---------- orden al azar (semilla fija, reproducible) ----------
SEED=20261214;rng=random.Random(SEED)
otros=[r for r in D if r['tier']!='S'];eses=[r for r in D if r['tier']=='S']
rng.shuffle(otros);rng.shuffle(eses)
N=len(D);FIN=24;CORTE=N-FIN;SZ=-(-N//5)
fin=otros[CORTE:]+eses;rng.shuffle(fin);orden=otros[:CORTE]+fin
def malos(o):
    return sum(rama(o[i]['id'])==rama(o[i-1]['id']) for i in range(1,len(o)))+sum(o[i]['tier']==o[i-1]['tier']==o[i-2]['tier'] for i in range(2,len(o)))
for _ in range(200000):
    m=malos(orden)
    if not m: break
    i=rng.randrange(N);lo,hi=(0,CORTE) if i<CORTE else (CORTE,N);j=rng.randrange(lo,hi)
    orden[i],orden[j]=orden[j],orden[i]
    if malos(orden)>m: orden[i],orden[j]=orden[j],orden[i]
assert len({r['id'] for r in orden})==N and all(r['tier']!='S' for r in orden[:CORTE])
json.dump({'semilla':SEED,'sin_violaciones':malos(orden)==0,'orden':[{'n':i+1,'id':r['id'],'arma':r['es'],'tier':r['tier']} for i,r in enumerate(orden)]},open(f'{H}/orden.json','w',encoding='utf8'),ensure_ascii=False,indent=0)

say('hook1',f'En esta tier list vamos a ver qué armas son mejores según su KD justo en duelos en solitario.',{'cards':[],'big':f'<span class="g">{N} ARMAS</span><br>según su KD justo','chips':['Duelos en solitario','Últimos 28 días']})
say('hook2','El KD justo son las kills por cada muerte, comparadas con otras armas en peleas con la misma diferencia de IP. 1,00 es el arma típica.',{'cards':[],'big':'KD <span class="g">JUSTO</span>','chips':['Kills por muerte','1,00 = arma típica']})
say('hook3','En cada arma verás contra cuáles gana y contra cuáles pierde, con el porcentaje de victoria a igual IP. El KD sale de todas sus peleas, no solo de esos duelos.',{'cards':[],'big':'<span class="g">GANA</span> y <span class="r">PIERDE</span>','chips':['Hasta 5 y 5 duelos','A igual IP']})
OLDN={}
if os.path.exists(f'{H}/orden_120.json'):
    _k=0
    for _e in json.load(open(f'{H}/orden_120.json',encoding='utf8'))['orden']:
        if _e['tier']!='S': OLDN[_e['id']]=_k;_k+=1
vistas_s=0;n=0
for idx,r in enumerate(orden):
    sec=min(idx//SZ,4)+1;k=f't{sec}_{idx:03d}'
    if idx==N//2: say(f't{sec}_{idx:03d}0','Vamos por la mitad. Si te está sirviendo, suscríbete ahora, que las de la tier S todavía no han salido.',{'cards':[],'big':'<span class="r">SUSCRÍBETE</span>','chips':['La tier S está por salir']})
    if r['tier']=='S':
        vistas_s+=1
        if vistas_s==len(eses): say(f't{sec}_{idx:03d}0','Queda una sola arma de la tier S. Antes de verla, suscríbete, que voy a seguir sacando guías de estas armas.',{'cards':[],'big':'Falta una <span class="g">S</span>…','chips':['Suscríbete antes de verla']})
        more=f'{r["es"]}: {num(r["kd_fair"])} de KD justo en {mil(r["fights"])} peleas.'
        if r['fights']<700: more+=f' Pero ojo: con tan poca gente usándola, no la tomes como segura. Sin ajustar, su KD es de {num(r["kd"])}.'
        more+=' '+resumen(r,len(LINES))
        va='Directa a la tier S.'
    else:
        more,va=frase(r,OLDN.get(r['id'],n));n+=1
    LINES.append((k+'a',f'{more} {va}',{'cards':[],'w':carta(r),'tierAt':len(more.split())}))
    if r['tier']=='S':
        pz={'SECUNDARIA':'en la otra mano','CABEZA':'en la cabeza','PECHO':'en el pecho','PIES':'en los pies','CAPA':'y la'}
        txt='En PvP en general, lo que más se lleva con ella: '+', '.join(f'{pz[s]} {nm}' for _,s,nm in BUILDS[r['id']])+'.'
        c=carta(r);c['build']=BUILDS[r['id']]
        LINES.append((k+'b',txt,{'cards':[c]}))

stxt=[r['es'] for r in orden if r['tier']=='S']
say('fin1','Resumen: en la tier S quedan '+', '.join(stxt[:-1])+' y '+stxt[-1]+'.',{'cards':[],'board':True})
say('fin2','Recuerda que la tier list sale de duelos en solitario. En grupo cambia por completo, y una buena mano vale más que una letra.',{'cards':[],'board':True})
say('fin3','¿En qué tier está tu arma? Déjamelo en los comentarios, dime cuál quieres en una guía completa y suscríbete.',{'cards':[],'board':True})

# ---------- tiempos a ritmo de lectura ----------
t=1.3;words=[];lines=[]
for i,(k,txt,_) in enumerate(LINES):
    s=t
    for w in txt.split():
        d=0.27+0.022*max(0,len(w)-4)+(0.22 if any(ch.isdigit() for ch in w) else 0)
        words.append({'w':w,'s':round(t,3),'e':round(t+d,3),'line':i});t+=d
        if w[-1] in '.:?!…': t+=0.35
        elif w[-1]==',': t+=0.15
    lines.append({'k':k,'s':round(s,3),'e':round(t,3)})
    nxt=LINES[i+1][0] if i+1<len(LINES) else ''
    w_=LINES[i][2].get('w')
    if w_: t+=0.6+0.3*(len(w_['win'])+len(w_['lose'])); lines[-1]['e']=round(t,3)
    t+=0.45 if nxt[:2]==k[:2] else 0.9
total=round(t+2.5,2)
C_=['#ff9a6b','#b34512','rgba(230,100,30,.35)']
SEC=[['hook','INTRO','pvp_combate.jpg',20,C_],
 ['t1',f'ARMAS <b>{0*SZ+1} A {1*SZ}</b>','mazmorra_oscura.jpg',0,['#c78bff','#5a1fa8','rgba(140,70,230,.35)']],
 ['t2',f'ARMAS <b>{1*SZ+1} A {2*SZ}</b>','corr_07.jpeg',-30,['#6fc3ff','#1d5fa8','rgba(60,140,230,.35)']],
 ['t3',f'ARMAS <b>{2*SZ+1} A {3*SZ}</b>','pvp_grupo.jpg',100,['#7ff0b0','#1d8a55','rgba(50,200,120,.3)']],
 ['t4',f'ARMAS <b>{3*SZ+1} A {4*SZ}</b>','corr_02.jpeg',30,['#ffd36b','#b8860b','rgba(230,170,40,.35)']],
 ['t5','ÚLTIMO <b>TRAMO</b>','dragon.jpg',0,['#ff6b6b','#b3122e','rgba(220,30,60,.35)']],
 ['fin','RESUMEN','mapa_mundo.jpg',300,['#ffe08a','#a87a1d','rgba(230,190,60,.35)']]]
for s in SEC:
    c=glob.glob(f'{LIB}/**/{s[2]}',recursive=True)
    if c: shutil.copy(c[0],f'{REF}/{s[2]}')
board=[]
for i,(k,txt,sc) in enumerate(LINES):
    c=sc.get('w')
    if not c: continue
    ws=[w for w in words if w['line']==i]
    land=round(lines[i]['e']-0.15,3);tt=min(ws[sc['tierAt']]['s'],land-1.25)
    sc['tt']=round(tt,3);sc['fly']=[round(land-0.8,3),land]
    board.append({'id':c['id'],'tier':c['tier'],'t':land})
assert len(board)==N and len({b['id'] for b in board})==N,(len(board),N)
assert all(b['tier']==next(r['tier'] for r in D if r['id']==b['id']) for b in board)
CFG={'words':words,'lines':lines,'total':total}
SP={'scenes':[sc for _,_,sc in LINES],'keys':[k for k,_,_ in LINES],'sections':SEC,'board':board,'brand':'ALBION ONLINE · TIER LIST DE ARMAS'}
json.dump(CFG,open(f'{H}/cfg.json','w',encoding='utf8'),ensure_ascii=False)
json.dump(SP,open(f'{H}/spec.json','w',encoding='utf8'),ensure_ascii=False)
css=open(f'{H}/motor_largo.html',encoding='utf8').read()
css=css[css.index('<style>'):css.index('</style>')+8]
tpl=open(f'{H}/tier_tpl.html',encoding='utf8').read().replace('<!--CSS-->',css)
open(f'{H}/tier.html','w',encoding='utf8').write(tpl)
open(f'{H}/guion.txt','w',encoding='utf8').write('\n'.join(f'[{int(l["s"]//60)}:{int(l["s"]%60):02d}] {LINES[i][1]}' for i,l in enumerate(lines)))
ts=lambda s:f'{int(s//60)}:{int(s%60):02d}'
ini={}
for l,(k,_,_) in zip(lines,LINES):
    ini.setdefault(k.split('_')[0] if '_' in k else k[:3] if k.startswith('fin') else 'hook',l['s'])
cap=[('0:00','Qué es el KD justo')]+[(ts(ini[f't{j}']),n_) for j,n_ in enumerate([f'Armas 1 a {SZ}',f'Armas {SZ+1} a {2*SZ}','Mitad de la lista',f'Del arma {3*SZ+1} a la {4*SZ}','Último tramo: aquí salen las de la tier S'],1)]+[(ts(ini['fin']),'Resumen de la tier list')]
json.dump(cap,open(f'{H}/capitulos.json','w',encoding='utf8'),ensure_ascii=False)
pub=f"""# Tier list de armas v2 (vídeo largo, sin audio por ahora)

## Título
TIER LIST de las {N} armas de Albion Online según su KD justo (PvP en solitario)

## Descripción
Las {N} armas de Albion Online según su KD justo en duelos en solitario de los últimos 28 días, con los duelos que cada una gana y pierde (servidor de Américas, albionfreemarket.com). Las de la tier S salen en el último tramo, con el equipo más usado con ellas en PvP en general.

¿En qué tier está tu arma? Déjalo en los comentarios y suscríbete para más guías.

"""+'\n'.join(f'{a} {b}' for a,b in cap)+"""

## Hashtags
#AlbionOnline #Albion #TierList #AlbionPvP #MMORPG

## Pedido por
Pedido por: no consta
"""
open(f'{H}/publicacion_tier_list.md','w',encoding='utf8').write(pub)
print('líneas',len(LINES),'total',total,round(total/60,2),'min')
print(cap);print('sin violaciones',malos(orden)==0,'S en',[i+1 for i,r in enumerate(orden) if r['tier']=='S'])
print(' '.join(r['tier'] for r in orden))

# Short 9:16 por capas de facciones. Uso: python3 gen_short.py <carpeta>
import guion,guion_short; guion.G=guion_short.G
src=open('gen_orig.py').read()
exec(src[:src.index('# ---- subtitulos + voz ----')].replace("u=V['cierre_sub'];V['cierre_sub']=(u[0],TOTAL,u[2],u[3])","u=V['s_cierre'];V['s_cierre']=(u[0],TOTAL,u[2],u[3])").replace(" else .3)"," else .45)"))
from fotos import FO
AZUL,AMA,MOR='#4aa3ff','#f0c630','#a05ad6'
def usa(n):
    n=FO.get(n,n);p=next(p for p in (f'fuente_img/{n}{e}' for e in ('.jpg','.jpeg','.png')) if os.path.exists(p));b=os.path.basename(p)
    if b not in hechos: shutil.copy(p,f'{M}/{b}');hechos.add(b)
    return b,Image.open(p)
def T(t,a,b,y,tam,**k): return tit(t,a,b,14,y,512,tam,**k)
for i,s in G:
    if not s: continue
    S,E=se(i);A,P=V[i][2:];ch=[];c=[]
    for p in P:
        c.append(p);f=p[0][-1]
        if len(c)>=5 or f in '.?!:' or (f==',' and len(c)>=3): ch.append(c);c=[]
    if c: ch.append(c)
    k=0
    while k<len(ch):
        if len(ch[k])==1 and k and ch[k-1][-1][0][-1] not in '.?!:': ch[k-1]+=ch.pop(k)
        elif len(ch[k])==1 and k+1<len(ch): ch[k]+=ch.pop(k+1)
        else: k+=1
    for k,c in enumerate(ch): txt(' '.join(x[0] for x in c),A+c[0][1],A+ch[k+1][0][1] if k+1<len(ch) else E-.02,24,716,492,32,'#ffffff',9,entrada='golpe',dur=.12)
    hechos.add(f'v_{i}.mp3');add(tipo='audio',src=f'v_{i}.mp3',ini=A,fin=A+P[-1][2]+.25,capa=10)
B=[('s_gancho','asalto_bandidos'),('s_marca','mapa_provincias_2'),('s_gente','grupo_faccion_2'),('s_arma','pvp_grupo'),('s_equipo','grupo_faccion_2'),('s_puntos','ciudad_bg'),('s_cierre','estandarte_batalla')]
for k,(i,n) in enumerate(B):
    a=0 if not k else V[i][0];b=V[B[k+1][0]][0]+.4 if k+1<len(B) else TOTAL
    s,im=usa(n);w=round(1010*im.width/im.height)
    img(s,a,b,-(w-540)//2,-25,w,0,brillo=36,sat=90,entrada='fundido',dur=.4,zoomlento=.05,pan=50 if k%2 else -50)
Image.new('RGBA',(540,6),(214,172,86,255)).save(M+'/progreso.png');hechos.add('progreso.png');img('progreso.png',0,TOTAL,0,954,540,8,desliza=540)
yy,xx=np.mgrid[0:960,0:540];g=np.clip(1-(((xx-270)/300)**2+((yy-400)/500)**2),0,1)*190
f=np.empty((960,540,4),'uint8');f[...,:3]=(255,214,120);f[...,3]=g;Image.fromarray(f).save(M+'/destello.png');hechos.add('destello.png')
if os.path.exists('miniatura_short.png'): img('miniatura_short.png',0,1,0,0,540,12,entrada='',dur=.1)
cajat('ALBION ONLINE · PvP',1,TOTAL,135,48,270,34,15,ROJO,6)
def fit(n,a,b,y,mh,mw=500):
    s,im=usa(n);r=im.width/im.height;w=min(mw,mh*r);h=w/r;foto(s,a,b,round(270-w/2),round(y+(mh-h)/2),round(w))
def paso(i,t,tam=42):
    S,E=se(i);img('destello.png',S,S+.45,0,0,540,2,salida='fundido',dur=.4);son('impacto',S,.35);T(t,S,E,104,tam);return S,E
def rot(i,w,n,t,y,c,fill=False,E=None,tam=25,a=None):
    a=q(i,w,n) if a is None else a;cajat(t,a,E or V[i][1],40,y,460,60,tam,c,5,fill=fill,entrada='izquierda',dur=.3);son('pop',a,.4)
# gancho: apertura "del día"
S,E=se('s_gancho');a=q('s_gancho','facciones')
son('impacto',S,.35);cajat('PvP · PRINCIPIANTES',S,a,120,104,300,40,18,MOR,5);T('PvP SIN PERDER\nTU EQUIPO',S,a,166,46);fit('pelea_amarilla',S+.1,a,300,300)
T('HAZ FACCIONES',a,E,104,46);son('impacto',a,.35);fit('grupo_faccion_2',a,E,170,290)
z=q('s_gancho','amarilla');rot('s_gancho','amarilla',0,'EN ZONA AMARILLA',480,AMA,True,tam=30);rot('s_gancho','derriban',0,'Te derriban',552,ROJO);rot('s_gancho','todo',0,'Te levantas con TODO',624,VERDE,True)
S,E=paso('s_marca','ALÍSTATE Y MÁRCATE',36);a=q('s_marca','activa');b=q('s_marca','mapa')
fit('comandante_alistarse',S+.15,a,170,290);fit('marcado_faccion',a,b,170,290);fit('mapa_provincias',b,E,170,290)
rot('s_marca','alístate',0,'1 · Comandante de la ciudad',480,CRAFT);rot('s_marca','activa',0,'2 · Activa el marcado',552,CRAFT);rot('s_marca','provincias',0,'3 · Provincia en conflicto',624,VERDE,True)
S,E=paso('s_gente','NO VAYAS SOLO');b=q('s_gente','campamentos');c=q('s_gente','puestos');d=q('s_gente','asedio')
fit('chat_faccion',S+.15,b,170,290);fit('cofre_campamento',b,c,170,290);fit('puesto_avanzado',c,d,170,290);fit('asedio_fortaleza',d,E,170,290)
rot('s_gente','/faction',0,'/faction «Sanador busca grupo»',480,VERDE,True,b,23)
for w,t_,y,k in (('campamentos','Campamentos',480,CRAFT),('puestos','Puestos avanzados',552,CRAFT),('asedio','Asedio a la fortaleza',624,ROJO)): rot('s_gente',w,0,t_,y,k,w=='asedio')
S,E=paso('s_arma','BASTÓN DE INFORTUNIO',34);caja(S+.1,E,170,166,200,200,CRAFT,3,entrada='golpe',dur=.35);img('T8_2H_NATURESTAFF_HELL',S+.1,E,190,186,160,5,entrada='golpe',dur=.4,sombra=20,flota=5)
for w,ic,l,t_,y in (('flor','Rejuvenating_Flower','Q','Flor rejuvenecedora',385),('cura','Cleanse_Heal','W','Cura purificadora',490),('naturaleza','Elevated_Nature','E','Naturaleza elevada',595)):
    a=q('s_arma',w);caja(a,E,40,y,460,96,VERDE,3,entrada='izquierda',dur=.3);img('SPELL_'+ic,a,E,62,y+10,76,5,entrada='golpe',dur=.3,sombra=10);tit(l,a,E,142,y+24,60,42);txt(t_,a,E,200,y+35,290,23,CLARO,5,True);son('pop',a,.45)
S,E=paso('s_equipo','EL EQUIPO');p=q('s_equipo','22.000')
for k,(w,ic,t_) in enumerate((('capucha','T8_HEAD_LEATHER_SET3','Capucha de\nasesino'),('túnica','T8_ARMOR_CLOTH_SET2','Túnica de\nclérigo'),('zapatos','T8_SHOES_LEATHER_SET1','Zapatos de\nmercenario'),('capa','T8_CAPEITEM_FW_LYMHURST','Capa de\nLymhurst'))):
    a=q('s_equipo',w);x=40+(k%2)*236;y=170+(k//2)*222;caja(a,E,x,y,224,210,CRAFT,3,entrada='abajo',dur=.3);img(ic,a,E,x+47,y+10,130,5,entrada='golpe',dur=.35,sombra=14,flota=3);txt(t_,a,E,x+4,y+146,216,20,CLARO,5,True);son('pop',a,.45)
rot('s_equipo','22.000',0,'T4 SIN CAPA: ≈ 22.000',624,VERDE,True,tam=28)
S,E=paso('s_puntos','¿Y LOS PUNTOS?');b=q('s_puntos','9.000')-.3
caja(S+1,b,120,180,300,300,VERDE,3,entrada='golpe',dur=.35);img('T1_FACTION_FOREST_TOKEN_1',S+1,b,160,220,220,5,entrada='golpe',dur=.4,sombra=22,flota=5)
rot('s_puntos','3.000',0,'3.000 puntos = 1 corazón',510,CRAFT,False,b);rot('s_puntos','30.000',0,'≈ 30.000 DE PLATA',582,VERDE,True,b,30)
caja(b,E,120,170,300,300,ORO,3,entrada='golpe',dur=.35);img('UNIQUE_LOOTCHEST_FACTIONCAMPAIGN_REWARD_FOREST_01',b,E,160,210,220,5,entrada='golpe',dur=.4,sombra=22,flota=5);son('impacto',b,.35)
f3=q('s_puntos','300.000');rot('s_puntos','9.000',0,'9.000 puntos = este cofre',486,CRAFT);rot('s_puntos','300.000',0,'HASTA +300.000 DE FAMA',556,VERDE,True,tam=27);rot('s_puntos','arma',0,'Para el arma que lleves puesta',626,ORO,tam=23)
for x in (24,406): img('T8_SKILLBOOK_NONTRADABLE',f3,E,x,250,110,6,entrada='golpe',dur=.35,sombra=14)
S,E=se('s_cierre');g=q('s_cierre','guías');h=q('s_cierre','tú')
T('SUSCRÍBETE',S,h,104,58);son('impacto',S,.35);caja(S+.2,h,175,185,190,190,CRAFT,3,entrada='golpe',dur=.3);img('suscribirse',S+.2,h,212,207,116,4,entrada='golpe',dur=.35,late=.05,sombra=14);txt('Suscríbete',S+.2,h,180,331,180,25)
img('keider_avatar_recortado',S+.3,h,140,390,260,2,entrada='abajo',dur=.4,sombra=18);cajat('Guías completas en YouTube',g,h,40,630,460,64,29,CRAFT,5,fill=True)
T('¿DE QUÉ\nFACCIÓN ERES?',h,E,150,50);son('impacto',h,.35)
for k,n in enumerate(('MARTLOCK','LYMHURST','FORTSTERLING','BRIDGEWATCH','THETFORD','CAERLEON')): img('T8_CAPEITEM_FW_'+n,h+.08*k,E,60+(k%3)*145,300+(k//3)*145,130,5,entrada='golpe',dur=.3,sombra=12)
img('comentar',h+.5,E,230,610,80,6,entrada='golpe',dur=.3,late=.05)
t=0
while t<TOTAL-1: add(tipo='audio',src=media('musica_epica_75s.wav'),ini=t,fin=min(t+59.1,TOTAL),vol=.07,capa=13);t+=57.5
for l in L:
    if l.get('fx') and not l['fx'].get('entrada',1): l['fx'].pop('entrada');l['fx'].pop('dur',None)
L.sort(key=lambda x:x['ini'])
json.dump(L,open(OUT+'/extras.json','w'),ensure_ascii=False,indent=0)
json.dump({'lines':[],'words':[],'total':round(TOTAL,1),'ancho':540,'alto':960},open(OUT+'/cfg.json','w'));open(OUT+'/ajustes.json','w').write('{}')
json.dump({i:[round(v[0],2),round(v[1],2)] for i,v in V.items()},open('tiempos_short.json','w'),indent=0)
print(len(L),'capas',round(TOTAL,1),'s')

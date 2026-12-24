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
B=[('s_gancho','radiant_wilds_28'),('s_datos','into_the_fray_31'),('s_peor','crystal_raiders_30'),('s_top3','baston_14'),('s_top2','corr_01'),('s_top1','wild_blood_25'),('s_cierre','corr_05')]
for k,(i,n) in enumerate(B):
    a=0 if not k else V[i][0];b=V[B[k+1][0]][0]+.4 if k+1<len(B) else TOTAL
    s,im=usa(n);w=round(1010*im.width/im.height)
    img(s,a,b,-(w-540)//2,-25,w,0,brillo=36,sat=90,entrada='fundido',dur=.4,zoomlento=.05,pan=50 if k%2 else -50)
Image.new('RGBA',(540,6),(214,172,86,255)).save(M+'/progreso.png');hechos.add('progreso.png');img('progreso.png',0,TOTAL,0,954,540,8,desliza=540)
yy,xx=np.mgrid[0:960,0:540];g=np.clip(1-(((xx-270)/300)**2+((yy-400)/500)**2),0,1)*190
f=np.empty((960,540,4),'uint8');f[...,:3]=(255,214,120);f[...,3]=g;Image.fromarray(f).save(M+'/destello.png');hechos.add('destello.png')
if os.path.exists('miniatura_short.png'): img('miniatura_short.png',0,1,0,0,540,12,entrada='',dur=.1)
cajat('ALBION ONLINE · 1 VS 1',1,TOTAL,135,48,270,34,15,ROJO,6)
def fit(n,a,b,y,mh,mw=500):
    s,im=usa(n);r=im.width/im.height;w=min(mw,mh*r);h=w/r;foto(s,a,b,round(270-w/2),round(y+(mh-h)/2),round(w))
def paso(i,t,tam=42):
    S,E=se(i);img('destello.png',S,S+.45,0,0,540,2,salida='fundido',dur=.4);son('impacto',S,.35);T(t,S,E,104,tam);return S,E
def rot(i,w,n,t,y,c,fill=False,E=None,tam=25,a=None):
    a=q(i,w,n) if a is None else a;cajat(t,a,E or V[i][1],40,y,460,60,tam,c,5,fill=fill,entrada='izquierda',dur=.3);son('pop',a,.4)

def arma_g(id_,a,E,y,l,c): caja(a,E,270-l//2,y,l,l,c,3,entrada='golpe',dur=.35);img(id_,a,E,270-l//2+20,y+20,l-40,5,entrada='golpe',dur=.4,sombra=22,flota=5)
S,E=se('s_gancho');a=q('s_gancho','64');son('impacto',S,.35)
T('¿LA MEJOR ARMA\n1 CONTRA 1?',S,E,100,46);arma_g('T8_2H_SHAPESHIFTER_AVALON',S+.05,E,225,250,ROJO)
cajat('64 DE CADA 100',a,E,40,500,460,80,40,'#ff4d3d',5,fill=True,titulo=True);son('impacto',a,.4);cajat('duelos parejos ganados',a+.4,E,70,596,400,54,25,CRAFT,5)
S,E=paso('s_datos','LOS DATOS',48);a=q('s_datos','200.000');T('+200.000',a,E,190,84,capa=5) if 0 else tit('+200.000',a,E,14,180,512,88,False,'#ffe08a');son('impacto',a,.4);txt('batallas de uno contra uno',a+.3,E,20,290,500,28)
rot('s_datos','ayudas',0,'✓  Sin ayudas',370,VERDE,True);rot('s_datos','europa',0,'Europa y Américas',446,'#4aa3ff',True);rot('s_datos','porcentaje',0,'Solo equipo parecido',522,CRAFT);rot('s_datos','parecido',0,'≈ 96.000 duelos parejos',598,ORO)
S,E=paso('s_peor','LA PEOR Y LA MÁS USADA',28)
for id_,w,p,t_,n_,y,c in (('T8_2H_BOW_AVALON','perforador','24 %','La peor si estás solo','Perforador de niebla',170,ROJO),('T8_2H_DUALSWORD','espadas','50 %','La más usada','Dos espadas',420,ORO)):
    a=q('s_peor',w);caja(a,E,30,y,480,230,c,3,entrada='izquierda',dur=.35);img(id_,a,E,48,y+25,180,5,entrada='golpe',dur=.35,sombra=18,flota=4);txt(n_,a,E,236,y+30,262,23 if len(n_)<15 else 20,CLARO,5);txt(t_,a,E,236,y+66,262,21,'#ffe08a');son('pop',a,.5)
    b=q('s_peor',p);tit(p,b,E,236,y+116,262,72,False,'#ff9a8f' if c==ROJO else '#ffe08a');son('impacto',b,.35)
def top(i,num,n,tam,id_,sp,hab,ex):
    S,E=paso(i,n.upper(),tam);img('destello.png',S,S+.5,0,0,540,2,salida='fundido',dur=.45);arma_g(id_,S+.1,E,166,230,'#ff4d3d')
    cajat(f'N.º {num}',S+.1,E,30,180,100,64,30,CRAFT,5,fill=True,titulo=True)
    a=q(i,'62 %' if num>1 else '64 %');cajat('62 %' if num>1 else '64 %',a,E,130,408,280,74,46,'#ff4d3d',5,fill=True,titulo=True);son('impacto',a,.4)
    b=ex[0][0];caja(b,E,30,496,480,94,CRAFT,3,entrada='izquierda',dur=.3);img('SPELL_'+sp,b,E,44,505,76,5,entrada='golpe',dur=.3,sombra=10);tit('E · '+hab,b,E,126,506,376,round(min(24,376/(len(hab)+4)/.74)));txt(ex[0][1],b,E,126,546,376,22);son('pop',b,.45)
    if len(ex)>1: cajat(ex[1][1],ex[1][0],E,40,604,460,60,27,VERDE,5,fill=True,entrada='izquierda',dur=.3);son('pop',ex[1][0],.45)
top('s_top3',3,'Buscador de grial',38,'T8_2H_QUARTERSTAFF_AVALON','Soul_Shaker','Agitador de almas',[(q('s_top3','su'),'Un muro que inmoviliza')])
top('s_top2',2,'Martillo de la tumba',32,'T8_2H_HAMMER_UNDEAD','Grasp_of_the_Undead','Agarrón de muerto viviente',[(q('s_top2','segunda')+.6,'Aturde y baja la vida máxima'),(q('s_top2','barata'),'Tier 4: ≈ 3.500 de plata')])
top('s_top1',1,'Invocador de luz',40,'T8_2H_SHAPESHIFTER_AVALON','Dawnbird_Transformation','Ave del Alba',[(q('s_top1','con',1),'En el aire, nadie te inmoviliza'),(q('s_top1','1.000'),'+1.000 MUERTES 1 VS 1')])
S,E=se('s_cierre');g=q('s_cierre','guías');z=q('s_cierre','ahí');h=q('s_cierre','qué')-.15
T('SUSCRÍBETE',S,z,104,58);son('impacto',S,.35);caja(S+.2,z,175,185,190,190,CRAFT,3,entrada='golpe',dur=.3);img('suscribirse',S+.2,z,212,207,116,4,entrada='golpe',dur=.35,late=.05,sombra=14);txt('Suscríbete',S+.2,z,180,331,180,25)
img('keider_avatar_recortado',S+.3,z,140,390,260,2,entrada='abajo',dur=.4,sombra=18);cajat('Guías completas en YouTube',g,z,40,630,460,64,29,CRAFT,5,fill=True)
T('LAS 80 ARMAS',z,h,104,50);son('impacto',z,.35);img('tabla.png',z+.1,h,12,240,516,5,entrada='zoom',dur=.35,sombra=20);cajat('Tier list completa en YouTube',z+.4,h,40,540,460,64,27,CRAFT,5,fill=True)
T('¿EN QUÉ TIER\nESTÁ LA TUYA?',h,E,120,48);son('impacto',h,.35)
CT=dict(S='#ff4d3d',A='#ff9a3c',B='#f0c630',C='#4cc46a',D='#4aa3ff',E='#9aa0ae')
for k,n in enumerate('SABCDE'): x=60+(k%3)*145;y=270+(k//3)*145;caja(h+.08*k,E,x,y,130,130,CT[n],3,fill=True,entrada='golpe',dur=.3);tit(n,h+.08*k,E,x,y+20,130,78,False,'#ffffff')
img('comentar',h+.5,E,230,590,80,6,entrada='golpe',dur=.3,late=.05)
t=0
while t<TOTAL-1: add(tipo='audio',src=media('musica_epica_75s.wav'),ini=t,fin=min(t+59.1,TOTAL),vol=.07,capa=13);t+=57.5
for l in L:
    if l.get('fx') and not l['fx'].get('entrada',1): l['fx'].pop('entrada');l['fx'].pop('dur',None)
L.sort(key=lambda x:x['ini'])
json.dump(L,open(OUT+'/extras.json','w'),ensure_ascii=False,indent=0)
json.dump({'lines':[],'words':[],'total':round(TOTAL,1),'ancho':540,'alto':960},open(OUT+'/cfg.json','w'));open(OUT+'/ajustes.json','w').write('{}')
json.dump({i:[round(v[0],2),round(v[1],2)] for i,v in V.items()},open('tiempos_short.json','w'),indent=0)
print(len(L),'capas',round(TOTAL,1),'s')

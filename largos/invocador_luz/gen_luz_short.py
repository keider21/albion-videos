# Short 9:16 "Invocador de luz". Uso: python3 gen_luz_short.py <carpeta>
import guion,guion_short; guion.G=guion_short.G
src=open('gen_orig.py').read().replace('voz/','voz_s/')
exec(src[:src.index('# ---- subtitulos + voz ----')].replace("u=V['cierre_sub'];V['cierre_sub']=(u[0],TOTAL,u[2],u[3])","u=V['s_cierre'];V['s_cierre']=(u[0],TOTAL,u[2],u[3])").replace(" else .3)"," else .45)"))
FO={}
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
B=[('s_gancho','into_the_fray_31'),('s_build','corr_01'),('s_uno','niebla_01'),('s_dos','baston_15'),('s_tres','ave_del_alba'),('s_cuatro','ave_del_alba'),('s_contra','corr_05'),('s_cierre','into_the_fray_31')]
for k,(i,n) in enumerate(B):
    a=0 if not k else V[i][0];b=V[B[k+1][0]][0]+.4 if k+1<len(B) else TOTAL
    s,im=usa(n);w=round(1010*im.width/im.height)
    img(s,a,b,-(w-540)//2,-25,w,0,brillo=36,sat=90,entrada='fundido',dur=.4,zoomlento=.05,pan=50 if k%2 else -50)
Image.new('RGBA',(540,6),(214,172,86,255)).save(M+'/progreso.png');hechos.add('progreso.png');img('progreso.png',0,TOTAL,0,954,540,8,desliza=540)
yy,xx=np.mgrid[0:960,0:540];g=np.clip(1-(((xx-270)/300)**2+((yy-400)/500)**2),0,1)*190
f=np.empty((960,540,4),'uint8');f[...,:3]=(255,214,120);f[...,3]=g;Image.fromarray(f).save(M+'/destello.png');hechos.add('destello.png')
if os.path.exists('miniatura_short.png'): img('miniatura_short.png',0,1,0,0,540,12,entrada='',dur=.1)
cajat('ALBION ONLINE · 1 VS 1',V['s_build'][0],TOTAL,135,48,270,34,15,ROJO,6)
def paso(i,t,tam=42):
    S,E=se(i);img('destello.png',S,S+.45,0,0,540,2,salida='fundido',dur=.4);son('impacto',S,.35);T(t,S,E,104,tam);return S,E
def rot(i,w,n,t,y,c,fill=False,E=None,tam=25,a=None):
    a=q(i,w,n) if a is None else a;cajat(t,a,E or V[i][1],40,y,460,60,tam,c,5,fill=fill,entrada='izquierda',dur=.3);son('pop',a,.4)

def arma_g(id_,a,E,y,l,c): caja(a,E,270-l//2,y,l,l,c,3,entrada='golpe',dur=.35);img(id_,a,E,270-l//2+20,y+20,l-40,5,entrada='golpe',dur=.4,sombra=22,flota=5)

exec(open('comun.py').read());pinta_cargas()
def ico(n,a,E,x,y,w,capa=5,**fx): return img(n,a,E,x,y,w,capa,**(fx or dict(entrada='golpe',dur=.35,sombra=16)))
def num(n,a,E,x=30,y=172,s=76): cajat(str(n),a,E,x,y,s,s,42,ROJO,7,fill=True,titulo=True,entrada='golpe',dur=.3);son('impacto',a,.35)
def fr(t,a,E,y,h=66,tam=28,c=ORO,fill=False): cajat(t,a,E,30,y,480,h,tam,c,5,fill=fill,entrada='izquierda',dur=.3);son('pop',a,.4)
S,E=se('s_gancho');L_='T8_2H_SHAPESHIFTER_AVALON';a=q('s_gancho','64');b=q('s_gancho','invocador');son('impacto',S,.35)
cajat('BUILD DEL DÍA · ALBION ONLINE',S,E,70,92,400,42,21,ROJO,5,fill=True);T('BORRA AL RIVAL\nCON UN RAYO',S,E,142,46)
arma_g(L_,S+.05,E,262,230,ROJO)
for k,id_ in enumerate(('T8_HEAD_PLATE_ROYAL','T8_ARMOR_PLATE_AVALON','T8_SHOES_LEATHER_AVALON','T8_CAPEITEM_SMUGGLER')): ico(id_,S+.2+.12*k,E,28 if k<2 else 400,262+(k%2)*118,112);tit('INVOCADOR DE LUZ',b,E,14,500,512,37,False,'#ffe08a')
cajat('64 DE CADA 100',a,E,40,548,460,70,37,'#ff4d3d',5,fill=True,titulo=True);son('impacto',a,.4);cajat('duelos parejos ganados',a+.3,E,70,626,400,48,24,CRAFT,5)
S,E=paso('s_build','LA BUILD MÁS USADA',32)
for k,(w,id_,n,d) in enumerate((('casco','T8_HEAD_PLATE_ROYAL','Casco real','Balista · Dureza'),('armadura','T8_ARMOR_PLATE_AVALON','Armadura de valor','Retribución · Dureza'),('zapatos','T8_SHOES_LEATHER_AVALON','Zapatos de tenacidad','Sprint vigorizante · Decisiones rápidas'),('capa','T8_CAPEITEM_SMUGGLER','Capa de contrabandista','2 curaciones por pelea'))):
    a=q('s_build',w);y=160+k*108;caja(a,E,24,y,492,102,CRAFT,3,entrada='izquierda',dur=.35);ico(id_,a,E,36,y+5,92);txt(n,a,E,134,y+18,374,27 if len(n)<21 else 25,'#ffe08a',5);txt(d,a,E,134,y+58,374,21 if len(d)<30 else 17);son('pop',a,.45)
a=S+.3
for k,sp in enumerate(('Adapting_Matter','Polymorph','Dawnbird_Transformation','Rule_Bender')): ico('SPELL_'+sp,a+.1*k,E,88+k*94,602,82);txt('Q W E P'.split()[k],a+.1*k,E,88+k*94,684,82,20,'#ffe08a')
S,E=paso('s_uno','CÁRGATE',50);num(1,S,E);a=q('s_uno','materia');ico('SPELL_Adapting_Matter',a,E,160,186,220,sombra=22,entrada='golpe',dur=.35,late=.03);txt('Q · Materia adaptativa',a,E,14,418,512,32,'#ffe08a');fr('Lánzala SOBRE TI',q('s_uno','encima'),E,470,70,32,VERDE,True);a=q('s_uno','hasta');cargas(38,572,86,a,E,[a+.18*k for k in range(5)],94);son('pop',a,.4)
S,E=paso('s_dos','POLIMORFO',50);num(2,S,E);ico('SPELL_Polymorph',S+.1,E,160,176,220,sombra=22,entrada='golpe',dur=.35,late=.03);a=q('s_dos','animal');fr('ANIMAL: 2,5 SEGUNDOS',a,E,416,72,32,ROJO,True);fr('✗  No ataca',q('s_dos','atacar'),E,504,64,29,ROJO);fr('✗  No usa habilidades',q('s_dos','usar'),E,582,64,29,ROJO)
S,E=paso('s_tres','EL RAYO',50);num(3,S,E);a=q('s_tres','transformas');b=q('s_tres','sentencia');foto('ave_del_alba',S+.1,E,110,170,400)
for t_,sp,n,x in ((a,'Dawnbird_Transformation','E · Ave del alba',60),(b,'Judgment','W · Sentencia',300)): ico('SPELL_'+sp,t_,E,x+20,408,140);txt(n,t_,E,x-20,552,220,23,'#ffe08a');son('impacto',t_,.35)
a=q('s_tres','romperreglas');fr('Pasiva: Romperreglas  +30 %',a,E,590,56,26,CRAFT);a=q('s_tres','rayo');cajat('CAE SIENDO ANIMAL',a,E,30,652,480,56,30,VERDE,6,fill=True);son('impacto',a,.4)
S,E=paso('s_cuatro','REMATA',50);num(4,S,E);b=q('s_cuatro','luz')
for t_,sp,n,x in ((q('s_cuatro','auto'),'Light_Spark','Auto ataque',60),(b,'Piercing_Light','Q · Luz penetrante',290)): ico('SPELL_'+sp,t_,E,x+5,256,180);txt(n,t_,E,x-25,444,240,24,'#ffe08a');son('pop',t_,.45)
tit('→',b,E,230,300,70,50,False,'#ffe08a');a=q('s_cuatro','si');fr('¿Te salta encima?',a,E,500,64,29,ROJO);a=q('s_cuatro','vuelve');fr('E: VUELVE A HUMANO',a,E,578,70,32,VERDE,True)
S,E=paso('s_contra','¿CONTRA QUIÉN?',42)
for w,id_,n,p,x,y,ok in (('bastón','T8_MAIN_FIRESTAFF','Bastón ígneo','7 DE 10',24,166,1),('arco','T8_2H_WARBOW','Arco de guerra','7 DE 10',276,166,1),('grito','T8_MAIN_FROSTSTAFF_AVALON','Grito gélido','GANA 6 DE 23',90,430,0)):
    a=q('s_contra',w);c=VERDE if ok else ROJO;W=240 if ok else 360;caja(a,E,x,y,W,252,c,3,entrada='golpe',dur=.35);ico(id_,a,E,x+W//2-75,y+8,150);txt(n,a,E,x+5,y+160,W-10,25);tit(p,a,E,x+5,y+194,W-10,36 if ok else 38,False,'#8ff0a4' if ok else '#ff9a8f');son('pop' if ok else 'impacto',a,.45)
S,E=se('s_cierre');g=q('s_cierre','guías');h=q('s_cierre','dime')-.15
T('SUSCRÍBETE',S,h,104,58);son('impacto',S,.35);caja(S+.2,h,175,185,190,190,CRAFT,3,entrada='golpe',dur=.3);img('suscribirse',S+.2,h,212,207,116,4,entrada='golpe',dur=.35,late=.05,sombra=14);txt('Suscríbete',S+.2,h,180,331,180,25)
img('keider_avatar_recortado',S+.3,h,140,390,260,2,entrada='abajo',dur=.4,sombra=18);cajat('Guías completas en YouTube',g,h,40,630,460,64,29,CRAFT,5,fill=True)
T('¿YA TE HICIERON\nSAPO?',h,E,120,46);son('impacto',h,.35);ico('UNIQUE_MOUNT_GIANTTOAD_TELLAFRIEND',h,E,130,260,280,sombra=22,entrada='golpe',dur=.35,late=.04);img('comentar',h+.5,E,220,570,100,6,entrada='golpe',dur=.3,late=.05)
t=0
while t<TOTAL-1: add(tipo='audio',src=media('musica_epica_75s.wav'),ini=t,fin=min(t+59.1,TOTAL),vol=.07,capa=13);t+=57.5
for l in L:
    if l.get('fx') and not l['fx'].get('entrada',1): l['fx'].pop('entrada');l['fx'].pop('dur',None)
L.sort(key=lambda x:x['ini'])
json.dump(L,open(OUT+'/extras.json','w'),ensure_ascii=False,indent=0)
json.dump({'lines':[],'words':[],'total':round(TOTAL,1),'ancho':540,'alto':960},open(OUT+'/cfg.json','w'));open(OUT+'/ajustes.json','w').write('{}')
json.dump({i:[round(v[0],2),round(v[1],2)] for i,v in V.items()},open('tiempos_short.json','w'),indent=0)
print(len(L),'capas',round(TOTAL,1),'s')

# Short 9:16 "Buscador de grial". Uso: python3 gen_grial_short.py <carpeta>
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
B=[('s_gancho','radiant_wilds_28'),('s_build','corr_01'),('s_uno','niebla_01'),('s_dos','baston_15'),('s_tres','wild_blood_24'),('s_cuatro','into_the_fray_31'),('s_contra','corr_05'),('s_barata','niebla_01'),('s_cierre','radiant_wilds_28')]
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

def ico(n,a,E,x,y,w,capa=5,**fx): return img(n,a,E,x,y,w,capa,**(fx or dict(entrada='golpe',dur=.35,sombra=16)))
def num(n,a,E,x=30,y=172,s=76): cajat(str(n),a,E,x,y,s,s,42,ROJO,7,fill=True,titulo=True,entrada='golpe',dur=.3);son('impacto',a,.35)
def fr(t,a,E,y,h=66,tam=28,c=ORO,fill=False): cajat(t,a,E,30,y,480,h,tam,c,5,fill=fill,entrada='izquierda',dur=.3);son('pop',a,.4)
im=Image.new('RGBA',(1040,140),(0,0,0,0));yy,xx=np.mgrid[0:140,0:1040]
b_=np.exp(-((yy-70)/9.)**2)+.55*np.exp(-((yy-70)/28.)**2);e_=np.clip(np.minimum(xx,1039-xx)/60.,0,1)
f=np.empty((140,1040,4),'uint8');f[...,0]=255;f[...,1]=np.clip(205+50*b_,0,255);f[...,2]=np.clip(110+150*np.exp(-((yy-70)/9.)**2),0,255);f[...,3]=np.clip(b_,0,1)*e_*255
Image.fromarray(f).save(M+'/muro.png');hechos.add('muro.png')
def muro(a,E,x,y,w): img('muro.png',a,E,x,y,w,4,entrada='izquierda',dur=.3);son('impacto',a,.4)
def sp(n,a,E,x,y,w,t=None,tam=26):
    ico('SPELL_'+n,a,E,x,y,w,sombra=22,entrada='golpe',dur=.35,late=.03);son('pop',a,.45)
    if t: txt(t,a,E,x-60,y+w+8,w+120,tam,'#ffe08a')
exec(open('equipo.py').read())
S,E=se('s_gancho');a=q('s_gancho','clavado');b=q('s_gancho','buscador');son('impacto',S,.35)
cajat('BUILD DEL DÍA · ALBION ONLINE',S,E,70,92,400,42,21,ROJO,5,fill=True);T('TU RIVAL\nNO SE MUEVE',S,E,142,50)
arma_g(ARMA,S+.05,E,262,230,ROJO)
for k,id_ in enumerate((E1[1],E1[2],E1[3],E1[4])): ico(id_,S+.2+.12*k,E,28 if k<2 else 400,262+(k%2)*118,112)
tit('BUSCADOR DE GRIAL',b,E,14,500,512,37,False,'#ffe08a')
cajat('CLAVADO 8 SEGUNDOS',a,E,40,548,460,70,33,'#ff4d3d',5,fill=True,titulo=True);son('impacto',a,.4);cajat('Vara de Avalon · dos manos',b+.4,E,70,626,400,48,24,CRAFT,5)
S,E=paso('s_build','LO QUE LLEVAN\nLOS QUE GANAN',30)
for k,(w,id_,n,d) in enumerate((('hábito',E1[1],'Hábito de mago','Aliento de fuego · Agresión'),('armadura',E1[2],'Armadura de valor','Retribución · Autoridad'),('zapatos',E1[3],'Zapatos de cazador','Ráfaga · Mente equilibrada'),('capa',E1[4],'Capa demoníaca','Abre lava al pegar'))):
    a=q('s_build',w);y=180+k*104;caja(a,E,24,y,492,98,CRAFT,3,entrada='izquierda',dur=.35);ico(id_,a,E,36,y+4,88);txt(n,a,E,134,y+16,374,27,'#ffe08a',5);txt(d,a,E,134,y+56,374,21);son('pop',a,.45)
a=S+.3
for k,(t_,s_,n) in enumerate(H1): ico('SPELL_'+s_,a+.1*k,E,88+k*94,604,82);txt('Q W E P'.split()[k],a+.1*k,E,88+k*94,686,82,20,'#ffe08a')
S,E=paso('s_uno','ATÚRDELO',50);num(1,S,E);a=q('s_uno','ráfaga');b=q('s_uno','carrera');sp('Rush',a,E,112,210,140,'Zapatos · Ráfaga',22);sp('Stun_Run',b,E,326,210,140,'W · Carrera\naturdidora',22)
fr('TU PRIMER GOLPE ATURDE',q('s_uno','primer'),E,460,72,29,ROJO,True);a=q('s_uno','capa');ico(E1[4],a,E,120,548,130);ico('SPELL_Opening_to_Hell',a+.15,E,290,553,120)
S,E=paso('s_dos','EL MURO',50);num(2,S,E);a=q('s_dos','agitador');sp('Soul_Shaker',S+.1,E,170,170,200);txt('E · Agitador de almas',a,E,14,380,512,30,'#ffe08a')
a=q('s_dos','muro');muro(a,E,20,430,500);b=q('s_dos','toca');cajat('RIVAL',b,E,215,436,110,56,24,ROJO,6,fill=True,entrada='golpe',dur=.3);fr('NO SE PUEDE MOVER',b+.5,E,530,72,33,ROJO,True);fr('Dura 3,5 segundos',b+1.1,E,618,60,28)
S,E=paso('s_tres','TODO TU DAÑO',46);num(3,S,E)
sp('Firebreath',q('s_tres','aliento'),E,60,260,170,'Casco · Aliento\nde fuego',23);a=q('s_tres','veneno');ico(E1[6],a,E,310,260,170);txt('Veneno mayor',a,E,250,438,290,24,'#ffe08a');son('pop',a,.45)
a=q('s_tres','combo');sp('Concussive_Combo',a,E,60,520,130);fr_=lambda t,a,y,c,f: cajat(t,a,E,210,y,300,60,21,c,5,fill=f,entrada='derecha',dur=.3);fr_('Q · Combo contundente',a+.1,526,ORO,False);fr_('EL 3.º ATURDE',a+.5,594,ROJO,True)
S,E=paso('s_cuatro','SEGUNDO MURO',44);num(4,S,E);a=q('s_cuatro','lanza');sp('Soul_Shaker',a,E,185,170,170);txt('E otra vez',a,E,14,348,512,28,'#ffe08a')
b=q('s_cuatro','otros');muro(b,E,20,380,500);cajat('RIVAL',b+.1,E,215,386,110,56,24,ROJO,6,fill=True,entrada='golpe',dur=.3);fr('OTROS 3,5 SEGUNDOS',b+.3,E,470,68,31,VERDE,True)
a=q('s_cuatro','retribución');ico('SPELL_Requite',a,E,50,556,130);son('pop',a,.45);fr_('¿Te pega? Retribución',a,562,AZUL,False);fr_('LO SILENCIAS: 2 S',q('s_cuatro','silencias'),630,ROJO,True)
S,E=paso('s_contra','¿CONTRA QUIÉN?',42)
for w,id_,n,p,x,y,ok in (('hacha','T8_MAIN_AXE','Hacha de guerra','78 %',24,166,1),('arco','T8_2H_WARBOW','Arco de guerra','71 %',276,166,1),('martillo','T8_2H_HAMMER_UNDEAD','Martillo de la tumba','GANA 16 DE 39',90,430,0)):
    a=q('s_contra',w);c=VERDE if ok else ROJO;W=240 if ok else 360;caja(a,E,x,y,W,252,c,3,entrada='golpe',dur=.35);ico(id_,a,E,x+W//2-75,y+8,150);txt(n,a,E,x+5,y+160,W-10,25);tit(p,a,E,x+5,y+194,W-10,40 if ok else 36,False,'#8ff0a4' if ok else '#ff9a8f');son('pop' if ok else 'impacto',a,.45)
S,E=paso('s_barata','VERSIÓN BARATA',42)
for w,id_,n,d,y in (('armadura','T8_ARMOR_PLATE_SET1','Armadura de soldado','Furia · Autoridad',180),('capa','T8_CAPE','Capa normal','Sin habilidad',340)):
    a=q('s_barata',w);caja(a,E,24,y,492,146,VERDE,3,entrada='izquierda',dur=.35);ico(id_,a,E,38,y+8,130);txt(n,a,E,172,y+36,326,26,'#ffe08a',5);txt(d,a,E,176,y+84,334,23);son('pop',a,.45)
fr('EL COMBO FUNCIONA IGUAL',q('s_barata','combo'),E,530,74,26,VERDE,True)
S,E=se('s_cierre');g=q('s_cierre','guías');h=q('s_cierre','dime')-.15
T('SUSCRÍBETE',S,h,104,58);son('impacto',S,.35);caja(S+.2,h,175,185,190,190,CRAFT,3,entrada='golpe',dur=.3);img('suscribirse',S+.2,h,212,207,116,4,entrada='golpe',dur=.35,late=.05,sombra=14);txt('Suscríbete',S+.2,h,180,331,180,25)
img('keider_avatar_recortado',S+.3,h,140,390,260,2,entrada='abajo',dur=.4,sombra=18);cajat('Guías completas en YouTube',g,h,40,630,460,64,29,CRAFT,5,fill=True)
T('¿CUÁL PREFIERES?',h,E,130,42);son('impacto',h,.35)
for id_,n,x in ((ARMA,'Vara de Avalon',24),('T8_2H_QUARTERSTAFF','Vara normal',276)): caja(h+.1,E,x,230,240,270,CRAFT,3,entrada='golpe',dur=.35);ico(id_,h+.1,E,x+20,240,200);txt(n,h+.1,E,x+5,452,230,27,'#ffe08a')
img('comentar',h+.5,E,220,560,100,6,entrada='golpe',dur=.3,late=.05)
t=0
while t<TOTAL-1: add(tipo='audio',src=media('musica_epica_75s.wav'),ini=t,fin=min(t+59.1,TOTAL),vol=.07,capa=13);t+=57.5
for l in L:
    if l.get('fx') and not l['fx'].get('entrada',1): l['fx'].pop('entrada');l['fx'].pop('dur',None)
L.sort(key=lambda x:x['ini'])
json.dump(L,open(OUT+'/extras.json','w'),ensure_ascii=False,indent=0)
json.dump({'lines':[],'words':[],'total':round(TOTAL,1),'ancho':540,'alto':960},open(OUT+'/cfg.json','w'));open(OUT+'/ajustes.json','w').write('{}')
json.dump({i:[round(v[0],2),round(v[1],2)] for i,v in V.items()},open('tiempos_short.json','w'),indent=0)
print(len(L),'capas',round(TOTAL,1),'s')

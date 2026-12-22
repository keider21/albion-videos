# Short 9:16 por capas (540x960) reutilizando los ayudantes de gen.py. Uso: python3 gen_short.py <carpeta proyecto>
import guion,guion_short; guion.G=guion_short.G
src=open('gen.py').read()
exec(src[:src.index('# ---- subtitulos + voz ----')])
W=540
def T(t,a,b,y,tam,**k): return tit(t,a,b,14,y,512,tam,**k)
# subtitulos grandes de 2-5 palabras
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
B=[('s_gancho','crafteo_1'),('s_intro','rd_28'),('s_p1','mundo_04'),('s_p2','isla_01'),('s_p3','mundo_02'),('s_p4','rd_28'),('s_p5','contrabandistas_1'),('s_riesgo','bm_01'),('s_aviso','crafteo_1'),('cierre_sub','mundo_01')]
for k,(i,n) in enumerate(B):
    a=0 if not k else V[i][0];b=V[B[k+1][0]][0]+.4 if k+1<len(B) else TOTAL
    im=Image.open(f'fuente_img/{n}.jpeg');w=round(1010*im.width/im.height)
    img(n,a,b,-(w-540)//2,-25,w,0,brillo=34,sat=90,entrada='fundido',dur=.4,zoomlento=.05,pan=50 if k%2 else -50)
Image.new('RGBA',(540,6),(214,172,86,255)).save(M+'/progreso.png');hechos.add('progreso.png');img('progreso.png',0,TOTAL,0,954,540,8,desliza=540)
yy,xx=np.mgrid[0:960,0:540];g=np.clip(1-(((xx-270)/300)**2+((yy-400)/500)**2),0,1)*190
f=np.empty((960,540,4),'uint8');f[...,:3]=(255,214,120);f[...,3]=g;Image.fromarray(f).save(M+'/destello.png');hechos.add('destello.png')
if os.path.exists('miniatura_short.png'): img('miniatura_short.png',0,1,0,0,540,12,entrada='',dur=.1)
cajat('ALBION ONLINE · CRAFTEO',1,TOTAL,135,48,270,34,15,ORO,6)
# fila 1-5
NP=['s_p1','s_p2','s_p3','s_p4','s_p5'];d0,d1=V['s_p1'][0],V['s_riesgo'][1]
for k,i in enumerate(NP):
    x=95+k*72;cajat(str(k+1),d0,d1,x,96,62,42,22,ORO,5,entrada='abajo',dur=.3)
    cajat(str(k+1),V[i][0],V[i][1] if k<4 else d1,x,96,62,42,22,CRAFT,7,fill=True,entrada='golpe',dur=.3)
def paso(i,t,tam=46):
    S,E=se(i);img('destello.png',S,S+.45,0,0,540,2,salida='fundido',dur=.4);son('impacto',S,.35);T(t,S,E,158,tam);return S,E
TU='T4_ARMOR_CLOTH_SET1'
# gancho
S,E=se('s_gancho');a1=q('s_gancho','aquí');a2=q('s_gancho','aquí',1);p1=q('s_gancho','pierdes');p2=q('s_gancho','ganas')
T('LA MISMA TÚNICA',S,E,100,40);img(TU,S,E,150,150,240,5,entrada='golpe',dur=.4,sombra=24,vibra=12,flota=5);cajat('Fabricarla: 3.200',q('s_gancho','3.200'),E,110,392,320,54,28,ORO,4);son('impacto',S,.35)
for a,p,x,n,r,c,cc in ((a1,p1,20,'AQUÍ','−1.000',ROJO,'#ff6a5c'),(a2,p2,278,'¿Y AQUÍ?','+1.600',VERDE,'#6fe08a')):
    caja(a,E,x,470,242,200,c,3,entrada='izquierda' if x<99 else 'derecha',dur=.35);tit(n,a,E,x+10,490,222,26,entrada='golpe',dur=.3);son('whoosh',a-.1,.22)
    tit(r,p,E,x+6,546,230,48,False,cc);txt('de plata por túnica',p,E,x+6,620,230,18);son('impacto',p,.3)
# intro
S,E=se('s_intro');a=q('s_intro','cinco');T('5 PASOS',S,E,200,78);son('impacto',S,.3);tit('PARA GANAR PLATA',S+.3,E,14,310,512,36,False)
for k in range(5): cajat(str(k+1),a+.1*k,E,35+k*96,420,86,100,48,CRAFT,4,titulo=True,oro=True,entrada='golpe',dur=.25)
son('pop',a,.5)
# 1
S,E=paso('s_p1','LO QUE SE VENDE',42);a=q('s_p1','vende');b=q('s_p1','gusta');c=q('s_p1','historial')
cajat('Lo que se vende  ✓',a,c,60,250,420,74,30,VERDE,3,entrada='izquierda',dur=.3);cajat('Lo que te gusta  ✗',b-.4,c,60,344,420,74,30,ROJO,3,entrada='derecha',dur=.3);son('pop',a,.5);son('pop',b-.4,.5)
for k,n in enumerate(('T8_CAPE','T8_BAG','T8_ARMOR_PLATE_SET1')): img(n,a+.12*k,c,65+k*140,450,130,4,entrada='abajo',dur=.3,sombra=12,flota=4)
c-=.5
for l in L[-8:]:
    if l['fin']==round(c+.5,2): l['fin']=round(c,2)
caja(c,E,40,240,460,320,ORO,3);txt('Ejemplo de gráfica',c,E,40,256,460,16,'#d9cfb4')
for k,hh in enumerate([60,80,70,105,95,130,115,150,170]):
    n=f'bar_{hh}.png';Image.new('RGBA',(34,hh),(242,193,78,255)).save(M+'/'+n);hechos.add(n);img(n,c+.06*k,E,74+k*44,530-hh,34,4,entrada='abajo',dur=.25)
cajat('Historial de precios del mercado',c+.3,E,40,590,460,56,24,CRAFT,5);son('pop',c,.5)
# 2
S,E=paso('s_p2','EL COSTE REAL',44);cy=q('s_p2','Y');z=q('s_p2','farmeaste')
for k,(w,n,t_) in enumerate((('Material','T8_CLOTH','Material'),('estación','crafteo_17','Tasa de la estación'),('impuestos','inicio_12','Impuestos'))):
    a=q('s_p2',w);y=234+k*112;caja(a,E,40,y,460,102,CRAFT,3,entrada='izquierda',dur=.3)
    if n[0]=='T': img(n,a,E,75,y+8,86,4,entrada='golpe',dur=.3)
    else: img(n,a,E,62,y+20,112,4,entrada='golpe',dur=.3,redondo=6,borde=2,colorBorde='#d6ac56')
    txt(t_,a,E,185,y+35,300,26);son('pop',a,.5)
cajat('Lo farmeado también cuenta',z,E,40,590,460,58,27,ROJO,5);son('impacto',z,.3)
# 3
S,E=paso('s_p3','LA CIUDAD CON BONO',36);c=q('s_p3','100');a=q('s_p3','25');z=q('s_p3','Para');foto('inicio_8',S+.3,c-.3,60,240,420);cajat('Devolución de recursos',q('s_p3','bono'),c-.3,60,520,420,58,27,CRAFT,5)
c-=.3
for k in range(20): img('T8_CLOTH',c+.03*k,z,38+(k%5)*94,234+(k//5)*82,80,4,entrada='zoom',dur=.2,**({} if k>=15 else {'brillo':45}))
cajat('De 100 telas, vuelven casi 25',a,z,30,590,480,58,27,VERDE,5);son('impacto',a,.3)
img('T8_ARMOR_CLOTH_SET1',z,E,150,235,240,4,entrada='golpe',dur=.35,sombra=22,flota=5);txt('Pechos de tela',z,E,40,480,460,28);k=q('s_p3','Fort');cajat('FORT STERLING',k,E,60,530,420,84,38,CRAFT,4,titulo=True,oro=True,entrada='golpe',dur=.3,vibra=8);son('impacto',k,.35)
# 4
S,E=paso('s_p4','EL FOCO',60);a=q('s_p4','Con');m=q('s_p4','mitad');img('premium_corona_600',S+.2,a,170,250,200,4,entrada='golpe',dur=.35,late=.04,sombra=16);cajat('Solo con Premium',q('s_p4','Premium'),a,90,500,360,60,28,ORO,4)
for a_,y,t_,n,co in ((a,240,'Con bono, sin foco','≈ 25 %',ORO),(m-.5,410,'Con bono y foco','≈ 48 %',VERDE)): caja(a_,E,60,y,420,156,co,3,entrada='golpe',dur=.3);txt(t_,a_,E,65,y+18,410,24);tit(n,a_+.15,E,65,y+60,410,64);son('impacto',a_,.3)
cajat('Vuelve casi la mitad',m,E,60,590,420,58,28,CRAFT,5)
# 5
S,E=paso('s_p5','DÓNDE VENDES',46);c=q('s_p5','Mercado');R=V['s_riesgo'][0]
for a,n,y,ti,r,rr,co in ((q('s_p5','Fort'),'inicio_12',226,'FORT STERLING','1.034','−1.034',ROJO),(c,'bm_06',446,'MERCADO NEGRO','1.645','+1.645',VERDE)):
    caja(a,E,30,y,480,206,co,3,entrada='izquierda' if co==ROJO else 'derecha',dur=.35);img(n,a,E,50,y+56,190,4,entrada='zoom',dur=.3,redondo=6,borde=2,colorBorde='#d6ac56');tit(ti,a,E,40,y+16,460,26);b=q('s_p5',r)
    tit(rr,b,E,246,y+72,254,50,False,'#ff6a5c' if co==ROJO else '#6fe08a',entrada='golpe',dur=.3,vibra=12);txt('por túnica',b,E,246,y+138,254,20);son('impacto',b,.4)
txt('Precios medios de Europa, 14–21 dic 2026 · sin Premium',S+.3,E,20,664,500,16,'#d9cfb4')
# riesgo
S,E=se('s_riesgo');T('ZONA ROJA',S,E,158,58,oro=False,color='#ff6a5c');foto('bm_02',S,E,40,250,460);z=q('s_riesgo','roja');img('zona_roja',z,E,205,440,130,5,entrada='golpe',dur=.35,vibra=14,sombra=18);son('impacto',z,.4);cajat('Te pueden quitar todo',q('s_riesgo','matar'),E,60,590,420,60,29,ROJO,5)
# aviso
S,E=se('s_aviso');a=q('s_aviso','No');b=q('s_aviso','copia');T('LOS PRECIOS\nCAMBIAN',S,a,240,56);T('NO COPIES\nMIS NÚMEROS',a,E,200,46,oro=False);T('COPIA\nLA CUENTA',b,E,370,72);son('impacto',b,.4)
# cierre
S,E=se('cierre_sub');g=q('cierre_sub','guía');h=q('cierre_sub','Tú');T('SUSCRÍBETE',S,h,100,58);son('impacto',S,.35)
for w,n,t_,x in (('Suscríbete','suscribirse','Suscríbete',60),('dale','me_gusta','Dale like',290)): a=q('cierre_sub',w);caja(a,h,x,190,190,200,CRAFT,3,entrada='golpe',dur=.3);img(n,a,h,x+42,206,106,4,entrada='golpe',dur=.35,late=.05,sombra=14);txt(t_,a,h,x+5,340,180,25);son('pop',a,.5)
img('keider_avatar_recortado',S+.2,h,150,400,260,2,entrada='abajo',dur=.4,sombra=18)
cajat('Guía completa en YouTube',g,h,40,600,460,64,30,CRAFT,5,fill=True)
T('¿TÚ QUÉ HACES?',h,E,170,46);son('impacto',h,.35);c=q('cierre_sub','crafteas');k=q('cierre_sub','compras')
for a,x,n,t_ in ((c,30,'T8_2H_TOOL_HAMMER','Crafteo'),(k,280,'T8_BAG','Lo compro')): caja(a,E,x,270,230,260,CRAFT,3,entrada='golpe',dur=.3);img(n,a,E,x+35,285,160,4,entrada='golpe',dur=.3,sombra=14,flota=4);txt(t_,a,E,x+5,470,220,28);son('pop',a,.5)
img('comentar',k+.4,E,235,560,70,6,entrada='golpe',dur=.3,late=.05)
add(tipo='audio',src=media('musica_epica_75s.wav'),ini=0,fin=min(73.9,TOTAL),vol=.07,capa=13)
for l in L:
    if l.get('fx') and not l['fx'].get('entrada',1): l['fx'].pop('entrada');l['fx'].pop('dur',None)
L.sort(key=lambda x:x['ini'])
json.dump(L,open(OUT+'/extras.json','w'),ensure_ascii=False,indent=0)
json.dump({'lines':[],'words':[],'total':round(TOTAL,1),'ancho':540,'alto':960},open(OUT+'/cfg.json','w'));open(OUT+'/ajustes.json','w').write('{}')
json.dump({i:[round(v[0],2),round(v[1],2)] for i,v in V.items()},open('tiempos_short.json','w'),indent=0)
print(len(L),'capas',round(TOTAL,1),'s')

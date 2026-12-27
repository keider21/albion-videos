# Genera el proyecto por capas para el editor en vivo (extras.json + media). Estilo épico dorado.
import json,os,shutil,subprocess,re,sys
from PIL import Image,ImageDraw
import numpy as np
from guion import G,tokens
OUT=sys.argv[1]; M=OUT+'/media'
for d in (M,OUT+'/ico',OUT+'/ref',OUT+'/salida'): os.makedirs(d,exist_ok=True)
ORO,VERDE,ROJO,CRAFT='#c9a45a','#4cc46a','#e5483f','#f2c14e'
CLARO='#f7f1e1'
L=[];hechos=set()
def media(n):
    if n in hechos: return n
    for d in ('fuente_img','ico','.'):
        for e in ('','.png','.jpeg','.jpg'):
            p=f'{d}/{n}{e}'
            if os.path.isfile(p):
                hechos.add(n+e); 
                if not os.path.exists(f'{M}/{n}{e}'): shutil.copy(p,f'{M}/{n}{e}')
                return n+e
    raise SystemExit('falta '+n)
def rgb(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
def card(color,w,h,fill=False):
    k=f"card_{color[1:]}_{w}x{h}{'_f' if fill else ''}.png"
    if k in hechos: return k
    S=3;R=rgb(color);W,H=w*S,h*S;big=h>50;r=(10 if big else 7)*S
    q=np.linspace(0,1,H)[:,None]
    if fill: c=np.clip(np.array(R)*(1.15-.5*q),0,255);a=250
    else: c=np.hstack([34-22*q+R[0]*.1*q,30-20*q+R[1]*.1*q,40-26*q+R[2]*.1*q]);a=236
    arr=np.empty((H,W,4),'uint8');arr[...,:3]=c[:,None,:];arr[...,3]=a
    mask=Image.new('L',(W,H),0);ImageDraw.Draw(mask).rounded_rectangle([S,S,W-S-1,H-S-1],radius=r,fill=255)
    im=Image.new('RGBA',(W,H),(0,0,0,0));im.paste(Image.fromarray(arr),(0,0),mask);d=ImageDraw.Draw(im);oro=(214,172,86,255)
    d.rounded_rectangle([S,S,W-S-1,H-S-1],radius=r,outline=oro,width=(3 if big else 2)*S)
    b=(6 if big else 4)*S;d.rounded_rectangle([b,b,W-b,H-b],radius=r-3*S,outline=R+(210,),width=S+1)
    if big:
        for cx,cy in ((11*S,H//2),(W-11*S,H//2)):
            z=6*S;d.polygon([(cx,cy-z),(cx+z,cy),(cx,cy+z),(cx-z,cy)],fill=R+(255,),outline=oro)
    im.save(f'{M}/{k}');hechos.add(k);return k
def add(**k):
    k={'x':0,'y':0,'w':960,'desde':0,'vol':1,**k};k['id']=f'x{len(L)+1:04d}';k['ini']=round(k['ini'],2);k['fin']=round(k['fin'],2);L.append(k);return k
def img(n,a,b,x,y,w,capa=4,**fx): return add(tipo='imagen',src=media(n) if n not in hechos else n,ini=a,fin=b,x=x,y=y,w=w,capa=capa,fx=fx or {'entrada':'zoom','dur':.35})
def txt(t,a,b,x,y,w,tam,color=CLARO,capa=5,titulo=False,oro=False,**fx):
    k=add(tipo='texto',texto=t,ini=a,fin=b,x=x,y=round(y),w=w,tam=tam,color=color,capa=capa,fx=fx or {'entrada':'zoom','dur':.3});k['fuente']='titulo' if titulo else 'cuerpo'
    if oro:k['oro']=True
    return k
def tit(t,a,b,x,y,w,tam,oro=True,color=CLARO,capa=5,**fx): return txt(t,a,b,x,y,w,tam,color,capa,True,oro,**(fx or {'entrada':'golpe','dur':.3,'sombra':10,'vibra':10}))
def caja(a,b,x,y,w,h,color=CRAFT,capa=3,fill=False,**fx): return img(card(color,w,h,fill),a,b,x,y,w,capa,**(fx or {'entrada':'zoom','dur':.3}))
def cajat(t,a,b,x,y,w,h,tam,color=CRAFT,capa=3,fill=False,tc=None,titulo=False,oro=False,**fx):
    caja(a,b,x,y,w,h,color,capa,fill,**fx)
    n=t.count('\n')+1;txt(t,a,b,x+4,y+(h-n*tam*1.15)/2,w-8,tam,tc or CLARO,capa+1,titulo,oro,**(fx or {'entrada':'zoom','dur':.3}))
def foto(n,a,b,x,y,w): return img(n,a,b,x,y,w,3,entrada='zoom',dur=.35,borde=3,colorBorde='#d6ac56',redondo=8,sombra=24,zoomlento=.03,flota=3)
DS={}
def son(n,a,vol):
    n=media(n+'.wav')
    if n not in DS: DS[n]=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','fuente_img/'+n],capture_output=True,text=True).stdout)
    add(tipo='audio',src=n,ini=max(0,a),fin=max(0,a)+DS[n],vol=vol,capa=11)
# ---- tiempos y voz ----
V={};t=0
for i,s in G:
    if not s: V[i]=(0,1.0,0,[]);t=1.0;continue
    d=json.load(open(f'voz/{i}.json'));W=d['w'];fin_=W[-1][2]+.12
    mp=f'{M}/v_{i}.mp3'
    if not os.path.exists(mp): subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'voz/{i}.wav','-t',str(fin_+.15),'-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-b:a','160k',mp],check=True)
    pares=[];j=0
    for a,b in tokens(s):
        n=len(b.split());pares.append((a,W[j][1],W[j+n-1][2]));j+=n
    S=t;A=t+.15;E=A+fin_+(.55 if i in('gancho2','resumen','base_consejo','p1_datos','p2_impuesto','sub_mitad','p4_sin','p5_riesgo','cuenta_aviso') else .3)
    if i=='b1': E=S+9.19  # duración fija: así no se mueve el resto del vídeo
    V[i]=(S,E,A,pares);t=E
TOTAL=t+1.2
u=V['cierre_sub'];V['cierre_sub']=(u[0],TOTAL,u[2],u[3])
def lim(x): return x.lower().strip('.,:;¿?¡! %')
def q(i,pal,n=0,d=.08):
    h=[p for p in V[i][3] if lim(p[0])==lim(pal)]
    if len(h)<=n: raise SystemExit(f'no está "{pal}" {n} en {i}')
    return V[i][2]+h[n][1]-d
def se(i): return V[i][0],V[i][1]
# ---- subtitulos + voz ----
for i,s in G:
    if not s: continue
    S,E,A,P=V[i];ch=[];c=[]
    for k,p in enumerate(P):
        c.append(p);f=p[0][-1]
        if len(c)>=9 or (f in '.?!:' and len(c)>=3) or (f in ',;' and len(c)>=5): ch.append(c);c=[]
    if c:
        if len(c)<3 and ch and len(ch[-1])+len(c)<=11: ch[-1]+=c
        else: ch.append(c)
    for k,c in enumerate(ch):
        a=A+c[0][1];b=A+ch[k+1][0][1] if k+1<len(ch) else E-.02
        txt(' '.join(x[0] for x in c),a,b,40,484,880,22,'#ffffff',9,entrada='',dur=.1)
    hechos.add(f'v_{i}.mp3');add(tipo='audio',src=f'v_{i}.mp3',ini=A,fin=A+P[-1][2]+.25,capa=10)
# ---- fondos ----
B=[('gancho1','crafteo_1'),('gancho2','contrabandistas_1'),('serie','mundo_01'),('resumen','rd_28'),('base_refinar','crafteo_1'),('base_tablero','inicio_1'),('base_consejo','rd_28'),
('p1','mundo_04'),('p1_datos','contrabandistas_1'),('p2','rd_28'),('p2_material','isla_01'),('p2_estacion','crafteo_1'),('p2_impuesto','contrabandistas_1'),('p3','mundo_02'),('p3_bono','crafteo_1'),('p3_ciudades','inicio_1'),
('p3_donde','rd_28'),('p3_riesgo','bm_01'),('sub_mitad','mundo_01'),('p4','rd_28'),('p4_espe','inicio_1'),('p4_sin','mundo_01'),('p5','contrabandistas_1'),('p5_ciudad','mundo_04'),('p5_negro','bm_01'),
('cuenta','contrabandistas_1'),('cuenta_mal','mundo_04'),('cuenta_bien','bm_01'),('cuenta_foco','rd_28'),('cuenta_aviso','contrabandistas_1'),('diarios','isla_01'),('errores','bm_01'),('plan','inicio_1'),('cierre','mundo_01')]
for k,(i,n) in enumerate(B):
    a=V[i][0];b=V[B[k+1][0]][0]+.6 if k+1<len(B) else TOTAL
    img(n,a,min(b,TOTAL),-40,-22,1040,0,brillo=34,sat=90,entrada='fundido',dur=.6,zoomlento=.05,pan=40 if k%2 else -40)
band=np.zeros((90,960,4),'uint8');band[...,3]=(np.minimum(1,np.arange(90)/55)*190).astype('uint8')[:,None];Image.fromarray(band).save(M+'/banda.png');hechos.add('banda.png')
img('banda.png',1,TOTAL,0,450,960,1,entrada='',dur=.1)
Image.new('RGBA',(960,5),(214,172,86,255)).save(M+'/progreso.png');hechos.add('progreso.png');img('progreso.png',0,TOTAL,0,535,960,8,desliza=960)
yy,xx=np.mgrid[0:540,0:960];g=np.clip(1-(((xx-480)/520)**2+((yy-270)/300)**2),0,1)*190
f=np.empty((540,960,4),'uint8');f[...,:3]=(255,214,120);f[...,3]=g;Image.fromarray(f).save(M+'/destello.png');hechos.add('destello.png')
# ---- miniatura 1 s ----
if os.path.exists('miniatura.png'): img('miniatura.png',0,1,0,0,960,12,entrada='',dur=.1)
# ---- cabecera: PvP / PvE / CRAFT ----
h0=q('serie','CRAFT')
img('logo_albion',h0,TOTAL,454,3,52,6,entrada='zoom',dur=.4,sombra=6)
for n,x,c in (('PvP',300,ROJO),('PvE',420,VERDE),('CRAFT',540,CRAFT)): cajat(n,h0,TOTAL,x,40,110,24,13,c,6,fill=n=='CRAFT')
# ---- columna de los 5 pasos ----
PAS=['1 · Qué fabricar','2 · Coste real','3 · Ciudad','4 · Foco','5 · Vender'];XP=[('p1','p1_datos'),('p2','p2_impuesto'),('p3','p3_riesgo'),('p4','p4_sin'),('p5','p5_riesgo')]
d0=V['p1'][0];d1=V['p5_riesgo'][1]
for k,p in enumerate(PAS):
    y=92+k*42;a,b=V[XP[k][0]][0],V[XP[k][1]][1]
    for u,v in ((d0,V['sub_mitad'][0]),(V['p4'][0],d1)): cajat(p,u,v,14,y,150,34,14,ORO,5,entrada='izquierda',dur=.4)
    cajat(p,a,b,14,y,150,34,14,CRAFT,7,fill=True,entrada='fundido',dur=.3)
def paso(i,n,t,ics):
    """portada de paso: destello, PASO n, titulo grande"""
    S,E=se(i);img('destello.png',S,S+.5,0,0,960,2,salida='fundido',dur=.45);son('impacto',S,.35);return S,E
X0=180;CX=563 # zona de contenido con columna: 180..946
# ================= GANCHO =================
S,E=se('gancho1');a1=q('gancho1','aquí',0);a2=q('gancho1','aquí',1);p1=q('gancho1','pierdes');p2=q('gancho1','ganas')
img('T4_ARMOR_CLOTH_SET1',S,E,365,60,230,5,entrada='golpe',dur=.4,sombra=24,vibra=12,flota=5);son('impacto',S,.35)
c=q('gancho1','3.200');cajat('Fabricarla: 3.200',c,E,340,290,280,46,24,ORO,4)
for a,x,n,c in ((a1,40,'EN LA CIUDAD',ROJO),(a2,640,'AQUÍ',VERDE)): caja(a,E,x,100,280,250,c,3,entrada='izquierda' if x<300 else 'derecha',dur=.35);tit(n,a,E,x+10,122,260,26,entrada='golpe',dur=.3);son('whoosh',a-.1,.22)
tit('−1.000',p1,E,50,190,260,62,False,'#ff6a5c');txt('por túnica',p1,E,50,272,260,20);son('impacto',p1,.3)
tit('+1.600',p2,E,650,190,260,62,False,'#6fe08a');txt('por túnica',p2,E,650,272,260,20);son('impacto',p2,.3)
S,E=se('gancho2');h=q('gancho2','Hoy');a=q('gancho2','pierde')
tit('CRAFTEAN...',S,h,40,120,880,60);tit('Y PIERDEN PLATA',a,h,40,210,880,72,False,'#ff6a5c',sombra=20,vibra=18,entrada='golpe',dur=.3);son('impacto',a,.35)
tit('PRIMERO LA CUENTA',h,E,40,130,880,62);c=q('gancho2','apretar');tit('DESPUÉS EL BOTÓN',c,E,40,225,880,50,False);son('impacto',h,.3)
for k,n in enumerate(('T8_CLOTH','T8_METALBAR','T8_LEATHER','T8_PLANKS')): img(n,h+.2+.12*k,E,240+k*124,320,108,4,entrada='abajo',dur=.35,sombra=14,flota=5)
# ================= SERIE =================
S,E=se('serie');c=h0;hy=q('serie','Hoy')
foto('mundo_04',S,c,280,90,400);cajat('LOS 3 CAMINOS DE ALBION',S,c,230,340,500,60,26,ORO,4,titulo=True,oro=True)
for k,(w,ds) in enumerate((('Crafteo','T8_2H_TOOL_HAMMER'),('Reventa','T8_BAG'),('Agricultura','T8_FARM_HORSE_GROWN'),('Farmeo','T8_2H_TOOL_PICK'),('Transporte','T8_MOUNT_OX'))):
    a=q('serie',w);x=60+k*170;caja(a,E,x,96,160,250,CRAFT,3,entrada='abajo',dur=.35);tit(w[0],a,E,x+5,108,150,88);txt(w,a,E,x+5,208,150,20);img(ds,a+.1,E,x+36,240,88,4,entrada='golpe',dur=.3,sombra=10);son('pop',a,.4)
caja(hy,E,60,96,160,250,CRAFT,5,fill=True,entrada='golpe',dur=.35,vibra=10);txt('C',hy,E,65,108,150,88,'#ffffff',6,True,entrada='golpe',dur=.35,vibra=10);txt('Crafteo',hy,E,65,208,150,20,'#ffffff',6);img('T8_2H_TOOL_HAMMER',hy,E,96,240,88,7,entrada='golpe',dur=.35,late=.04);son('impacto',hy,.35)
tit('HOY: LA C DE CRAFTEO',hy,E,40,372,880,44)
# ================= RESUMEN =================
S,E=se('resumen');tit('LOS 5 PASOS',S,E,40,74,880,44);son('impacto',S,.3)
for k,(w,t1,t2) in enumerate((('elegir','QUÉ FABRICAR','Lo que se vende, no lo que te gusta'),('saber','COSTE REAL','Material + estación + impuestos'),('ciudad','LA CIUDAD','Donde te devuelven más material'),('foco','EL FOCO','¿Lo usas o no lo usas?'),('dónde','DÓNDE VENDER','El que decide si ganas'))):
    a=q('resumen',w);y=130+k*62;caja(a,E,180,y,600,54,CRAFT,3,entrada='izquierda',dur=.35);tit(str(k+1),a,E,196,y+7,60,34);txt(t1,a,E,250,y+8,510,20,CLARO,5,True,True);txt(t2,a,E,250,y+30,510,15);son('pop',a,.4)
# ================= BASE =================
S,E=se('base_refinar');tit('REFINAR',S,E,40,74,880,50);txt('recurso → material',S+.5,E,40,132,880,22)
for k,(w,w2,r,m) in enumerate((('fibra','tela','T8_FIBER','T8_CLOTH'),('piel','cuero','T8_HIDE','T8_LEATHER'),('mineral','lingotes','T8_ORE','T8_METALBAR'),('madera','tablas','T8_WOOD','T8_PLANKS'))):
    a=q('base_refinar',w);b=q('base_refinar',w2);x=60+k*215;caja(a,E,x,175,195,280,ORO,3,entrada='abajo',dur=.35);img(r,a,E,x+50,185,95,4,entrada='golpe',dur=.3,sombra=10);txt(w.capitalize(),a,E,x+5,278,185,18)
    tit('▼',b,E,x+5,300,185,22);img(m,b,E,x+50,325,95,4,entrada='golpe',dur=.3,sombra=10);txt(w2.capitalize(),b,E,x+5,420,185,18,'#ffe9a8');son('pop',b,.35)
S,E=se('base_craftear');tit('CRAFTEAR',S,E,40,74,880,50);txt('material → equipo',S+.5,E,40,132,880,22);f=q('base_craftear','También')
for k,(w,n) in enumerate((('armas','T8_MAIN_SWORD'),('armaduras','T8_ARMOR_PLATE_SET1'),('bolsas','T8_BAG'),('capas','T8_CAPE'))):
    a=q('base_craftear',w);x=100+k*195;caja(a,E,x,178,175,190,CRAFT,3,entrada='abajo',dur=.35);img(n,a,E,x+27,186,120,4,entrada='golpe',dur=.3,sombra=12,flota=4);txt(w.capitalize(),a,E,x+5,322,165,22);son('pop',a,.35)
for w,n,x in (('comida','T8_MEAL_STEW',330),('pociones','T8_POTION_COOLDOWN',500)):
    a=q('base_craftear',w);caja(a,E,x,384,160,54,ORO,3,entrada='abajo',dur=.3);txt(w.capitalize(),a,E,x+64,400,84,17);img(n,a,E,x+20,390,42,5)
S,E=se('base_tablero');tit('TABLERO DEL DESTINO',S,E,40,72,880,40);foto('crafteo_3',S+.3,q('base_tablero','nodo'),220,128,520);foto('crafteo_6',q('base_tablero','nodo'),q('base_tablero','bajo'),220,128,520)
cajat('Rama de artesano',q('base_tablero','artesano'),q('base_tablero','nodo'),330,424,300,40,20,CRAFT,5);cajat('Fabricas → ganas fama → sube el nodo',q('base_tablero','fama'),q('base_tablero','bajo'),250,424,460,40,20,CRAFT,5)
T0=q('base_tablero','bajo')
for w,t_,k in (('cuatro','4',0),('cinco','5',1),('seis','6',2),('seis','7',3),('ocho','8',4)):
    a=q('base_tablero',w)+(.45 if t_=='7' else 0);x=70+k*166;caja(a,E,x,160,156,220,CRAFT,3,entrada='abajo',dur=.35);img(f'T{t_}_ARMOR_CLOTH_SET1',a,E,x+13,172,130,4,entrada='golpe',dur=.3,sombra=12);tit('TIER '+t_,a,E,x+5,318,146,28);son('pop',a,.4)
S,E=se('base_estudiar');tit('ESTUDIAR',S,E,40,72,880,40);foto('crafteo_12',S+.3,E,220,128,520);a=q('base_estudiar','destruye');cajat('El objeto se destruye y te da fama',a,E,250,424,460,40,20,ROJO,5);son('pop',a,.4)
S,E=se('base_consejo');a=q('base_consejo','Elige');tit('NO TOQUES DE TODO',S,a+.2,40,90,880,48)
for k,n in enumerate(('T8_MAIN_SWORD','T8_2H_BOW','T8_BAG','T8_MAIN_AXE','T8_ARMOR_CLOTH_SET1')): img(n,S+.1*k,E if k==4 else a+.2,130+k*145,190,120,4,entrada='abajo',dur=.3,sombra=12)
L[-1]['fin']=round(a+.2,2);img('T8_ARMOR_CLOTH_SET1',a+.2,E,355,130,250,5,entrada='golpe',dur=.35,sombra=24,late=.03);tit('ELIGE UNA SOLA COSA',a+.2,E,40,74,880,44);b=q('base_consejo','súbela');cajat('Pechos de tela · nivel 100',b,E,280,392,400,52,24,CRAFT,5);son('impacto',b,.3)
# ================= PASO 1 =================
S,E=paso('p1',1,'',[]);tit('PASO 1',S,E,X0,80,766,30);tit('QUÉ FABRICAR',S,E,X0,116,766,60);a=q('p1','No');b=q('p1','Fabrica');c=q('p1','PvP')
cajat('Lo que te gusta  ✗',a,E,250,215,300,60,22,ROJO,3,entrada='izquierda',dur=.3);cajat('Lo que se vende  ✓',b,E,576,215,300,60,22,VERDE,3,entrada='derecha',dur=.3);son('pop',a,.4);son('pop',b,.4)
for k,n in enumerate(('T8_ARMOR_PLATE_SET1','T8_ARMOR_LEATHER_SET1','T8_CAPE','T8_BAG')): img(n,q('p1','compra')+.12*k,E,338+k*116,300,105,4,entrada='abajo',dur=.3,sombra=12,flota=4)
cajat('Lo que más se pierde en PvP es lo que más se compra',c-.6,E,263,414,600,44,20,CRAFT,5)
S,E=se('p1_historial');a=q('p1_historial','historial');tit('MIRA EL HISTORIAL',S,E,X0,74,766,40)
caja(a,E,263,140,600,240,ORO,3);v=[42,55,48,70,64,88,76,95,82,110]
for k,hh in enumerate(v): 
    n=f'bar_{hh}.png';Image.new('RGBA',(36,hh),(242,193,78,255)).save(M+'/'+n);hechos.add(n);img(n,a+.08*k,E,312+k*51,350-hh,36,4,entrada='abajo',dur=.25)
pr=[(300+int(k*50.5)+30,235-int(30*np.sin(k*.9))-k*4) for k in range(10)];S3=3;ln=Image.new('RGBA',(600*S3,240*S3),(0,0,0,0));ImageDraw.Draw(ln).line([((x-263)*S3,(y-140)*S3) for x,y in pr],fill=(111,224,138,255),width=4*S3,joint='curve');ln.save(M+'/linea.png');hechos.add('linea.png')
b=q('p1_historial','cuánto');img('linea.png',b,E,263,140,600,5,entrada='fundido',dur=.4);c=q('p1_historial','cuántas')
txt('Ejemplo de gráfica: precio (verde) y unidades al día (dorado)',a,E,263,152,600,14,'#d9cfb4')
cajat('1 · A cuánto se vendió',b,E,263,396,290,48,20,VERDE,5);cajat('2 · Cuántas unidades al día',c,E,573,396,290,48,20,CRAFT,5);son('pop',b,.4);son('pop',c,.4)
S,E=se('p1_datos');tit('MERCADO NEGRO · VENTAS AL DÍA',S,E,X0,74,766,30);a=q('p1_datos','capa');a2=q('p1_datos','2.000');b=q('p1_datos','claymore');b2=q('p1_datos','100');c=q('p1_datos','Si')
for a_,a3,n,nm,num,y,wd,co in ((a,a2,'T4_CAPE','Capa T4','≈ 2.000',130,520,VERDE),(b,b2,'T4_2H_CLAYMORE','Claymore T4','≈ 100',245,26,ROJO)):
    caja(a_,E,215,y,696,104,co,3,entrada='izquierda',dur=.35);img(n,a_,E,232,y+6,92,4,entrada='golpe',dur=.3);tit(num,a3,E,620,y+14,270,34);k=f'barra_{wd}.png';Image.new('RGBA',(wd,22),rgb(co)+(255,)).save(M+'/'+k);hechos.add(k);img(k,a3,E,345,y+62,wd,4,entrada='izquierda',dur=.3)
    txt(nm,a_,E,335,y+20,260,24);son('pop',a3,.45)
cajat('Poca venta = días esperando y otros bajándote el precio',c,E,253,362,620,48,19,ROJO,5);txt('Fuente: Albion Online Data, Europa, 14–21 dic 2026 (ventas registradas)',S+.4,E,X0,426,766,14,'#d9cfb4')
# ================= PASO 2 =================
S,E=paso('p2',2,'',[]);tit('PASO 2',S,E,X0,80,766,30);tit('EL COSTE REAL',S,E,X0,116,766,60);a=q('p2','tres')
for k,(n,t_) in enumerate((('T8_CLOTH','Material'),('crafteo_17','Estación'),('inicio_12','Impuesto'))):
    x=215+k*240;a=q('p2','material')-.2 if k==0 else q('p2','tres')-.2;caja(a+.2*k,E,x,220,216,200,CRAFT,3,entrada='abajo',dur=.3);tit(str(k+1),a+.2*k,E,x+5,228,206,30)
    if n[0]=='T': img(n,a+.2*k,E,x+58,266,100,4)
    else: foto(n,a+.2*k,E,x+20,268,176)
    txt(t_,a+.2*k,E,x+5,378,206,22);son('pop',a+.2*k,.4)
S,E=se('p2_material');tit('1 · EL MATERIAL',S,E,X0,74,766,38);a=q('p2_material','túnica');b=q('p2_material','16');c=q('p2_material','255');d=q('p2_material','4.080')
img('T4_ARMOR_CLOTH_SET1',a,E,205,150,190,4,entrada='golpe',dur=.35,sombra=18,flota=4);txt('Túnica de erudito T4',a,E,190,345,220,18)
for k in range(16): img('T4_CLOTH',b+.04*k,E,430+(k%8)*62,140+(k//8)*66,58,4,entrada='zoom',dur=.2)
cajat('16 telas finas',b,E,470,284,200,44,20,ORO,4);cajat('× 255 de plata',c,E,690,284,200,44,20,ORO,4);cajat('= 4.080',d,E,470,342,420,80,46,CRAFT,4,titulo=True,oro=True,entrada='golpe',dur=.3,vibra=8);son('pop',c,.4);son('impacto',d,.3);txt('Tela en Lymhurst · precio medio 14–21 dic 2026, Europa',c,E,440,434,480,14,'#d9cfb4')
S,E=se('p2_gratis');a=q('p2_gratis','no');b=q('p2_gratis','cuéntala');img('T8_FIBER',S,E,300,100,170,4,entrada='golpe',dur=.35,sombra=18);img('T8_CLOTH',S+.2,E,656,100,170,4,entrada='golpe',dur=.35,sombra=18);tit('→',S+.2,E,470,140,186,70);tit('FARMEADO NO ES GRATIS',a,E,X0,295,766,42,False,'#ff6a5c');cajat('Cuéntalo a precio de mercado',b,E,313,366,500,52,24,CRAFT,5);son('impacto',a,.3)
S,E=se('p2_estacion');tit('2 · LA ESTACIÓN',S,E,X0,74,766,38);a=q('p2_estacion','dueño',1);foto('crafteo_17',S+.3,q('p2_estacion','Con'),303,130,520);cajat('El dueño pone el precio: compara',a,q('p2_estacion','Con'),313,428,500,42,20,CRAFT,5)
c0=q('p2_estacion','Con');b=q('p2_estacion','144');c=q('p2_estacion','ocho');d=q('p2_estacion','2.300');txt('Con una tasa de 500',c0,E,X0,130,766,24)
for a_,a3,n,t_,num,x in ((q('p2_estacion','túnica'),b,'T4_ARMOR_CLOTH_SET1','Tier 4','144',240),(c-.6,d,'T8_ARMOR_CLOTH_SET1','Tier 8','2.304',590)): caja(a_,E,x,170,300,250,CRAFT,3,entrada='abajo',dur=.3);img(n,a_,E,x+85,180,130,4,entrada='golpe',dur=.3,sombra=14);txt(t_,a_,E,x+5,314,290,22);tit(num,a3,E,x+5,344,290,46,x<400,'#ff6a5c');son('pop',a3,.45)
S,E=se('p2_impuesto');tit('3 · EL IMPUESTO',S,E,X0,74,766,38)
for w,t_,num,x,co in (('8','Sin Premium','8 %',215,ROJO),('4','Con Premium','4 %',455,VERDE),('2,5','Orden de venta','+2,5 %',695,CRAFT)):
    a=q('p2_impuesto',num.strip('+'));a_=q('p2_impuesto',{'8':'Sin','4':'Con','2,5':'orden'}[w]);caja(a_,E,x,150,220,230,co,3,entrada='abajo',dur=.3);txt(t_,a_,E,x+5,168,210,21);tit(num,a,E,x+5,215,210,54);son('impacto',a,.25)
img('premium_corona_600',q('p2_impuesto','Con'),E,532,290,66,5,entrada='golpe',dur=.3,late=.05);txt('de cada venta',S+.8,E,220,300,210,18);txt('por colocarla',q('p2_impuesto','orden'),E,700,300,210,18)
cajat('Sin Premium: 10,5 % en total    ·    Con Premium: 6,5 %',q('p2_impuesto','2,5')+.7,E,253,400,620,48,20,ORO,5)
# ================= PASO 3 =================
S,E=paso('p3',3,'',[]);a=q('p3','devolución');tit('PASO 3',S,E,X0,80,766,30);tit('LA CIUDAD',S,a,X0,116,766,64);foto('inicio_8',S+.5,a,383,205,360);tit('DEVOLUCIÓN DE RECURSOS',a,E,X0,116,766,40);foto('crafteo_9',a+.2,E,343,178,440);b=q('p3','devuelve');cajat('Fabricas y vuelve parte del material',b,E,313,432,500,42,20,CRAFT,5);son('impacto',a,.3)
S,E=se('p3_bono');c=q('p3_bono','De')
for w,t_,num,x,co in (('normal','Ciudad normal','15 %',235,ORO),('bono','Ciudad con bono','≈ 25 %',585,VERDE)):
    a_=q('p3_bono',w);a=q('p3_bono',num.strip('≈ '));caja(a_,E,x,84,310,160,co,3,entrada='abajo',dur=.3);txt(t_,a_,E,x+5,100,300,24);tit(num,a,E,x+5,142,300,64);son('impacto',a,.3)
for k in range(20): img('T8_CLOTH',c+.03*k,E,263+(k%10)*61,262+(k//10)*62,56,4,entrada='zoom',dur=.2,**({} if k>=15 else {'brillo':45}))
a=q('p3_bono','25',0 if sum(lim(p[0])=='25' for p in V['p3_bono'][3])==1 else 1);cajat('De 100 telas, casi 25 vuelven a tu bolsa',a,E,283,400,560,50,23,CRAFT,5);son('pop',a,.5)
S,E=se('p3_ciudades');tit('BONOS DE FABRICACIÓN',S,E,X0,68,766,28)
CI=[('Fort','Fort Sterling','MAIN_HAMMER MAIN_SPEAR MAIN_HOLYSTAFF HEAD_PLATE_SET1 ARMOR_CLOTH_SET1','Martillos, lanzas, sagrados,\ncasco de placas, pecho de tela'),('Lymhurst','Lymhurst','MAIN_SWORD 2H_BOW MAIN_ARCANESTAFF HEAD_LEATHER_SET1 SHOES_LEATHER_SET1','Espadas, arcos, arcanos,\ncasco y botas de cuero'),('Bridgewatch','Bridgewatch','MAIN_1HCROSSBOW MAIN_DAGGER MAIN_CURSEDSTAFF ARMOR_PLATE_SET1 SHOES_CLOTH_SET1','Ballestas, dagas, malditos,\npecho de placas, botas de tela'),('Martlock','Martlock','MAIN_AXE 2H_QUARTERSTAFF MAIN_FROSTSTAFF SHOES_PLATE_SET1 OFF_SHIELD','Hachas, varas, escarcha,\nbotas de placas, mano secundaria'),('Thetford','Thetford','MAIN_MACE MAIN_NATURESTAFF MAIN_FIRESTAFF ARMOR_LEATHER_SET1 HEAD_CLOTH_SET1','Mazas, naturaleza, fuego,\npecho de cuero, casco de tela'),('Caerleon','Caerleon','2H_KNUCKLES_SET1 2H_SHAPESHIFTER_SET1 2H_TOOL_PICK HEAD_GATHERER_ORE MEAL_STEW','Guantes de guerra, cambiaformas,\nherramientas, recolección, comida'),('Brecilien','Brecilien','CAPE BAG POTION_COOLDOWN','Capas, bolsas,\npociones')]
for k,(w,n,ics,ds) in enumerate(CI):
    a=q('p3_ciudades',w);y=104+k*53;caja(a,E,X0,y,766,50,CRAFT,3,entrada='derecha',dur=.3);txt(n,a,E,X0+18,y+13,150,20,CLARO,5,False,False);L[-1]['color']='#ffe9a8'
    for j,ic in enumerate(ics.split()): img('T8_'+ic,a+.06*j,E,362+j*48,y+3,44,5,entrada='zoom',dur=.2)
    txt(ds,a,E,612,y+8,320,14);son('pop',a,.4)
S,E=se('p3_donde');b=q('p3_donde','revisa');tit('MÍRALO EN EL JUEGO',S,E,X0,74,766,38);foto('bm_04',S+.3,E,195,150,360);cajat('Bonos de la ciudad',q('p3_donde','bonos'),E,235,368,280,44,20,CRAFT,5);foto('crafteo_10',b,E,571,150,360);c=q('p3_donde','extra');cajat('Bono extra del día',c,E,611,368,280,44,20,VERDE,5);son('whoosh',b,.22);tit('¿TOCA LA TUYA? FABRICA HOY',q('p3_donde','Si'),E,X0,424,766,28)
S,E=se('p3_riesgo');a=q('p3_riesgo','arriesgada');caja(S,E,215,100,330,290,VERDE,3);tit('SEGURO',S,E,220,118,320,34);foto('inicio_8',S,E,245,170,270);txt('Estaciones de la ciudad',S,E,220,345,320,20)
caja(a,E,581,100,330,290,ROJO,3,entrada='derecha',dur=.35);tit('ARRIESGADO',a,E,586,118,320,34);img('UNIQUE_HIDEOUT',a,E,666,166,160,4,entrada='golpe',dur=.3,sombra=18);img('zona_negra',a+.3,E,846,170,46,5);txt('Escondite en zona negra',a,E,586,345,320,20);b=q('p3_riesgo','mayor');cajat('Más bono, pero tú llevas el material',b,E,313,408,500,48,21,CRAFT,5);son('whoosh',a-.1,.22)
S,E=se('sub_mitad');tit('¿TE ESTÁ SIRVIENDO?',S,E,40,90,880,46);son('impacto',S,.25)
for w,n,t_,x in (('suscríbete','suscribirse','Suscríbete',270),('dale','me_gusta','Dale like',520)): a=q('sub_mitad',w);caja(a,E,x,170,170,200,CRAFT,3,entrada='golpe',dur=.3);img(n,a,E,x+35,185,100,4,entrada='golpe',dur=.35,late=.05,sombra=14);txt(t_,a,E,x+5,315,160,22);son('pop',a,.5)
img('keider_avatar_recortado',S+.2,E,730,180,220,2,entrada='derecha',dur=.4,sombra=18)
# ================= PASO 4 =================
S,E=paso('p4',4,'',[]);c=q('p4','Al');tit('PASO 4',S,E,X0,80,766,30);tit('EL FOCO',S,E,X0,112,766,60);img('premium_corona_600',q('p4','Premium')-.3,c,513,180,100,4,entrada='golpe',dur=.35,late=.04,sombra=14)
for w,t_,x in (('10.000','al día',263),('30.000','máximo acumulado',573)): a=q('p4',w);caja(a,c,x,300,290,130,CRAFT,3,entrada='abajo',dur=.3);tit(w,a,c,x+5,316,280,46);txt(t_,a,c,x+5,378,280,20);son('pop',a,.45)
caja(c,E,235,200,310,190,ORO,3,entrada='abajo',dur=.3);txt('Con bono, sin foco',c,E,240,222,300,22);tit('≈ 25 %',c,E,240,268,300,60);a=q('p4','48');caja(a,E,585,200,310,190,VERDE,3,entrada='golpe',dur=.3);txt('Con bono y foco',a,E,590,222,300,22);tit('≈ 48 %',a,E,590,268,300,60);son('impacto',a,.35);cajat('Vuelve casi la mitad del material',q('p4','mitad')-.3,E,313,412,500,48,22,CRAFT,5)
S,E=se('p4_gasto');tit('SE VA VOLANDO',S,E,X0,80,766,44,False,'#ff6a5c');a=q('p4_gasto','túnica');img('T4_ARMOR_CLOTH_SET1',a,E,225,160,190,4,entrada='golpe',dur=.35,sombra=18);b=q('p4_gasto','858');cajat('858 de foco',b,E,460,170,400,70,36,CRAFT,4,titulo=True,oro=True);c=q('p4_gasto','once');tit('11 TÚNICAS AL DÍA',c,E,440,270,440,34);son('pop',b,.45);son('impacto',c,.3)
for k in range(11): img('T4_ARMOR_CLOTH_SET1',c+.05*k,E,232+k*61,370,58,4,entrada='zoom',dur=.2)
S,E=se('p4_espe');a=q('p4_espe','abaratar');tit('ESPECIALIZACIÓN',S,E,X0,74,766,40);foto('crafteo_8',S+.3,a,303,130,520);b=q('p4_espe','Con')
cajat('No devuelve más: abarata el foco',a-.6,b,303,428,520,44,22,CRAFT,5);foto('crafteo_11',a,b,303,130,520)
c=q('p4_espe','baja');d=q('p4_espe','once');e=q('p4_espe','100',-1 if False else sum(lim(p[0])=='100' for p in V['p4_espe'][3])-1)
for a_,x,t_,n1,n2,co,a3 in ((b,235,'Sin especialización','858 de foco','11 al día',ORO,d),(c,585,'Rama y túnica al 100','≈ 100 de foco','≈ 100 al día',VERDE,e)): caja(a_,E,x,140,310,270,co,3,entrada='abajo',dur=.3);img('T4_ARMOR_CLOTH_SET1',a_,E,x+100,150,110,4,entrada='golpe',dur=.3,sombra=12);txt(t_,a_,E,x+5,268,300,21);txt(n1,a_,E,x+5,300,300,24,'#ffe9a8');tit(n2,a3,E,x+5,346,300,34);son('pop',a3,.5)
S,E=se('p4_sin');a=q('p4_sin','También');tit('¿SIN PREMIUM?',S,E,X0,110,766,56);tit('TAMBIÉN PUEDES GANAR',a,E,X0,190,766,42,False,'#6fe08a');b=q('p4_sin','último');cajat('La clave está en el paso 5: dónde vendes',q('p4_sin','sobre'),E,283,280,560,60,24,CRAFT,4);son('impacto',a,.3);img('T8_BAG',a+.3,E,508,355,110,4,entrada='abajo',dur=.3,flota=5,sombra=12)
# ================= PASO 5 =================
S,E=paso('p5',5,'',[]);tit('PASO 5',S,E,X0,80,766,30);tit('DÓNDE VENDER',S,E,X0,116,766,60);a=q('p5','Este');foto('inicio_12',a,E,215,210,340);foto('bm_06',a+.3,E,571,210,340);txt('Mercados de ciudad',a,E,215,415,340,22);txt('Mercado Negro',a+.3,E,571,415,340,22)
S,E=se('p5_ciudad');a=q('p5_ciudad','Reparte');n_=q('p5_ciudad','Y');o=q('p5_ciudad','Pon');tit('MERCADOS DE CIUDAD',S,E,X0,74,766,38)
for k,ct in enumerate(('Lymhurst','Fort Sterling','Martlock','Thetford','Bridgewatch')): x=190+k*152;caja(a+.1*k,n_,x,180,142,150,CRAFT,3,entrada='abajo',dur=.3);img('T4_ARMOR_CLOTH_SET1',a+.1*k,n_,x+26,188,90,4);txt(ct,a+.1*k,n_,x+3,290,136,17)
cajat('Un poco en cada una',a+.5,n_,363,360,400,52,24,CRAFT,5)
caja(n_,E,215,140,330,250,ROJO,3,entrada='izquierda',dur=.3);tit('VENTA DIRECTA',n_,E,220,160,320,28);txt('Aceptas la oferta\nde otro jugador',n_,E,220,215,320,22);tit('PRECIO BAJO',q('p5_ciudad','baja'),E,220,310,320,30,False,'#ff6a5c')
caja(o,E,581,140,330,250,VERDE,3,entrada='derecha',dur=.3);tit('ORDEN DE VENTA',o,E,586,160,320,28);txt('Un poquito por debajo\nde la más barata',q('p5_ciudad','poquito'),E,586,215,320,22);tit('MEJOR PRECIO',q('p5_ciudad','espera'),E,586,310,320,30,False,'#6fe08a');son('pop',n_,.4);son('pop',o,.4)
S,E=se('p5_negro');a=q('p5_negro','Compra');tit('MERCADO NEGRO',S,E,X0,74,766,42);foto('bm_06',S+.3,a,303,134,520);foto('bm_07',a,E,303,134,520);cajat('Caerleon',q('p5_negro','Caerleon'),a,443,430,240,40,20,CRAFT,5);cajat('Tu equipo acaba en cofres y monstruos',a+.4,q('p5_negro','suele'),293,430,540,42,20,CRAFT,5);cajat('Paga mucho más, incluso por tier 4',q('p5_negro','suele'),E,293,430,540,42,21,VERDE,5);son('whoosh',a-.1,.22)
S,E=se('p5_riesgo');a=q('p5_riesgo','matar');tit('CUIDADO: ZONA ROJA',S,E,X0,74,766,40,False,'#ff6a5c');foto('bm_02',S+.2,E,195,136,470);img('zona_roja',q('p5_riesgo','roja'),E,730,130,120,4,entrada='golpe',dur=.35,vibra=14,sombra=18);son('impacto',q('p5_riesgo','roja'),.35);cajat('Pueden matarte\ny quitarte todo',a,E,685,262,240,70,19,ROJO,4);img('T8_MOUNT_OX',q('p5_riesgo','viaje')-.5,E,750,340,90,4);cajat('Lleva solo lo que puedas perder',q('p5_riesgo','solo'),E,313,416,500,48,22,CRAFT,5)
# ================= CUENTA =================
S,E=se('cuenta');img('destello.png',S,S+.5,0,0,960,2,salida='fundido',dur=.45);son('impacto',S,.35);tit('LA CUENTA COMPLETA',S,E,40,80,880,52);img('T4_ARMOR_CLOTH_SET1',q('cuenta','Túnica'),E,385,150,190,4,entrada='golpe',dur=.35,sombra=20,flota=4);cajat('Túnica de erudito T4',q('cuenta','Túnica'),E,300,345,360,46,22,CRAFT,4)
cajat('Sin Premium',q('cuenta','Premium')-.2,E,190,402,180,42,18,ROJO,4);cajat('Sin foco',q('cuenta','foco')-.2,E,390,402,180,42,18,ROJO,4);cajat('Europa, 14–21 dic',q('cuenta','precios'),E,590,402,180,42,18,ORO,4)
def fila(t_,num,a,a2,b,x,y,w,co=CLARO,tam=22): txt(t_,a,b,x+14,y,int(w*.6),tam-2,CLARO,5,entrada='izquierda',dur=.25);tit(num,a2,b,x+int(w*.6),y-4,int(w*.4)-14,tam+4,co==CLARO,co,entrada='golpe',dur=.25);son('pop',a2,.4)
C1,C2=V['cuenta_coste'][0],V['cuenta_foco'][1]
S,E=se('cuenta_coste');f=q
caja(S,V['cuenta_foco'][0],50,84,400,360,CRAFT,3,entrada='izquierda',dur=.35);F=V['cuenta_foco'][0]
tit('LO QUE CUESTA',S,F,55,100,390,28);fila('16 telas','4.080',S+.2,q('cuenta_coste','4.080'),F,50,155,400);fila('Vuelve el 24,8 %','−1.012',q('cuenta_coste','devolución'),q('cuenta_coste','3.068'),F,50,203,400,'#6fe08a');fila('Material real','3.068',q('cuenta_coste','3.068'),q('cuenta_coste','3.068')+.2,F,50,251,400);fila('Estación (tasa 500)','144',q('cuenta_coste','estación'),q('cuenta_coste','144'),F,50,299,400)
a=q('cuenta_coste','Total');cajat('TOTAL   3.212',q('cuenta_coste','3.212')-.3,F,80,362,340,62,32,CRAFT,4,fill=True,titulo=True,entrada='golpe',dur=.3,vibra=8);son('impacto',q('cuenta_coste','3.212'),.35)
img('T4_ARMOR_CLOTH_SET1',S+.2,E,560,110,220,4,entrada='derecha',dur=.4,sombra=20,flota=5);cajat('Fort Sterling: bono de pecho de tela',q('cuenta_coste','Fort'),E,480,350,420,48,20,VERDE,4)
for i,ti,co,num,imp,net,res,rr,tx in (('cuenta_mal','FORT STERLING',ROJO,'2.434','−256','2.178','1.034','−1.034','Impuestos (10,5 %)'),('cuenta_bien','MERCADO NEGRO',VERDE,'5.279','−422','4.857','1.645','+1.645','Impuesto (8 %)')):
    S,E=se(i);caja(S,E,480,84,430,360,co,3,entrada='derecha',dur=.35);tit(ti,S,E,485,100,420,28);fila('Se vende a',num,q(i,num)-.4,q(i,num),E,480,155,430);w='impuestos' if i=='cuenta_mal' else 'impuesto';fila(tx,imp,q(i,w),q(i,w)+.2,E,480,203,430,'#ff6a5c');fila('Te quedan',net,q(i,net)-.3,q(i,net),E,480,251,430);fila('Te costó','−3.212',q(i,net)+.5,q(i,net)+.7,E,480,299,430,'#ff6a5c')
    a=q(i,res)-.2;cajat(rr+'  por túnica',a,E,510,362,370,62,30,co,4,fill=True,titulo=True,entrada='golpe',dur=.3,vibra=12);son('impacto',a,.4)
S,E=se('cuenta_bien');a=q('cuenta_bien','treinta');cajat('30 túnicas ≈ 50.000 de plata',a,E,480,450,430,30,17,VERDE,6,entrada='abajo',dur=.3);son('pop',a,.5)
S,E=se('cuenta_foco');tit('CON PREMIUM Y FOCO',S,E,40,84,880,46);img('premium_corona_600',S,E,430,140,100,4,entrada='golpe',dur=.35,late=.04)
for w,t_,num,x,co in (('2.269','Coste por túnica','2.269',170,ORO),('2.800','Ganancia por túnica','≈ +2.800',500,VERDE)): a=q('cuenta_foco',w);caja(a-.4,E,x,260,290,160,co,3,entrada='abajo',dur=.3);txt(t_,a-.4,E,x+5,280,280,21);tit(num,a,E,x+5,322,280,48);son('impacto',a,.3)
txt('Mercado Negro a 5.279, impuesto del 4 %',q('cuenta_foco','2.800'),E,40,432,880,15,'#d9cfb4')
S,E=se('cuenta_aviso');a=q('cuenta_aviso','No');tit('NO COPIES MIS NÚMEROS',S,E,40,120,880,46,False);L[-1]['ini']=round(a,2);txt('Los precios cambian cada día y en cada servidor',S,E,40,84,880,22);b=q('cuenta_aviso','copia');tit('COPIA LA CUENTA',b,E,40,190,880,66);son('impacto',b,.35);cajat('Material − devolución + estación + impuesto  <  precio de venta',b+.3,E,130,300,700,60,18,CRAFT,4)
# ================= DIARIOS =================
S,E=se('diarios');tit('EL EXTRA: LOS DIARIOS',S,E,40,74,880,42);a=q('diarios','vacío');b=q('diarios','llena');c=q('diarios','En',0)
for a_,x,n,t_,w in ((a,170,'T5_JOURNAL_MAGE_EMPTY','Vacío','4.600'),(b,570,'T5_JOURNAL_MAGE_FULL','Lleno','6.000')): caja(a_,E,x,130,220,250,CRAFT,3,entrada='abajo',dur=.3);img(n,a_,E,x+40,142,140,4,entrada='golpe',dur=.3,sombra=14,flota=4);txt(t_,a_,E,x+5,288,210,22);k=q('diarios',w);tit('≈ '+w,k,E,x+5,322,210,34);son('pop',k,.5)
tit('→',b-.5,E,390,190,180,80);txt('se llena solo\nal fabricar',b-.2,E,390,270,180,18)
m=q('diarios','herrero');cajat('Túnicas: diario del herrero mágico',m-.4,q('diarios','Lleno'),250,398,460,46,21,ORO,5);l_=q('diarios','Lleno');cajat('Véndelo o dáselo a tu trabajador',l_,q('diarios','tier',1),250,398,460,46,21,VERDE,5);txt('Diario T5 del herrero mágico, precio medio en Fort Sterling antes de impuestos',q('diarios','tier',1),E,40,412,880,16,'#d9cfb4')
# ================= ERRORES / PLAN / CIERRE =================
S,E=se('errores');tit('4 ERRORES QUE TE CUESTAN PLATA',S,E,40,74,880,36);son('impacto',S,.3)
for k,(w,t_) in enumerate((('Uno','Fabricar sin mirar cuánto se vende'),('Dos','Fabricar en una ciudad sin bono'),('Tres','Creer que lo que farmeaste es gratis'),('cuatro','Vender directo por no esperar'))): a=q('errores',w,1 if w=='cuatro' and sum(lim(p[0])=='cuatro' for p in V['errores'][3])>1 else 0);y=136+k*78;caja(a,E,170,y,620,68,ROJO,3,entrada='izquierda',dur=.3);tit(str(k+1),a,E,190,y+12,60,38,False,'#ff6a5c');txt(t_,a,E,250,y+20,520,24);son('pop',a,.5)
S,E=se('plan');tit('SI EMPIEZAS HOY',S,E,40,74,880,42);son('impacto',S,.3)
for k,(w,t1,t2) in enumerate((('Elige','ELIGE','una pieza T4'),('haz','CUENTA','antes de fabricar'),('fabrica','FABRICA 10','solo diez'),('véndelas','VENDE','y compara'))): a=q('plan',w,1 if w=='haz' else 0);x=62+k*212;caja(a,E,x,140,200,150,CRAFT,3,entrada='abajo',dur=.3);tit(str(k+1),a,E,x+5,150,190,38);tit(t1,a,E,x+5,200,190,23);txt(t2,a,E,x+5,240,190,18);son('pop',a,.45)
a=q('plan','sale');b=q('plan','sale',1);cajat('¿Sale la cuenta?  Repite con 30',a,E,170,316,620,56,24,VERDE,4);cajat('¿No sale?  Cambia de pieza',b,E,170,386,620,56,24,ORO,4)
S,E=se('cierre');tit('¿CUÁL HAGO DESPUÉS?',q('cierre','Qué') if any(lim(p[0])=='qué' for p in V['cierre'][3]) else S,E,40,84,880,48);cajat('✓  C · Crafteo',S,E,350,150,260,46,22,CRAFT,4,fill=True)
for k,(w,n) in enumerate((('Reventa','T8_BAG'),('Agricultura','T8_FARM_HORSE_GROWN'),('Farmeo','T8_2H_TOOL_PICK'),('Transporte','T8_MOUNT_OX'))): a=q('cierre',w);x=70+k*208;caja(a,E,x,212,196,190,CRAFT,3,entrada='abajo',dur=.3);img(n,a,E,x+43,220,110,4,entrada='golpe',dur=.3,sombra=12);txt(w,a,E,x+5,346,186,24);son('pop',a,.5)
a=q('cierre','comentarios');img('comentar',a-.6,E,452,410,56,6,entrada='golpe',dur=.3,late=.05)
S,E=se('cierre_sub');tit('SUSCRÍBETE',S,E,40,84,640,64);son('impacto',S,.35)
for w,n,t_,x in (('Suscríbete','suscribirse','Suscríbete',190),('dale','me_gusta','Dale like',390)): a=q('cierre_sub',w);caja(a,E,x,176,170,180,CRAFT,3,entrada='golpe',dur=.3);img(n,a,E,x+40,188,90,4,entrada='golpe',dur=.35,late=.05,sombra=14);txt(t_,a,E,x+5,306,160,22);son('pop',a,.5)
cajat('Guías completas en YouTube',q('cierre_sub','guía'),E,140,380,480,56,25,CRAFT,4);img('keider_avatar_recortado',S+.2,E,660,110,300,2,entrada='derecha',dur=.4,sombra=18)
# ---- musica (75 s en bucle, muy baja) ----
t=0
while t<TOTAL: 
    add(tipo='audio',src=media('musica_epica_75s.wav'),ini=t,fin=min(t+73.9,TOTAL),vol=.07,capa=13);t+=73.9
# sin caracteres vacíos de fx
for l in L:
    if l.get('fx') and not l['fx'].get('entrada',1): l['fx'].pop('entrada');l['fx'].pop('dur',None)
L.sort(key=lambda x:x['ini'])
json.dump(L,open(OUT+'/extras.json','w'),ensure_ascii=False,indent=0)
json.dump({'lines':[],'words':[],'total':round(TOTAL,1),'ancho':960,'alto':540},open(OUT+'/cfg.json','w'));open(OUT+'/ajustes.json','w').write('{}')
json.dump({i:[round(v[0],2),round(v[1],2)] for i,v in V.items()},open('tiempos.json','w'),indent=0)
print(len(L),'capas',round(TOTAL/60,2),'min',len(os.listdir(M)),'archivos')

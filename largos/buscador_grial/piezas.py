def qn(i,frase,n=0,d=.08):
    P=[lim(p[0]) for p in V[i][3]];f=[y for y in (lim(x) for x in frase.split()) if y]
    h=[k for k in range(len(P)-len(f)+1) if P[k:k+len(f)]==f]
    if len(h)<=n: raise SystemExit(f'no está "{frase}" {n} en {i}: {P}')
    return V[i][2]+V[i][3][h[n]][1]-d
def png(n,arr): Image.fromarray(arr).save(f'{M}/{n}.png');hechos.add(n+'.png')
band=np.zeros((90,960,4),'uint8');band[...,3]=(np.minimum(1,np.arange(90)/55)*190).astype('uint8')[:,None];png('banda',band);img('banda.png',1,TOTAL,0,450,960,1,entrada='',dur=.1)
Image.new('RGBA',(960,5),(214,172,86,255)).save(M+'/progreso.png');hechos.add('progreso.png');img('progreso.png',0,TOTAL,0,535,960,8,desliza=960)
yy,xx=np.mgrid[0:540,0:960];g=np.clip(1-(((xx-480)/520)**2+((yy-270)/300)**2),0,1)*190
f=np.empty((540,960,4),'uint8');f[...,:3]=(255,214,120);f[...,3]=g;png('destello',f)
if os.path.exists('miniatura.png'): img('miniatura.png',0,1,0,0,960,12,entrada='',dur=.1)
# ---- piezas de dibujo ----
def cab(i,t,tam=40,fl=False):
    S,E=se(i)
    if fl: img('destello.png',S,S+.5,0,0,960,2,salida='fundido',dur=.45);son('impacto',S,.35)
    tit(t,S,E,30,22,900,tam);return S,E
def ico(n,a,E,x,y,w,capa=5,**fx): return img(n,a,E,x,y,w,capa,**(fx or dict(entrada='golpe',dur=.35,sombra=14)))
def linea(i,a,E,t,x,y,w,h=46,tam=20,c=ORO,fill=False,snd=True):
    cajat(t,a,E,x,y,w,h,tam,c,4,fill=fill,entrada='derecha',dur=.3)
    if snd: son('pop',a,.4)
def hab(i,a,E,y,h,tecla,sp,nombre,nivel,datos,c=CRAFT,x=36,w=888):
    """tarjeta de habilidad: icono + tecla + nombre + nivel + datos [(instante,texto)]"""
    caja(a,E,x,y,w,h,c,3,entrada='izquierda',dur=.35);s=min(h-24,150);ico('SPELL_'+sp,a,E,x+14,y+(h-s)//2,s);son('pop',a,.5)
    cajat(tecla,a,E,x+14+s-34,y+(h+s)//2-40,42,38,22,c,6,fill=True,titulo=True,entrada='golpe',dur=.3)
    X=x+s+30;tn=30 if h>120 else 24;k=txt(nombre,a,E,X,y+14,w-s-190,tn,AMA,5,True,entrada='derecha',dur=.3)
    cajat(nivel,a,E,x+w-150,y+12,134,34,17,VERDE if nivel=='INICIO' else AZUL,5,fill=True)
    n=len(datos)
    if n:
        W=(w-s-50-(n-1)*8)//n
        for k,(b,t) in enumerate(datos): cajat(t,b,E,X+k*(W+8),y+h-14-(h-68),W,h-68,23 if h>150 else 21,ORO,5,entrada='derecha',dur=.3);b>a+.1 and son('pop',b,.35)
def pieza(i,item,nom,pct,act,pas,lineas,ids=None,cur=0,tam=38):
    """act/pas: (instante,icono,nombre,texto)"""
    S,E=cab(i,nom.upper(),tam);caja(S,E,36,84,230,296,CRAFT,3,entrada='izquierda',dur=.35);ico(item,S,E,56,90,190,sombra=18,entrada='golpe',dur=.35,flota=4)
    if pct: tit(pct[1],pct[0],E,40,282,222,50,False,AMA);txt(pct[2],pct[0],E,42,342,218,17);son('impacto',pct[0],.35)
    else: tit({1:'CABEZA',2:'PECHO',3:'PIES'}[cur],S,E,40,304,222,32,False,AMA)
    a,sp,n,t=act;hh=166 if lineas else 180;caja(a,E,284,84,640,150,CRAFT,3,entrada='derecha',dur=.35);ico('SPELL_'+sp,a,E,298,98,122);son('pop',a,.5)
    txt('ACTIVA · '+n,a,E,430,98,486,24 if len(n)<22 else 21,AMA,5,True)
    for k,(b,x) in enumerate(t): cajat(x,b,E,434,136+k*44,474,40,19,ORO,4,entrada='derecha',dur=.3);son('pop',b,.35)
    a,sp,n,t=pas;caja(a,E,284,244,640,70,VERDE,3,entrada='derecha',dur=.35);ico('SPELL_'+sp,a,E,298,250,58);txt('PASIVA · '+n+': '+t,a,E,366,266,548,22 if len(n+t)<36 else 18,CLARO,5,True);son('pop',a,.4)
    for b,x,c,fl in lineas: linea(i,b,E,x,284,324,640,56,22,c,fl)
    if ids: tira(ids,S,E,cur)
def tira(ids,S,E,cur=-1,y=392,s=54):
    n=len(ids);x0=(960-n*(s+12))//2
    for k,id_ in enumerate(ids):
        x=x0+k*(s+12);caja(S,E,x-3,y-2,s+6,s+6,CRAFT if k==cur else ORO,3,fill=k==cur,entrada='fundido',dur=.2);img(id_,S,E,x,y+1,s,5,entrada='golpe' if k==cur else 'fundido',dur=.3,**({} if k==cur or cur<0 else {'brillo':55}))
exec(open('equipo.py').read())
def equipo(ids,a,E,y=96,s=118,paso=.12):
    n=len(ids);w=(904-(n-1)*8)//n
    for k,id_ in enumerate(ids):
        x=28+k*(w+8);t=a+k*paso;caja(t,E,x,y,w,s+56,CRAFT if k else ROJO,3,entrada='abajo',dur=.35);ico(id_,t,E,x+(w-s)//2,y+6,s);txt(NOM[id_],t,E,x+3,y+s+10,w-6,14 if 'guardat' in NOM[id_] else 16);son('pop',t,.3)
def habs(l,a,E,y,rot=True):
    """fila Q W E pasiva: (tecla,icono,nombre)"""
    n=len(l);w=(904-(n-1)*8)//n
    for k,(t_,sp,nm) in enumerate(l):
        x=28+k*(w+8);t=a+k*.12;caja(t,E,x,y,w,84,ORO,3,entrada='abajo',dur=.35);ico('SPELL_'+sp,t,E,x+8,y+9,66);txt(t_,t,E,x+76,y+12,w-82,20,AMA,5,True);txt(nm,t,E,x+76,y+38,w-84,14.5)
def sp_g(n,a,E,x,y,w,t=None,c=AMA,tam=20): ico('SPELL_'+n,a,E,x,y,w);t and txt(t,a,E,x-30,y+w+4,w+60,tam,c,5,True);son('pop',a,.45)
def num(n,a,E,x,y,s=70,c=ROJO): cajat(str(n),a,E,x,y,s,s,round(s*.56),c,7,fill=True,titulo=True,entrada='golpe',dur=.3);son('impacto',a,.3)
def sus(i):
    S,E=se(i);tit('SUSCRÍBETE',S,E,40,84,640,64);son('impacto',S,.35)
    for w_,n,t_,x in (('suscríbete','suscribirse','Suscríbete',190),('dale','me_gusta','Dale like',390)):
        try: a=q(i,w_)
        except SystemExit: a=S+.8
        caja(a,E,x,176,170,180,CRAFT,3,entrada='golpe',dur=.3);img(n,a,E,x+40,188,90,4,entrada='golpe',dur=.35,late=.05,sombra=14);txt(t_,a,E,x+5,306,160,22);son('pop',a,.5)
    img('keider_avatar_recortado',S+.2,E,660,110,300,2,entrada='derecha',dur=.4,sombra=18);return S,E
def riv(i,a,E,x,y,n,id_,frac,ok,w=210,h=250):
    c=VERDE if ok else ROJO;caja(a,E,x,y,w,h,c,3,entrada='golpe',dur=.3);s=min(w-40,h-90);ico(id_,a,E,x+(w-s)//2,y+6,s);txt(n,a,E,x+4,y+h-82,w-8,18 if w<250 else 20);tit(frac,a,E,x+4,y+h-52,w-8,30 if w<250 else 40,False,'#8ff0a4' if ok else '#ff9a8f');son('pop',a,.45)
def err(i,n,fr,t_,sp,y,h=84,m=0):
    a=qn(i,fr,m);num(n,a,E,50,y+(h-64)//2,64);cajat(t_,a,E,130,y,650,h,27,ROJO,4,entrada='derecha',dur=.3);ico(sp,a,E,800,y,h)
def paso_c(i,k,t,tam=40): return cab(i,f'COMBO · {t}',tam,k==1)

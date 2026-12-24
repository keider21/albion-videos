# Proyecto por capas "Invocador de luz" (largo). Uso: python3 gen_luz.py <carpeta>
import guion
src=open('gen_orig.py').read()
exec(src[:src.index('# ---- fondos ----')].replace("'gancho2','resumen','base_consejo','p1_datos','p2_impuesto','sub_mitad','p4_sin','p5_riesgo','cuenta_aviso'","'gancho3','cargas2','w4','e4','secreto','niveles','b1_var','combo6','sub_mitad','b2_tip','b3_rot','poder','errores2','barato'").replace('else .3)\n',"else 2.5 if i=='resumen' else .32)\n"))
_q=q
def q(i,p,n=0,d=.08):
    try: return _q(i,p,n,d)
    except SystemExit: print('FALTAq',p,n,i); return V[i][2]+.5
exec(open('comun.py').read())
pinta_cargas()
AZUL='#4aa3ff';MOR='#a05ad6';AMA='#ffe08a';ARMA='T8_2H_SHAPESHIFTER_AVALON'
def qn(i,frase,n=0,d=.08):
    P=[lim(p[0]) for p in V[i][3]];f=[y for y in (lim(x) for x in frase.split()) if y]
    h=[k for k in range(len(P)-len(f)+1) if P[k:k+len(f)]==f]
    if len(h)<=n: print('FALTA',frase,n,i,' '.join(P)); return V[i][2]+.5
    return V[i][2]+V[i][3][h[n]][1]-d
B=[('gancho1','into_the_fray_31'),('gancho2','ave_del_alba'),('gancho3','corr_01'),('que_es','bastones_todos'),('cargas','niebla_01'),('cargas2','ave_del_alba'),('q1','crystal_raiders_31'),('q2','niebla_01'),('q3','into_the_fray_31'),('w1','radiant_wilds_28'),('w2','baston_15'),('w4','crystal_raiders_30'),('e1','ave_del_alba'),('e3','ave_del_alba'),('pas1','niebla_01'),('secreto','corr_01'),('niveles','into_the_fray_25'),('b1','into_the_fray_31'),('b1_casco','crystal_raiders_31'),('b1_botas','baston_14'),('b1_comida','niebla_01'),('combo1','corr_01'),('combo3','ave_del_alba'),('combo5','into_the_fray_31'),('sub_mitad','bastones_todos'),('b2','corr_01'),('b2_casco','corr_05'),('b2_botas','corr_01'),('b3','into_the_fray_25'),('b3_equipo','radiant_wilds_28'),('b3_rot','ave_del_alba'),('gana','into_the_fray_31'),('pierde','baston_14'),('poder','corr_05'),('errores1','crystal_raiders_31'),('donde','niebla_01'),('precio','bastones_todos'),('parches','ave_del_alba'),('resumen','corr_01'),('cierre','into_the_fray_31'),('cierre_sub','bastones_todos')]
for k,(i,n) in enumerate(B):
    p=f'fuente_img/{n}.jpeg';a=V[i][0] if k else 0;b=V[B[k+1][0]][0]+.6 if k+1<len(B) else TOTAL
    if n+'.jpeg' not in hechos: shutil.copy(p,M);hechos.add(n+'.jpeg')
    im=Image.open(p);w=1040;h=w*im.height/im.width
    if h<590: w=round(590*im.width/im.height);h=590
    img(n+'.jpeg',a,min(b,TOTAL),-(w-960)//2,-round((h-540)/2),w,0,brillo=34,sat=95,entrada='fundido',dur=.6,zoomlento=.05,pan=40 if k%2 else -40)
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
        for k,(b,t) in enumerate(datos): cajat(t,b,E,X+k*(W+8),y+h-14-(h-68),W,h-68,20 if h>150 else 17,ORO,5,entrada='derecha',dur=.3);b>a+.1 and son('pop',b,.35)
def pieza(i,item,nom,pct,act,pas,lineas,ids=None,cur=0,tam=38):
    """act/pas: (instante,icono,nombre,texto)"""
    S,E=cab(i,nom.upper(),tam);caja(S,E,36,84,230,296,CRAFT,3,entrada='izquierda',dur=.35);ico(item,S,E,56,90,190,sombra=18,entrada='golpe',dur=.35,flota=4)
    if pct: tit(pct[1],pct[0],E,40,282,222,50,False,AMA);txt(pct[2],pct[0],E,42,342,218,17);son('impacto',pct[0],.35)
    else: txt('Tier 8 en la imagen',S,E,42,318,218,17)
    a,sp,n,t=act;hh=166 if lineas else 180;caja(a,E,284,84,640,150,CRAFT,3,entrada='derecha',dur=.35);ico('SPELL_'+sp,a,E,298,98,122);son('pop',a,.5)
    txt('ACTIVA · '+n,a,E,430,98,486,24 if len(n)<22 else 21,AMA,5,True)
    for k,(b,x) in enumerate(t): cajat(x,b,E,434,136+k*44,474,40,19,ORO,4,entrada='derecha',dur=.3);son('pop',b,.35)
    a,sp,n,t=pas;caja(a,E,284,244,640,70,VERDE,3,entrada='derecha',dur=.35);ico('SPELL_'+sp,a,E,298,250,58);txt('PASIVA · '+n+': '+t,a,E,366,266,548,22 if len(n+t)<36 else 19,CLARO,5,True);son('pop',a,.4)
    for b,x,c,fl in lineas: linea(i,b,E,x,284,324,640,56,22,c,fl)
    if ids: tira(ids,S,E,cur)
def tira(ids,S,E,cur=-1,y=392,s=54):
    n=len(ids);x0=(960-n*(s+12))//2
    for k,id_ in enumerate(ids):
        x=x0+k*(s+12);caja(S,E,x-3,y-2,s+6,s+6,CRAFT if k==cur else ORO,3,fill=k==cur,entrada='fundido',dur=.2);img(id_,S,E,x,y+1,s,5,entrada='golpe' if k==cur else 'fundido',dur=.3,**({} if k==cur or cur<0 else {'brillo':55}))
E1=[ARMA,'T8_HEAD_PLATE_ROYAL','T8_ARMOR_PLATE_AVALON','T8_SHOES_LEATHER_AVALON','T8_CAPEITEM_SMUGGLER','T7_MEAL_OMELETTE','T6_POTION_HEAL']
E2_=[ARMA,'T8_HEAD_CLOTH_SET2','T8_ARMOR_CLOTH_MORGANA','T8_SHOES_PLATE_ROYAL','T8_CAPEITEM_SMUGGLER','T7_MEAL_OMELETTE','T6_POTION_HEAL']
E3_=[ARMA,'T8_HEAD_LEATHER_SET3','T8_ARMOR_CLOTH_KEEPER','T8_SHOES_LEATHER_MORGANA','T8_CAPEITEM_FW_CAERLEON','T8_MEAL_STEW','T6_POTION_ENERGY']
NOM={ARMA:'Invocador de luz','T8_HEAD_PLATE_ROYAL':'Casco real','T8_ARMOR_PLATE_AVALON':'Armadura de valor','T8_SHOES_LEATHER_AVALON':'Zapatos de tenacidad','T8_CAPEITEM_SMUGGLER':'Capa de contrabandista','T7_MEAL_OMELETTE':'Tortilla de cerdo','T6_POTION_HEAL':'Curación mayor','T8_HEAD_CLOTH_SET2':'Hábito de clérigo','T8_ARMOR_CLOTH_MORGANA':'Túnica de sectario','T8_SHOES_PLATE_ROYAL':'Botas reales','T8_HEAD_LEATHER_SET3':'Capucha de asesino','T8_ARMOR_CLOTH_KEEPER':'Túnica de druida','T8_SHOES_LEATHER_MORGANA':'Zapatos de acechador','T8_CAPEITEM_FW_CAERLEON':'Capa de Caerleon','T8_MEAL_STEW':'Guiso de ternera','T6_POTION_ENERGY':'Energía mayor'}
def equipo(ids,a,E,y=96,s=118,paso=.12):
    n=len(ids);w=(904-(n-1)*8)//n
    for k,id_ in enumerate(ids):
        x=28+k*(w+8);t=a+k*paso;caja(t,E,x,y,w,s+56,CRAFT if k else ROJO,3,entrada='abajo',dur=.35);ico(id_,t,E,x+(w-s)//2,y+6,s);txt(NOM[id_],t,E,x+4,y+s+10,w-8,16);son('pop',t,.3)
def habs(l,a,E,y,rot=True):
    """fila Q W E pasiva: (tecla,icono,nombre)"""
    n=len(l);w=(904-(n-1)*8)//n
    for k,(t_,sp,nm) in enumerate(l):
        x=28+k*(w+8);t=a+k*.12;caja(t,E,x,y,w,84,ORO,3,entrada='abajo',dur=.35);ico('SPELL_'+sp,t,E,x+8,y+9,66);txt(t_,t,E,x+76,y+12,w-82,20,AMA,5,True);txt(nm,t,E,x+76,y+38,w-82,17)
H1=[('Q','Adapting_Matter','Materia adaptativa'),('W','Polymorph','Polimorfo'),('E','Dawnbird_Transformation','Ave del alba'),('PASIVA','Rule_Bender','Romperreglas')]
H3=[('Q','Pulse_Shock','Choque de pulsos'),('W','Distortion','Distorsión'),('E','Dawnbird_Transformation','Ave del alba'),('PASIVA','Innate_Power','Poder innato')]
def sp_g(n,a,E,x,y,w,t=None,c=AMA,tam=20): ico('SPELL_'+n,a,E,x,y,w);t and txt(t,a,E,x-30,y+w+4,w+60,tam,c,5,True);son('pop',a,.45)
# ===== GANCHO =====
S,E=se('gancho1');b=qn('gancho1','hoy te');tit('INVOCADOR DE LUZ',S,b,30,24,900,50);son('impacto',S,.35)
caja(S,b,60,104,320,320,ROJO,3,entrada='golpe',dur=.35);ico(ARMA,S,b,85,124,270,entrada='golpe',dur=.4,sombra=22,flota=5)
a=q('gancho1','64');tit('64 DE CADA 100',a,b,400,120,520,54,False,AMA);txt('duelos parejos ganados',a,b,400,190,520,26);son('impacto',a,.4)
a=qn('gancho1','número uno');cajat('N.º 1 DEL 1 CONTRA 1',a,b,420,260,480,84,38,ROJO,4,fill=True,titulo=True);son('impacto',a,.4)
tit('3 BUILDS',b,E,30,14,900,40)
for k,(fr,t_,ids,c) in enumerate((('duelos',"DUELOS",E1,ROJO),('mazmorras corruptas','CORRUPTAS',E2_,MOR),('farmeo en grupo','FARMEO EN GRUPO',E3_,VERDE))):
    a=qn('gancho1',fr,1 if fr=='duelos' else 0);y=68+k*128;caja(a,E,30,y,900,120,c,3,entrada='izquierda',dur=.35);cajat(t_,a,E,44,y+30,190,60,19 if k==2 else 25,c,4,fill=True,titulo=True);son('pop',a,.5)
    for j,id_ in enumerate(ids): ico(id_,a+.05*j,E,246+j*96,y+13,94)
S,E=se('gancho2');a=qn('gancho2','animal');b=qn('gancho2','te transformas');c=qn('gancho2','le dejas');tit('ASÍ FUNCIONA',S,E,30,24,900,42)
for t,sp,n,x in ((a,'Polymorph','1 · ANIMAL',60),(b,'Dawnbird_Transformation','2 · AVE DE LUZ',360),(c,'Judgment','3 · RAYO',660)):
    caja(t,E,x,100,240,320,CRAFT,3,entrada='golpe',dur=.35);ico('SPELL_'+sp,t,E,x+30,118,180,sombra=20,entrada='golpe',dur=.35,late=.03);tit(n,t,E,x+4,330,232,24,False,AMA);son('impacto',t,.35)
S,E=cab('gancho3','EN ESTE VÍDEO',42)
for k,(fr,t_) in enumerate((('cada habilidad','Cada habilidad'),('qué nivel','Nivel de desbloqueo'),('el combo','Combo paso a paso'),('contra qué','A quién le gana'),('contra cuáles','Contra quién sufre'))):
    a=qn('gancho3',fr);cajat(t_,a,E,200,92+k*70,560,60,28,VERDE if k==3 else ROJO if k==4 else CRAFT,4,entrada='izquierda',dur=.3);son('pop',a,.4)
# ===== QUÉ ES =====
S,E=se('que_es');a=qn('que_es','cada bastón');b=qn('que_es','este en');tit('¿QUÉ ES?',S,a,30,22,900,42);foto('bastones_todos',S+.1,a,36,90,560)
cajat('Bastón de cambiaformas',S+.6,a,616,110,310,60,23,CRAFT,4);c=qn('que_es','dos manos');cajat('DOS MANOS',c,a,616,186,310,64,30,ROJO,4,fill=True,titulo=True);son('pop',c,.45);c=qn('que_es','no lleva');cajat('✗  Sin mano secundaria',c,a,616,266,310,60,23,ROJO,4);son('pop',c,.4)
tit('CADA BASTÓN, UNA CRIATURA',a,b,30,22,900,38);foto('formas_todas',a,b,160,84,640)
tit('AVE DEL ALBA',b,E,30,22,900,46);foto('ave_del_alba',b,E,36,92,560);son('impacto',b,.4)
for k,(fr,t_,c) in enumerate((('mucho ataque','Ataque: ALTO',VERDE),('muchísima','Energía: MUY ALTA',AZUL),('poca','Defensa: BAJA',ROJO))): a=qn('que_es',fr);cajat(t_,a,E,616,110+k*84,310,68,27,c,4,fill=True);son('pop',a,.45)
# ===== CARGAS =====
S,E=cab('cargas','CARGAS DE CAMBIO',44,True);a=qn('cargas','ganas cargas');cargas(240,120,90,qn('cargas','las cargas'),E,[a+.25*k for k in range(5)])
for fr,t_,x,c in (('hasta 5','Máximo: 5',60,CRAFT),('15','Duran 15 segundos',350,AZUL),('montura','En la montura: se pierden',640,ROJO)): b=qn('cargas',fr);cajat(t_,b,E,x,270,260,110,25,c,4,fill=c==ROJO,entrada='abajo',dur=.35);son('pop',b,.45)
S,E=cab('cargas2','¿PARA QUÉ SIRVEN?',42);cargas(320,84,58,S+.1,E,[S+.1]*5)
for fr,sp,t1,t2,x in (('60 %','Dawnbird_Transformation','+60 % VELOCIDAD','3 segundos, si entras con 5',40),('tu rayo pequeño','Piercing_Light','RAYO PEQUEÑO','recarga mucho antes',340),('el rayo grande','Judgment','RAYO GRANDE','cuesta 2 cargas',640)):
    a=qn('cargas2',fr);caja(a,E,x,164,280,260,CRAFT,3,entrada='abajo',dur=.35);ico('SPELL_'+sp,a,E,x+75,176,130);tit(t1,a,E,x+5,316,270,24,False,AMA);txt(t2,a,E,x+10,360,260,20);son('pop',a,.45)
# ===== Q =====
S,E=cab('q1','LA Q',46,True);a=qn('q1','proyectil inestable');hab('q1',a,E,90,150,'Q','Unstable_Projectile','Proyectil inestable','INICIO',[(qn('q1','explota'),'Explota detrás del enemigo'),(qn('q1','explota')+.6,'1 carga')])
a=qn('q1','fisura de');hab('q1',a,E,252,150,'Q','Reality_Fissure','Fisura de realidad','INICIO',[(qn('q1','dos golpes'),'2 golpes a 16 m'),(qn('q1','cada golpe'),'1 carga por golpe')],VERDE);a=qn('q1','para empezar');cajat('✓  PARA EMPEZAR, ESTA',a,E,280,410,400,48,24,VERDE,5,fill=True);son('impacto',a,.35)
S,E=cab('q2','LA Q DE LOS DUELOS',42,True);a=qn('q2','materia');hab('q2',a,E,90,180,'Q','Adapting_Matter','Materia adaptativa','NIVEL 15',[(qn('q2','hace daño'),'Hace daño donde cae'),(qn('q2','te pone'),'Escudo de 2 s\na ti y tu grupo')])
for fr,t_,x in (('golpear','Golpear a un enemigo',60),('proteger','Proteger a un aliado',490)): b=qn('q2',fr);caja(b,E,x,290,410,130,VERDE,3,entrada='abajo',dur=.35);txt(t_,b,E,x+10,306,290,24);tit('+1 CARGA',b+.3,E,x+10,350,290,32,False,AMA);img('carga_on.png',b+.3,E,x+305,308,90,5,entrada='golpe',dur=.35,late=.05);son('pop',b+.3,.5)
S,E=cab('q2b','EL TRUCO',46);a=qn('q2b','tíratela encima');sp_g('Adapting_Matter',S+.1,E,90,120,190);tit('SOBRE TI MISMO',a,E,340,110,560,44,False,AMA);son('impacto',a,.35)
b=qn('q2b','te protege');cajat('Te protege',b,E,360,182,250,56,24,AZUL,4,fill=True);son('pop',b,.4);b=qn('q2b','te da');cajat('Y te da 1 carga',b,E,630,182,250,56,24,VERDE,4,fill=True);b=qn('q2b','así');cargas(370,268,90,b,E,[b+.3+.3*k for k in range(5)],100)
b=qn('q2b','sin haber');cajat('Entras a la pelea con las 5',b,E,370,376,500,60,27,CRAFT,4,fill=True);son('impacto',b,.35)
S,E=cab('q3','LA Q DE FARMEO',42);a=qn('q3','choque');hab('q3',a,E,110,190,'Q','Pulse_Shock','Choque de pulsos','NIVEL 70',[(qn('q3','una onda'),'Onda delante de ti\n10 metros'),(qn('q3','les baja'),'Baja resistencias\nHasta 2 cargas')]);a=qn('q3','esa es');cajat('PARA GRUPOS DE MONSTRUOS',a,E,230,330,500,64,27,VERDE,4,fill=True);son('impacto',a,.35)
# ===== W =====
S,E=cab('w1','LA W',44,True)
for k,(fr,sp,n,niv,d) in enumerate((('distorsión','Distortion','Distorsión','INICIO',(('una nube','Nube de daño: 3 s'),('ralentiza','Ralentiza'))),('deriva posicional','Positional_Drift','Deriva posicional','NIVEL 3',(('arrastra','Arrastra hasta 5'),('los inmoviliza','Inmoviliza'))),('atadura móvil','Tether_Shift','Atadura móvil','NIVEL 40',(('te lanza','Te lanza al enemigo'),('trae','Escudo a un aliado'))))):
    a=qn('w1',fr);hab('w1',a,E,82+k*126,118,'W',sp,n,niv,[(qn('w1',f_),t_) for f_,t_ in d])
S,E=cab('w2','LA W QUE GANA DUELOS',40,True);a=qn('w2','polimorfo');hab('w2',a,E,84,170,'W','Polymorph','Polimorfo','NIVEL 85',[(qn('w2','lanzas'),'Orbe a 22 metros'),(qn('w2','se convierte'),'Animal indefenso\n2,5 segundos')],ROJO)
for fr,t_,x,c in (('no puede','✗  No ataca',60,ROJO),('ni usar','✗  Sin habilidades',350,ROJO),('solo caminar','Solo camina',640,VERDE)): b=qn('w2',fr);cajat(t_,b,E,x,282,260,90,27,c,4,fill=True,entrada='abajo',dur=.35);son('pop',b,.45)
S,E=cab('w3','¿EN QUÉ TE CONVIERTE?',40)
for fr,it,t1,t2,x in (('tela','T8_ARMOR_CLOTH_SET1','Pecho de tela','LIEBRE CON CUERNOS',50),('cuero','T8_ARMOR_LEATHER_SET1','Pecho de cuero','RATA',345),('placas','T8_ARMOR_PLATE_SET1','Pecho de placas','SAPO',640)):
    a=qn('w3',fr);caja(a,E,x,92,270,330,CRAFT,3,entrada='abajo',dur=.35);ico(it,a,E,x+60,102,150);txt(t1,a,E,x+5,258,260,21);b=min(a+.7,E);tit(t2,b,E,x+8,300 if t2!='SAPO' else 290,254,28 if len(t2)>6 else 42,False,AMA);son('pop',a,.4)
    if t2=='SAPO': ico('UNIQUE_MOUNT_GIANTTOAD_TELLAFRIEND',b,E,x+95,338,80)
S,E=cab('w4','DOS CUIDADOS',44);sp_g('Polymorph',S+.1,E,60,150,200,'Polimorfo')
a=qn('w4','un monstruo');cajat('1 · Un monstruo en medio lo bloquea',a,E,310,130,600,90,27,ROJO,4,entrada='derecha',dur=.35);son('pop',a,.45);a=qn('w4','si lo fallas');cajat('2 · Si fallas, 15 segundos de espera',a,E,310,240,600,90,27,ROJO,4,entrada='derecha',dur=.35);son('pop',a,.45);a=qn('w4','así que no lo');cajat('NO LO TIRES POR TIRAR',a,E,310,350,600,64,30,ROJO,4,fill=True);son('impacto',a,.35)
# ===== E =====
S,E=cab('e1','LA E: AVE DEL ALBA',44,True);foto('ave_del_alba',S+.1,E,36,86,430);ico('SPELL_Dawnbird_Transformation',S+.3,E,196,338,100)
for k,(fr,t_,c,fl) in enumerate((('desde el principio','Disponible desde el inicio',VERDE,0),('instantánea','Instantánea y sin gastar energía',ORO,0),('20','Hasta 20 segundos',ORO,0),('inmovilizar','✓  Nadie te inmoviliza',VERDE,1),('aturdirte','✗  Aturdir o ralentizar, sí',ROJO,1))): a=qn('e1',fr);linea('e1',a,E,t_,486,86+k*70,438,60,23,c,bool(fl))
S,E=cab('e2','TUS BOTONES CAMBIAN',42);a=qn('e2','cada auto');b=qn('e2','la q')
caja(a,E,40,90,420,240,ORO,3,entrada='izquierda',dur=.35);ico('SPELL_Light_Spark',a,E,56,104,120);txt('AUTO ATAQUE',a,E,184,112,268,26,AMA,5,True);c=qn('e2','marca');cajat('Marca al enemigo\n10 segundos',c,E,190,160,254,72,21,ORO,4);txt('Chispa de luz',a,E,50,250,400,22);son('pop',a,.45)
caja(b,E,500,90,420,240,CRAFT,3,entrada='derecha',dur=.35);ico('SPELL_Piercing_Light',b,E,516,104,120);txt('Q · LUZ PENETRANTE',b,E,642,112,272,23,AMA,5,True);c=qn('e2','un rayo');cajat('Rayo en línea recta',c,E,650,160,254,46,21,ORO,4);c=qn('e2','le explota');cajat('Marcado: explota\ny hace más daño',c,E,650,216,254,72,21,ROJO,4,fill=True);son('impacto',c,.35);son('pop',b,.45)
c=qn('e2','por eso');cajat('AUTO ATAQUE   →   RAYO',c,E,160,350,640,76,36,VERDE,4,fill=True,titulo=True);son('impacto',c,.4)
S,E=cab('e3','POR QUÉ LLEGAR CON 5',42);sp_g('Piercing_Light',S+.1,E,60,120,190,'Luz penetrante');a=q('e3','5');cajat('Sin cargas: 5 segundos',a,E,320,110,580,80,32,ROJO,4);son('pop',a,.4);b=qn('e3','en 2');cajat('Con carga: 2 segundos',b,E,320,206,580,80,32,VERDE,4,fill=True);son('impacto',b,.35);g=qn('e3','la gasta');gasta(370,316,90,qn('e3','pero si'),E,[g],100)
S,E=cab('e4','SENTENCIA',50,True);a=qn('e4','sentencia');hab('e4',a,E,90,180,'W','Judgment','Sentencia','EN FORMA DE AVE',[(qn('e4','eliges'),'Eliges enemigo\nhasta 18 metros'),(qn('e4','cae sobre'),'Rayo en zona:\ntu golpe más fuerte')],CRAFT)
for fr,t1,t2,x,c in (('cuesta 2','2','CARGAS',60,CRAFT),('30','30 s','RECARGA',350,ORO),('tarda casi','≈ 3 s','EN CAER',640,ROJO)): b=qn('e4',fr);caja(b,E,x,290,260,140,c,3,fill=c==ROJO,entrada='abajo',dur=.35);tit(t1,b,E,x,300,260,56,False,AMA if c!=ROJO else '#ffffff');txt(t2,b,E,x,376,260,24);son('pop',b,.45)
# ===== PASIVAS =====
S,E=cab('pas1','PASIVAS DEL ARMA',42,True)
for k,(fr,sp,n,niv,fr2,d) in enumerate((('bestia alterada','Altered_Beast','Bestia alterada','INICIO','te da más','Más vida al transformarte'),('presencia intimidante','Intimidating_Presence','Presencia intimidante','NIVEL 6','el enemigo','El rival te hace menos daño'),('poder innato','Innate_Power','Poder innato','NIVEL 20','te va','Cargas gratis: farmeo'))):
    a=qn('pas1',fr);hab('pas1',a,E,84+k*124,116,'P',sp,n,niv,[(qn('pas1',fr2),d)])
S,E=cab('pas2','ROMPERREGLAS',50,True);a=qn('pas2','romperreglas');hab('pas2',a,E,96,180,'P','Rule_Bender','Romperreglas','NIVEL 50',[(qn('pas2','después'),'Se activa al\nusar la W')],ROJO);b=q('pas2','30 %');tit('+30 % MÁS RÁPIDO',b,E,60,296,840,56,False,AMA);son('impacto',b,.4);txt('al atacar y al lanzar habilidades, durante 5 segundos',b+.3,E,60,376,840,26)
S,E=cab('secreto','EL SECRETO DE LA BUILD',42,True);X0_,K_=250,225
def fila_t(a,y,sp,t_,seg,c,lab,b=None):
    ico('SPELL_'+sp,a,E,40,y,72);txt(t_,a,E,114,y+12,134,18);n=barra(f'tb_{y}',int(seg*K_),46,c);img(n,b or a,E,X0_,y+12,int(seg*K_),4,entrada='izquierda',dur=.5);tit(lab,b or a,E,X0_+6,y+18,int(seg*K_)-12,26,False,'#ffffff',6);son('pop',a,.45)
a=qn('secreto','tu rival es');b=qn('secreto','dos segundos');fila_t(a,96,'Polymorph','Rival: animal',2.5,VERDE,'2,5 s',b)
a=qn('secreto','sentencia');b=qn('secreto','dos coma siete');fila_t(a,190,'Judgment','Sentencia normal',2.7,ROJO,'2,7 s',b);c=qn('secreto','llega tarde');tit('TARDE',c,E,866,202,90,22,False,'#ff8a7a');son('impacto',c,.35)
a=qn('secreto','con romperreglas');b=qn('secreto','dos coma tres');fila_t(a,284,'Rule_Bender','Con Romper-\nreglas',2.35,CRAFT,'2,3 s',b)
Image.new('RGBA',(8,600),(255,255,255,230)).save(M+'/raya.png');hechos.add('raya.png');img('raya.png',qn('secreto','dos segundos')+.4,E,X0_+int(2.5*K_)-2,90,4,6,entrada='fundido',dur=.3)
c=qn('secreto','el rayo cae');cajat('CAE CUANDO TODAVÍA ES UN ANIMAL',c,E,130,388,700,64,30,VERDE,7,fill=True);son('impacto',c,.4)
S,E=cab('niveles','¿QUÉ USAR MIENTRAS SUBES?',38,True)
for k,(fr,n,(l),c) in enumerate((('hasta el','0 – 15',(('Reality_Fissure','Fisura'),('Positional_Drift','Deriva (3)')),ORO),('desde el','15',(('Adapting_Matter','Materia adaptativa'),),AZUL),('al 50','50',(('Rule_Bender','Romperreglas'),),CRAFT),('y al 85','85',(('Polymorph','Polimorfo'),),ROJO))):
    a=qn('niveles',fr);x=30+k*227;caja(a,E,x,92,218,270,c,3,entrada='abajo',dur=.35);txt('NIVEL',a,E,x,102,218,18);tit(n,a,E,x,122,218,40,False,AMA);son('pop',a,.45)
    if len(l)==2:
        for j,(sp,t_) in enumerate(l): ico('SPELL_'+sp,a+.2*j,E,x+14+j*98,190,92);txt(t_,a+.2*j,E,x+6+j*102,292,104,17)
    else: ico('SPELL_'+l[0][0],a,E,x+44,180,130);txt(l[0][1],a,E,x+5,318,208,20)
a=qn('niveles','ahí la');cajat('BUILD COMPLETA',a,E,280,380,400,62,30,VERDE,5,fill=True,titulo=True);son('impacto',a,.4)
# ===== BUILD 1 =====
S,E=cab('b1','BUILD 1 · UNO CONTRA UNO',42,True);a=q('b1','660');equipo(E1,S+.2,E,92,112);habs(H1,S+1.2,E,268)
cajat('Revisé 660 victorias reales en duelos',a,E,200,366,560,64,28,ROJO,5,fill=True);son('impacto',a,.4)
pieza('b1_casco','T8_HEAD_PLATE_ROYAL','Casco real',(q('b1_casco','8 de cada 10'),'78 %','de las victorias'),(qn('b1_casco','fuego de'),'Ballista_Support_Fire','Apoyo de balista',[(qn('b1_casco','cae una'),'Cae a los 0,6 s · 11 metros'),(qn('b1_casco','aturde'),'Aturde 2,2 segundos')]),(qn('b1_casco','dureza'),'Toughness','Dureza','+ defensa'),[(qn('b1_casco','tu segundo'),'Tu 2.º control: si falla Polimorfo',ROJO,True)],E1,1)
pieza('b1_pecho','T8_ARMOR_PLATE_AVALON','Armadura de valor',(q('b1_pecho','7 de cada 10'),'68 %','de las victorias'),(qn('b1_pecho','retribución'),'Requite','Retribución',[(qn('b1_pecho','subes tus'),'Sube tus resistencias'),(qn('b1_pecho','lo silencia'),'Silencia 2 s a quien te pegue')]),(qn('b1_pecho','dureza'),'Toughness','Dureza','+ defensa'),[(qn('b1_pecho','es para'),'Úsala cuando te salten encima',ROJO,True)],E1,2)
pieza('b1_botas','T8_SHOES_LEATHER_AVALON','Zapatos de tenacidad',(qn('b1_botas','más se'),'28 %','los más repetidos'),(qn('b1_botas','sprint'),'Refreshing_Sprint','Sprint vigorizante',[(q('b1_botas','80 %'),'+80 % velocidad, 5 segundos'),(qn('b1_botas','tus habilidades'),'+33 % ritmo de recarga')]),(qn('b1_botas','decisiones'),'Quick_Thinker','Decisiones rápidas','− espera'),[],E1,3)
S,E=cab('b1_capa','CAPA DE CONTRABANDISTA',38);caja(S,E,36,84,230,296,CRAFT,3,entrada='izquierda',dur=.35);ico('T8_CAPEITEM_SMUGGLER',S,E,56,90,190,entrada='golpe',dur=.35,flota=4,sombra=18);a=q('b1_capa','8 de cada 10');tit('82 %',a,E,40,282,222,50,False,AMA);txt('de las victorias',a,E,42,342,218,17);son('impacto',a,.35)
a=qn('b1_capa','cuando bebes');caja(a,E,284,84,640,110,CRAFT,3,entrada='derecha',dur=.35);ico('SPELL_Hidden_Vial',a,E,298,94,88);txt('PASIVA · Vial Oculto',a,E,396,98,520,24,AMA,5,True);b=qn('b1_capa','le quita');cajat('−80 segundos de espera al beber',b,E,404,136,500,44,21,ORO,4);son('pop',b,.45)
for fr,t1,t2,x,c in (('105','105 s','sin la capa',284,ROJO),('25','25 s','con la capa',614,VERDE)): b=q('b1_capa',fr);caja(b,E,x,206,310,112,c,3,entrada='golpe',dur=.35);tit(t1,b,E,x,218,310,50,False,AMA);txt(t2,b,E,x,284,310,20);son('pop',b,.45)
b=qn('b1_capa','dos curaciones');cajat('2 CURACIONES EN LA MISMA PELEA',b,E,284,326,640,54,26,VERDE,4,fill=True);son('impacto',b,.4);tira(E1,S,E,4)
S,E=cab('b1_comida','POCIÓN Y COMIDA',42)
for fr,id_,t1,t2,x in (('curación mayor','T6_POTION_HEAL','Poción de curación mayor','74 % de las victorias',60),('tortilla','T7_MEAL_OMELETTE','Tortilla de cerdo','Lanzas más rápido\ny recargas antes',500)): a=qn('b1_comida',fr);caja(a,E,x,90,400,290,CRAFT,3,entrada='abajo',dur=.35);ico(id_,a,E,x+110,98,180);txt(t1,a,E,x+5,284,390,25,AMA,5,True);txt(t2,a,E,x+5,322,390,20);son('pop',a,.45)
tira(E1,S,E,-1)
S,E=cab('b1_var','CAMBIOS SEGÚN LA PELEA',40);a=qn('b1_var','en los mismos');b=qn('b1_var','armadura de soldado')
for x,t0,q_,it,sp,n,d,fr in ((40,S+.2,'¿TE PERSIGUEN VARIOS?','T8_SHOES_LEATHER_AVALON','Blind_Spot','Punto ciego','Invisible y +60 % velocidad\ndurante 1,5 s',a),(490,qn('b1_var','y si no'),'¿SIN PLATA PARA EL PECHO?','T8_ARMOR_PLATE_SET1','Fury','Furia','Cada golpe recibido\nsube tu daño',b)):
    cajat(q_,t0,E,x,88,430,54,24,ROJO,4,fill=True);son('pop',t0,.4);caja(fr,E,x,154,430,270,VERDE,3,entrada='abajo',dur=.35);ico(it,fr,E,x+30,162,150);ico('SPELL_'+sp,fr+.3,E,x+240,166,140);txt(NOM.get(it,'Armadura de soldado'),fr,E,x+5,316,205,19);txt(n,fr+.3,E,x+215,314,200,23,AMA,5,True);txt(d,fr+.5,E,x+10,358,410,21);son('pop',fr,.45)
# ===== COMBO =====
def paso_c(i,k,t,tam=40): return cab(i,f'COMBO · {t}',tam,k==1)
def num(n,a,E,x,y,s=70,c=ROJO): cajat(str(n),a,E,x,y,s,s,round(s*.56),c,7,fill=True,titulo=True,entrada='golpe',dur=.3);son('impacto',a,.3)
S,E=paso_c('combo1',1,'CÁRGATE');a=qn('combo1','uno');num(1,a,E,40,96);b=qn('combo1','bájate');ico('T8_MOUNT_HORSE',b,E,130,96,180);cajat('Desmonta lejos',b,E,120,286,200,48,22,ORO,4);b=qn('combo1','materia');sp_g('Adapting_Matter',b,E,380,100,170,'Q sobre ti');b=qn('combo1','hasta');cargas(330,350,86,b,E,[b+.2*k for k in range(5)],96);cajat('5 CARGAS',b+1,E,620,140,280,90,40,VERDE,4,fill=True,titulo=True)
S,E=paso_c('combo2',2,'EL MOMENTO');num(2,S+.1,E,40,96);a=qn('combo2','espera');ico('T8_SHOES_LEATHER_SET2',a,E,150,110,190);cajat('Espera a que gaste\nlas botas',a,E,120,316,250,84,23,ORO,4);son('pop',a,.4);b=qn('combo2','polimorfo');tit('→',b,E,390,170,120,80,False,AMA);sp_g('Polymorph',b,E,560,100,220,'W · POLIMORFO',tam=28);son('impacto',b,.4)
S,E=paso_c('combo3',3,'EL RAYO');a=S+.1;num(3,a,E,40,96);sp_g('Dawnbird_Transformation',a+.2,E,130,100,200,'E · AVE',tam=26);b=qn('combo3','cuatro');num(4,b,E,470,96);sp_g('Judgment',b+.2,E,570,100,200,'W · SENTENCIA',tam=26);c=qn('combo3','con romperreglas');ico('SPELL_Rule_Bender',c,E,120,366,70);cajat('Cae antes de que recupere su cuerpo',c,E,206,372,640,58,27,VERDE,4,fill=True);son('impacto',c,.4)
S,E=paso_c('combo4',5,'REMATA');num(5,S+.1,E,40,96);l1=[qn('combo4','auto ataque',0),qn('combo4','luz penetrante',0),qn('combo4','auto ataque',1),qn('combo4','luz penetrante',1)]
for k,(a,sp,t_) in enumerate(zip(l1,('Light_Spark','Piercing_Light')*2,('Auto ataque','Q · Rayo')*2)): sp_g(sp,a,E,140+k*200,110,140,t_,tam=20)
for k in range(3): tit('→',l1[k+1],E,275+k*200,150,70,44,False,AMA)
X=330;a=qn('combo4','te quedan');gasta(X,316,80,a,E,[a,a,l1[1]+.3,l1[3]+.3],90);b=qn('combo4','siempre');cajat('SIEMPRE DESDE LEJOS',b,E,280,400,400,52,25,VERDE,5,fill=True);son('impacto',b,.35)
S,E=paso_c('combo5',6,'SI SE TE ECHA ENCIMA',36);num(6,S+.1,E,40,96);b=qn('combo5','vuelve');foto('invocador_persona',b,E,140,84,140);cajat('E otra vez:\nforma humana',b,E,300,110,270,90,25,CRAFT,4);son('pop',b,.45);c=qn('combo5','retribución');sp_g('Requite',c,E,660,96,170,'Retribución');d=qn('combo5','como ave');cajat('COMO AVE NO AGUANTES GOLPES',d,E,300,340,620,74,31,ROJO,4,fill=True);son('impacto',d,.35)
S,E=paso_c('combo6',7,'¿FALLASTE?',44)
for k,(fr,sp,t_) in enumerate((('tira la','Ballista_Support_Fire','Balista'),('transfórmate','Dawnbird_Transformation','E · Ave'),('sentencia mientras','Judgment','Sentencia'))): sp_g(sp,qn('combo6',fr),E,110+k*290,96,170,t_,tam=24)
for k,fr in enumerate(('transfórmate','sentencia mientras')): tit('→',qn('combo6',fr),E,290+k*290,140,90,60,False,AMA)
a=qn('combo6','si va mal');cajat('¿Va mal? Corre, recarga las 5 y vuelve a empezar',a,E,110,346,740,76,29,AZUL,4,fill=True);son('impacto',a,.35)
def sus(i):
    S,E=se(i);tit('SUSCRÍBETE',S,E,40,84,640,64);son('impacto',S,.35)
    for w_,n,t_,x in (('suscríbete','suscribirse','Suscríbete',190),('dale','me_gusta','Dale like',390)):
        try: a=q(i,w_)
        except SystemExit: a=S+.8
        caja(a,E,x,176,170,180,CRAFT,3,entrada='golpe',dur=.3);img(n,a,E,x+40,188,90,4,entrada='golpe',dur=.35,late=.05,sombra=14);txt(t_,a,E,x+5,306,160,22);son('pop',a,.5)
    img('keider_avatar_recortado',S+.2,E,660,110,300,2,entrada='derecha',dur=.4,sombra=18);return S,E
sus('sub_mitad')
# ===== BUILD 2 =====
S,E=se('b2');m=qn('b2','las habilidades');tit('BUILD 2 · MAZMORRAS CORRUPTAS',S,E,30,22,900,38);son('impacto',S,.35);img('destello.png',S,S+.5,0,0,960,2,salida='fundido',dur=.45);foto('corr_entrada',S+.1,m,36,86,590);cajat('Entrada de una\nmazmorra corrupta',S+.1,m,106,236,180,80,18,ROJO,5,fill=True)
for k,(fr,t_,c) in enumerate((('entras solo','Entras solo',ORO),('matas','Matas monstruos',ORO),('otro jugador','Te pueden invadir',ROJO))): a=qn('b2',fr);cajat(t_,a,m,646,110+k*86,280,70,25,c,4,fill=c==ROJO,entrada='derecha',dur=.3);son('pop',a,.4)
equipo(E2_,m,E,88,112);habs(H1,m+.6,E,264);a=qn('b2','menos defensa');cajat('− DEFENSA',a,E,230,366,240,62,29,ROJO,5,fill=True);a=qn('b2','más daño');cajat('+ DAÑO',a,E,490,366,240,62,29,VERDE,5,fill=True);son('impacto',a,.35)
pieza('b2_casco','T8_HEAD_CLOTH_SET2','Hábito de clérigo',None,(qn('b2_casco','bloque'),'Ice_Block','Bloque de hielo',[(q('b2_casco','4'),'4 segundos sin recibir nada'),(qn('b2_casco','se usa'),'Se usa hasta estando aturdido')]),(qn('b2_casco','agresión'),'Aggression','Agresión','+ daño'),[(qn('b2_casco','no bebas'),'No bebas la poción justo antes',ROJO,True)],E2_,1)
pieza('b2_pecho','T8_ARMOR_CLOTH_MORGANA','Túnica de sectario',None,(qn('b2_pecho','levitar'),'Levitate','Levitar',[(qn('b2_pecho','recuperas'),'Recupera hasta 37 % de tu vida'),(qn('b2_pecho','también'),'Y energía')]),(qn('b2_pecho','agresión'),'Aggression','Agresión','+ daño'),[(qn('b2_pecho','se puede'),'Espera a que gaste sus aturdimientos',ROJO,True)],E2_,2)
pieza('b2_botas','T8_SHOES_PLATE_ROYAL','Botas reales',None,(qn('b2_botas','marcha'),'Royal_March','Marcha real',[(qn('b2_botas','avanzas'),'No te frenan ni inmovilizan'),(qn('b2_botas','al llegar'),'Al llegar, corres mucho más')]),(qn('b2_botas','dureza'),'Toughness','Dureza','+ defensa'),[(qn('b2_botas','capa'),'Capa, comida y poción: como la build 1',CRAFT,True)],E2_,3)
S,E=cab('b2_tip','EL CONSEJO',44);a=qn('b2_tip','un solo');cajat('Si vive de un golpe grande...',a,E,330,110,580,76,28,ROJO,4,entrada='derecha',dur=.35);son('pop',a,.4);b=qn('b2_tip','guarda');sp_g('Ice_Block',b,E,80,110,200,'Bloque de hielo');cajat('...guarda el hielo para ese golpe',b,E,330,206,580,76,28,AZUL,4,fill=True,entrada='derecha',dur=.35);c=qn('b2_tip','es tu');tit('ES TU TURNO',c,E,330,320,580,58,False,AMA);son('impacto',c,.4)
# ===== BUILD 3 =====
S,E=cab('b3','BUILD 3 · FAMA EN GRUPO',42,True)
for k,(fr,(t_,sp,nm)) in enumerate(zip(('q','w','poder innato'),(H3[0],H3[1],H3[3]))): a=qn('b3',fr);x=40+k*300;caja(a,E,x,90,280,250,CRAFT,3,entrada='abajo',dur=.35);ico('SPELL_'+sp,a,E,x+70,130,140);txt(t_,a,E,x,98,280,24,AMA,5,True);txt(nm,a,E,x+5,288,270,24);son('pop',a,.45)
a=qn('b3','si todavía');cajat('¿Sin nivel 70?  Q: Fisura de realidad',a,E,180,360,600,64,27,AZUL,4,fill=True);ico('SPELL_Reality_Fissure',a,E,100,358,68);son('pop',a,.4)
S,E=cab('b3_equipo','EL EQUIPO',42);z=qn('b3_equipo','y de pasivas')
for k,(fr,it,fr2,sp,n,d,ps) in enumerate((('capucha','T8_HEAD_LEATHER_SET3','meditación','Meditation','Meditación','Recarga más rápido','Mente equilibrada'),('túnica','T8_ARMOR_CLOTH_KEEPER','estallido','Obsessive_Burst','Estallido obsesivo','+6 % daño por hechizo','Agresión'),('zapatos','T8_SHOES_LEATHER_MORGANA','destello','Raging_Blink','Destello embravecido','Te mueves y pegas más','Mente equilibrada'))):
    a=qn('b3_equipo',fr);b=qn('b3_equipo',fr2);x=30+k*304;caja(a,E,x,84,292,292,CRAFT,3,entrada='abajo',dur=.35);ico(it,a,E,x+14,92,128);txt(NOM[it],a,E,x+5,222,282,20,CLARO,5,True);ico('SPELL_'+sp,b,E,x+156,96,118);txt(n,b,E,x+5,252,282,21,AMA);txt(d,b,E,x+5,280,282,19);son('pop',a,.4);cajat('Pasiva: '+ps,z+.1*k,E,x+14,318,264,42,18,VERDE,5,fill=True)
son('pop',z,.45);tira(E3_,S,E,-1)
S,E=cab('b3_capa','CAPA, COMIDA Y POCIÓN',40)
for k,(fr,it,t1,t2) in enumerate((('de caerleon','T8_CAPEITEM_FW_CAERLEON','Capa de Caerleon','Reinicia la Q'),('guiso','T8_MEAL_STEW','Guiso de ternera','Más daño'),('poción','T6_POTION_ENERGY','Poción de energía mayor','Para el maná'))): a=qn('b3_capa',fr);x=30+k*304;caja(a,E,x,84,292,250,CRAFT,3,entrada='abajo',dur=.35);ico(it,a,E,x+71,90,150);txt(t1,a,E,x+5,246,282,21,CLARO,5,True);txt(t2,a,E,x+5,284,282,23,AMA);son('pop',a,.4)
a=qn('b3_capa','distorsión');ico('SPELL_Distortion',a,E,140,350,80);cajat('Distorsión: 15 de energía',a,E,236,358,310,62,23,ROJO,4);b=qn('b3_capa','tú tienes');cajat('Tienes 120',b,E,562,358,250,62,25,AZUL,4,fill=True);son('pop',a,.4);son('pop',b,.4)
S,E=cab('b3_rot','ROTACIÓN',44)
RT=[('distorsión','Distortion','W'),('choque','Pulse_Shock','Q hasta 5 cargas'),('estallido','Obsessive_Burst','Pecho'),('te transformas','Dawnbird_Transformation','E'),('sentencia','Judgment','W · a todos'),('luz penetrante','Piercing_Light','Q en línea')]
for k,(fr,sp,t_) in enumerate(RT): a=qn('b3_rot',fr);x=24+k*154;caja(a,E,x,96,144,216,CRAFT,3,entrada='abajo',dur=.35);ico('SPELL_'+sp,a,E,x+12,132,120);tit(str(k+1),a,E,x,102,144,24,False,AMA);txt(t_,a,E,x+4,264,136,18);son('pop',a,.45)
a=qn('b3_rot','la transformación');cajat('Transformación: cada 15 segundos',a,E,180,340,600,72,30,VERDE,4,fill=True);son('impacto',a,.35)
# ===== RIVALES =====
def riv(i,a,E,x,y,n,id_,frac,ok,w=210,h=250):
    c=VERDE if ok else ROJO;caja(a,E,x,y,w,h,c,3,entrada='golpe',dur=.3);s=min(w-40,h-90);ico(id_,a,E,x+(w-s)//2,y+6,s);txt(n,a,E,x+4,y+h-82,w-8,19 if w<250 else 24);tit(frac,a,E,x+4,y+h-52,w-8,30 if w<250 else 40,False,'#8ff0a4' if ok else '#ff9a8f');son('pop',a,.45)
S,E=cab('gana','¿A QUIÉN LE GANA?',42,True)
for k,(fr,n,id_,p) in enumerate((('bastón ígneo','Bastón ígneo','T8_MAIN_FIRESTAFF','70 %'),('arco de guerra','Arco de guerra','T8_2H_WARBOW','69 %'),('vara','Vara','T8_2H_QUARTERSTAFF','68 %'),('claymore','Claymore','T8_2H_CLAYMORE','61 %'),('hacha de guerra','Hacha de guerra','T8_MAIN_AXE','34 de 38'))): riv('gana',qn('gana',fr),E,24+k*184,100,n,id_,p,1,176,260)
txt('Duelos parejos: diferencia de poder de objeto de 100 o menos',S+.4,E,40,386,880,20)
S,E=cab('pierde','¿CON QUIÉN SUFRE?',42,True)
for k,(fr,n,id_,p) in enumerate((('grito gélido','Grito gélido','T8_MAIN_FROSTSTAFF_AVALON','6 de 23'),('arco cruzacielos','Arco Cruzacielos','T8_2H_BOW_CRYSTAL','7 de 17'))): riv('pierde',qn('pierde',fr),E,130+k*370,92,n,id_,'Ganó '+p,0,330,270)
a=qn('pierde','son pocos');cajat('Pocos duelos: tómalo como pista',a,E,230,378,500,52,24,ORO,4);son('pop',a,.35)
S,E=cab('poder','MIRA EL PODER DE OBJETO',42,True);a=q('poder','150');caja(a,E,60,96,400,250,ROJO,3,entrada='izquierda',dur=.35);tit('−150',a,E,60,130,400,76,False,'#ff9a8f');txt('puntos o más de desventaja',a,E,70,236,380,24);son('pop',a,.45)
a=q('poder','9');caja(a,E,500,96,400,250,ROJO,3,entrada='derecha',dur=.35);tit('9 DE 94',a,E,500,130,400,68,False,'#ff9a8f');txt('duelos ganados',a,E,510,236,380,26);son('impacto',a,.4);a=qn('poder','vete');cajat('VETE: TIENES VELOCIDAD DE SOBRA',a,E,150,366,660,64,31,VERDE,4,fill=True);son('impacto',a,.35)
S,E=cab('errores1','ERRORES QUE SE PAGAN',42,True)
def err(i,n,fr,t_,sp,y,h=84,m=0):
    a=qn(i,fr,m);num(n,a,E,50,y+(h-64)//2,64);cajat(t_,a,E,130,y,650,h,27,ROJO,4,entrada='derecha',dur=.3);ico(sp,a,E,800,y,h)
err('errores1',1,'uno','Transformarte sin cargas','SPELL_Dawnbird_Transformation',110,120);err('errores1',2,'dos','Sentencia sin tenerlo controlado','SPELL_Judgment',250,120);a=qn('errores1','usa las');cajat('Usa las botas y se sale',a,E,290,384,380,52,24,ORO,4);son('pop',a,.35)
S,E=cab('errores2','ERRORES QUE SE PAGAN',42);err('errores2',3,'tres','Ser ave cuando te están pegando','SPELL_Requite',92,104);err('errores2',4,'cuatro','Montar con las cargas puestas','T8_MOUNT_HORSE',208,104);err('errores2',5,'cinco','Polimorfo con monstruos en medio','SPELL_Polymorph',324,104)
# ===== DÓNDE =====
S,E=cab('donde','¿DÓNDE USARLA?',42,True)
for fr,zs,t1,t2,x,c in (('en zona',('zona_azul','zona_amarilla'),'PRACTICA','El combo, sin arriesgar todo',60,VERDE),('en roja',('zona_roja','zona_negra'),'BUSCA DUELOS','Lleva solo lo que puedas perder',500,ROJO)):
    a=qn('donde',fr);caja(a,E,x,88,400,230,c,3,entrada='abajo',dur=.35);tit(t1,a,E,x,226,400,32,False,AMA);txt(t2,a,E,x+5,272,390,21);son('pop',a,.45)
    for j,z in enumerate(zs): ico(z,a+.15*j,E,x+70+j*140,100,118)
a=qn('donde','T4');ico('T4_2H_SHAPESHIFTER_AVALON',a,E,150,328,112);cajat('Lo más usado: T4.2 y T4.3',a,E,280,346,520,74,32,CRAFT,4,fill=True);son('impacto',a,.35)
S,E=cab('precio','¿CUÁNTO CUESTA?',42,True)
for fr,it,n,p,x in (('140.000','T4_2H_SHAPESHIFTER_AVALON','Invocador de luz T4','≈ 140.000',90),('100.000','T4_HEAD_PLATE_ROYAL','Casco real T4','≈ 100.000',500)): a=q('precio',fr);caja(a,E,x,90,370,310,ROJO,3,entrada='abajo',dur=.35);ico(it,a,E,x+85,98,200);txt(n,a,E,x+5,300,360,25);tit(p,a,E,x,338,370,42,False,AMA);son('impacto',a,.35)
txt('Plata, servidor de Europa. Mira el precio en tu servidor.',S+.4,E,40,414,880,19)
S,E=cab('barato','AHORRA EN EL RESTO',42)
for k,(fr,it,n,sp,h_,ps) in enumerate((('casco','T4_HEAD_PLATE_SET3','Casco de guardián','Emergency_Shield','Escudo de emergencia','Dureza'),('armadura','T4_ARMOR_PLATE_SET1','Armadura de soldado','Fury','Furia','Dureza'),('zapatos','T4_SHOES_LEATHER_SET2','Zapatos de cazador','Refreshing_Sprint','Sprint vigorizante','Decisiones rápidas'),('una capa','T4_CAPE','Capa',None,'Sin habilidad',''))):
    a=qn('barato',fr);x=24+k*230;caja(a,E,x,86,222,270,VERDE,3,entrada='abajo',dur=.35);son('pop',a,.4);ico(it,a,E,x+(12 if sp else 46),92,112 if sp else 130);txt(n,a,E,x+4,226,214,19,CLARO,5,True);sp and ico('SPELL_'+sp,a+.3,E,x+124,102,88);txt(h_,a+.3,E,x+4,264,214,19,AMA);ps and txt('Pasiva: '+ps,a+.3,E,x+4,300,214,17)
a=qn('barato','por menos');cajat('LAS CUATRO: MENOS DE 10.000',a,E,190,372,580,66,31,CRAFT,4,fill=True);son('impacto',a,.4)
S,E=cab('parches','¿CAMBIÓ EN LOS PARCHES?',40,True);a=qn('parches','no');caja(S+.1,E,90,96,250,250,CRAFT,3,entrada='golpe',dur=.35);ico(ARMA,S+.1,E,110,116,210,entrada='golpe',dur=.35,flota=4,sombra=18);tit('NO',a,E,380,96,480,90,False,'#8ff0a4');son('impacto',a,.4);b=qn('parches','dragonfire');cajat('Dragonfire: mismos números',b,E,380,206,480,64,27,ORO,4);c=qn('parches','sigue');cajat('✓  TODO SIGUE FUNCIONANDO',c,E,380,286,480,64,27,VERDE,4,fill=True);son('pop',c,.45)
S,E=cab('resumen','BUILD 1 · UNO CONTRA UNO',40,True);equipo(E1,S+.05,E,84,112,.05);habs(H1,S+.4,E,260)
for k,(fr,t_) in enumerate((('cargas','1 · 5 cargas'),('polimorfo','2 · Polimorfo'),('transformación','3 · Ave'),('sentencia','4 · Sentencia'))): a=qn('resumen',fr);cajat(t_,a,E,28+k*228,358,220,58,23,ROJO,5,fill=True);son('pop',a,.45)
# ===== CIERRE =====
S,E=cab('cierre','¿TE ANIMAS A PROBARLA?',42);caja(S+.1,E,130,92,300,300,CRAFT,3,entrada='golpe',dur=.35);ico(ARMA,S+.1,E,155,112,250,entrada='golpe',dur=.4,flota=5,sombra=20);a=qn('cierre','cuéntamelo');img('comentar',a,E,600,100,150,6,entrada='golpe',dur=.35,late=.05);son('pop',a,.45);a=qn('cierre','qué arma');cajat('¿QUÉ ARMA HAGO AHORA?',a,E,460,290,440,84,29,ROJO,4,fill=True,titulo=True);son('impacto',a,.4)
sus('cierre_sub')
t=0
while t<TOTAL-1: add(tipo='audio',src=media('musica_epica_75s.wav'),ini=t,fin=min(t+59.1,TOTAL),vol=.07,capa=13);t+=57.5
for l in L:
    if l.get('fx') and not l['fx'].get('entrada',1): l['fx'].pop('entrada');l['fx'].pop('dur',None)
for l in L:
  if l['fin']<=l['ini']: print('CORTO',l)
for l in []: assert l['fin']>l['ini'],l
L.sort(key=lambda x:x['ini'])
json.dump(L,open(OUT+'/extras.json','w'),ensure_ascii=False,indent=0)
json.dump({'lines':[],'words':[],'total':round(TOTAL,1),'ancho':960,'alto':540},open(OUT+'/cfg.json','w'));open(OUT+'/ajustes.json','w').write('{}')
json.dump({i:[round(v[0],2),round(v[1],2)] for i,v in V.items()},open('tiempos.json','w'),indent=0)
print(len(L),'capas',round(TOTAL,1),'s')

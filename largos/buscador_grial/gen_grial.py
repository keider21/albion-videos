# Proyecto por capas "Buscador de grial" (largo). Uso: python3 gen_grial.py <carpeta>
import guion
src=open('gen_orig.py').read()
exec(src[:src.index('# ---- fondos ----')].replace("'gancho2','resumen','base_consejo','p1_datos','p2_impuesto','sub_mitad','p4_sin','p5_riesgo','cuenta_aviso'","'gancho3','que_es','e4','w3','pas','secreto2','niveles','b1_var','mana','combo5','sub_mitad','b2_rot','b3_rot','poder','errores2','barato'").replace('else .3)\n',"else 2.5 if i=='resumen' else .32)\n"))
AZUL='#4aa3ff';MOR='#a05ad6';AMA='#ffe08a'
def fpath(n): return next(p for p in (f'fuente_img/{n}{e}' for e in ('.jpeg','.jpg','.png')) if os.path.exists(p))
B=[('gancho1','into_the_fray_31'),('gancho2','realm_divided_27'),('gancho3','wild_blood_24'),('que_es','into_the_fray_25'),('e1','niebla_01'),('e2','wild_blood_32'),('e4','crystal_raiders_31'),('q1','radiant_wilds_28'),('q2','temporadas_zvz_5'),('w1','into_the_fray_31'),('w2','corr_05'),('w3','wild_blood_30'),('pas','niebla_01'),('secreto','corr_01'),('niveles','into_the_fray_25'),('b1','into_the_fray_31'),('b1_casco','crystal_raiders_31'),('b1_botas','radiant_wilds_28'),('b1_comida','niebla_01'),('b1_var','wild_blood_24'),('mana','temporadas_zvz_5'),('combo1','corr_01'),('combo3','corr_05'),('combo5','into_the_fray_31'),('sub_mitad','bastones_todos'),('b2','pvp_grupo'),('b2_casco','wild_blood_32'),('b2_resto','realm_divided_27'),('b3','radiant_wilds_28'),('b3_resto','wild_blood_24'),('gana','into_the_fray_31'),('pierde','crystal_raiders_30'),('poder','corr_05'),('errores1','crystal_raiders_31'),('donde','niebla_01'),('precio','into_the_fray_25'),('parches','temporadas_zvz_3'),('resumen','corr_01'),('cierre','into_the_fray_31'),('cierre_sub','bastones_todos')]
for k,(i,n) in enumerate(B):
    p=fpath(n);nb=os.path.basename(p);a=V[i][0] if k else 0;b=V[B[k+1][0]][0]+.6 if k+1<len(B) else TOTAL
    if nb not in hechos: shutil.copy(p,M);hechos.add(nb)
    im=Image.open(p);w=1040;h=w*im.height/im.width
    if h<590: w=round(590*im.width/im.height);h=590
    img(nb,a,min(b,TOTAL),-(w-960)//2,-round((h-540)/2),w,0,brillo=34,sat=95,entrada='fundido',dur=.6,zoomlento=.05,pan=40 if k%2 else -40)
exec(open('piezas.py').read())
# muro de energía visto desde arriba
def hazmuro(n,w,h):
    S=2;im=np.zeros((h*S,w*S,4),'float32');y=np.abs(np.linspace(-1,1,h*S))[:,None];x=np.linspace(0,1,w*S)[None]
    g=np.clip(1-y,0,1)**2.2;co=np.clip((.24-y)/.1,0,1);bo=np.minimum(1,np.minimum(x,1-x)*18)
    im[...,0]=255;im[...,1]=190+65*co;im[...,2]=60+175*co;im[...,3]=np.clip(g*170+co*230,0,255)*bo
    Image.fromarray(im.astype('uint8')).save(f'{M}/{n}.png');hechos.add(n+'.png')
hazmuro('muro',520,70)
def muro(a,E,x,y,w,lab=None):
    img('muro.png',a,E,x,y,w,4,entrada='izquierda',dur=.3);son('impacto',a,.4);lab and txt(lab,a,E,x,y+w*70/520+2,w,20,AMA)
def mono(a,E,x,y,c,t,s=84):
    """ficha redondeada con el nombre del personaje"""
    cajat(t,a,E,x,y,s+26,s-26,19,c,6,fill=True,entrada='golpe',dur=.3)
def lista(i,items,y0=92,paso=70,x=486,w=438,h=60,tam=23):
    for k,(fr,t_,c,fl) in enumerate(items): linea(i,qn(i,fr),se(i)[1],t_,x,y0+k*paso,w,h,tam,c,bool(fl))
# ===== GANCHO =====
S,E=se('gancho1');b=qn('gancho1','hoy te');tit('LA VARA DE AVALON',S,b,30,24,900,54);son('impacto',S,.35)
caja(S,b,60,104,320,320,ROJO,3,entrada='golpe',dur=.35);ico(ARMA,S,b,85,124,270,entrada='golpe',dur=.4,sombra=22,flota=5)
a=qn('gancho1','buscador');tit('BUSCADOR DE GRIAL',a,b,400,120,520,40,False,CLARO);a=q('gancho1','6 de cada 10');tit('CASI 6 DE 10',a,b,400,196,520,62,False,AMA);txt('duelos parejos ganados',a,b,400,280,520,28);son('impacto',a,.4)
tit('3 BUILDS',b,E,30,14,900,40)
for k,(fr,t_,ids,c) in enumerate((('una para duelos',"DUELOS",E1,ROJO),('cazar','CAZA EN GRUPO',E2_,MOR),('farmear','FARMEO',E3_,VERDE))):
    a=qn('gancho1',fr);y=68+k*128;caja(a,E,30,y,900,120,c,3,entrada='izquierda',dur=.35);cajat(t_,a,E,44,y+30,190,60,25 if len(t_)<8 else 18,c,4,fill=True,titulo=True);son('pop',a,.5)
    for j,id_ in enumerate(ids): ico(id_,a+.05*j,E,246+j*96,y+13,94)
S,E=se('gancho2');tit('ASÍ FUNCIONA',S,E,30,24,900,42)
for fr,sp,n,x in (('aturdes','Stun_Run','1 · ATURDES',60),('levantas','Soul_Shaker','2 · MURO',360),('le levantas','Soul_Shaker','3 · OTRO MURO',660)):
    t=qn('gancho2',fr);caja(t,E,x,100,240,320,CRAFT,3,entrada='golpe',dur=.35);ico('SPELL_'+sp,t,E,x+30,118,180,sombra=20,entrada='golpe',dur=.35,late=.03);tit(n,t,E,x+4,330,232,23 if len(n)<12 else 20,False,AMA);son('impacto',t,.35)
S,E=cab('gancho3','EN ESTE VÍDEO',42)
for k,(fr,t_) in enumerate((('cada habilidad','Cada habilidad'),('qué nivel','Nivel de desbloqueo'),('cuánto maná','Cuánto maná gasta'),('el combo','Combo paso a paso'),('contra qué','A quién le gana, y con quién pierde'))): a=qn('gancho3',fr);cajat(t_,a,E,200,92+k*70,560,60,27,VERDE if k==4 else CRAFT,4,entrada='izquierda',dur=.3);son('pop',a,.4)
# ===== QUÉ ES =====
S,E=cab('que_es','¿QUÉ ES?',42);caja(S+.1,E,36,90,300,330,CRAFT,3,entrada='golpe',dur=.35);ico(ARMA,S+.1,E,56,96,260,flota=4,sombra=20,entrada='golpe',dur=.35);txt('Buscador de grial',S+.1,E,40,364,292,23,AMA,5,True)
a=qn('que_es','bastón de combate');cajat('Bastón de combate',a,E,356,90,280,56,23,CRAFT,4);son('pop',a,.4);a=qn('que_es','dos manos');cajat('DOS MANOS',a,E,648,90,276,56,25,ROJO,4,fill=True,titulo=True);son('pop',a,.4)
FAM=[('T8_2H_QUARTERSTAFF','Vara'),('T8_2H_IRONCLADEDSTAFF','Bastón metálico'),('T8_2H_DOUBLEBLADEDSTAFF','Doble filo'),('T8_2H_COMBATSTAFF_MORGANA','Monje negro'),('T8_2H_TWINSCYTHE_HELL','Guadaña de almas'),('T8_2H_ROCKSTAFF_KEEPER','Equilibrio'),('T8_2H_DOUBLEBLADEDSTAFF_CRYSTAL','Hoja doble fantasma'),(ARMA,'Buscador de grial')]
a=qn('que_es','la misma familia')
for k,(id_,n) in enumerate(FAM): x=356+k%4*143;y=156+k//4*104;t=a+.12*k;caja(t,E,x,y,138,99,ROJO if id_==ARMA else ORO,3,entrada='abajo',dur=.3);ico(id_,t,E,x+34,y+4,70);txt(n,t,E,x+2,y+77,134,13 if len(n)<17 else 11.5);son('pop',t,.25)
a=qn('que_es','las q');cajat('Q y W: iguales en toda la familia',a,E,356,370,340,54,18,AZUL,4);son('pop',a,.4);a=qn('que_es','lo que la hace');cajat('LA E ES ÚNICA',a,E,706,370,218,54,22,VERDE,4,fill=True);son('impacto',a,.35)
# ===== E =====
S,E=cab('e1','LA E: AGITADOR DE ALMAS',42,True);a=S+.3;hab('e1',a,E,84,160,'E','Soul_Shaker','Agitador de almas','INICIO',[(qn('e1','una línea'),'Línea de 20 metros\ncon daño'),(qn('e1','un muro'),'Deja un muro\nde energía')])
b=qn('e1','golpeas');mono(b,E,60,310,AZUL,'TÚ');c=qn('e1','una línea');muro(c,E,180,304,620,'20 metros');b=qn('e1','un muro');cajat('MURO DE ENERGÍA',b,E,330,424,320,40,20,CRAFT,6,fill=True)
S,E=cab('e2','EL MURO',50,True);a=qn('e2','tres segundos');tit('3,5 SEGUNDOS',a,E,60,84,840,62,False,AMA);son('impacto',a,.4);muro(S+.2,E,100,184,760);b=qn('e2','el que') if 0 else qn('e2','lo toca');mono(b,E,425,196,ROJO,'RIVAL')
b=qn('e2','inmovilizado');cajat('✗  Inmovilizado mientras dure',b,E,60,320,410,96,25,ROJO,4,fill=True,entrada='abajo',dur=.35);son('pop',b,.45);b=qn('e2','montado');caja(b,E,490,320,410,96,CRAFT,4,entrada='abajo',dur=.35);ico('T8_MOUNT_HORSE',b,E,502,326,84);txt('Montado: lo frena\n2 segundos',b,E,590,340,304,23);son('pop',b,.45)
S,E=cab('e3','DOS MUROS SEGUIDOS',44,True);a=S+.1;ico('SPELL_Soul_Shaker',a,E,60,90,120);muro(a+.2,E,210,110,300,'3,5 s');b=qn('e3','lanzarla');ico('SPELL_Soul_Shaker',b,E,520,90,120);muro(b+.2,E,650,110,270,'3,5 s');a=qn('e3','tienes 5');cajat('5 segundos para repetirla',a,E,300,204,360,52,23,AZUL,4)
a=qn('e3','siete');tit('= 7 SEGUNDOS',a,E,60,262,840,54,False,AMA);son('impacto',a,.4)
a=qn('e3','con un solo');cajat('Un muro: 20 s de recarga',a,E,60,346,410,72,25,VERDE,4,fill=True);son('pop',a,.4);a=qn('e3','con dos');cajat('Dos muros: 40 s de recarga',a,E,490,346,410,72,25,ROJO,4,fill=True);son('pop',a,.4)
S,E=cab('e4','DOS CUIDADOS',44);a=qn('e4','uno');num(1,a,E,50,100,64);b=qn('e4','muy estrecha');cajat('Es muy estrecha: solo 2 metros',b,E,130,94,770,76,28,ROJO,4,entrada='derecha',dur=.3);muro(b+.2,E,180,176,600);son('pop',b,.45);b=qn('e4','fácil');cajat('Fácil de fallar',b,E,360,250,240,40,20,ROJO,6,fill=True)
a=qn('e4','inmovilizado');num(2,a,E,50,312,64);cajat('Inmovilizado NO es aturdido',a,E,130,306,770,76,28,ROJO,4,entrada='derecha',dur=.3);b=qn('e4','no se puede');cajat('✗ No se mueve',b,E,200,390,260,48,23,VERDE,4);son('pop',b,.4);b=qn('e4','pero sí');cajat('✓ Sí te pega',b,E,500,390,260,48,23,ROJO,4,fill=True);son('pop',b,.4)
# ===== Q =====
S,E=cab('q1','LA Q',46,True);a=qn('q1','combo');hab('q1',a,E,84,170,'Q','Concussive_Combo','Combo contundente','INICIO',[(qn('q1','ralentizan'),'Golpes 1 y 2:\nralentizan'),(qn('q1','el tercero'),'Golpe 3: aturde\n1,4 segundos')])
for k,(t,t_,c) in enumerate(((qn('q1','los dos primeros'),'1',ORO),(qn('q1','los dos primeros')+.5,'2',ORO),(qn('q1','el tercero'),'3',ROJO))): cajat(t_,t,E,150+k*110,280,90,90,46,c,4,fill=True,titulo=True,entrada='golpe',dur=.3);son('pop',t,.5)
a=qn('q1','cada golpe');cajat('3 de maná\npor golpe',a,E,500,280,190,90,24,AZUL,4);son('pop',a,.4);a=qn('q1','es la mejor');cajat('✓  LA MEJOR PARA DUELOS',a,E,250,384,460,52,25,VERDE,5,fill=True);son('impacto',a,.35)
S,E=cab('q2','LAS OTRAS DOS Q',42,True);a=qn('q2','golpes');hab('q2',a,E,84,160,'Q','Whirling_Strikes','Golpes giratorios','INICIO',[(qn('q2','le pegas'),'Pega a todos\n5 metros'),(qn('q2','mientras'),'Puedes caminar'),(qn('q2','gasta 5'),'5 de maná')],VERDE)
a=qn('q2','esa es');cajat('PARA FARMEAR',a,E,640,220,270,38,20,VERDE,6,fill=True) if 0 else son('pop',a,.3)
a=qn('q2','pirueta');hab('q2',a,E,256,160,'Q','Cartwheel','Pirueta','NIVEL 40',[(qn('q2','8 metros'),'Corres\n8 metros'),(qn('q2','empujas'),'Empujas a\nquien cruzas'),(qn('q2','gasta 7'),'7 de maná')])
# ===== W =====
S,E=cab('w1','LA W',46,True);a=qn('w1','danza');hab('w1',a,E,84,165,'W','Gale_Dance','Danza vendaval','INICIO',[(qn('w1','tres golpes'),'3 golpes\n10 metros'),(qn('w1','corres'),'+30 % velocidad\n+50 % auto ataque')]);a=qn('w1','carrera');hab('w1',a,E,262,165,'W','Stun_Run','Carrera aturdidora','NIVEL 3',[],ROJO);cajat('LA MÁS IMPORTANTE',a+.3,E,240,342,440,60,28,ROJO,5,fill=True);son('impacto',a,.35)
S,E=cab('w2','CARRERA ATURDIDORA',44,True);sp_g('Stun_Run',S+.1,E,60,120,220,'NIVEL 3',tam=26)
lista('w2',[('corres','+30 % de velocidad, 4 segundos',VERDE,0),('tu primer','Tu primer golpe ATURDE: 2 s',ROJO,1),('gasta','14 de maná',AZUL,0),('recarga','Recarga: 15 segundos',ORO,0)],96,82,350,560,70,27)
S,E=cab('w3','MÁS ADELANTE',44,True)
for k,(fr,sp,n,niv,d) in enumerate((('oscilación','Forceful_Swing','Oscilación contundente','NIVEL 15',(('empujas','Empuja a todos'),('la mitad','Mitad de daño: 5 s'))),('golpe creciente','Rising_Blow','Golpe creciente','NIVEL 70',(('lanza','Lanza por el aire'),)),('separador','Separator','Separador','NIVEL 85',(('inmoviliza','Inmoviliza 2,2 s'),('los manda','Empuja 12 m'))))):
    a=qn('w3',fr);hab('w3',a,E,82+k*126,118,'W',sp,n,niv,[(qn('w3',f_),t_) for f_,t_ in d])
# ===== PASIVAS =====
S,E=cab('pas','PASIVAS DEL ARMA',42,True)
for k,(fr,sp,n,niv,fr2,d) in enumerate((('golpe aturdidor','Stunning_Strike','Golpe aturdidor','INICIO','cada 10','Cada 10 auto ataques: aturde'),('enérgico','Energetic','Enérgico','NIVEL 6','te devuelve','Cada auto ataque devuelve maná'),('drenar','Life_Leech','Drenar sangre','NIVEL 20','te curas','Cura más si le queda poca vida'),('combate','Dreadladen_Fighting','Combate aterrador','NIVEL 50','tus controles','Cada 8 auto ataques: controles +35 %'))):
    a=qn('pas',fr);y=78+k*91;c=VERDE if k==2 else CRAFT;caja(a,E,36,y,888,86,c,3,entrada='izquierda',dur=.35);ico('SPELL_'+sp,a,E,48,y+8,70);txt(n,a,E,130,y+29,250,23,AMA,5,True);cajat(d,qn('pas',fr2),E,386,y+16,400,54,18,ORO,5,entrada='derecha',dur=.3);cajat(niv,a,E,796,y+25,118,34,16,VERDE if k==0 else AZUL,5,fill=True);son('pop',a,.45)
# ===== SECRETO =====
S,E=cab('secreto','EL SECRETO',50,True);m=qn('secreto','pero si');a=qn('secreto','medio segundo');muro(S+.3,m,180,170,600);cajat('Tarda 0,5 s en salir',a,m,300,96,360,56,25,ORO,4);son('pop',a,.4);a=qn('secreto','a un rival');mono(a,m,420,170,ROJO,'RIVAL');b=qn('secreto','lo esquiva');cajat('LO ESQUIVA',b,m,300,320,360,72,34,ROJO,5,fill=True,titulo=True);son('impacto',b,.4)
sp_g('Stun_Run',m,E,130,110,200,'PRIMERO ATURDE',tam=24);b=m+1.2;tit('→',b,E,370,150,100,80,False,AMA);sp_g('Soul_Shaker',b,E,540,110,200,'DESPUÉS, EL MURO',tam=24);b=qn('secreto','no tiene');cajat('NO TIENE CÓMO SALIR',b,E,230,372,500,62,31,VERDE,5,fill=True);son('impacto',b,.4)
S,E=cab('secreto2','LAS CUENTAS',46,True)
X0_,K_=250,72
def fila_t(a,y,sp,t_,ini,seg,c,lab): ico('SPELL_'+sp,a,E,40,y,66);txt(t_,a,E,110,y+14,136,18);n=barra(f'tb_{y}',int(seg*K_),44,c);img(n,a,E,X0_+int(ini*K_),y+12,int(seg*K_),4,entrada='izquierda',dur=.5);tit(lab,a,E,X0_+int(ini*K_)+4,y+20,int(seg*K_)-8,22,False,'#ffffff',6);son('pop',a,.45)
src2=open('comun.py').read();exec(src2[src2.index('def barra'):src2.index('def cargas')])
fila_t(qn('secreto2','unos tres'),92,'Stun_Run','Aturdido',0,2.85,ROJO,'≈ 3 s');b=qn('secreto2','más dos');fila_t(b,176,'Soul_Shaker','Muro 1',1.5,3.5,CRAFT,'3,5 s');fila_t(b+.7,260,'Soul_Shaker','Muro 2',5,3.5,CRAFT,'3,5 s')
a=qn('secreto2','unos 8');cajat('UNOS 8 SEGUNDOS SIN ESCAPAR',a,E,160,362,640,70,32,VERDE,7,fill=True);son('impacto',a,.45)
S,E=cab('niveles','¿QUÉ USAR MIENTRAS SUBES?',38,True)
for k,(fr,n,sp,t_,c) in enumerate((('desde el principio','0','Soul_Shaker','Los dos muros y\nCombo contundente',VERDE),('al nivel 3','3','Stun_Run','Carrera aturdidora',ROJO),('y al 20','20','Life_Leech','Drenar sangre',ROJO),('pirueta','40 / 85','Separator','Pirueta y Separador:\nmejoras',AZUL))):
    a=qn('niveles',fr);x=30+k*227;caja(a,E,x,92,218,270,c,3,entrada='abajo',dur=.35);txt('NIVEL',a,E,x,102,218,18);tit(n,a,E,x,122,218,40,False,AMA);son('pop',a,.45);ico('SPELL_'+sp,a,E,x+44,180,130);txt(t_,a,E,x+7,314,204,16.5)
a=qn('niveles','y al 20')+.8;cajat('BUILD 1 LISTA AL NIVEL 20',a,E,230,380,500,58,28,VERDE,5,fill=True,titulo=True);son('impacto',a,.4)
# ===== BUILD 1 =====
S,E=cab('b1','BUILD 1 · UNO CONTRA UNO',42,True);a=qn('b1','que más llevan');equipo(E1,S+.2,E,92,112);habs(H1,S+1.2,E,268)
cajat('Lo que más llevan los que ganan',a,E,200,366,560,64,26,ROJO,5,fill=True);son('impacto',a,.4)
pieza('b1_casco','T8_HEAD_CLOTH_SET3','Hábito de mago',(qn('b1_casco','lo más'),'39 %','de las victorias'),(qn('b1_casco','aliento'),'Firebreath','Aliento de fuego',[(qn('b1_casco','quemas'),'Quema en cono · 13 metros'),(qn('b1_casco','le bajas'),'− resistencias, 3 segundos')]),(qn('b1_casco','agresión'),'Aggression','Agresión','+ daño'),[(qn('b1_casco','úsalo'),'Úsalo con el rival clavado',ROJO,True)],E1,1)
pieza('b1_pecho','T8_ARMOR_PLATE_AVALON','Armadura de valor',(S0:=qn('b1_pecho','armadura'),'27 %','de las victorias'),(qn('b1_pecho','retribución'),'Requite','Retribución',[(qn('b1_pecho','subes tus'),'Sube tus resistencias'),(qn('b1_pecho','al que'),'Silencia 2 s a quien te pegue')]),(qn('b1_pecho','autoridad'),'Authority','Autoridad','controles más largos'),[(qn('b1_pecho','si te pega'),'¿Te pega? Se queda sin habilidades',ROJO,True)],E1,2)
pieza('b1_botas','T8_SHOES_LEATHER_SET2','Zapatos de cazador',(S0:=qn('b1_botas','zapatos'),'26 %','de las victorias'),(qn('b1_botas','ráfaga'),'Rush','Ráfaga',[(qn('b1_botas','corres'),'+120 % velocidad, 3 segundos'),(qn('b1_botas','tus controles'),'Controles +35 % de duración')]),(qn('b1_botas','mente'),'Balanced_Mind','Mente equilibrada','+ daño y defensa'),[(qn('b1_botas','tu carrera'),'Aturde casi 3 segundos',ROJO,True)],E1,3)
S,E=cab('b1_capa','CAPA DEMONÍACA',40);caja(S,E,36,84,230,296,CRAFT,3,entrada='izquierda',dur=.35);ico('T8_CAPEITEM_DEMON',S,E,56,90,190,entrada='golpe',dur=.35,flota=4,sombra=18);a=qn('b1_capa','más de');tit('58 %',a,E,40,282,222,50,False,AMA);txt('de las victorias',a,E,42,342,218,17);son('impacto',a,.35)
a=qn('b1_capa','tu auto');caja(a,E,284,84,640,150,CRAFT,3,entrada='derecha',dur=.35);ico('SPELL_Opening_to_Hell',a,E,298,98,122);txt('PASIVA · Abriendo el infierno',a,E,430,98,486,22,AMA,5,True);cajat('Se activa con tu auto ataque',a+.2,E,434,136,474,40,19,ORO,4);b=qn('b1_capa','que quema');cajat('Charco de lava: 5 segundos',b,E,434,180,474,40,19,ROJO,4);son('pop',b,.45)
b=qn('b1_capa','si está');cajat('CLAVADO = SE LA COME ENTERA',b,E,284,246,640,62,27,VERDE,4,fill=True);son('impacto',b,.4);b=qn('b1_capa','recarga');cajat('Recarga: 1 minuto',b,E,284,320,640,56,23,AZUL,4);son('pop',b,.4);tira(E1,S,E,4)
S,E=cab('b1_comida','POCIÓN, COMIDA Y ARMA',40);z=qn('b1_comida','en el arma')
for fr,id_,t1,t2,x in (('veneno mayor','T8_POTION_COOLDOWN','Poción de veneno mayor','Daño verdadero\ny ralentiza',60),('guiso','T8_MEAL_STEW','Guiso de ternera','Más daño',500)): a=qn('b1_comida',fr);caja(a,E,x,84,400,200,CRAFT,3,entrada='abajo',dur=.35);ico(id_,a,E,x+14,100,160);txt(t1,a,E,x+172,126,222,23,AMA,5,True);txt(t2,a,E,x+172,196,222,21);son('pop',a,.45)
habs(H1,z,E,300);son('pop',z,.4);tira(E1,S,E,-1)
S,E=cab('b1_var','CAMBIOS',42);b=qn('b1_var','chaqueta')
for x,t0,q_,it,sp,n,d,fr in ((40,S+.2,'¿SIN PLATA PARA EL PECHO?','T8_ARMOR_PLATE_SET1','Fury','Furia','Cada golpe recibido sube\ntu daño y tus controles',qn('b1_var','usa armadura')),(490,qn('b1_var','prefieres'),'¿PEGAR MÁS?','T8_ARMOR_LEATHER_SET3','Ambush','Emboscada','La 2.ª más usada: 16 %\nMás daño, menos aguante',b)):
    cajat(q_,t0,E,x,88,430,54,24,ROJO,4,fill=True);son('pop',t0,.4);caja(fr,E,x,154,430,270,VERDE,3,entrada='abajo',dur=.35);ico(it,fr,E,x+30,162,150);ico('SPELL_'+sp,fr+.3,E,x+240,166,140);txt(NOM[it],fr,E,x+5,316,205,19);txt(n,fr+.3,E,x+215,314,200,23,AMA,5,True);txt(d,fr+.5,E,x+10,364,410,20);son('pop',fr,.45)
S,E=cab('mana','EL MANÁ',46,True);a=q('mana','120');tit('120',a,E,40,84,260,70,False,'#8fc4ff');txt('es lo que tienes',a,E,40,164,260,21);son('pop',a,.45)
for k,(fr,sp,t_) in enumerate((('los dos muros','Soul_Shaker','2 × 12 = 24'),('la carrera','Stun_Run','14'),('los tres','Concussive_Combo','3 × 3 = 9'))): a=qn('mana',fr);x=310+k*205;caja(a,E,x,84,196,170,ORO,3,entrada='abajo',dur=.3);ico('SPELL_'+sp,a,E,x+48,92,100);txt(t_,a,E,x+4,204,188,24,AMA,5,True);son('pop',a,.4)
a=q('mana','47');cajat('Combo: 47',a,E,60,274,400,66,30,AZUL,4,fill=True);son('impacto',a,.35);a=q('mana','55');cajat('Con Retribución: 55',a,E,500,274,400,66,30,ROJO,4,fill=True);son('pop',a,.4)
a=qn('mana','dos rondas');cajat('Te da para 2 rondas',a,E,60,356,330,66,24,ORO,4);son('pop',a,.4);a=qn('mana','cambia');ico('SPELL_Energetic',a,E,410,352,74);cajat('¿Corto? Pasiva: Enérgico (6)',a,E,500,356,400,66,24,VERDE,4,fill=True);son('pop',a,.4)
# ===== COMBO =====
def flecha(a,E,x,y): tit('→',a,E,x,y,80,60,False,AMA)
S,E=paso_c('combo1',1,'ENTRA');num(1,S+.1,E,40,96);a=qn('combo1','ráfaga');sp_g('Rush',a,E,150,100,170,'Zapatos · RÁFAGA',tam=22);b=qn('combo1','carrera');flecha(b,E,330,150);sp_g('Stun_Run',b,E,420,100,170,'W · CARRERA',tam=22);c=qn('combo1','tu primer');cajat('TU PRIMER GOLPE\nLO ATURDE',c,E,640,110,280,96,25,ROJO,4,fill=True);son('impacto',c,.4)
c=qn('combo1','la lava');ico('T8_CAPEITEM_DEMON',c,E,650,216,110);ico('SPELL_Opening_to_Hell',c,E,790,226,90);cajat('Y la capa le abre lava debajo',c,E,200,352,560,66,28,CRAFT,4,fill=True);son('pop',c,.45)
S,E=paso_c('combo2',2,'EL MURO');num(2,S+.1,E,40,96);a=qn('combo2','lanza');sp_g('Soul_Shaker',a,E,130,96,170,'E · AGITADOR',tam=22);mono(S+.3,E,740,150,ROJO,'RIVAL');b=qn('combo2','de cerca');muro(b,E,340,140,580);cajat('De cerca, y al centro',b,E,470,226,320,48,23,ORO,4);c=qn('combo2','cuando');cajat('SE ACABA EL ATURDIMIENTO: YA ESTÁ CLAVADO',c,E,100,356,760,66,27,VERDE,4,fill=True);son('impacto',c,.4)
S,E=paso_c('combo3',3,'TODO TU DAÑO');num(3,S+.1,E,40,96)
for fr,n,x,t_ in (('aliento','SPELL_Firebreath',150,'Aliento de fuego'),('veneno','T8_POTION_COOLDOWN',410,'Veneno'),('combo','SPELL_Concussive_Combo',670,'Q × 3')): a=qn('combo3',fr);ico(n,a,E,x,100,180);txt(t_,a,E,x-30,288,240,25,AMA,5,True);son('pop',a,.45)
a=qn('combo3','el tercer');cajat('EL TERCER GOLPE VUELVE A ATURDIR',a,E,150,356,660,66,29,ROJO,4,fill=True);son('impacto',a,.4)
S,E=paso_c('combo4',4,'SEGUNDO MURO');num(4,S+.1,E,40,96);a=qn('combo4','lanza');sp_g('Soul_Shaker',a,E,130,96,170,'E otra vez',tam=24);mono(S+.3,E,740,150,ROJO,'RIVAL');muro(S+.1,a,340,140,580);muro(a+.3,E,340,140,580,'Otros 3,5 segundos');b=qn('combo4','con poca');ico('SPELL_Life_Leech',b,E,140,346,84);cajat('Con poca vida, Drenar sangre cura más',b,E,240,356,620,64,26,VERDE,4,fill=True);son('impacto',b,.35)
S,E=paso_c('combo5',5,'SI ALGO SALE MAL',38);a=S+.1;cajat('¿TE PEGA MUCHO?',a,E,40,88,430,54,25,ROJO,4,fill=True);b=qn('combo5','retribución');sp_g('Requite',b,E,165,152,180,'Silencio: 2 s',tam=25);a=qn('combo5','si se limpia');cajat('¿SE LIMPIA EL MURO?',a,E,490,88,430,54,25,ROJO,4,fill=True);son('pop',a,.4);b=qn('combo5','guárdalo');sp_g('Soul_Shaker',b,E,615,152,180,'Guarda el 2.º',tam=25);b=qn('combo5','tienes 5');cajat('Tienes 5 segundos para lanzarlo',b,E,190,382,580,56,26,VERDE,4,fill=True);son('impacto',b,.35)
sus('sub_mitad')
# ===== BUILD 2 =====
S,E=se('b2');m=qn('b2','en la q');tit('BUILD 2 · CAZA EN GRUPO PEQUEÑO',S,E,30,22,900,38);son('impacto',S,.35);img('destello.png',S,S+.5,0,0,960,2,salida='fundido',dur=.45);foto('pvp_grupo',S+.1,m,36,86,560)
a=qn('b2','no es matar');cajat('✗  Tu trabajo NO es matar',a,m,616,130,310,76,22,ROJO,4);son('pop',a,.4);a=qn('b2','que nadie');cajat('QUE NADIE\nESCAPE',a,m,616,226,310,120,36,VERDE,4,fill=True,titulo=True);son('impacto',a,.4)
equipo(E2_,m,E,88,112);habs(H2,m+.5,E,268);cajat('Las tres habilidades: control',m+1.2,E,230,366,500,58,26,CRAFT,5,fill=True)
pieza('b2_casco','T8_HEAD_PLATE_HELL','Casco de demonio',None,(qn('b2_casco','chitón'),'Hush','Chitón',[(qn('b2_casco','silencia'),'Silencia a todos: 3,3 segundos'),(qn('b2_casco','y desde'),'Recarga: 20 s (antes 25)')]),(qn('b2_casco','autoridad'),'Authority','Autoridad','controles más largos'),[(qn('b2_casco','clavados'),'Clavados y en silencio',ROJO,True)],E2_,1)
pieza('b2_pecho','T8_ARMOR_PLATE_UNDEAD','Armadura de guardatumbas',None,(qn('b2_pecho','encadenar'),'Soul_Chain','Encadenar alma',[(qn('b2_pecho','enganchas'),'Lo enganchas y a los 2 s...'),(qn('b2_pecho','lo arrastras'),'...lo arrastras hasta ti')]),(qn('b2_pecho','autoridad'),'Authority','Autoridad','controles más largos'),[(q('b2_pecho','30'),'Aunque se aleje 30 metros',ROJO,True)],E2_,2)
S,E=cab('b2_resto','EL RESTO DEL EQUIPO',40)
for k,(fr,it,sp,t2) in enumerate((('zapatos','T8_SHOES_LEATHER_SET2','Rush','Ráfaga\nMente equilibrada'),('capa','T8_CAPEITEM_DEMON','Opening_to_Hell','Lava al pegar'),('veneno','T8_POTION_COOLDOWN',None,'Ralentiza'),('bocadillo','T8_MEAL_SANDWICH',None,'Más vida'))):
    a=qn('b2_resto',fr);x=24+k*230;caja(a,E,x,88,222,290,CRAFT,3,entrada='abajo',dur=.35);ico(it,a,E,x+41,94,140);txt(NOM[it],a,E,x+4,240,214,19,CLARO,5,True);sp and ico('SPELL_'+sp,a+.2,E,x+12,280,76);txt(t2,a+.2,E,x+(88 if sp else 6),296 if sp else 300,128 if sp else 210,17 if sp else 22,AMA);son('pop',a,.4)
tira(E2_,S,E,-1)
S,E=cab('b2_rot','ROTACIÓN',44);m=qn('b2_rot','un consejo')
for k,(fr,sp,t_) in enumerate((('ráfaga','Rush','Zapatos'),('carrera','Stun_Run','W'),('muro','Soul_Shaker','E'),('empújalo','Cartwheel','Q · empuja'),('el segundo','Soul_Shaker','E otra vez'))): a=qn('b2_rot',fr);x=34+k*181;caja(a,E,x,88,170,212,CRAFT,3,entrada='abajo',dur=.35);tit(str(k+1),a,E,x,94,170,24,False,AMA);ico('SPELL_'+sp,a,E,x+25,124,120);txt(t_,a,E,x+4,256,162,20);son('pop',a,.45)
a=qn('b2_rot','puentes');cajat('En puentes y pasillos, nadie lo rodea',a,E,60,320,840,56,27,VERDE,4,fill=True);son('impacto',a,.35);a=qn('b2_rot','también');ico('T8_MOUNT_HORSE',a,E,190,380,64);cajat('También frena a los montados',a,E,270,386,500,52,24,AZUL,4);son('pop',a,.4)
# ===== BUILD 3 =====
S,E=cab('b3','BUILD 3 · FARMEO EN MODO SOLITARIO',36,True)
for k,(fr,sp,t1,t2,t3) in enumerate((('en la q','Whirling_Strikes','Q','Golpes giratorios','A todos a la vez'),('danza','Gale_Dance','W','Danza vendaval','Hasta el nivel 85'),('separador','Separator','W','Separador','Desde el nivel 85'),('drenar','Life_Leech','PASIVA','Drenar sangre','Te mantiene con vida'))): a=qn('b3',fr);x=24+k*230;caja(a,E,x,92,222,300,VERDE if k==3 else CRAFT,3,entrada='abajo',dur=.35);txt(t1,a,E,x,102,222,24,AMA,5,True);ico('SPELL_'+sp,a,E,x+41,136,140);txt(t2,a,E,x+4,290,214,22);txt(t3,a,E,x+4,334,214,18,AMA);son('pop',a,.45)
S,E=cab('b3_equipo','EL EQUIPO',42)
for k,(fr,it,fr2,sp,n,d,ps) in enumerate((('hábito','T8_HEAD_CLOTH_SET3','aliento','Firebreath','Aliento de fuego','Quema y baja resistencias','Agresión'),('chaqueta','T8_ARMOR_LEATHER_SET1','sed de','Bloodlust','Sed de sangre','Te cura al hacer daño','Mente equilibrada'),('zapatos','T8_SHOES_LEATHER_SET2','zapatos','Rush','Ráfaga','Corres y controlas más','Mente equilibrada'))):
    a=qn('b3_equipo',fr);b=qn('b3_equipo',fr2)+(.3 if fr==fr2 else 0);x=30+k*304;caja(a,E,x,84,292,292,CRAFT,3,entrada='abajo',dur=.35);ico(it,a,E,x+14,92,128);txt(NOM[it],a,E,x+5,222,282,20 if len(NOM[it])<20 else 16,CLARO,5,True);ico('SPELL_'+sp,b,E,x+156,96,118);txt(n,b,E,x+5,252,282,21,AMA);txt(d,b,E,x+5,280,282,19);son('pop',a,.4);cajat('Pasiva: '+ps,b+.4,E,x+14,318,264,42,18,VERDE,5,fill=True)
tira(E3_,S,E,-1)
S,E=cab('b3_resto','CAPA, COMIDA Y POCIÓN',40)
for k,(fr,it,t1,t2) in enumerate((('demoníaca','T8_CAPEITEM_DEMON','Capa demoníaca','Lava debajo de ellos'),('normal','T8_CAPE','Capa normal','Para empezar'),('guiso','T8_MEAL_STEW','Guiso de ternera','Más daño'),('poción','T6_POTION_HEAL','Curación mayor','Vida'))): a=qn('b3_resto',fr);x=24+k*230;caja(a,E,x,84,222,250,CRAFT,3,entrada='abajo',dur=.35);ico(it,a,E,x+41,90,140);txt(t1,a,E,x+4,246,214,17.5,CLARO,5,True);txt(t2,a,E,x+4,284,214,19,AMA);son('pop',a,.4)
a=qn('b3_resto','golpes');ico('SPELL_Whirling_Strikes',a,E,90,350,80);cajat('5 de maná cada 3 segundos',a,E,184,358,340,62,21,ROJO,4);son('pop',a,.4);b=qn('b3_resto','cambia');ico('SPELL_Energetic',b,E,550,350,80);cajat('¿Seco? Enérgico',b,E,640,358,240,62,22,AZUL,4,fill=True);son('pop',b,.4)
S,E=cab('b3_rot','ROTACIÓN',44)
for k,(fr,sp,t_) in enumerate((('junta','Rush','Júntalos'),('muro','Soul_Shaker','E · muro'),('aliento','Firebreath','Cabeza'),('a girar','Whirling_Strikes','Q sin parar'),('sed','Bloodlust','Poca vida: pecho'))): a=qn('b3_rot',fr);x=34+k*181;caja(a,E,x,96,170,216,CRAFT,3,entrada='abajo',dur=.35);tit(str(k+1),a,E,x,102,170,24,False,AMA);ico('SPELL_'+sp,a,E,x+25,132,120);txt(t_,a,E,x+4,264,162,19);son('pop',a,.45)
a=qn('b3_rot','guarda');cajat('Guarda el 2.º muro por si aparece otro jugador',a,E,110,342,740,72,28,ROJO,4,fill=True);son('impacto',a,.35)
# ===== RIVALES =====
S,E=cab('gana','¿A QUIÉN LE GANA?',42,True)
for k,(fr,n,id_,p) in enumerate((('hacha de guerra','Hacha de guerra','T8_MAIN_AXE','78 %'),('arco de guerra','Arco de guerra','T8_2H_WARBOW','71 %'),('lanzasaetas','Lanzasaetas','T8_2H_DUALCROSSBOW_HELL','70 %'),('bastón ígneo','Bastón ígneo','T8_MAIN_FIRESTAFF','66 %'),('vara normal','Vara','T8_2H_QUARTERSTAFF','59 %'))): riv('gana',qn('gana',fr),E,24+k*184,100,n,id_,p,1,176,260)
txt('Duelos parejos: diferencia de poder de objeto de 100 o menos',S+.4,E,40,386,880,20)
S,E=cab('pierde','¿CON QUIÉN SUFRE?',42,True)
for k,(fr,n,id_,p) in enumerate((('martillo','Martillo de la tumba','T8_2H_HAMMER_UNDEAD','16 de 39'),('hoja','Hoja doble fantasma','T8_2H_DOUBLEBLADEDSTAFF_CRYSTAL','10 de 26'),('gran bastón','Gran bastón de hielo','T8_2H_FROSTSTAFF','6 de 19'))): riv('pierde',qn('pierde',fr),E,60+k*290,92,n,id_,p,0,260,270)
a=qn('pierde','son pocos');cajat('Duelos ganados. Son pocos: tómalo como pista',a,E,180,378,600,52,23,ORO,4);son('pop',a,.35)
S,E=cab('poder','MIRA EL PODER DE OBJETO',42,True);a=q('poder','150');caja(a,E,60,96,400,250,ROJO,3,entrada='izquierda',dur=.35);tit('−150',a,E,60,130,400,76,False,'#ff9a8f');txt('puntos o más de desventaja',a,E,70,236,380,24);son('pop',a,.45)
a=q('poder','59');caja(a,E,500,96,400,250,ROJO,3,entrada='derecha',dur=.35);tit('59 DE 388',a,E,500,136,400,58,False,'#ff9a8f');txt('duelos ganados',a,E,510,236,380,26);son('impacto',a,.4);a=qn('poder','vete');cajat('SI TE LLEVA TANTO EQUIPO, VETE',a,E,150,366,660,64,28,VERDE,4,fill=True);son('impacto',a,.35)
S,E=cab('errores1','ERRORES QUE SE PAGAN',42,True);err('errores1',1,'uno','Abrir con el muro, sin aturdir','SPELL_Soul_Shaker',110,120);err('errores1',2,'dos','Tirar los dos muros por nervios','SPELL_Soul_Shaker',250,120);a=q('errores1','40');cajat('40 segundos sin tu mejor habilidad',a,E,240,384,480,52,24,ORO,4);son('pop',a,.35)
S,E=cab('errores2','ERRORES QUE SE PAGAN',42);err('errores2',3,'tres','Gastar tu daño antes de clavarlo','SPELL_Firebreath',92,110);err('errores2',4,'cuatro','Olvidar que clavado todavía pega','SPELL_Requite',214,110);a=qn('errores2','puedes alejarte');cajat('¿Cuerpo a cuerpo? Aléjate y espera tus recargas',a,E,130,344,700,70,26,VERDE,4,fill=True);son('pop',a,.4)
# ===== DÓNDE =====
S,E=cab('donde','¿DÓNDE USARLA?',42,True)
for fr,zs,t1,t2,x,c in (('en zona',('zona_azul','zona_amarilla'),'PRACTICA','El combo, sin arriesgar todo',60,VERDE),('en roja',('zona_roja','zona_negra'),'DUELOS Y CAZA','Lleva solo lo que puedas perder',500,ROJO)):
    a=qn('donde',fr);caja(a,E,x,88,400,230,c,3,entrada='abajo',dur=.35);tit(t1,a,E,x,226,400,32,False,AMA);txt(t2,a,E,x+5,272,390,21);son('pop',a,.45)
    for j,z in enumerate(zs): ico(z,a+.15*j,E,x+70+j*140,100,118)
a=qn('donde','T4');ico('T4_2H_QUARTERSTAFF_AVALON',a,E,150,328,112);cajat('Lo más usado: T4.2',a,E,280,346,520,74,32,CRAFT,4,fill=True);son('impacto',a,.35)
S,E=cab('precio','¿CUÁNTO CUESTA?',42,True)
for k,(fr,it,n,p) in enumerate((('40.000','T4_2H_QUARTERSTAFF_AVALON','Buscador de grial T4','≈ 40.000'),('75.000','T4_CAPEITEM_DEMON','Capa demoníaca T4','≈ 75.000'),('150.000','T4_ARMOR_PLATE_AVALON','Armadura de valor T4','+150.000'))): a=q('precio',fr);x=36+k*300;caja(a,E,x,90,288,310,ROJO,3,entrada='abajo',dur=.35);ico(it,a,E,x+54,98,180);txt(n,a,E,x+5,290,278,22);tit(p,a,E,x,332,288,38,False,AMA);son('impacto',a,.35)
txt('Plata, servidor de Europa. Mira el precio en tu servidor.',S+.4,E,40,414,880,19)
S,E=cab('barato','VERSIÓN BARATA',42)
for k,(fr,it,n,sp,h_,ps) in enumerate((('hábito','T4_HEAD_CLOTH_SET3','Hábito de mago','Firebreath','Aliento de fuego','Agresión'),('armadura','T4_ARMOR_PLATE_SET1','Armadura de soldado','Fury','Furia','Autoridad'),('zapatos','T4_SHOES_LEATHER_SET2','Zapatos de cazador','Rush','Ráfaga','Mente equilibrada'),('una capa','T4_CAPE','Capa',None,'Sin habilidad',''))):
    a=qn('barato',fr);x=24+k*230;caja(a,E,x,86,222,270,VERDE,3,entrada='abajo',dur=.35);son('pop',a,.4);ico(it,a,E,x+(12 if sp else 46),92,112 if sp else 130);txt(n,a,E,x+4,228,214,16 if len(n)<18 else 14,CLARO,5,True);sp and ico('SPELL_'+sp,a+.3,E,x+124,102,88);txt(h_,a+.3,E,x+4,262,214,18,AMA);ps and txt('Pasiva: '+ps,a+.3,E,x+4,302,214,16)
a=q('barato','10.000');cajat('LAS CUATRO: UNOS 10.000',a,E,190,372,580,66,31,CRAFT,4,fill=True);son('impacto',a,.4)
S,E=cab('parches','LOS ÚLTIMOS PARCHES',40,True)
for k,(fr,sp,t_,c) in enumerate((('combo','Concussive_Combo','✓  Combo contundente: ahora ralentiza',VERDE),('pirueta','Cartwheel','Pirueta: 7 de maná (antes 5)',ORO),('los bastones','Forceful_Swing','Sin penetración de resiliencia: peleas grandes',ROJO),('el muro','Soul_Shaker','✓  EL MURO SIGUE IGUAL',VERDE))): a=qn('parches',fr);y=88+k*88;ico('SPELL_'+sp,a,E,70,y,76);cajat(t_,a,E,160,y,730,76,26,c,4,fill=k in(0,3),entrada='derecha',dur=.3);son('pop',a,.45)
S,E=cab('resumen','BUILD 1 · UNO CONTRA UNO',40,True);equipo(E1,S+.05,E,84,112,.05);habs(H1,S+.4,E,260)
for k,(fr,t_) in enumerate((('ráfaga','1 · Ráfaga'),('carrera','2 · Carrera'),('muro','3 · Muro'),('todo tu','4 · Tu daño'),('y segundo','5 · Muro 2'))): a=qn('resumen',fr);cajat(t_,a,E,28+k*182,358,176,58,21,ROJO,5,fill=True);son('pop',a,.45)
# ===== CIERRE =====
S,E=cab('cierre','¿TE ANIMAS A PROBARLA?',42);caja(S+.1,E,60,92,250,250,CRAFT,3,entrada='golpe',dur=.35);ico(ARMA,S+.1,E,80,110,210,entrada='golpe',dur=.4,flota=5,sombra=20);txt('Vara de Avalon',S+.1,E,60,350,250,24,AMA);a=qn('cierre','la vara');caja(a,E,340,92,250,250,ORO,3,entrada='golpe',dur=.35);ico('T8_2H_QUARTERSTAFF',a,E,360,110,210,entrada='golpe',dur=.4,flota=5,sombra=20);txt('Vara normal',a,E,340,350,250,24,AMA);son('pop',a,.4)
a=qn('cierre','cuéntamelo');img('comentar',a,E,700,100,140,6,entrada='golpe',dur=.35,late=.05);son('pop',a,.45);a=qn('cierre','qué arma');cajat('¿QUÉ ARMA\nHAGO AHORA?',a,E,620,260,300,110,30,ROJO,4,fill=True,titulo=True);son('impacto',a,.4)
sus('cierre_sub')
t=0
while t<TOTAL-1: add(tipo='audio',src=media('musica_epica_75s.wav'),ini=t,fin=min(t+59.1,TOTAL),vol=.07,capa=13);t+=57.5
for l in L:
    if l.get('fx') and not l['fx'].get('entrada',1): l['fx'].pop('entrada');l['fx'].pop('dur',None)
for l in L: assert l['fin']>l['ini'],l
L.sort(key=lambda x:x['ini'])
json.dump(L,open(OUT+'/extras.json','w'),ensure_ascii=False,indent=0)
json.dump({'lines':[],'words':[],'total':round(TOTAL,1),'ancho':960,'alto':540},open(OUT+'/cfg.json','w'));open(OUT+'/ajustes.json','w').write('{}')
json.dump({i:[round(v[0],2),round(v[1],2)] for i,v in V.items()},open('tiempos.json','w'),indent=0)
print(len(L),'capas',round(TOTAL,1),'s')

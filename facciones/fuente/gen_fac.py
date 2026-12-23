# Proyecto por capas "Facciones: guía PvP" (camino PvP). Uso: python3 gen_fac.py <carpeta>
import guion
src=open('gen_orig.py').read()
exec(src[:src.index('# ---- fondos ----')].replace("'gancho2','resumen','base_consejo','p1_datos','p2_impuesto','sub_mitad','p4_sin','p5_riesgo','cuenta_aviso'","'gancho2','que_es','p1_cambio','p2_amarilla','p3_transporte','sub_mitad','p4_grupo','p5_horas','bandidos_ojo','p6_discord','b_contra','p8_cofre','p8_diario'"))
AZUL,AMA,NEG,MOR='#4aa3ff','#f0c630','#8a8f9c','#a05ad6'
from fotos import FO,B
def fp(n):
    n=FO.get(n,n);return n,next(p for p in (f'fuente_img/{n}{e}' for e in ('.jpg','.jpeg','.png')) if os.path.exists(p))
def usa(n):
    n,p=fp(n);b=os.path.basename(p)
    if b not in hechos: shutil.copy(p,f'{M}/{b}');hechos.add(b)
    return b,Image.open(p)
for k,(i,n) in enumerate(B):
    a=V[i][0] if k else 0;b=V[B[k+1][0]][0]+.6 if k+1<len(B) else TOTAL
    s,im=usa(n);w=1040;h=w*im.height/im.width
    if h<590: w=round(590*im.width/im.height);h=590
    img(s,a,min(b,TOTAL),-(w-960)//2,-round((h-540)/2),w,0,brillo=36,sat=95,entrada='fundido',dur=.6,zoomlento=.05,pan=40 if k%2 else -40)
band=np.zeros((90,960,4),'uint8');band[...,3]=(np.minimum(1,np.arange(90)/55)*190).astype('uint8')[:,None];Image.fromarray(band).save(M+'/banda.png');hechos.add('banda.png')
img('banda.png',1,TOTAL,0,450,960,1,entrada='',dur=.1)
Image.new('RGBA',(960,5),(214,172,86,255)).save(M+'/progreso.png');hechos.add('progreso.png');img('progreso.png',0,TOTAL,0,535,960,8,desliza=960)
yy,xx=np.mgrid[0:540,0:960];g=np.clip(1-(((xx-480)/520)**2+((yy-270)/300)**2),0,1)*190
f=np.empty((540,960,4),'uint8');f[...,:3]=(255,214,120);f[...,3]=g;Image.fromarray(f).save(M+'/destello.png');hechos.add('destello.png')
if os.path.exists('miniatura.png'): img('miniatura.png',0,1,0,0,960,12,entrada='',dur=.1)
h0=q('serie','PvP')
img('logo_albion',h0,TOTAL,454,3,52,6,entrada='zoom',dur=.4,sombra=6)
for n,x,c in (('PvP',300,ROJO),('PvE',420,VERDE),('CRAFT',540,CRAFT)): cajat(n,h0,TOTAL,x,40,110,24,13,c,6,fill=n=='PvP')
def fit(n,a,b,x,y,mw,mh):
    s,im=usa(n);r=im.width/im.height;w=min(mw,mh*r);h=w/r
    foto(s,a,b,round(x+(mw-w)/2),round(y+(mh-h)/2),round(w))
PASOS=['p1','p2','p3','p4','p5','p6','p7','p8']
def cab(i,t,tam=36):
    S,E=se(i)
    if i in PASOS: img('destello.png',S,S+.5,0,0,960,2,salida='fundido',dur=.45);son('impacto',S,.35)
    tit(t,S,E,40,72,880,tam);return S,E
def esc(i,t,fotos,items,tam=36,h=56):
    """título + foto real + rótulos sincronizados"""
    S,E=cab(i,t,tam);pts=[S+.15 if w is None else q(i,w,k) for w,k,_ in fotos]+[E]
    for k,(_,_,n) in enumerate(fotos): fit(n,pts[k],pts[k+1],36,130,540,300)
    y=130+max(0,(300-len(items)*(h+8))//2)
    for k,(w,n,tx,c,*fl) in enumerate(items):
        a=q(i,w,n);cajat(tx,a,E,592,y+k*(h+8),332,h,19 if max(map(len,tx.split('\n')))<27 else 16,c,4,fill=bool(fl),entrada='derecha',dur=.35);son('pop',a,.4)
    return S,E
def fila(i,items,E,y=132,h=230,w=205,ti=20,ic=120):
    """tarjetas con icono: (palabra,n,icono,rótulo,color[,subrótulo])"""
    N=len(items);g=min(218,880//N);w=min(w,g-12);x0=480-(N*g-(g-w))/2
    for k,(p,n,im,t1,c,*s) in enumerate(items):
        a=q(i,p,n);x=round(x0+k*g);caja(a,E,x,y,w,h,c,3,entrada='abajo',dur=.35);m=min(ic,w-30);img(im,a,E,round(x+(w-m)/2),y+12,m,5,entrada='golpe',dur=.35,sombra=14,flota=3)
        txt(t1,a,E,x+5,y+m+20,w-10,ti,CLARO,5,True)
        if s: txt(s[0],a+.1,E,x+5,y+m+20+ti*1.2*(t1.count('\n')+1)+6,w-10,18,'#ffe08a')
        son('pop',a,.45)
def hab(i,t,arma,sp,nom,filas,extra=None):
    """pieza + habilidad"""
    S,E=cab(i,t);caja(S+.1,E,50,136,190,190,CRAFT,3,entrada='izquierda',dur=.35);img(arma,S+.1,E,70,156,150,5,entrada='golpe',dur=.35,sombra=16,flota=4)
    a=q(i,*sp[1:]) if isinstance(sp,tuple) else S;n=sp[0] if isinstance(sp,tuple) else sp
    caja(a,E,260,136,190,190,VERDE,3,entrada='abajo',dur=.35);img(n,a,E,290,166,130,5,entrada='golpe',dur=.35,sombra=16);son('pop',a,.45);cajat(nom,a,E,50,340,400,60,22 if len(nom)<26 else 19,VERDE,4,fill=True)
    y=136
    for k,(w,m,tx,c,*fl) in enumerate(filas):
        b=q(i,w,m);cajat(tx,b,E,470,y+k*66,454,58,20 if len(tx)<36 else 17,c,4,fill=bool(fl),entrada='derecha',dur=.35);son('pop',b,.4)
    return S,E
# ===== GANCHO =====
S,E=se('gancho1');a=q('gancho1','plata');b=q('gancho1','cofre');c=q('gancho1','amarilla')
tit('9.000 PUNTOS',S,b,40,60,880,54);son('impacto',S,.35)
for k,n in enumerate(('FOREST','HIGHLAND','SWAMP')): caja(S+.3+k*.25,b,150+k*225,140,205,205,CRAFT,3,entrada='golpe',dur=.35);img(f'T1_FACTION_{n}_TOKEN_1',S+.3+k*.25,b,177+k*225,167,150,5,entrada='golpe',dur=.4,sombra=20,flota=5)
cajat('≈ 80.000 DE PLATA',q('gancho1','80.000'),b,230,366,500,66,34,VERDE,5,fill=True)
tit('O ESTE COFRE',b,c,40,60,880,54);son('impacto',b,.35);caja(b,c,130,140,270,270,ORO,3,entrada='golpe',dur=.35);img('UNIQUE_LOOTCHEST_FACTIONCAMPAIGN_REWARD_FOREST_01',b,c,155,165,220,5,entrada='golpe',dur=.4,sombra=24,flota=5)
f3=q('gancho1','300.000');img('T8_SKILLBOOK_NONTRADABLE',f3,c,440,150,150,5,entrada='golpe',dur=.35,sombra=16);tit('+300.000',f3,c,590,165,330,50,False,'#6fe08a');txt('de fama, como máximo',f3,c,590,228,330,20);cajat('Para el arma que tú quieras',q('gancho1','arma'),c,430,330,490,64,28,VERDE,5,fill=True)
tit('EN ZONA AMARILLA',c,E,40,60,880,50);fit('pelea_amarilla',c,E,210,125,540,290);cajat('Sin perder tu equipo',q('gancho1','perder'),E,290,418,380,48,24,VERDE,6,fill=True)
S,E=se('gancho2')
fila('gancho2',(('entrar',0,'T8_CAPEITEM_FW_LYMHURST','CÓMO ENTRAR',CRAFT),('hora',0,'T8_2H_TOOL_SIEGEHAMMER','A QUÉ HORA',CRAFT),('gente',0,'T8_MOUNT_HORSE','DÓNDE SE JUNTAN',CRAFT),('build',0,'T8_2H_NATURESTAFF_HELL','CON QUÉ BUILD',VERDE)),E,y=120,h=210,ti=17)
cajat('BASTÓN DE INFORTUNIO',q('gancho2','bastón'),E,200,356,560,66,34,VERDE,5,fill=True,titulo=True);son('impacto',q('gancho2','bastón'),.35)
S,E=se('serie');a=q('serie','guerra');tit('CAMINO PvP',S,E,40,84,880,46);son('impacto',S,.3);cajat('GUERRA DE FACCIONES',a,E,180,150,600,70,36,ROJO,4,fill=True,titulo=True)
for k,n in enumerate(('grupo_faccion','asedio_fortaleza','mapa_provincias')): fit(n,S+.4+k*.3,E,40+k*300,240,280,190)
S,E=cab('que_es','SEIS FACCIONES')
pr,ca=q('que_es','provincias'),q('que_es','caerleon')
fila('que_es',tuple((w,0,'T8_CAPEITEM_FW_'+c,t,co) for w,c,t,co in (('martlock','MARTLOCK','Martlock',AZUL),('lymhurst','LYMHURST','Lymhurst',VERDE),('fort','FORTSTERLING','Fort Sterling',CLARO),('bridgewatch','BRIDGEWATCH','Bridgewatch',ORO),('thetford','THETFORD','Thetford',MOR))),pr,h=210,ti=16)
fit('mapa_provincias',pr,ca,210,126,540,310)
caja(ca,E,150,140,230,230,ROJO,3,entrada='golpe',dur=.35);img('T8_CAPEITEM_FW_CAERLEON',ca,E,180,170,170,5,entrada='golpe',dur=.35,sombra=18);tit('CAERLEON',ca,E,400,180,440,48);cajat('Ataca a todos',q('que_es','ataca'),E,420,270,400,64,28,ROJO,5,fill=True);son('impacto',ca,.35)
# ===== PASO 1 =====
esc('p1','PASO 1 · ALÍSTATE',[(None,0,'comandante_alistarse')],[('comandante',0,'Comandante de la ciudad',CRAFT,1),('experto',0,'Nodo: Experto Aventurero',ORO),('tablero',0,'En el Tablero del Destino',ORO)])
esc('p1_cual','¿QUÉ FACCIÓN ELIJO?',[(None,0,'ciudad_faccion'),('reclutamiento',0,'comandante2')],[('vives',0,'1 · Donde vives y vendes',CRAFT),('reclutamiento',0,'2 · Reclutamiento bajo',CRAFT),('más',0,'= MÁS PUNTOS',VERDE,1)])
esc('p1_cambio','ELIGE CON CALMA',[(None,0,'comandante2')],[('una',0,'Un cambio al día',ORO),('reputación',0,'Pierdes reputación',ROJO,1)],h=64)
# ===== PASO 2 =====
esc('p2','PASO 2 · MÁRCATE',[(None,0,'marcado_faccion'),('otras',0,'pelea_amarilla')],[('basta',0,'Alistarte no basta',ROJO),('puntos',0,'Sin marcado, no hay puntos',ROJO),('marcado',1,'Marcado = guerra activa',VERDE,1),('azul',0,'Te atacan incluso en azul',ORO)])
S,E=cab('p2_zonas','¿QUÉ PASA SI PIERDES?')
for w,n,ic,t1,t2,c,y in (('azul',0,'zona_azul','AZUL','Te derriban',AZUL,128),('amarilla',0,'zona_amarilla','AMARILLA','Te derriban: conservas el equipo',AMA,230),('roja',0,'zona_roja','ROJA','MUERES Y LO PIERDES TODO',ROJO,332)):
    a=q('p2_zonas',w,n);caja(a,E,130,y,700,94,c,3,entrada='izquierda',dur=.35);img(ic,a,E,150,y+12,70,5,entrada='golpe',dur=.35,sombra=12);tit(t1,a,E,232,y+28,210,30);txt(t2,a,E,440,y+34,380,21 if c!=ROJO else 23,CLARO if c!=ROJO else '#ff8a7c');son('pop',a,.45)
esc('p2_amarilla','EMPIEZA EN AMARILLA',[(None,0,'pelea_amarilla'),('transporte',0,'carreta_transporte')],[('pelea',0,'Pelea de verdad',ROJO),('puntos',0,'Ganas puntos',CRAFT),('equipo',0,'NO ARRIESGAS EL EQUIPO',VERDE,1),('transporte',0,'Llega el Transporte',ORO)])
# ===== PASO 3 =====
esc('p3','PASO 3 · EL MAPA',[(None,0,'mapa_provincias')],[('mapa',1,'Abre el mapa del mundo',CRAFT),('capa',0,'Capa: Guerra de Facciones',VERDE,1),('color',0,'Color = quién manda',ORO)])
esc('p3_frente','LA REGLA QUE CASI NADIE SABE',[(None,0,'mapa_provincias2')],[('atacando',0,'Provincia que ATACAS',VERDE,1),('defendiendo',0,'Provincia que DEFIENDES',VERDE,1),('otra',0,'Cualquier otra: no cuenta',ROJO)],tam=32)
esc('p3_espadas','ESPADAS ROJAS = PELEA',[(None,0,'espadas_rojas'),('atacando',0,'puesto_avanzado_mapa')],[('rojo',0,'Espadas cruzadas en rojo',ROJO,1),('atacando',0,'Atacan ese puesto AHORA',ORO),('acción',0,'Ahí está la acción',VERDE)])
esc('p3_transporte','TRANSPORTE DE FACCIÓN',[(None,0,'carreta_transporte')],[('ciudad',0,'Está en tu ciudad',CRAFT),('frente',0,'Te lleva al frente',VERDE,1),('plata',0,'Precio: distancia + inventario',ORO),('puesto',0,'Equipo puesto, mochila vacía',VERDE)])
# ===== PASO 4 =====
S,E=cab('p4','PASO 4 · GANA PUNTOS')
for k,n in enumerate(('campamento_faccion','cofre_campamento','puesto_avanzado','pelea_amarilla','estandarte_batalla')):
    x=(60,340,620,200,480)[k];y=126 if k<3 else 286;fit(n,S+.5+k*.45,E,x,y,265,150);txt(str(k+1),S+.6+k*.45,E,x+6,y+6,40,34,'#ffe08a',7,True);son('pop',S+.5+k*.45,.4)
esc('p4_peq','1 · CAMPAMENTO PEQUEÑO',[(None,0,'campamento_faccion'),('cofre',0,'cofre_campamento')],[('bandidos',0,'Mata a los bandidos',ROJO),('cofre',0,'Abre el cofre del centro',CRAFT,1),('tres',0,'Bien con 2 o 3 personas',VERDE),('ruta',0,'Reaparecen: haz una ruta',ORO)])
esc('p4_gran','2 · CAMPAMENTO MEDIANO',[(None,0,'campamento_mediano'),('cofre',0,'cofre_campamento')],[('cinco',0,'× 5 suministros',VERDE,1),('grupo',0,'Necesitas grupo',ORO),('espanta',0,'Te pueden robar el cofre',ROJO)])
esc('p4_puesto','3 · PUESTO AVANZADO',[(None,0,'puesto_avanzado')],[('guardias',0,'Guardias y jefe',ROJO),('montura',0,'Bájate de la montura',ORO),('círculo',0,'Quédate en el círculo',CRAFT,1),('700',0,'Mínimo 700 de poder',ROJO),('cuatro',0,'Todo en T4: ya llegas',VERDE)],h=50)
S,E=esc('p4_kill','4 · DERRIBAR ENEMIGOS',[(None,0,'pelea_amarilla'),('roja',0,'grupo_faccion')],[('500',0,'AMARILLA: hasta 500',AMA),('1.500',0,'ROJA: hasta 1.500',ROJO)],h=72)
esc('p4_estandarte','5 · ESTANDARTE DE BATALLA',[(None,0,'estandarte_batalla')],[('conflicto',0,'En provincias en conflicto',ORO),('recoge',0,'Uno lo lleva',CRAFT),('protegen',0,'Los demás lo protegen',CRAFT),('puesto',0,'Hasta un puesto amigo',VERDE,1)])
S,E=cab('p4_grupo','NO VAYAS SOLO');fit('grupo_faccion',S+.15,E,36,130,540,300)
for w,t1,t2,y,c in (('4',"+4 %",'2 personas',150,ORO),('40','+40 %','20 personas',292,VERDE)): a=q('p4_grupo',w) if any(lim(p[0])==w for p in V['p4_grupo'][3]) else S+3;caja(a,E,592,y,332,128,c,3,entrada='derecha',dur=.35);tit(t1,a,E,600,y+18,316,54,False,'#6fe08a');txt(t2,a,E,600,y+86,316,20);son('pop',a,.45)
def sus(i):
    S,E=se(i);tit('SUSCRÍBETE',S,E,40,84,640,64);son('impacto',S,.35)
    for w_,n,t_,x in (('suscríbete','suscribirse','Suscríbete',190),('dale','me_gusta','Dale like',390)): a=q(i,w_);caja(a,E,x,176,170,180,CRAFT,3,entrada='golpe',dur=.3);img(n,a,E,x+40,188,90,4,entrada='golpe',dur=.35,late=.05,sombra=14);txt(t_,a,E,x+5,306,160,22);son('pop',a,.5)
    img('keider_avatar_recortado',S+.2,E,660,110,300,2,entrada='derecha',dur=.4,sombra=18);return S,E
sus('sub_mitad')
# ===== PASO 5 =====
S,E=cab('p5','PASO 5 · LAS HORAS');fit('horas_asedio',S+.15,E,36,130,540,300)
for w,t_,c,y,*fl in (('suministros','Todo genera SUMINISTROS',CRAFT,160),('ocho','8 recuentos al día',VERDE,232,1),('provincia','Provincia por provincia',ORO,304)): a=q('p5',w);cajat(t_,a,E,592,y,332,58,20,c,4,fill=bool(fl),entrada='derecha',dur=.35);son('pop',a,.4)
S,E=cab('p5_defiende','¿QUIÉN TIENE MÁS SUMINISTROS?',32);b=q('p5_defiende','ataca')
for a,t1,t2,t3,x,c,w in ((S+.3,'EL QUE DEFIENDE','Rechaza el ataque','Y ahora invade él',50,AZUL,'invadir'),(b,'EL QUE ATACA','Empieza el ASEDIO','a la fortaleza',490,ROJO,'fortaleza')):
    caja(a,E,x,132,420,110,c,3,fill=True,entrada='abajo',dur=.35);tit(t1,a,E,x+5,146,410,30);txt(t2,a,E,x+5,196,410,23);u=q('p5_defiende',w);txt(t3,u,E,x+5,412,410,20,'#ffe08a');son('impacto',a,.3)
fit('puesto_avanzado',S+.5,E,90,250,340,155);fit('asedio_fortaleza',b+.2,E,530,250,340,155)
esc('p5_asedio','EL ASEDIO',[(None,0,'asedio_fortaleza'),('martillos',0,'martillo_asedio'),('defienden',0,'asedio_fortaleza2'),('arcas',0,'arca_armas')],[('martillos',0,'Martillos: rompe o repara',CRAFT),('centro',0,'ATACA: gana en el centro',ROJO),('100',0,'DEFIENDE: barra al 100 %',AZUL),('arcas',0,'Arcas de armas = bonos',VERDE,1)] )
S,E=cab('p5_horas','HORAS DE ASEDIO',38)
ame=q('p5_horas','américa');eu=q('p5_horas','europa')
for a,x,t1,hs,c in ((ame,50,'SERVIDOR AMÉRICA',(('Perú · Colombia · Ecuador',('8:00','12:00','14:00','16:00','18:00','20:00','22:00','0:00')),('México (centro)',('7:00','11:00','13:00','15:00','17:00','19:00','21:00','23:00')),('Argentina',('10:00','14:00','16:00','18:00','20:00','22:00','0:00','2:00'))),VERDE),(eu,490,'SERVIDOR EUROPA',(('España',('2:00','10:00','14:00','16:00','18:00','20:00','22:00','0:00')),('Hora mundial (UTC)',('1:00','9:00','13:00','15:00','17:00','19:00','21:00','23:00'))),AZUL)):
    caja(a,E,x,122,420,320,c,3,entrada='abajo',dur=.35);tit(t1,a,E,x+5,136,410,24);son('impacto',a,.3)
    hh=88 if len(hs)==3 else 128
    for k,(p,l) in enumerate(hs):
        y=172+k*hh;txt(p,a+.2,E,x+10,y,400,17,'#ffe08a',5,True);t_=22 if len(hs)==3 else 25
        txt('  ·  '.join(l[:4]),a+.3,E,x+8,y+24,404,t_);txt('  ·  '.join(l[4:]),a+.3,E,x+8,y+24+t_*1.25,404,t_)
esc('p5_comprueba','MÍRALO EN TU MAPA',[(None,0,'horas_asedio')],[('desplegable',0,'Desplegable: horas de asedio',CRAFT,1),('hora',0,'Entra 1 hora antes',VERDE,1),('suministros',0,'Todos juntan suministros',ORO)])
esc('bandidos','ASALTO DE BANDIDOS',[(None,0,'asalto_bandidos'),('veinte',0,'cofre_fortaleza')],[('quince',0,'Aviso: 15 minutos antes',ORO),('caerleon',0,'Zonas rojas, junto a Caerleon',ROJO),('cuarenta',0,'40 min: suministros',CRAFT),('veinte',0,'20 min: cofres de fortaleza',VERDE,1)])
S,E=cab('bandidos_ojo','¡OJO: ZONA ROJA!',44);son('impacto',S,.4);img('zona_roja',S+.1,E,130,150,210,5,entrada='golpe',dur=.4,sombra=20,flota=4)
for w,t_,c,y,*fl in (('mueres','Si mueres, lo pierdes todo',ROJO,150,1),('gente','Ve con gente',VERDE,226),('barato','Lleva equipo barato',ORO,302)): a=q('bandidos_ojo',w);cajat(t_,a,E,400,y,470,64,25,c,4,fill=bool(fl),entrada='derecha',dur=.35);son('pop',a,.4)
# ===== PASO 6 =====
S,E=cab('p6','PASO 6 · TU GENTE');fit('grupo_faccion',S+.1,E,210,126,540,310)
S,E=esc('p6_chat','1 · EL CHAT DE FACCIÓN',[(None,0,'chat_faccion')],[('/faction',0,'/faction = toda la facción',VERDE,1),('/factionlocal',0,'/factionlocal = tu mapa',CRAFT),('atacan',0,'Dónde atacan y se reúnen',ORO),('sanador',0,'«Sanador busca grupo»',VERDE,1)])
esc('p6_abiertos','2 · GRUPOS ABIERTOS',[(None,0,'grupos_abiertos')],[('carreta',0,'En la carreta de tu ciudad',CRAFT),('eliges',0,'Elige un grupo',CRAFT),('lleva',0,'Te lleva con ellos',VERDE,1)])
S,E=esc('p6_discord','3 · EL DISCORD',[(None,0,'discord')],[('español',0,'Algunos en español',VERDE),('calendario',0,'Calendario de reuniones',CRAFT,1),('voz',0,'Alguien dirige por voz',CRAFT),('descripción',0,'ENLACES EN LA DESCRIPCIÓN',VERDE,1)])
# ===== PASO 7: BUILD =====
S,E=cab('p7','PASO 7 · LA BUILD');b=q('p7','¿por');caja(S+.2,E,60,136,270,270,VERDE,3,entrada='golpe',dur=.35);img('T8_2H_NATURESTAFF_HELL',S+.2,E,85,161,220,5,entrada='golpe',dur=.4,sombra=24,flota=5)
for w,n,t_,c,y,*fl in (('bastón',0,'BASTÓN DE INFORTUNIO',VERDE,136,1),('dos',0,'Sanador · arma de dos manos',CRAFT,208),('faltan',0,'Faltan los que curan',ORO,280),('cobras',0,'Tú también cobras puntos',VERDE,352)): a=q('p7',w,n);cajat(t_,a,E,370,y,540,62,25,c,4,fill=bool(fl),entrada='derecha',dur=.35);son('pop',a,.4)
W_='T8_2H_NATURESTAFF_HELL'
hab('b_q','Q · FLOR REJUVENECEDORA',W_,('SPELL_Rejuvenating_Flower','flor',0),'Flor rejuvenecedora',[('pisa',0,'El aliado que la pisa se cura',CRAFT),('tres',0,'3 segundos creciendo = cura mucho más',VERDE,1),('cuarenta',0,'Se abre a nivel 40',ORO),('rejuvenecimiento',0,'Antes: Rejuvenecimiento',ORO)])
a=q('b_q','rejuvenecimiento');img('SPELL_Rejuvenation',a,se('b_q')[1],868,338,48,7,entrada='golpe',dur=.3)
hab('b_w','W · CURA PURIFICADORA',W_,('SPELL_Cleanse_Heal','cura',0),'Cura purificadora',[('cura',1,'Cura a los aliados cercanos',CRAFT),('quita',0,'Les quita los controles',VERDE,1),('setenta',0,'Se abre a nivel 70',ORO),('protección',0,'Antes: Protección de la naturaleza (15)',ORO)])
a=q('b_w','protección');img('SPELL_Protection_of_Nature',a,se('b_w')[1],876,340,44,7,entrada='golpe',dur=.3)
hab('b_e','E · NATURALEZA ELEVADA',W_,('SPELL_Elevated_Nature','naturaleza',0),'Naturaleza elevada',[('diez',0,'Cura hasta a 10 aliados',VERDE,1),('mueves',0,'Te mueves mientras curas',CRAFT),('principio',0,'La tienes desde el principio',ORO),('caridad',0,'Pasiva: Caridad llena de adrenalina',CRAFT)])
a=q('b_e','caridad');img('SPELL_Adrenaline_Driven_Charity',a,se('b_e')[1],876,340,44,7,entrada='golpe',dur=.3)
hab('b_casco','CABEZA · CAPUCHA DE ASESINO','T8_HEAD_LEATHER_SET3',('SPELL_Meditation','meditación',0),'Meditación',[('recuperar',0,'Recuperas antes tus habilidades',VERDE,1),('mente',0,'Pasiva: Mente equilibrada',ORO)])
hab('b_pecho','PECHO · TÚNICA DE CLÉRIGO','T8_ARMOR_CLOTH_SET2',('SPELL_Everlasting_Spirit','espíritu',0),'Espíritu infinito',[('saltan',0,'Actívalo cuando te saltan',ROJO),('inmune',0,'INMUNE unos segundos',VERDE,1),('agresión',0,'Pasiva: Agresión (sube tu cura)',ORO)])
hab('b_botas','PIES · ZAPATOS DE MERCENARIO','T8_SHOES_LEATHER_SET1',('SPELL_Break_Free','libérate',0),'Libérate',[('corres',0,'Corres hacia donde señalas',CRAFT),('controles',0,'Te quitas los controles',VERDE,1),('mente',0,'Pasiva: Mente equilibrada',ORO)])
S,E=cab('b_capa','CAPA, COMIDA Y POCIÓN')
fila('b_capa',(('lymhurst',0,'T8_CAPEITEM_FW_LYMHURST','Capa de\nLymhurst',CRAFT,'Te da energía'),('tortilla',0,'T7_MEAL_OMELETTE','Tortilla\nde cerdo',CRAFT),('gigantismo',0,'T7_POTION_REVIVE','Poción de\ngigantismo',CRAFT),('energía',1,'T6_POTION_ENERGY','Poción de\nenergía',AZUL,'Si te secas')),E,h=250)
S,E=cab('b_precio','¿CUÁNTO CUESTA EN T4?');z=q('b_precio','capa')
fila('b_precio',(('bastón',0,'T4_2H_NATURESTAFF_HELL','Bastón',CRAFT,'9.300'),('capucha',0,'T4_HEAD_LEATHER_SET3','Capucha',CRAFT,'3.500'),('túnica',0,'T4_ARMOR_CLOTH_SET2','Túnica',CRAFT,'3.800'),('zapatos',0,'T4_SHOES_LEATHER_SET1','Zapatos',CRAFT,'4.900'),('capa',0,'T4_CAPEITEM_FW_LYMHURST','Capa',ROJO,'50.000')),E,y=124,h=200,ic=105,ti=17)
cajat('TODO: UNOS 22.000',q('b_precio','22.000'),z,250,350,460,64,32,VERDE,5,fill=True);cajat('Empieza con una capa normal',q('b_precio','empieza'),E,220,350,520,62,27,VERDE,5,fill=True);img('T4_CAPE',q('b_precio','empieza'),E,752,342,78,6,entrada='golpe',dur=.3)
esc('b_jugar','CÓMO SE JUEGA',[(None,0,'sanador_naturaleza')],[('detrás',0,'Detrás del que aguanta',CRAFT),('flores',0,'Flores ANTES de la pelea',VERDE),('guarda',0,'Guarda la E: grupo junto',VERDE,1),('túnica',0,'¿Te buscan? Túnica primero',ROJO),('zapatos',0,'Y zapatos para salir',ORO)],h=50)
S,E=cab('b_contra','TU PUNTO DÉBIL')
for w,n,ic,t_,x,c in (('matas',0,'T8_2H_NATURESTAFF_HELL','Solo, casi no matas',90,ORO),('ballestas',0,'T8_2H_CROSSBOWLARGE','Ballestas pesadas',500,ROJO)): a=q('b_contra',w,n);caja(a,E,x,136,370,240,c,3,entrada='abajo',dur=.35);img(ic,a,E,x+110,150,150,5,entrada='golpe',dur=.35,sombra=16,flota=3);txt(t_,a,E,x+5,322,360,24,CLARO,5,True);son('pop',a,.45)
cajat('Vuelve con los tuyos',q('b_contra','vuelve'),E,280,392,400,52,24,VERDE,5,fill=True)
# ===== PASO 8 =====
S,E=cab('p8','PASO 8 · GASTA TUS PUNTOS');fit('tienda_faccion',S+.15,E,36,130,540,300)
for k,(ic,t_) in enumerate((('T1_FACTION_FOREST_TOKEN_1','Corazones'),('T4_CAPEITEM_FW_LYMHURST_BP','Insignias'),('UNIQUE_LOOTCHEST_FACTIONCAMPAIGN_REWARD_FOREST_01','Cofre de hierro'))): a=q('p8','tres')+k*.35;caja(a,E,592,130+k*102,332,94,CRAFT,3,entrada='derecha',dur=.35);img(ic,a,E,606,138+k*102,78,5,entrada='golpe',dur=.3,sombra=10);txt(t_,a,E,690,162+k*102,226,23,CLARO,5,True);son('pop',a,.45)
S,E=cab('p8_corazon','CORAZONES = PLATA')
for k,(n,t_,p) in enumerate((('FOREST','Lymhurst','30.000'),('SWAMP','Thetford','29.000'),('MOUNTAIN','Fort Sterling','29.000'),('STEPPE','Bridgewatch','29.000'),('HIGHLAND','Martlock','25.000'))):
    a=S+.2+k*.25;x=46+k*176;caja(a,E,x,124,164,200,CRAFT,3,entrada='abajo',dur=.35);img(f'T1_FACTION_{n}_TOKEN_1',a,E,x+32,134,100,5,entrada='golpe',dur=.35,sombra=14,flota=3);txt(t_,a,E,x+4,242,156,16,CLARO,5,True);tit(p,q('p8_corazon','25.000'),E,x+4,276,156,28,False,'#6fe08a')
cajat('3.000 PUNTOS CADA UNO',q('p8_corazon','3.000'),E,60,346,410,60,25,ORO,5,fill=True);cajat('No necesitas rango',q('p8_corazon','rango'),E,490,346,410,60,25,VERDE,5,fill=True);txt('Precio medio en Europa: mira el de tu servidor',q('p8_corazon','25.000'),E,60,418,840,14)
S,E=cab('p8_insignia','COMPARA SIEMPRE');b=q('p8_insignia','siete')
caja(S+.2,E,60,128,410,200,CRAFT,3,entrada='izquierda',dur=.35);img('T4_CAPEITEM_FW_LYMHURST_BP',S+.2,E,76,146,120,5,entrada='golpe',dur=.35,sombra=14);txt('Insignia de capa T4',S+.2,E,200,146,262,19,CLARO,5,True);tit('400 pts',q('p8_insignia','400'),E,200,180,262,34);txt('Se vende por unos 5.000',q('p8_insignia','5.000'),E,200,232,262,18,'#ffe08a');txt('Lymhurst · Fort Sterling · Thetford',q('p8_insignia','lymhurst'),E,66,292,398,17)
caja(b,E,490,128,410,200,VERDE,3,entrada='derecha',dur=.35);txt('Con 3.000 puntos',b,E,495,142,400,19,CLARO,5,True);son('impacto',b,.35)
for y,ic,t_,p,c in ((176,'T4_CAPEITEM_FW_LYMHURST_BP','7 insignias','≈ 35.000','#6fe08a'),(250,'T1_FACTION_FOREST_TOKEN_1','1 corazón','≈ 30.000',CLARO)): img(ic,b,E,506,y,62,5,entrada='golpe',dur=.3);txt(t_,b,E,572,y+20,150,20);tit(p,b,E,722,y+14,172,30,False,c)
cajat('Martlock y Bridgewatch: gana el corazón',q('p8_insignia','martlock'),E,190,350,580,58,24,ORO,5,fill=True)
for k,n in enumerate(('MARTLOCK','BRIDGEWATCH')): img(f'T4_CAPEITEM_FW_{n}_BP',q('p8_insignia',n.lower()),E,(110,780)[k],344,70,5,entrada='golpe',dur=.3)
S,E=cab('p8_cofre','COFRE DE CAMPAÑA DE HIERRO',34);caja(S+.2,E,50,128,230,290,ORO,3,entrada='golpe',dur=.35);img('UNIQUE_LOOTCHEST_FACTIONCAMPAIGN_REWARD_FOREST_01',S+.2,E,70,140,190,5,entrada='golpe',dur=.4,sombra=20,flota=4);tit('9.000 pts',q('p8_cofre','9.000'),E,55,348,220,34)
for k,(w,n,ics,t1,t2,c) in enumerate((('tomos',0,('T7_SKILLBOOK_NONTRADABLE','T8_SKILLBOOK_NONTRADABLE'),'200.000 a 300.000','de fama en tomos',VERDE),('dos',0,('T4_SILVERBAG_NONTRADABLE','T4_SILVERBAG_NONTRADABLE'),'2 bolsas (o 3)','de unos 10.000 de plata',ORO),('recursos',0,('T6_ORE','T6_RUNE','TREASURE_RITUAL_RARITY3'),'Y además','recursos, runas y un tesoro',CRAFT))):
    a=q('p8_cofre',w,n);y=128+k*99;caja(a,E,300,y,610,92,c,3,entrada='derecha',dur=.35);son('pop',a,.45)
    for j,ic in enumerate(ics): img(ic,a,E,312+j*70,y+12,68,5,entrada='golpe',dur=.3,sombra=8)
    tit(t1,a,E,530,y+16,372,30,False,'#6fe08a' if c==VERDE else CLARO);txt(t2,a,E,530,y+56,372,18)
S,E=cab('p8_tomos','EL TRUCO DE LOS TOMOS');a=q('p8_tomos','ponte');b=q('p8_tomos','fama');c=q('p8_tomos','espada')
for u,x,ic,t1,co in ((a,60,'T8_MAIN_SWORD','1 · Ponte el arma',CRAFT),(b,355,'T8_SKILLBOOK_NONTRADABLE','2 · Usa el tomo',CRAFT),(c,650,'T8_MAIN_SWORD','3 · ¡Sube sin pelear!',VERDE)): caja(u,E,x,134,250,230,co,3,entrada='abajo',dur=.35);img(ic,u,E,x+50,146,150,5,entrada='golpe',dur=.35,sombra=16,flota=3);txt(t1,u,E,x+5,316,240,20,CLARO,5,True);son('pop',u,.45)
tit('+FAMA',c,E,690,268,180,36,False,'#6fe08a',7);cajat('La fama va a lo que lleves puesto',b,E,190,382,580,58,26,VERDE,5,fill=True)
S,E=cab('p8_cual','9.000 PUNTOS: ¿CUÁL?');a=q('p8_cual','corazones');b=q('p8_cual','cofre')
caja(a,E,50,130,420,220,CRAFT,3,entrada='izquierda',dur=.35);[img('T1_FACTION_FOREST_TOKEN_1',a+k*.12,E,72+k*128,140,120,5,entrada='golpe',dur=.35,sombra=14) for k in range(3)];txt('3 corazones',a,E,55,268,410,20,CLARO,5,True);tit('MÁS PLATA',a,E,55,298,410,34,False,'#ffe08a')
caja(b,E,490,130,420,220,VERDE,3,entrada='derecha',dur=.35);img('UNIQUE_LOOTCHEST_FACTIONCAMPAIGN_REWARD_FOREST_01',b,E,560,140,120,5,entrada='golpe',dur=.35,sombra=14);img('T8_SKILLBOOK_NONTRADABLE',b,E,720,140,120,5,entrada='golpe',dur=.35,sombra=14);txt('1 cofre de hierro',b,E,495,268,410,20,CLARO,5,True);tit('FAMA + PLATA',b,E,495,298,410,34,False,'#6fe08a')
son('pop',a,.45);son('pop',b,.45);cajat('¿Empiezas? Ve por el cofre',q('p8_cual','empezando'),E,220,372,520,62,28,VERDE,5,fill=True)
S,E=cab('p8_campana','COFRES DE CAMPAÑA: GRATIS',34)
fila('p8_campana',tuple((w,0,f'UNIQUE_LOOTCHEST_FACTIONCAMPAIGN_REWARD_FOREST_0{k+1}',t_,c,w) for k,(w,t_,c) in enumerate((('25.000','Hierro',NEG),('50.000','Bronce','#c98046'),('75.000','Plata','#c9d2dc'),('100.000','Oro',ORO)))),E,y=124,h=226,ic=130)
cajat('Una campaña = 4 semanas',S+1,E,60,368,410,58,24,CRAFT,5);cajat('Solo con Premium comprado',q('p8_campana','premium'),E,490,368,410,58,24,ROJO,5,fill=True)
S,E=cab('p8_diario','PREMIO DE CADA DÍA');fit('campana_rangos',S+.15,E,36,130,540,300)
for k,w in enumerate(('1.250','2.500','5.000')): a=q('p8_diario',w);cajat(f'{w} pts = +{w}\nde reputación',a,E,592,130+k*74,332,68,18,CRAFT,4,entrada='derecha',dur=.35);son('pop',a,.4)
cajat('MÁS RANGO = MÁS PUNTOS',q('p8_diario','rango'),E,592,356,332,66,20,VERDE,4,fill=True)
# ===== CIERRE =====
S,E=cab('errores','4 ERRORES',44);son('impacto',S,.3)
for k,(w_,n,t_,ic) in enumerate((('uno',0,'Provincia que no está en conflicto','T8_2H_TOOL_SIEGEHAMMER'),('dos',0,'Menos de 700 de poder de objeto','T4_ARMOR_CLOTH_SET2'),('tres',0,'Zona roja con tu mejor equipo','zona_roja'),('cuatro',1,'No gastar nunca los puntos','T1_FACTION_FOREST_TOKEN_1'))): a=q('errores',w_,n);y=124+k*78;caja(a,E,150,y,660,70,ROJO,3,entrada='izquierda',dur=.3);tit(str(k+1),a,E,166,y+12,54,40,False,'#ff6a5c');txt(t_,a,E,222,y+21,500,23);img(ic,a,E,732,y+6,58,5,entrada='golpe',dur=.3);son('pop',a,.5)
S,E=cab('plan','TU PLAN PARA HOY',42);son('impacto',S,.3)
for k,(w_,n,ic,t1) in enumerate((('alístate',0,'T8_CAPEITEM_FW_LYMHURST','Alístate\ny márcate'),('hora',0,'T8_2H_TOOL_SIEGEHAMMER','1 hora antes\ndel asedio'),('sanador',0,'T8_2H_NATURESTAFF_HELL','«Sanador\nbusca grupo»'),('amarilla',0,'zona_amarilla','Zona\namarilla'),('9.000',0,'UNIQUE_LOOTCHEST_FACTIONCAMPAIGN_REWARD_FOREST_01','Abre tu\ncofre'))): a=q('plan',w_,n);x=42+k*177;caja(a,E,x,132,168,270,CRAFT,3,entrada='abajo',dur=.3);tit(str(k+1),a,E,x+5,142,158,34);img(ic,a,E,x+29,190,110,5,entrada='golpe',dur=.3,sombra=12);txt(t1,a,E,x+4,322,160,18,CLARO,5,True);son('pop',a,.45)
S,E=cab('cierre','¿DE QUÉ FACCIÓN ERES?',46)
for k,n in enumerate(('MARTLOCK','LYMHURST','FORTSTERLING','BRIDGEWATCH','THETFORD','CAERLEON')): caja(S+.2+k*.12,E,48+k*146,150,136,136,CRAFT,3,entrada='golpe',dur=.3);img('T8_CAPEITEM_FW_'+n,S+.2+k*.12,E,61+k*146,163,110,5,entrada='golpe',dur=.35,sombra=14,flota=3)
img('comentar',S+.8,E,430,310,100,6,entrada='golpe',dur=.35,late=.05)
sus('cierre_sub')
t=0
while t<TOTAL-1: add(tipo='audio',src=media('musica_epica_75s.wav'),ini=t,fin=min(t+73.9,TOTAL),vol=.07,capa=13);t+=73.4
for l in L:
    if l.get('fx') and not l['fx'].get('entrada',1): l['fx'].pop('entrada');l['fx'].pop('dur',None)
L.sort(key=lambda x:x['ini'])
json.dump(L,open(OUT+'/extras.json','w'),ensure_ascii=False,indent=0)
json.dump({'lines':[],'words':[],'total':round(TOTAL,1),'ancho':960,'alto':540},open(OUT+'/cfg.json','w'));open(OUT+'/ajustes.json','w').write('{}')
json.dump({i:[round(v[0],2),round(v[1],2)] for i,v in V.items()},open('tiempos.json','w'),indent=0)
print(len(L),'capas',round(TOTAL,1),'s')

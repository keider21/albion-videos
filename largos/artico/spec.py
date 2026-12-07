import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor'))
from kit import *
WEP='T8_2H_FROSTSTAFF_CRYSTAL'
BRAND='ALBION ONLINE · BASTÓN ÁRTICO'
LINES=[
("hook1","El Bastón ártico congela, se teletransporta con la Nova helada y casi no tiene cruces malos en duelos. Es el mago de hielo más flexible de Albion."),
("hook2","Te enseño tres builds, PvP en solitario, grupo y mazmorras, el combo, los errores y contra qué armas gana o pierde."),
("base1","Primero, lo básico. Es un bastón de dos manos de hielo. Su Q puede ser Congelamiento, un proyectil que ralentiza, Fragmento de hielo, un impacto en área, o Ola helada."),
("base2","La W te da herramientas distintas: Nova helada te teletransporta y suelta una explosión, Rayo de hielo es un canal continuo, Lanza de hielo atraviesa en línea, y Obelisco glacial sube el daño de tu zona."),
("base3","La E, Descarga ártica: canalizas y lanzas carámbanos en la dirección que apuntas, uno tras otro. Es tu daño sostenido."),
("base4","Regla de oro: cada ciertos hechizos, tu siguiente ataque básico inmoviliza. Guárdalo para quien intenta huir."),
("pvp0","Variante uno: PvP en solitario. Es la build de controlar y rematar."),
("pvp1","En el arma: Q Congelamiento, W Nova helada, E Descarga ártica, y de pasiva Congelado, que inmoviliza con el ataque básico."),
("pvp2","En la cabeza, Hábito de druida. En el pecho, Túnica de escamas feéricas, la más usada con este bastón en los últimos veintiocho días."),
("pvp3","En los pies, Zapatos de acechador. Y la capa de Lymhurst."),
("pvp4","Comida: guiso de anguila. Poción: curación mayor."),
("pvp5","El combo. Uno: Congelamiento para ralentizarlo. Dos: ataque básico para inmovilizarlo con Congelado."),
("pvp6","Tres: Descarga ártica para el daño sostenido. Cuatro: Nova helada para escapar o para entrar de nuevo."),
("pvp7","Dónde usarla: mundo abierto, mazmorras corruptas y zonas rojas, con equipo de nivel cuatro o cinco."),
("pve0","Variante dos: grupo. Aquí el bastón aporta área y control."),
("pve1","Cambias la Q a Fragmento de hielo, para pegar en área, y la W a Obelisco glacial, que sube el daño y la velocidad de tu zona."),
("pve2","Cabeza: Hábito de pureza. Pecho: Túnica de escamas feéricas. Pies: Sandalias de pureza. Capa de Contrabandista."),
("pve3","Comida: guiso de ternera. Poción: gigantismo mayor."),
("pve4","La clave: pon el Obelisco antes de la pelea, y luego Fragmento de hielo sobre el grupo enemigo, con Descarga ártica cuando se amontonen."),
("pve5","Dónde: pequeños grupos de PvP y capturas, con equipo de nivel cuatro o cinco en zonas amarillas y rojas."),
("esc0","Variante tres: mazmorras. Para limpiar grupos de bichos con control."),
("esc1","Q Ola helada, W Rayo de hielo, E Descarga ártica, y de pasiva Atacante agresivo."),
("esc2","Cabeza: Casco real. Pecho: Túnica de escamas feéricas. Pies: Zapatos de acechador. Capa de Contrabandista."),
("esc3","Comida: tortilla de cerdo. Poción: curación mayor."),
("esc4","Cómo se juega. Ola helada para empujar y ralentizar, Rayo de hielo para dañar al más fuerte, y Descarga ártica para el resto."),
("esc5","Dónde: mazmorras de solitario y grupo, con nivel cuatro o cinco en zonas verdes y azules."),
("err1","Errores comunes. Primero: usar la Nova helada para entrar en vez de para escapar, y quedarte sin salida."),
("err2","Segundo: canalizar Descarga ártica cuando hay un enemigo que te puede aturdir."),
("err3","Tercero: gastar todo el control y no tener con qué inmovilizar a quien huye."),
("err4","Cuarto: poner el Obelisco en un sitio donde tu equipo no va a pelear."),
("vs1","¿Y contra qué armas? Según los datos de duelos en solitario del último mes, a igual poder de objeto, el Bastón ártico apenas tiene cruces malos. Los peores son el Arco Cruzacielos, con un treinta y nueve por ciento de victorias, y el Bastón de Caminallamas, con cuarenta."),
("vs2","Son armas de rango que te pegan antes de que cierres distancia."),
("vs3","En cambio, gana a la Gran hacha, hasta un sesenta y uno por ciento, a los Concedemuertes, hasta un sesenta y dos, al Bastón arcano, a la Daga y al Hacha de guerra."),
("vs4","Contra los arcos, no pelees de frente: usa la Nova helada para meterte a su lado y el ataque básico para inmovilizarlos."),
("fin1","Resumen: para empezar, la de mazmorras, porque con piezas sencillas ya controlas y haces plata."),
("fin2","¿Qué arma quieres que analice así en el próximo vídeo largo? Déjamelo en los comentarios y suscríbete."),
]
SECTIONS=[list(s) for s in SECTIONS]
for s in SECTIONS:
    if s[0]=='pvp': s[1]='VARIANTE 1 · <b>PvP SOLO</b>'
    if s[0]=='pve': s[1]='VARIANTE 2 · <b>GRUPO</b>';s[5]='GRUPO'
    if s[0]=='esc': s[1]='VARIANTE 3 · <b>MAZMORRAS</b>';s[5]='MAZMORRAS'
T='T8_'
DRUID=T+'HEAD_CLOTH_KEEPER';FEY=T+'ARMOR_CLOTH_FEY';STALK=T+'SHOES_LEATHER_MORGANA';LYM=T+'CAPEITEM_FW_LYMHURST'
PUREC=T+'HEAD_CLOTH_AVALON';PURES=T+'SHOES_CLOTH_AVALON';SMU=T+'CAPEITEM_SMUGGLER';ROYH=T+'HEAD_PLATE_ROYAL'
SCENES={
'hook1':R(C(item(WEP,'Bastón ártico','MAGO DE HIELO',kw='artico',size=150)),C(chip('Congela y ralentiza','bl',kw='congela'),chip('Nova helada: teletransporte','ok',kw='nova'),chip('Casi sin cruces malos','gd',kw='cruces'))),
'hook2':C(big('<span class="g">3 BUILDS</span> completas',kw='tres'),R(chip('Solo','ko',kw='solitario'),chip('Grupo','gd',kw='grupo'),chip('Mazmorras','ok',kw='mazmorras'))),
'base1':R(bigsp('Frostbite','Q · CONGELAMIENTO',kw='congelamiento'),C(chip('Proyectil que ralentiza','bl',kw='ralentiza'),spell('Ice Shard','Fragmento: área','ko',kw='fragmento'),spell('Frozen Surge','Ola helada','ok',kw='ola'))),
'base2':R(bigsp('Frost Nova','NOVA HELADA',kw='nova'),bigsp('Frost Beam','RAYO DE HIELO',kw='rayo'),bigsp('Frost Lance','LANZA DE HIELO',kw='lanza'),bigsp('Glacial Obelisk','OBELISCO',kw='obelisco')),
'base3':R(bigsp('Arctic Volley','E · DESCARGA ÁRTICA',kw='descarga'),C(chip('Canalizas','bl',kw='canalizas'),chip('Carámbanos uno tras otro','ko',kw='carambanos'),chip('Daño sostenido','gd',kw='sostenido'))),
'base4':C(big('REGLA DE ORO',kw='regla'),chip('Cada ciertos hechizos: ataque que inmoviliza','ok',kw='siguiente',fs=20),chip('Guárdalo para quien huye','gd',kw='guardalo',fs=20)),
'pvp0':C(big('VARIANTE 1',kw='variante'),chip('PvP en solitario','ko',kw='pvp',fs=22),big2('Controla y <span class="r">remata</span>',kw='controlar',a='up')),
'pvp1':R(bigsp('Frostbite','Q',kw='q'),bigsp('Frost Nova','W',kw='w'),bigsp('Arctic Volley','E',kw='e'),bigsp('Frost','PASIVA · CONGELADO',kw='congelado')),
'pvp2':R(item(DRUID,'Hábito de druida','CABEZA',kw='druida',size=100),item(FEY,'Túnica de escamas feéricas','PECHO',kw='tunica',size=100),C(chip('La más usada en 28 días','gd',kw='usada'))),
'pvp3':R(item(STALK,'Zapatos de acechador','BOTAS',kw='zapatos',size=95),item(LYM,'Capa de Lymhurst','CAPA',kw='capa',size=95)),
'pvp4':R(item('T8_MEAL_STEW_FISH','Guiso de anguila','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'pvp5':C(big2('EL COMBO',kw='combo'),keys([('1','Frostbite','RALENTIZA','congelamiento'),('2','Frost','INMOVILIZA','basico')],kw='')),
'pvp6':C(big2('EL COMBO',kw='tres'),keys([('3','Arctic Volley','DESCARGA','descarga'),('4','Frost Nova','ESCAPA / ENTRA','nova')],kw='')),
'pvp7':C(R(zone('amarilla',OK,'Nivel 4-5',kw='cuatro'),zone('roja',OK,'Nivel 4-5',kw='rojas')),R(chip('Mundo abierto','ko',kw='mundo',a='up'),chip('Mazmorras corruptas','gd',kw='corruptas',a='up'))),
'pve0':C(big('VARIANTE 2',kw='variante'),chip('Grupo','gd',kw='grupo',fs=22),big2('Área y <span class="b">control</span>',kw='area',a='up')),
'pve1':R(bigsp('Ice Shard','Q · FRAGMENTO',kw='fragmento'),bigsp('Glacial Obelisk','W · OBELISCO',kw='obelisco'),C(chip('Sube el daño de tu zona','ok',kw='sube'))),
'pve2':R(item(PUREC,'Hábito de pureza','CABEZA',kw='habito',size=90),item(FEY,'Túnica de escamas feéricas','PECHO',kw='tunica',size=90),item(PURES,'Sandalias de pureza','BOTAS',kw='sandalias',size=90),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=90)),
'pve3':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T7_POTION_REVIVE','Poción de gigantismo mayor','POCIÓN',kw='pocion')),
'pve4':C(big2('LA CLAVE',kw='clave'),keys([('1','Glacial Obelisk','ANTES','obelisco'),('2','Ice Shard','FRAGMENTO','fragmento'),('3','Arctic Volley','DESCARGA','descarga')],kw='')),
'pve5':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('Pequeños grupos y capturas','gd',kw='pequenos',a='up')),
'esc0':C(big('VARIANTE 3',kw='variante'),chip('Mazmorras','ok',kw='mazmorras',fs=22),big2('Limpia con <span class="b">control</span>',kw='limpiar',a='up')),
'esc1':R(bigsp('Frozen Surge','Q · OLA HELADA',kw='ola'),bigsp('Frost Beam','W · RAYO',kw='rayo'),bigsp('Arctic Volley','E',kw='e'),bigsp('Aggressive Caster','PASIVA',kw='atacante')),
'esc2':R(item(ROYH,'Casco real','CABEZA',kw='casco',size=90),item(FEY,'Túnica de escamas feéricas','PECHO',kw='pecho',size=90),item(STALK,'Zapatos de acechador','BOTAS',kw='pies',size=90),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=90)),
'esc3':R(item('T7_MEAL_OMELETTE','Tortilla de cerdo','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'esc4':C(big2('CÓMO SE JUEGA',kw='juega'),keys([('1','Frozen Surge','EMPUJA','ola'),('2','Frost Beam','AL FUERTE','rayo'),('3','Arctic Volley','EL RESTO','descarga')],kw='')),
'esc5':C(R(zone('verde',OK,'Nivel 4-5',kw='verdes'),zone('azul',OK,'Nivel 4-5',kw='azules')),chip('Mazmorras solo y en grupo','ok',kw='mazmorras',a='up')),
'err1':C(big('ERRORES <span class="r">COMUNES</span>',kw='errores'),chip('1 · Nova para entrar, no para escapar','ko',kw='primero',a='up'),chip('Te quedas sin salida','gd',kw='salida',a='up')),
'err2':C(chip('2 · Canalizar con un aturdidor cerca','ko',kw='segundo',fs=22),chip('Te cortan la Descarga','gd',kw='aturdirte',a='up')),
'err3':C(chip('3 · Gastar todo el control','ko',kw='tercero',fs=22),chip('Guarda algo para quien huye','ok',kw='huye',a='up')),
'err4':C(chip('4 · Obelisco mal puesto','ko',kw='cuarto',fs=22),chip('Donde tu equipo pelea','ok',kw='pelear',a='up')),
'vs1':C(big2('¿Contra qué armas <span class="r">sufre</span>?',kw='armas'),chip('Duelos en solitario · último mes · igual poder de objeto · albionfreemarket.com','bl',kw='segun',fs=12,a='up'),R(vs('T8_2H_BOW_CRYSTAL','Arco Cruzacielos','39 %','lose',kw='cruzacielos'),vs('T8_MAIN_FIRESTAFF_CRYSTAL','Caminallamas','40 %','lose',kw='caminallamas'),nw=True)),
'vs2':C(R(chip('Armas de rango','ko',kw='rango'),chip('Te pegan antes de llegar','ko',kw='pegan'),chip('39 - 40 % de victorias','gd',kw='treinta'))),
'vs3':C(big2('Le <span class="v">gana</span> a...',kw='cambio'),R(vs('T8_2H_AXE','Gran hacha','61 %','win',kw='gran'),vs('T8_2H_DUALSICKLE_UNDEAD','Concedemuertes','62 %','win',kw='concedemuertes'),vs('T8_MAIN_ARCANESTAFF','Bastón arcano','60 %','win',kw='arcano'),vs('T8_MAIN_DAGGER','Daga','60 %','win',kw='daga'),vs('T8_MAIN_AXE','Hacha de guerra','57 %','win',kw='hacha'),nw=True)),
'vs4':C(chip('No pelees de frente contra arcos','ko',kw='pelees',fs=22),chip('Nova helada: métete a su lado','bl',kw='nova',a='up'),chip('Ataque básico: inmovilízalos','ok',kw='inmovilizarlos',a='up')),
'fin1':C(big('La más sencilla: <span class="g">MAZMORRAS</span>',kw='sencilla',c='big2'),R(item(ROYH,'','',kw='piezas',size=80),item(FEY,'','',kw='',size=80),item(STALK,'','',kw='',size=80)),chip('Controlas y haces plata','ok',kw='plata',a='up')),
'fin2':C(big2('¿Qué arma <span class="g">analizo</span> después?',kw='arma'),chip('Déjalo en los comentarios','gd',kw='comentarios',fs=22,a='up'),chip('Suscríbete','ko',kw='suscribete',fs=24)),
}
def PG(title,items,note):return {'title':title,'items':items,'note':note}
PANEL={
'pvp':PG('PvP EN SOLITARIO',[[WEP,'ARMA'],['Frostbite','Q',1],['Frost Nova','W',1],['Arctic Volley','E',1],[DRUID,'CABEZA'],[FEY,'PECHO'],[STALK,'BOTAS'],[LYM,'CAPA'],['T8_MEAL_STEW_FISH','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'pve':PG('GRUPO',[[WEP,'ARMA'],['Ice Shard','Q',1],['Glacial Obelisk','W',1],['Arctic Volley','E',1],[PUREC,'CABEZA'],[FEY,'PECHO'],[PURES,'BOTAS'],[SMU,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T7_POTION_REVIVE','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'esc':PG('MAZMORRAS',[[WEP,'ARMA'],['Frozen Surge','Q',1],['Frost Beam','W',1],['Arctic Volley','E',1],[ROYH,'CABEZA'],[FEY,'PECHO'],[STALK,'BOTAS'],[SMU,'CAPA'],['T7_MEAL_OMELETTE','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Verdes y azules con nivel 4-5'),
'base':PG('BASTÓN ÁRTICO',[[WEP,'ARMA'],['Frostbite','Q',1],['Frost Nova','W',1],['Arctic Volley','E',1]],'Congelado: el ataque inmoviliza'),
}
MINI=dict(c1='#0f4a7a',c2='#04182c',g='rgba(90,200,255,.55)',top='3 BUILDS · SOLO · GRUPO · MAZMORRAS',weapon=WEP,
 left=[('SPELL_Frostbite','RALENTIZA','#7fd8ff'),('SPELL_Frost','INMOVILIZA','#ffd23f')],
 right=[('SPELL_Arctic_Volley','DESCARGA','#6fc3ff'),('SPELL_Frost_Nova','ESCAPA','#a0ffe8')],
 text='CONGELA Y <span>ESCAPA</span>',fs=124)
PUB=dict(title='CONGELA Y ESCAPA ❄️ | Bastón ártico: 3 Builds PvP, Grupo y Mazmorras | Albion Online',
 desc='El Bastón ártico congela, inmoviliza y casi no tiene cruces malos en duelos. Te enseño 3 builds (PvP en solitario, grupo y mazmorras), el combo, los errores más comunes y contra qué armas ganas o pierdes.',
 base='Cómo funciona el Bastón ártico',pvp='PvP en solitario',pve='Grupo',esc='Mazmorras',
 fuentes='datos del juego (ao-bin-dumps) y albionfreemarket.com (equipo más usado y duelos en solitario); las variantes de grupo y mazmorras son adaptaciones',
 tags='#AlbionOnline #Albion #BuildAlbion #BastonArtico #AlbionPvP #GuiaAlbion')

import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor'))
from kit import *
WEP='T8_MAIN_AXE'
BRAND='ALBION ONLINE · HACHA DE GUERRA'
LINES=[
("hook1","El Hacha de guerra es el arma de los que quieren pelear de cerca sin miedo: tu daño se acumula con cada golpe, Carrera de batalla te cura al aterrizar y Aumento de adrenalina te pone a mil."),
("hook2","Te enseño tres builds, PvP en solitario, grupo pequeño y farmeo en mazmorras, el combo, los errores y contra qué armas gana o pierde."),
("base1","Primero, lo básico. Es un hacha de una mano, y se usa con la antorcha. Su Q, Golpe desgarrador, golpea y aplica una carga de sangrado; cada carga hace más daño. También puedes elegir Vuelta desgarradora, un giro en área, o Furia desgarradora, un combo de dos golpes."),
("base2","La W cambia según el momento: Corte mortal baja la resistencia del enemigo, Aumento de adrenalina sube tu daño y tu velocidad, Carrera de batalla te lanza y te cura si aterrizas cerca de un enemigo, y Cuchillas enfurecidas te rodean con daño mágico."),
("base3","Y la E, Bandido de sangre: dos habilidades en una, primero lanzas un hacha y luego te lanzas hacia el enemigo. Es tu herramienta para entrar o para rematar."),
("base4","Regla de oro: no sueltes todo de golpe. Aplica las cargas de sangrado antes de usar el Corte mortal, y guarda la Carrera de batalla para curarte."),
("pvp0","Variante uno: PvP en solitario. Es la build de pelear sin soltar al enemigo."),
("pvp1","En el arma: Q Golpe desgarrador, W Carrera de batalla, E Bandido de sangre, y de pasiva Drenar sangre, que te roba vida con cada golpe. En la otra mano, la Antorcha."),
("pvp2","En la cabeza, Casco de guardián. En el pecho, Chaqueta de mercenario, la más usada con esta hacha en los últimos veintiocho días."),
("pvp3","En los pies, Botas de soldado. Y una capa de ciudad, la de Lymhurst."),
("pvp4","Comida: guiso de ternera. Poción: curación mayor."),
("pvp5","El combo. Uno: Bandido de sangre para entrar con el hacha lanzada. Dos: Golpe desgarrador para poner la primera carga."),
("pvp6","Tres: Carrera de batalla para curarte y pegarte a él. Cuatro: ataques básicos con Drenar sangre para ir ganando vida."),
("pvp7","Dónde usarla: mundo abierto, mazmorras corruptas y zonas rojas, con equipo de nivel cuatro o cinco."),
("pve0","Variante dos: grupo pequeño. Aquí el hacha es la que se mete al medio."),
("pve1","Cambias la Q a Vuelta desgarradora, para dañar a varios, y la W a Corte mortal, para bajar su resistencia al daño."),
("pve2","Cabeza: Capucha de cazador. Pecho: Chaqueta de mercenario. Pies: Botas de soldado, y la Antorcha."),
("pve3","Comida: guiso de ternera. Poción: gigantismo mayor."),
("pve4","La clave: Corte mortal primero, para que todo tu equipo pegue más fuerte, y luego Vuelta desgarradora en el grupo."),
("pve5","Dónde: pequeños grupos de PvP y capturas, con equipo de nivel cuatro o cinco en zonas amarillas y rojas."),
("esc0","Variante tres: farmeo en mazmorras. Para limpiar grupos de bichos rápido."),
("esc1","Q Furia desgarradora, W Cuchillas enfurecidas, E Bandido de sangre, y de pasiva Defensa aumentada."),
("esc2","Cabeza: Capucha de mercenario. Pecho: Chaqueta de mercenario. Pies: Botas de soldado. Y la Antorcha."),
("esc3","Comida: tortilla de cerdo. Poción: curación mayor."),
("esc4","Cómo se juega. Furia desgarradora en el grupo, Cuchillas enfurecidas para el daño constante alrededor, y el Bandido de sangre para saltar al siguiente."),
("esc5","Dónde: mazmorras de solitario y grupo, con nivel cuatro o cinco en zonas verdes y azules."),
("err1","Errores comunes. Primero: usar la Carrera de batalla sin enemigos cerca, porque solo te cura si aterrizas junto a uno."),
("err2","Segundo: olvidar la Antorcha. Sin ella pierdes mucha presión."),
("err3","Tercero: pelear contra armas de lanza de frente. Pierdes mucho."),
("err4","Cuarto: gastar todas las habilidades a la vez y quedarte sin escape."),
("vs1","¿Y contra qué armas? Según los datos de duelos en solitario del último mes, a igual poder de objeto, el Hacha de guerra sufre contra la Pica, la Lanza de trinidad, el Bastón de fuego incontrolable, el Bastón infernal, el Gran martillo, la Calavera maldita y el Invocador de luz."),
("vs2","Casi siempre entre veintiocho y treinta y tres por ciento de victorias. Son armas de lanza o de control que te frenan antes de llegar."),
("vs3","En cambio, gana muchísimo al Arco de lamentaciones, hasta un sesenta y ocho por ciento, y también al Romperreinos, a la Guadaña de almas, al Perforador de niebla y al Colmillo demoníaco."),
("vs4","Contra las que te ganan, acércate con la Carrera de batalla cuando hayan gastado su control, y no persigas a pie."),
("fin1","Resumen: para empezar, la de farmeo, porque con piezas baratas ya limpias mazmorras y sacas plata."),
("fin2","¿Qué arma quieres que analice así en el próximo vídeo largo? Déjamelo en los comentarios y suscríbete."),
]
SECTIONS=[list(s) for s in SECTIONS]
for s in SECTIONS:
    if s[0]=='pvp': s[1]='VARIANTE 1 · <b>PvP SOLO</b>'
    if s[0]=='pve': s[1]='VARIANTE 2 · <b>GRUPO PEQUEÑO</b>';s[5]='GRUPO'
    if s[0]=='esc': s[1]='VARIANTE 3 · <b>FARMEO</b>';s[5]='FARMEO'
T='T8_'
TORCH=T+'OFF_TORCH';GUARD=T+'HEAD_PLATE_SET3';MJ=T+'ARMOR_LEATHER_SET1';SOL=T+'SHOES_PLATE_SET1';CAPE=T+'CAPEITEM_FW_LYMHURST'
HHOOD=T+'HEAD_LEATHER_SET2';MHOOD=T+'HEAD_LEATHER_SET1'
SCENES={
'hook1':R(C(item(WEP,'Hacha de guerra','PELEA DE CERCA',kw='hacha',size=150)),C(chip('Daño que se acumula','ko',kw='acumula'),chip('Carrera de batalla cura','ok',kw='carrera'),chip('Adrenalina: más daño','gd',kw='adrenalina'))),
'hook2':C(big('<span class="g">3 BUILDS</span> completas',kw='tres'),R(chip('Solo','ko',kw='solitario'),chip('Grupo pequeño','gd',kw='grupo'),chip('Farmeo','ok',kw='farmeo'))),
'base1':R(bigsp('Rending Strike','Q · GOLPE DESGARRADOR',kw='golpe'),C(chip('Aplica sangrado','ko',kw='sangrado'),chip('Cada carga: más daño','gd',kw='carga'),spell('Rending Spin','Vuelta: giro en área','bl',kw='vuelta'),spell('Rending Rage','Furia: combo de 2','ok',kw='furia'))),
'base2':R(bigsp('Deadly Chop','CORTE MORTAL',kw='corte'),bigsp('Adrenaline Boost','ADRENALINA',kw='adrenalina'),bigsp('Battle Rush','CARRERA DE BATALLA',kw='carrera'),bigsp('Raging Blades','CUCHILLAS',kw='cuchillas')),
'base3':R(bigsp('Blood Bandit','E · BANDIDO DE SANGRE',kw='bandido'),C(chip('Primero lanzas un hacha','ko',kw='lanzas'),chip('Luego te lanzas al enemigo','gd',kw='luego'),chip('Para entrar o rematar','ok',kw='rematar'))),
'base4':C(big('REGLA DE ORO',kw='regla'),chip('Cargas antes del Corte mortal','ok',kw='aplica',fs=22),chip('Carrera de batalla: guárdala para curarte','gd',kw='guarda',fs=18)),
'pvp0':C(big('VARIANTE 1',kw='variante'),chip('PvP en solitario','ko',kw='pvp',fs=22),big2('Pelea <span class="r">sin soltarlo</span>',kw='pelear',a='up')),
'pvp1':R(bigsp('Rending Strike','Q',kw='q'),bigsp('Battle Rush','W',kw='w'),bigsp('Blood Bandit','E',kw='e'),bigsp('Life Leech','PASIVA · DRENAR',kw='drenar'),item(TORCH,'Antorcha','OTRA MANO',kw='antorcha',size=90)),
'pvp2':R(item(GUARD,'Casco de guardián','CABEZA',kw='casco',size=100),item(MJ,'Chaqueta de mercenario','PECHO',kw='chaqueta',size=100),C(chip('La más usada en 28 días','gd',kw='usada'))),
'pvp3':R(item(SOL,'Botas de soldado','BOTAS',kw='botas',size=95),item(CAPE,'Capa de Lymhurst','CAPA',kw='capa',size=95)),
'pvp4':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'pvp5':C(big2('EL COMBO',kw='combo'),keys([('1','Blood Bandit','ENTRA','bandido'),('2','Rending Strike','CARGA','golpe')],kw='')),
'pvp6':C(big2('EL COMBO',kw='tres'),keys([('3','Battle Rush','CURA','carrera'),('4','Life Leech','BÁSICOS','basicos')],kw=''),chip('Ganando vida','ok',kw='vida')),
'pvp7':C(R(zone('amarilla',OK,'Nivel 4-5',kw='cuatro'),zone('roja',OK,'Nivel 4-5',kw='rojas')),R(chip('Mundo abierto','ko',kw='mundo',a='up'),chip('Mazmorras corruptas','gd',kw='corruptas',a='up'))),
'pve0':C(big('VARIANTE 2',kw='variante'),chip('Grupo pequeño','gd',kw='grupo',fs=22),big2('Se mete al <span class="g">medio</span>',kw='medio',a='up')),
'pve1':R(bigsp('Rending Spin','Q · VUELTA',kw='vuelta'),bigsp('Deadly Chop','W · CORTE MORTAL',kw='corte'),C(chip('Daño en área','ko',kw='varios'),chip('Baja su resistencia','bl',kw='resistencia'))),
'pve2':R(item(HHOOD,'Capucha de cazador','CABEZA',kw='capucha',size=90),item(MJ,'Chaqueta de mercenario','PECHO',kw='chaqueta',size=90),item(SOL,'Botas de soldado','BOTAS',kw='botas',size=90),item(TORCH,'Antorcha','OTRA MANO',kw='antorcha',size=90)),
'pve3':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T7_POTION_REVIVE','Poción de gigantismo mayor','POCIÓN',kw='pocion')),
'pve4':C(big2('LA CLAVE',kw='clave'),keys([('1','Deadly Chop','CORTE MORTAL','corte'),('2','Rending Spin','VUELTA','vuelta')],kw=''),chip('Todo tu equipo pega más fuerte','gd',kw='equipo',a='up')),
'pve5':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('Pequeños grupos y capturas','gd',kw='pequenos',a='up')),
'esc0':C(big('VARIANTE 3',kw='variante'),chip('Farmeo en mazmorras','ok',kw='mazmorras',fs=22),big2('Limpia <span class="g">rápido</span>',kw='limpiar',a='up')),
'esc1':R(bigsp('Rending Rage','Q · FURIA',kw='furia'),bigsp('Raging Blades','W · CUCHILLAS',kw='cuchillas'),bigsp('Blood Bandit','E',kw='e'),bigsp('Increased Defense','PASIVA',kw='defensa')),
'esc2':R(item(MHOOD,'Capucha de mercenario','CABEZA',kw='capucha',size=90),item(MJ,'Chaqueta de mercenario','PECHO',kw='chaqueta',size=90),item(SOL,'Botas de soldado','BOTAS',kw='botas',size=90),item(TORCH,'Antorcha','OTRA MANO',kw='antorcha',size=90)),
'esc3':R(item('T7_MEAL_OMELETTE','Tortilla de cerdo','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'esc4':C(big2('CÓMO SE JUEGA',kw='juega'),keys([('1','Rending Rage','FURIA','furia'),('2','Raging Blades','CUCHILLAS','cuchillas'),('3','Blood Bandit','SALTA','bandido')],kw='')),
'esc5':C(R(zone('verde',OK,'Nivel 4-5',kw='verdes'),zone('azul',OK,'Nivel 4-5',kw='azules')),chip('Mazmorras solo y en grupo','ok',kw='mazmorras',a='up')),
'err1':C(big('ERRORES <span class="r">COMUNES</span>',kw='errores'),chip('1 · Carrera sin enemigos cerca','ko',kw='primero',a='up'),chip('Solo cura si aterrizas junto a uno','gd',kw='cura',a='up')),
'err2':C(chip('2 · Olvidar la Antorcha','ko',kw='segundo',fs=22),item(TORCH,'Pierdes presión sin ella','','antorcha',size=80)),
'err3':C(chip('3 · Pelear de frente contra lanzas','ko',kw='tercero',fs=22),chip('Pierdes mucho','gd',kw='pierdes',a='up')),
'err4':C(chip('4 · Todo a la vez','ko',kw='cuarto',fs=22),chip('Guarda un escape','ok',kw='escape',a='up')),
'vs1':C(big2('¿Contra qué armas <span class="r">sufre</span>?',kw='armas'),chip('Duelos en solitario · último mes · igual poder de objeto · albionfreemarket.com','bl',kw='segun',fs=12,a='up'),R(vs('T8_2H_SPEAR','Pica','28 %','lose',kw='pica'),vs('T8_2H_TRIDENT_UNDEAD','Lanza de trinidad','28 %','lose',kw='trinidad'),vs('T8_MAIN_FIRESTAFF_KEEPER','Fuego incontrolable','31 %','lose',kw='fuego'),vs('T8_2H_INFERNOSTAFF','Bastón infernal','31 %','lose',kw='infernal'),vs('T8_2H_HAMMER','Gran martillo','33 %','lose',kw='martillo'),vs('T8_2H_SKULLORB_HELL','Calavera maldita','33 %','lose',kw='calavera'),vs('T8_2H_SHAPESHIFTER_AVALON','Invocador de luz','33 %','lose',kw='invocador'),nw=True)),
'vs2':C(R(chip('Armas de lanza','ko',kw='lanza'),chip('Te frenan antes de llegar','ko',kw='frenan'),chip('28 - 33 % de victorias','gd',kw='casi'))),
'vs3':C(big2('Le <span class="v">gana</span> a...',kw='cambio'),R(vs('T8_2H_BOW_HELL','Arco de lamentaciones','68 %','win',kw='arco'),vs('T8_2H_AXE_AVALON','Romperreinos','66 %','win',kw='romperreinos'),vs('T8_2H_TWINSCYTHE_HELL','Guadaña de almas','64 %','win',kw='guadana'),vs('T8_2H_BOW_AVALON','Perforador de niebla','64 %','win',kw='perforador'),vs('T8_MAIN_DAGGER_HELL','Colmillo demoníaco','63 %','win',kw='colmillo'),nw=True)),
'vs4':C(chip('Acércate con la Carrera','ko',kw='acercate',fs=22),chip('Cuando hayan gastado su control','gd',kw='gastado',a='up'),chip('No persigas a pie','bl',kw='persigas',a='up')),
'fin1':C(big('La más barata: <span class="g">FARMEO</span>',kw='barata',c='big2'),R(item(MHOOD,'','',kw='piezas',size=80),item(MJ,'','',kw='',size=80),item(SOL,'','',kw='',size=80)),chip('Limpias mazmorras y sacas plata','ok',kw='plata',a='up')),
'fin2':C(big2('¿Qué arma <span class="g">analizo</span> después?',kw='arma'),chip('Déjalo en los comentarios','gd',kw='comentarios',fs=22,a='up'),chip('Suscríbete','ko',kw='suscribete',fs=24)),
}
def PG(title,items,note):return {'title':title,'items':items,'note':note}
PANEL={
'pvp':PG('PvP EN SOLITARIO',[[WEP,'ARMA'],['Rending Strike','Q',1],['Battle Rush','W',1],['Blood Bandit','E',1],[TORCH,'OTRA'],[GUARD,'CABEZA'],[MJ,'PECHO'],[SOL,'BOTAS'],[CAPE,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'pve':PG('GRUPO PEQUEÑO',[[WEP,'ARMA'],['Rending Spin','Q',1],['Deadly Chop','W',1],['Blood Bandit','E',1],[TORCH,'OTRA'],[HHOOD,'CABEZA'],[MJ,'PECHO'],[SOL,'BOTAS'],['T8_MEAL_STEW','COMIDA'],['T7_POTION_REVIVE','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'esc':PG('FARMEO EN MAZMORRAS',[[WEP,'ARMA'],['Rending Rage','Q',1],['Raging Blades','W',1],['Blood Bandit','E',1],[TORCH,'OTRA'],[MHOOD,'CABEZA'],[MJ,'PECHO'],[SOL,'BOTAS'],['T7_MEAL_OMELETTE','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Verdes y azules con nivel 4-5'),
'base':PG('HACHA DE GUERRA',[[WEP,'ARMA'],['Rending Strike','Q',1],['Deadly Chop','W',1],['Blood Bandit','E',1]],'Cargas de sangrado<br>Carrera de batalla cura'),
}
MINI=dict(c1='#6a3a10',c2='#2a1204',g='rgba(255,150,40,.55)',top='3 BUILDS · SOLO · GRUPO · FARMEO',weapon=WEP,
 left=[('SPELL_Blood_Bandit','ENTRA','#ff6b6b'),('SPELL_Rending_Strike','SANGRA','#ffd23f')],
 right=[('SPELL_Battle_Rush','CURA','#7dff9a'),('SPELL_Adrenaline_Boost','ADRENALINA','#ff9a3a')],
 text='PELEA Y <span>CÚRATE</span>',fs=128)
PUB=dict(title='PELEA Y CÚRATE 🪓 | Hacha de guerra: 3 Builds PvP, Grupo y Farmeo | Albion Online',
 desc='El Hacha de guerra acumula sangrado y te cura con Carrera de batalla. Te enseño 3 builds (PvP en solitario, grupo pequeño y farmeo en mazmorras), el combo, los errores más comunes y contra qué armas ganas o pierdes.',
 base='Cómo funciona el Hacha de guerra',pvp='PvP en solitario',pve='PvP en grupo pequeño',esc='Farmeo en mazmorras',
 fuentes='datos del juego (ao-bin-dumps) y albionfreemarket.com (equipo más usado y duelos en solitario); las variantes de grupo y farmeo son adaptaciones de builds de hacha de la comunidad',
 tags='#AlbionOnline #Albion #BuildAlbion #HachaDeGuerra #AlbionPvP #GuiaAlbion')

import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor'))
from kit import *
WEP='T8_MAIN_RAPIER_MORGANA'
BRAND='ALBION ONLINE · DAGA SANGRADORA'
LINES=[
("hook1","La Sangradora remata a cualquiera por debajo del cuarenta por ciento de vida, y hasta puedes usar esa misma habilidad para escapar. Es la daga de los que cazan en solitario."),
("hook2","Te enseño tres builds para PvP en mundo abierto, para grupos pequeños y para las nieblas, el combo, los errores y contra qué armas gana o pierde."),
("base1","Primero, lo básico. Es una daga de una mano para quien le gusta cazar. Su Q, Golpe de muerte, es un salto: haces daño en área y te da una carga de Espíritu asesino por cada enemigo golpeado. Cada carga te sube el daño."),
("base2","La W cambia según lo que quieras hacer: Carrera para moverte, Cuchillas arrojadizas para golpear en cono, o Corte de cadena para saltar entre enemigos."),
("base3","Y la E, Arremetida acuchilladora: corres hacia delante y haces daño a todos los que cruzas. Pega mucho más a los enemigos por debajo del cuarenta por ciento, y si le das a un jugador así, su tiempo de espera se reduce a la mitad."),
("base4","Regla de oro: no uses la E hasta que el enemigo baje del cuarenta por ciento. Y antes de lanzarla, mira qué defensas le quedan."),
("pvp0","Variante uno: PvP en mundo abierto. Esta es la build de cazar en solitario."),
("pvp1","En el arma: Q Golpe de muerte, W Carrera, E Arremetida acuchilladora, y de pasiva Cortes profundos. En la otra mano, el Invocanieblas."),
("pvp2","En la cabeza, Hábito de sectario con Corrupción interna: bloquea los hechizos del enemigo. Con Mente equilibrada de pasiva, o Agresión."),
("pvp3","En el pecho, Chaqueta de acechador con Campo eléctrico, un aura que hace daño constante. Y Mente equilibrada."),
("pvp4","En los pies, Sandalias de pureza con Sprint energético y Agresión. Si prefieres, Flotar. Y la capa de muerto viviente, que te vuelve invisible cuando tu vida baja mucho."),
("pvp5","Comida: guiso de anguila de agua podrida. Poción: curación mayor."),
("pvp6","El combo. Uno: Golpe de muerte para entrar o para mantener la distancia. Dos: Corrupción interna para bloquear sus hechizos."),
("pvp7","Tres: Carrera para pegarte a él. Cuatro: Campo eléctrico para daño continuo. Cinco: Arremetida acuchilladora cuando baje del cuarenta por ciento."),
("pvp8","Dónde usarla: mundo abierto, mazmorras corruptas, nieblas en solitario y profundidades, con equipo de nivel cuatro o cinco en zonas amarillas y rojas."),
("pve0","Variante dos: PvP en grupo pequeño. Aquí la Sangradora es la que remata cuando tu equipo ya ha presionado."),
("pve1","Cambias la W a Cuchillas arrojadizas: tres cuchillas en cono que atraviesan a todos y te dan velocidad y daño por cada enemigo distinto que golpees."),
("pve2","En la otra mano, Partecaras. Cabeza: Capucha de asesino con Mente equilibrada. Pecho: Chaqueta de vándalo con Aura de robo vital."),
("pve3","Pies: Zapatos reales, con Salto evasivo, que te hace inmune un momento. Capa de Contrabandista."),
("pve4","Comida: guiso de ternera. Poción: gigantismo mayor."),
("pve5","La clave es el momento: presiona con la Q, la W y los auto ataques hasta que el objetivo se acerque al cuarenta por ciento, y entonces Arremetida acuchilladora."),
("pve6","Dónde: pequeños grupos de PvP y capturas de grupo, con equipo de nivel cuatro o cinco en zonas amarillas y rojas."),
("esc0","Variante tres: nieblas en solitario y emboscadas. Esta es para cazar y salir."),
("esc1","Q Golpe de muerte, W Carrera, E Arremetida acuchilladora, y la pasiva cambia a Drenar sangre: cada golpe te roba vida."),
("esc2","En la otra mano, el Invocanieblas. Cabeza: Capucha de mercenario. Pecho: Chaqueta de acechador."),
("esc3","Pies: Sandalias de erudito. Capa de muerto viviente, para desaparecer cuando todo se complica."),
("esc4","Comida: cerdo asado. Poción: curación mayor."),
("esc5","Cómo emboscar: entra con Golpe de muerte, Carrera para seguirle, y remata con Arremetida acuchilladora. Y si se complica, esa misma Arremetida te saca de la pelea."),
("esc6","Dónde: nieblas en solitario y zona negra, con nivel seis o más para pelear. Con nivel cuatro, solo para recolectar y emboscar."),
("err1","Errores comunes. Primero: pensar que bajo el cuarenta por ciento es muerte segura. Es el inicio de la ventana, no una garantía."),
("err2","Segundo: usar la E antes de que el enemigo baje del umbral, o esperar tanto que se cure y vuelva a subir."),
("err3","Tercero: gastar todos los saltos para atacar y quedarte sin salida. Guarda una habilidad de movilidad para escapar."),
("err4","Cuarto: perseguir a través de varios enemigos sin pensar dónde vas a aterrizar."),
("vs1","¿Y contra qué armas? Según los datos de duelos en solitario del último mes, a igual poder de objeto, la Sangradora sufre contra el Sonido equilibrado, la Calavera maldita, el Bastón de maldición de vida, el Bastón metálico, el Martillo de la tumba y el Bastón de fuego incontrolable."),
("vs2","Casi siempre entre treinta y cinco y cuarenta por ciento de victorias. Son armas que te controlan o te pegan de lejos antes de que llegues."),
("vs3","En cambio, gana muchísimo al Bastón sagrado, hasta un sesenta y nueve por ciento en Europa, y también a la Gran hacha, a las Garras, al Colmillo demoníaco, al Perforador de niebla y al Arco largo."),
("vs4","Contra las que te ganan, no entres de frente: espera a que gasten su control y entonces métete con el Golpe de muerte."),
("fin1","Resumen: si vas a empezar, la más barata es la de grupo pequeño, porque con piezas sencillas ya rematas y haces plata para pagar las otras dos."),
("fin2","¿Qué arma quieres que analice así en el próximo vídeo largo? Déjamelo en los comentarios y suscríbete."),
]
SECTIONS=[list(s) for s in SECTIONS]
for s in SECTIONS:
    if s[0]=='pvp': s[1]='VARIANTE 1 · <b>PvP SOLO</b>'
    if s[0]=='pve': s[1]='VARIANTE 2 · <b>GRUPO PEQUEÑO</b>';s[5]='GRUPO'
    if s[0]=='esc': s[1]='VARIANTE 3 · <b>NIEBLAS</b>';s[5]='NIEBLAS'
T='T8_'
COWL=T+'HEAD_CLOTH_MORGANA';STJ=T+'ARMOR_LEATHER_MORGANA';PUR=T+'SHOES_CLOTH_AVALON';UND=T+'CAPEITEM_UNDEAD';HORN=T+'OFF_HORN_KEEPER'
AHOOD=T+'HEAD_LEATHER_SET3';HELL=T+'ARMOR_LEATHER_HELL';ROY=T+'SHOES_LEATHER_ROYAL';SMU=T+'CAPEITEM_SMUGGLER';FACE=T+'OFF_SPIKEDSHIELD_MORGANA'
MHOOD=T+'HEAD_LEATHER_SET1';SCH=T+'SHOES_CLOTH_SET1'
SCENES={
'hook1':R(C(item(WEP,'Daga Sangradora','CAZAR EN SOLITARIO',kw='sangradora',size=150)),C(chip('Remata bajo el 40 %','ko',kw='remata'),chip('Escapa con la E','bl',kw='escapar'))),
'hook2':C(big('<span class="g">3 BUILDS</span> completas',kw='tres'),R(chip('Solo','ko',kw='mundo'),chip('Grupo pequeño','gd',kw='grupos'),chip('Nieblas','bl',kw='nieblas'))),
'base1':R(bigsp('Deadly Swipe','Q · GOLPE DE MUERTE',kw='golpe'),C(chip('Salto con daño en área','ko',kw='salto'),chip('Carga de Espíritu asesino','gd',kw='espiritu'),chip('Cada carga: + daño','ok',kw='sube'))),
'base2':R(bigsp('Dash','W · CARRERA',kw='carrera'),bigsp('Throwing Blades','CUCHILLAS',kw='cuchillas'),bigsp('Chain Slash','CORTE DE CADENA',kw='corte')),
'base3':R(bigsp('Lunging Stabs','E · ARREMETIDA',kw='arremetida'),C(chip('Daño a todos los que cruzas','ko',kw='daño'),chip('Bajo 40 %: mucho más','gd',kw='cuarenta'),chip('Recarga a la mitad','ok',kw='mitad'))),
'base4':C(big('REGLA DE ORO',kw='regla'),chip('E solo bajo el 40 %','ok',kw='uses',fs=22),chip('Mira sus defensas antes','gd',kw='defensas',fs=20)),
'pvp0':C(big('VARIANTE 1',kw='variante'),chip('PvP en mundo abierto','ko',kw='pvp',fs=22),big2('La build de <span class="r">cazar solo</span>',kw='cazar',a='up')),
'pvp1':R(bigsp('Deadly Swipe','Q',kw='q'),bigsp('Dash','W',kw='w'),bigsp('Lunging Stabs','E',kw='e'),bigsp('Deep Cuts','PASIVA',kw='pasiva'),item(HORN,'Invocanieblas','OTRA MANO',kw='invocanieblas',size=90)),
'pvp2':R(item(COWL,'Hábito de sectario','CABEZA',kw='habito'),C(spell('Inner Corruption','Corrupción interna','ko',kw='corrupcion'),chip('Bloquea sus hechizos','bl',kw='bloquea'),spell('Balanced Mind','Mente equilibrada','gd',kw='mente'))),
'pvp3':R(item(STJ,'Chaqueta de acechador','PECHO',kw='chaqueta'),C(spell('Electric Field','Campo eléctrico','ko',kw='campo'),chip('Daño constante','gd',kw='daño'))),
'pvp4':R(item(PUR,'Sandalias de pureza','BOTAS',kw='sandalias',size=95),item(UND,'Capa de muerto viviente','CAPA',kw='capa',size=95),C(spell('Energetic Sprint','Sprint energético','bl',kw='sprint'),spell('Vanisher','Desvanecer: invisible','ok',kw='invisible'))),
'pvp5':R(item('T8_MEAL_STEW_FISH','Guiso de anguila','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'pvp6':C(big2('EL COMBO',kw='combo'),keys([('1','Deadly Swipe','GOLPE','golpe'),('2','Inner Corruption','CORRUPCIÓN','corrupcion')],kw='')),
'pvp7':C(big2('EL COMBO',kw='tres'),keys([('3','Dash','CARRERA','carrera'),('4','Electric Field','CAMPO','campo'),('5','Lunging Stabs','ARREMETIDA','arremetida')],kw=''),chip('Cuando baje del 40 %','gd',kw='cuarenta')),
'pvp8':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),R(chip('Mundo abierto','ko',kw='mundo',a='up'),chip('Mazmorras corruptas','gd',kw='corruptas',a='up'),chip('Nieblas','bl',kw='nieblas',a='up'))),
'pve0':C(big('VARIANTE 2',kw='variante'),chip('PvP en grupo pequeño','gd',kw='grupo',fs=22),big2('El que <span class="g">remata</span> al equipo',kw='remata',a='up')),
'pve1':R(bigsp('Throwing Blades','W · CUCHILLAS ARROJADIZAS',kw='cuchillas'),C(chip('3 cuchillas en cono','ko',kw='cono'),chip('Atraviesan a todos','bl',kw='atraviesan'),chip('+ velocidad y daño por enemigo','gd',kw='velocidad'))),
'pve2':R(item(FACE,'Partecaras','OTRA MANO',kw='partecaras',size=90),item(AHOOD,'Capucha de asesino','CABEZA',kw='capucha',size=90),item(HELL,'Chaqueta de vándalo','PECHO',kw='chaqueta',size=90),C(spell('Life Steal Aura','Aura de robo vital','ko',kw='aura'))),
'pve3':R(item(ROY,'Zapatos reales','BOTAS',kw='zapatos',size=95),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=95),C(spell('Evasive Jump','Salto evasivo: inmune','bl',kw='salto'))),
'pve4':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T7_POTION_REVIVE','Poción de gigantismo mayor','POCIÓN',kw='pocion')),
'pve5':C(big2('EL MOMENTO',kw='clave'),keys([('1','Deadly Swipe','Q','presiona'),('2','Throwing Blades','W','cuchillas'),('3','Lunging Stabs','E · 40 %','arremetida')],kw=''),chip('Presiona hasta ~40 %','gd',kw='cuarenta',a='up')),
'pve6':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('Grupos pequeños','gd',kw='pequenos',a='up')),
'esc0':C(big('VARIANTE 3',kw='variante'),chip('Nieblas en solitario','bl',kw='nieblas',fs=22),big2('Cazar y <span class="b">salir</span>',kw='salir',a='up')),
'esc1':R(bigsp('Deadly Swipe','Q',kw='q'),bigsp('Dash','W',kw='w'),bigsp('Lunging Stabs','E',kw='e'),bigsp('Life Leech','PASIVA · DRENAR',kw='drenar')),
'esc2':R(item(HORN,'Invocanieblas','OTRA MANO',kw='invocanieblas',size=90),item(MHOOD,'Capucha de mercenario','CABEZA',kw='capucha',size=90),item(STJ,'Chaqueta de acechador','PECHO',kw='chaqueta',size=90)),
'esc3':R(item(SCH,'Sandalias de erudito','BOTAS',kw='sandalias',size=95),item(UND,'Capa de muerto viviente','CAPA',kw='capa',size=95),C(spell('Vanisher','Desvanecer','ok',kw='desaparecer'))),
'esc4':R(item('T7_MEAL_ROAST','Cerdo asado','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'esc5':C(big2('EMBOSCAR Y SALIR',kw='emboscar'),keys([('1','Deadly Swipe','ENTRA','entra'),('2','Dash','SIGUE','carrera'),('3','Lunging Stabs','REMATA','remata')],kw=''),chip('La E también te saca de la pelea','bl',kw='saca',a='up')),
'esc6':R(zone('negra','6+','Para pelear',kw='seis'),zone('negra','4','Recolectar y emboscar',kw='cuatro')),
'err1':C(big('ERRORES <span class="r">COMUNES</span>',kw='errores'),chip('1 · Bajo 40 % no es muerte segura','ko',kw='primero',a='up'),chip('Es una ventana, no una garantía','gd',kw='ventana',a='up')),
'err2':C(chip('2 · E antes del umbral','ko',kw='segundo',fs=22),chip('O esperar y que se cure','gd',kw='esperar',a='up'),spell('Lunging Stabs','Remata en el momento justo','ok',kw='usar')),
'err3':C(chip('3 · Gastar todos los saltos','ko',kw='tercero',fs=22),chip('Guarda uno para escapar','ok',kw='guarda',a='up')),
'err4':C(chip('4 · Perseguir a través de varios','ko',kw='cuarto',fs=22),chip('Piensa dónde aterrizas','gd',kw='aterrizar',a='up')),
'vs1':C(big2('¿Contra qué armas <span class="r">sufre</span>?',kw='armas'),chip('Duelos en solitario · último mes · igual poder de objeto · albionfreemarket.com','bl',kw='segun',fs=12,a='up'),R(vs('T8_2H_ARCANE_RINGPAIR_AVALON','Sonido equilibrado','35 %','lose',kw='sonido'),vs('T8_2H_SKULLORB_HELL','Calavera maldita','39 %','lose',kw='calavera'),vs('T8_MAIN_CURSEDSTAFF_UNDEAD','Maldición de vida','40 %','lose',kw='maldicion'),vs('T8_2H_IRONCLADEDSTAFF','Bastón metálico','35 %','lose',kw='metalico'),vs('T8_2H_HAMMER_UNDEAD','Martillo de la tumba','38 %','lose',kw='martillo'),vs('T8_MAIN_FIRESTAFF_KEEPER','Fuego incontrolable','38 %','lose',kw='fuego'),nw=True)),
'vs2':C(R(chip('Te controlan','ko',kw='controlan'),chip('Te pegan de lejos','ko',kw='pegan'),chip('35 - 40 % de victorias','gd',kw='casi'))),
'vs3':C(big2('Le <span class="v">gana</span> a...',kw='cambio'),R(vs('T8_MAIN_HOLYSTAFF','Bastón sagrado','61-69 %','win',kw='sagrado'),vs('T8_2H_AXE','Gran hacha','62 %','win',kw='gran'),vs('T8_2H_CLAWPAIR','Garras','59 %','win',kw='garras'),vs('T8_MAIN_DAGGER_HELL','Colmillo demoníaco','67 %','win',kw='colmillo'),vs('T8_2H_BOW_AVALON','Perforador de niebla','65 %','win',kw='perforador'),vs('T8_2H_LONGBOW','Arco largo','56 %','win',kw='arco'),nw=True)),
'vs4':C(chip('No entres de frente','ko',kw='entres',fs=24),chip('Espera a que gasten su control','gd',kw='espera',a='up'),bigsp('Deadly Swipe','Y ENTONCES, SALTA',kw='metes')),
'fin1':C(big('La más barata: <span class="g">GRUPO PEQUEÑO</span>',kw='barata',c='big2'),R(item(AHOOD,'','',kw='piezas',size=80),item(ROY,'','',kw='',size=80),item('T6_POTION_HEAL','','',kw='',size=80)),chip('Rematas y haces plata','ok',kw='plata',a='up')),
'fin2':C(big2('¿Qué arma <span class="g">analizo</span> después?',kw='arma'),chip('Déjalo en los comentarios','gd',kw='comentarios',fs=22,a='up'),chip('Suscríbete','ko',kw='suscribete',fs=24)),
}
def PG(title,items,note):return {'title':title,'items':items,'note':note}
PANEL={
'pvp':PG('PvP SOLO · MUNDO ABIERTO',[[WEP,'ARMA'],['Deadly Swipe','Q',1],['Dash','W',1],['Lunging Stabs','E',1],[HORN,'OTRA'],[COWL,'CABEZA'],[STJ,'PECHO'],[PUR,'BOTAS'],[UND,'CAPA'],['T8_MEAL_STEW_FISH','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Amarilla y roja con nivel 4-5<br>Negra: 6+'),
'pve':PG('PvP · GRUPO PEQUEÑO',[[WEP,'ARMA'],['Deadly Swipe','Q',1],['Throwing Blades','W',1],['Lunging Stabs','E',1],[FACE,'OTRA'],[AHOOD,'CABEZA'],[HELL,'PECHO'],[ROY,'BOTAS'],[SMU,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T7_POTION_REVIVE','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'esc':PG('NIEBLAS · EMBOSCADA',[[WEP,'ARMA'],['Deadly Swipe','Q',1],['Dash','W',1],['Life Leech','PASIVA',1],[HORN,'OTRA'],[MHOOD,'CABEZA'],[STJ,'PECHO'],[SCH,'BOTAS'],[UND,'CAPA'],['T7_MEAL_ROAST','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Nieblas y negra: 6+ para pelear<br>Nivel 4: solo emboscar'),
'base':PG('LA SANGRADORA',[[WEP,'ARMA'],['Deadly Swipe','Q',1],['Dash','W',1],['Lunging Stabs','E',1]],'E remata bajo el 40 %<br>Recarga a la mitad'),
}
MINI=dict(c1='#6a1020',c2='#2a0610',g='rgba(255,60,80,.55)',top='3 BUILDS · SOLO · GRUPO · NIEBLAS',weapon=WEP,
 left=[('SPELL_Deadly_Swipe','ENTRA','#ff6b6b'),('SPELL_Dash','SIGUE','#ffd23f')],
 right=[('SPELL_Lunging_Stabs','REMATA','#ff4f6e'),('SPELL_Vanisher','DESAPARECE','#6fc3ff')],
 text='REMATA BAJO <span>40 %</span>',fs=128)
PUB=dict(title='REMATA BAJO EL 40 % 🗡️ | Daga Sangradora: 3 Builds PvP, Grupo y Nieblas | Albion Online',
 desc='La Daga Sangradora remata a cualquiera por debajo del 40 % de vida y su E te sirve también para escapar. Te enseño 3 builds (PvP en solitario, grupo pequeño y nieblas), el combo, los errores más comunes y contra qué armas ganas o pierdes.',
 base='Cómo funciona la Sangradora',pvp='PvP en solitario',pve='PvP en grupo pequeño',esc='Nieblas y emboscada',
 fuentes='metabattle.com (Bloodletter Open World PvP), heaven-guardian.com (guía de Sangradora, 2026) y albionfreemarket.com (equipo más usado y matchups)',
 tags='#AlbionOnline #Albion #BuildAlbion #Sangradora #AlbionPvP #GuiaAlbion #Daga')

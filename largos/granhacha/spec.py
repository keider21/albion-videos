import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor'))
from kit import *
WEP='T8_2H_AXE'
BRAND='ALBION ONLINE · GRAN HACHA'
LINES=[
("hook1","La Gran hacha es el arma de dos manos de los que quieren pegar fuerte y aguantar: acumulas sangrado con cada golpe, Aumento de adrenalina te sube el daño y el Torbellino pega a todos los que te rodean."),
("hook2","Te enseño tres builds, PvP en solitario, grupo pequeño y mazmorras, el combo, los errores y contra qué armas gana o pierde."),
("base1","Primero, lo básico. Es un hacha de dos manos. Su Q puede ser Golpe desgarrador, que aplica una carga de sangrado, Vuelta desgarradora, un giro en área, o Furia desgarradora, un combo de dos golpes."),
("base2","La W cambia según el momento: Corte mortal baja la resistencia del enemigo, Aumento de adrenalina sube tu daño y velocidad, Carrera de batalla te lanza y te cura, Sangrado interno gira en área y Cuchillas enfurecidas te rodean con daño mágico."),
("base3","Y la E, Torbellino: giras como un torbellino y pegas cada instante a todos los que te rodean, en un radio grande. Es tu daño sostenido de área."),
("base4","Regla de oro: no entres al Torbellino sin cargas de sangrado. Prepara al enemigo con la Q y el Corte mortal, y después gira."),
("pvp0","Variante uno: PvP en solitario. Es la build de pegar fuerte y no soltar."),
("pvp1","En el arma: Q Golpe desgarrador, W Carrera de batalla, E Torbellino, y de pasiva Drenar sangre, que te roba vida con cada golpe."),
("pvp2","En la cabeza, Capucha de asesino. En el pecho, Chaqueta de acechador, la más usada con esta hacha en Asia y Europa."),
("pvp3","En los pies, Sandalias reales. Y la capa de Lymhurst."),
("pvp4","Comida: guiso de ternera. Poción: curación mayor."),
("pvp5","El combo. Uno: Carrera de batalla para entrar y curarte al aterrizar. Dos: Golpe desgarrador para poner sangrado."),
("pvp6","Tres: ataques básicos con Drenar sangre para ir recuperando vida. Cuatro: Torbellino para rematar con daño en área."),
("pvp7","Dónde usarla: mundo abierto, mazmorras corruptas y zonas rojas, con equipo de nivel cuatro o cinco. Y si este consejo te ahorra una muerte, suscríbete a RediekYT: cada semana desglosamos un arma completa así."),
("pve0","Variante dos: grupo pequeño. Aquí la hacha se mete y baja la resistencia de todos."),
("pve1","Cambias la Q a Vuelta desgarradora, para golpear a varios, y la W a Corte mortal, para bajar la resistencia del objetivo."),
("pve2","Cabeza: Casco de guardián. Pecho: Chaqueta de mercenario. Pies: Sandalias reales. Capa de Lymhurst."),
("pve3","Comida: guiso de ternera. Poción: gigantismo mayor."),
("pve4","La clave: Corte mortal primero, para que todo tu equipo pegue más fuerte, y luego Vuelta desgarradora y Torbellino sobre el grupo."),
("pve5","Dónde: pequeños grupos de PvP y capturas, con equipo de nivel cuatro o cinco en zonas amarillas y rojas."),
("esc0","Variante tres: mazmorras. Para limpiar grupos de bichos rápido."),
("esc1","Q Furia desgarradora, W Cuchillas enfurecidas, E Torbellino, y de pasiva Defensa aumentada."),
("esc2","Cabeza: Hábito de erudito. Pecho: Chaqueta de mercenario. Pies: Sandalias reales. Capa de Lymhurst."),
("esc3","Comida: tortilla de cerdo. Poción: curación mayor."),
("esc4","Cómo se juega. Furia desgarradora en el grupo, Cuchillas enfurecidas para el daño constante, y Torbellino cuando estén amontonados."),
("esc5","Dónde: mazmorras de solitario y grupo, con nivel cuatro o cinco en zonas verdes y azules."),
("err1","Errores comunes. Primero: usar el Torbellino sin sangrado previo. Pegas menos de lo que podrías."),
("err2","Segundo: perseguir a pie a un enemigo rápido. Usa la Carrera de batalla, pero solo si vas a aterrizar cerca."),
("err3","Tercero: olvidar la Defensa aumentada. Cada pocos golpes te protege, así que no pares de pegar."),
("err4","Cuarto: ir de frente contra armas de rango o de lanza. Te frenan antes de llegar."),
("vs1","¿Y contra qué armas? Según los datos de duelos en solitario del último mes, a igual poder de objeto, la Gran hacha sufre muchísimo contra la Calavera maldita, con un veinticinco por ciento, el Arco de guerra, el Bastón de fuego incontrolable, los Guantes de peleador, la Vara, el Bastón infernal y la Lanza de trinidad."),
("vs2","Casi siempre entre veinticinco y treinta y seis por ciento. Son armas de rango o control que te frenan antes de que llegues."),
("vs3","En cambio, gana al Bastón natural, con un cincuenta y nueve por ciento, y a los Guanteletes de púas, con un cincuenta y ocho."),
("vs4","Contra las que te ganan, no pelees de frente: entra con la Carrera de batalla cuando hayan gastado su control, y abandona si te frenan."),
("fin1","Resumen: para empezar, la de mazmorras, porque con piezas sencillas ya limpias y sacas plata. Y si te ha servido, suscríbete a RediekYT para no perderte el siguiente."),
("fin2","¿Qué arma quieres que analice así en el próximo vídeo largo? Déjamelo en los comentarios y suscríbete a RediekYT para más builds."),
]
SECTIONS=[list(s) for s in SECTIONS]
for s in SECTIONS:
    if s[0]=='pvp': s[1]='VARIANTE 1 · <b>PvP SOLO</b>'
    if s[0]=='pve': s[1]='VARIANTE 2 · <b>GRUPO PEQUEÑO</b>';s[5]='GRUPO'
    if s[0]=='esc': s[1]='VARIANTE 3 · <b>MAZMORRAS</b>';s[5]='MAZMORRAS'
T='T8_'
AHOOD=T+'HEAD_LEATHER_SET3';STJ=T+'ARMOR_LEATHER_MORGANA';ROYS=T+'SHOES_CLOTH_ROYAL';LYM=T+'CAPEITEM_FW_LYMHURST'
GUARD=T+'HEAD_PLATE_SET3';MJ=T+'ARMOR_LEATHER_SET1';SCH=T+'HEAD_CLOTH_SET1'
SCENES={
'hook1':R(C(item(WEP,'Gran hacha','PEGA FUERTE, AGUANTA',kw='gran',size=150)),C(chip('Sangrado acumulado','ko',kw='sangrado'),chip('Adrenalina: más daño','gd',kw='adrenalina'),chip('Torbellino en área','bl',kw='torbellino'))),
'hook2':C(big('<span class="g">3 BUILDS</span> completas',kw='tres'),R(chip('Solo','ko',kw='solitario'),chip('Grupo pequeño','gd',kw='grupo'),chip('Mazmorras','ok',kw='mazmorras'))),
'base1':R(bigsp('Rending Strike','Q · GOLPE DESGARRADOR',kw='golpe'),C(chip('Carga de sangrado','ko',kw='carga'),spell('Rending Spin','Vuelta: giro en área','bl',kw='vuelta'),spell('Rending Rage','Furia: combo de 2','ok',kw='furia'))),
'base2':R(bigsp('Deadly Chop','CORTE MORTAL',kw='corte'),bigsp('Adrenaline Boost','ADRENALINA',kw='adrenalina'),bigsp('Battle Rush','CARRERA',kw='carrera'),bigsp('Internal Bleeding','SANGRADO INTERNO',kw='interno'),bigsp('Raging Blades','CUCHILLAS',kw='cuchillas')),
'base3':R(bigsp('Whirlwind','E · TORBELLINO',kw='torbellino'),C(chip('Giras sin parar','ko',kw='giras'),chip('Radio grande','bl',kw='radio'),chip('Daño sostenido de área','gd',kw='sostenido'))),
'base4':C(big('REGLA DE ORO',kw='regla'),chip('Torbellino con sangrado puesto','ok',kw='entres',fs=22),chip('Antes: Q y Corte mortal','gd',kw='prepara',fs=22)),
'pvp0':C(big('VARIANTE 1',kw='variante'),chip('PvP en solitario','ko',kw='pvp',fs=22),big2('Pega fuerte y <span class="r">no sueltes</span>',kw='pegar',a='up')),
'pvp1':R(bigsp('Rending Strike','Q',kw='q'),bigsp('Battle Rush','W',kw='w'),bigsp('Whirlwind','E',kw='e'),bigsp('Life Leech','PASIVA · DRENAR',kw='drenar')),
'pvp2':R(item(AHOOD,'Capucha de asesino','CABEZA',kw='capucha',size=100),item(STJ,'Chaqueta de acechador','PECHO',kw='chaqueta',size=100),C(chip('La más usada en Asia y Europa','gd',kw='usada'))),
'pvp3':R(item(ROYS,'Sandalias reales','BOTAS',kw='sandalias',size=95),item(LYM,'Capa de Lymhurst','CAPA',kw='capa',size=95)),
'pvp4':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'pvp5':C(big2('EL COMBO',kw='combo'),keys([('1','Battle Rush','ENTRA Y CURA','carrera'),('2','Rending Strike','SANGRADO','golpe')],kw='')),
'pvp6':C(big2('EL COMBO',kw='tres'),keys([('3','Life Leech','BÁSICOS','basicos'),('4','Whirlwind','REMATA','torbellino')],kw='')),
'pvp7':C(R(zone('amarilla',OK,'Nivel 4-5',kw='cuatro'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('SUSCRÍBETE a RediekYT','ko',kw='suscribete',fs=26),chip('Cada semana, un arma completa','gd',kw='semana',a='up')),
'pve0':C(big('VARIANTE 2',kw='variante'),chip('Grupo pequeño','gd',kw='grupo',fs=22),big2('Baja la resistencia de <span class="g">todos</span>',kw='baja',a='up')),
'pve1':R(bigsp('Rending Spin','Q · VUELTA',kw='vuelta'),bigsp('Deadly Chop','W · CORTE MORTAL',kw='corte'),C(chip('Golpea a varios','ko',kw='varios'),chip('Baja la resistencia','bl',kw='resistencia'))),
'pve2':R(item(GUARD,'Casco de guardián','CABEZA',kw='casco',size=90),item(MJ,'Chaqueta de mercenario','PECHO',kw='chaqueta',size=90),item(ROYS,'Sandalias reales','BOTAS',kw='sandalias',size=90),item(LYM,'Capa de Lymhurst','CAPA',kw='capa',size=90)),
'pve3':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T7_POTION_REVIVE','Poción de gigantismo mayor','POCIÓN',kw='pocion')),
'pve4':C(big2('LA CLAVE',kw='clave'),keys([('1','Deadly Chop','CORTE MORTAL','corte'),('2','Rending Spin','VUELTA','vuelta'),('3','Whirlwind','TORBELLINO','torbellino')],kw='')),
'pve5':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('Pequeños grupos y capturas','gd',kw='pequenos',a='up')),
'esc0':C(big('VARIANTE 3',kw='variante'),chip('Mazmorras','ok',kw='mazmorras',fs=22),big2('Limpia <span class="g">rápido</span>',kw='limpiar',a='up')),
'esc1':R(bigsp('Rending Rage','Q · FURIA',kw='furia'),bigsp('Raging Blades','W · CUCHILLAS',kw='cuchillas'),bigsp('Whirlwind','E',kw='e'),bigsp('Increased Defense','PASIVA',kw='defensa')),
'esc2':R(item(SCH,'Hábito de erudito','CABEZA',kw='habito',size=90),item(MJ,'Chaqueta de mercenario','PECHO',kw='chaqueta',size=90),item(ROYS,'Sandalias reales','BOTAS',kw='sandalias',size=90),item(LYM,'Capa de Lymhurst','CAPA',kw='capa',size=90)),
'esc3':R(item('T7_MEAL_OMELETTE','Tortilla de cerdo','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'esc4':C(big2('CÓMO SE JUEGA',kw='juega'),keys([('1','Rending Rage','FURIA','furia'),('2','Raging Blades','CUCHILLAS','cuchillas'),('3','Whirlwind','AMONTONADOS','torbellino')],kw='')),
'esc5':C(R(zone('verde',OK,'Nivel 4-5',kw='verdes'),zone('azul',OK,'Nivel 4-5',kw='azules')),chip('Mazmorras solo y en grupo','ok',kw='mazmorras',a='up')),
'err1':C(big('ERRORES <span class="r">COMUNES</span>',kw='errores'),chip('1 · Torbellino sin sangrado','ko',kw='primero',a='up'),chip('Pegas menos de lo posible','gd',kw='pegas',a='up')),
'err2':C(chip('2 · Perseguir a pie','ko',kw='segundo',fs=22),chip('Carrera: solo si aterrizas cerca','gd',kw='carrera',a='up')),
'err3':C(chip('3 · Olvidar la Defensa aumentada','ko',kw='tercero',fs=22),chip('No pares de pegar','ok',kw='pares',a='up')),
'err4':C(chip('4 · De frente contra rango o lanza','ko',kw='cuarto',fs=22),chip('Te frenan antes de llegar','gd',kw='frenan',a='up')),
'vs1':C(big2('¿Contra qué armas <span class="r">sufre</span>?',kw='armas'),chip('Duelos en solitario · último mes · igual poder de objeto · albionfreemarket.com','bl',kw='segun',fs=12,a='up'),R(vs('T8_2H_SKULLORB_HELL','Calavera maldita','25 %','lose',kw='calavera'),vs('T8_2H_WARBOW','Arco de guerra','29 %','lose',kw='arco'),vs('T8_MAIN_FIRESTAFF_KEEPER','Fuego incontrolable','29 %','lose',kw='fuego'),vs('T8_2H_KNUCKLES_SET1','Guantes de peleador','34 %','lose',kw='guantes'),vs('T8_2H_QUARTERSTAFF','Vara','35 %','lose',kw='vara'),vs('T8_2H_INFERNOSTAFF','Bastón infernal','32 %','lose',kw='infernal'),vs('T8_2H_TRIDENT_UNDEAD','Lanza de trinidad','34 %','lose',kw='trinidad'),nw=True)),
'vs2':C(R(chip('Armas de rango o control','ko',kw='rango'),chip('Te frenan','ko',kw='frenan'),chip('25 - 36 % de victorias','gd',kw='casi'))),
'vs3':C(big2('Le <span class="v">gana</span> a...',kw='cambio'),R(vs('T8_2H_NATURESTAFF','Bastón natural','59 %','win',kw='natural'),vs('T8_2H_KNUCKLES_SET3','Guanteletes de púas','58 %','win',kw='guanteletes'),nw=True)),
'vs4':C(chip('No pelees de frente','ko',kw='pelees',fs=24),chip('Carrera tras su control','gd',kw='carrera',a='up'),chip('Si te frenan, abandona','bl',kw='abandona',a='up')),
'fin1':C(big('La más sencilla: <span class="g">MAZMORRAS</span>',kw='sencilla',c='big2'),R(item(SCH,'','',kw='piezas',size=80),item(MJ,'','',kw='',size=80),item(ROYS,'','',kw='',size=80)),chip('Suscríbete a RediekYT','ko',kw='suscribete',a='up')),
'fin2':C(big2('¿Qué arma <span class="g">analizo</span> después?',kw='arma'),chip('Déjalo en los comentarios','gd',kw='comentarios',fs=22,a='up'),chip('SUSCRÍBETE a RediekYT','ko',kw='suscribete',fs=26)),
}
def PG(title,items,note):return {'title':title,'items':items,'note':note}
PANEL={
'pvp':PG('PvP EN SOLITARIO',[[WEP,'ARMA'],['Rending Strike','Q',1],['Battle Rush','W',1],['Whirlwind','E',1],[AHOOD,'CABEZA'],[STJ,'PECHO'],[ROYS,'BOTAS'],[LYM,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'pve':PG('GRUPO PEQUEÑO',[[WEP,'ARMA'],['Rending Spin','Q',1],['Deadly Chop','W',1],['Whirlwind','E',1],[GUARD,'CABEZA'],[MJ,'PECHO'],[ROYS,'BOTAS'],[LYM,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T7_POTION_REVIVE','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'esc':PG('MAZMORRAS',[[WEP,'ARMA'],['Rending Rage','Q',1],['Raging Blades','W',1],['Whirlwind','E',1],[SCH,'CABEZA'],[MJ,'PECHO'],[ROYS,'BOTAS'],[LYM,'CAPA'],['T7_MEAL_OMELETTE','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Verdes y azules con nivel 4-5'),
'base':PG('GRAN HACHA',[[WEP,'ARMA'],['Rending Strike','Q',1],['Deadly Chop','W',1],['Whirlwind','E',1]],'E: Torbellino de área'),
}
MINI=dict(c1='#6a3a10',c2='#2a1204',g='rgba(255,150,40,.55)',top='3 BUILDS · SOLO · GRUPO · MAZMORRAS',weapon=WEP,
 left=[('SPELL_Rending_Strike','SANGRA','#ff6b6b'),('SPELL_Battle_Rush','CURA','#7dff9a')],
 right=[('SPELL_Whirlwind','TORBELLINO','#ffd23f'),('SPELL_Adrenaline_Boost','ADRENALINA','#ff9a3a')],
 text='TORBELLINO <span>DE ÁREA</span>',fs=118)
PUB=dict(title='TORBELLINO DE ÁREA 🪓 | Gran hacha: 3 Builds PvP, Grupo y Mazmorras | Albion Online',
 desc='La Gran hacha acumula sangrado y pega a todos con el Torbellino. Te enseño 3 builds (PvP en solitario, grupo pequeño y mazmorras), el combo, los errores más comunes y contra qué armas ganas o pierdes.',
 base='Cómo funciona la Gran hacha',pvp='PvP en solitario',pve='PvP en grupo pequeño',esc='Mazmorras',
 fuentes='datos del juego (ao-bin-dumps) y albionfreemarket.com (equipo más usado y duelos en solitario); las variantes de grupo y mazmorras son adaptaciones',
 tags='#AlbionOnline #Albion #BuildAlbion #GranHacha #AlbionPvP #GuiaAlbion')

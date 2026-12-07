import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor'))
from kit import *
WEP='T8_2H_CLAYMORE_AVALON'
BRAND='ALBION ONLINE · CREA-REYES'
LINES=[
("hook1","El Crea-reyes es la espada de dos manos de los que quieren estar siempre encima del enemigo: Golpe heroico te mete en la pelea, Interrumpir corta sus hechizos y Golpe majestuoso lanza a todos por los aires."),
("hook2","Te enseño tres builds, PvP en solitario, grupo pequeño y supervivencia, el combo, los errores y contra qué armas gana o pierde."),
("base1","Primero, lo básico. Es una espada de dos manos de Avalon. Su Q puede ser Golpe heroico, una carrera con ataque que te da velocidad, o Hendidura heroica, un giro en área alrededor de ti."),
("base2","La W te da herramientas distintas: Interrumpir corta los hechizos de tu rival, Corte separador agrieta el suelo en línea, Paralización frena al enemigo, Golpe fugaz te hace inmune mientras canalizas y Voluntad férrea te da velocidad."),
("base3","Y la E, Golpe majestuoso: giras tu espada y lanzas por los aires a todos los enemigos golpeados. Es tu herramienta para romper una formación."),
("base4","Regla de oro: usa Interrumpir justo cuando el rival empiece un hechizo largo. Si lo lanzas antes, lo gastas sin efecto."),
("pvp0","Variante uno: PvP en solitario. Es la build de pegarte y no soltar."),
("pvp1","En el arma: Q Golpe heroico, W Interrumpir, E Golpe majestuoso, y de pasiva Lucha heroica, que sube tu daño con cada ataque."),
("pvp2","En la cabeza, Capucha de acechador, la más usada con esta espada en los últimos veintiocho días. En el pecho, Armadura de soldado."),
("pvp3","En los pies, Zapatos de acechador. Y la capa de Lymhurst."),
("pvp4","Comida: guiso de ternera. Poción: curación mayor."),
("pvp5","El combo. Uno: Golpe heroico para entrar con velocidad. Dos: ataques básicos para cargar Lucha heroica."),
("pvp6","Tres: Interrumpir cuando empiece un hechizo. Cuatro: Golpe majestuoso para lanzarlo por los aires y rematar."),
("pvp7","Dónde usarla: mundo abierto, mazmorras corruptas y zonas rojas, con equipo de nivel cuatro o cinco. Y si este consejo te ahorra una muerte, suscríbete a RediekYT: cada semana desglosamos un arma completa así."),
("pve0","Variante dos: grupo pequeño. Aquí el Crea-reyes rompe formaciones."),
("pve1","Cambias la Q a Hendidura heroica, para golpear a varios, y la W a Corte separador, que daña en línea a quien esté detrás."),
("pve2","Cabeza: Capucha de acechador. Pecho: Chaqueta de vándalo. Pies: Zapatos de acechador. Capa de Lymhurst."),
("pve3","Comida: guiso de ternera. Poción: gigantismo mayor."),
("pve4","La clave: Hendidura heroica para engancharte a varios, y Golpe majestuoso para lanzarlos y dejar a tu equipo remate."),
("pve5","Dónde: pequeños grupos de PvP y capturas, con equipo de nivel cuatro o cinco en zonas amarillas y rojas."),
("esc0","Variante tres: supervivencia. Para pelear cuando vas con desventaja."),
("esc1","Q Golpe heroico, W Golpe fugaz, E Golpe majestuoso, y de pasiva Debilitamiento, que reduce el daño que hace el enemigo."),
("esc2","Cabeza: Capucha de acechador. Pecho: Armadura de soldado. Pies: Zapatos de acechador. Capa de Lymhurst."),
("esc3","Comida: tortilla de cerdo. Poción: curación mayor."),
("esc4","Cómo se juega. Golpe fugaz para ser inmune mientras el rival gasta habilidades, y luego Golpe heroico y Golpe majestuoso para castigar."),
("esc5","Dónde: mundo abierto y zonas rojas con nivel cuatro o cinco, y nieblas con nivel seis."),
("err1","Errores comunes. Primero: usar Interrumpir sin que el rival esté lanzando nada."),
("err2","Segundo: usar Golpe heroico sin saber dónde vas a acabar. Te metes en medio de todo el equipo enemigo."),
("err3","Tercero: olvidar que Golpe fugaz es un canal. Si te aturden, lo pierdes."),
("err4","Cuarto: gastar Golpe majestuoso al principio. Es tu herramienta para cuando ya estén encima."),
("vs1","¿Y contra qué armas? Según los datos de duelos en solitario del último mes, a igual poder de objeto, el Crea-reyes sufre contra el Arco de guerra, con un treinta y cinco por ciento, los Lanzasaetas, la Pica, el Sonido equilibrado y el Bastón druida."),
("vs2","Casi siempre entre treinta y cinco y cuarenta y uno por ciento. Son armas de rango que te castigan antes de que llegues."),
("vs3","Contra armas cuerpo a cuerpo, el Crea-reyes aguanta bien, y por eso es tan buena para entrar con velocidad."),
("vs4","Contra los arcos, no los persigas de frente: usa Golpe heroico desde un ángulo o desde una esquina, y Voluntad férrea para cerrar distancia."),
("fin1","Resumen: para empezar, la de solitario, porque con piezas sencillas ya peleas en cualquier zona. Y si te ha servido, suscríbete a RediekYT para no perderte el siguiente."),
("fin2","¿Qué arma quieres que analice así en el próximo vídeo largo? Déjamelo en los comentarios y suscríbete a RediekYT para más builds."),
]
SECTIONS=[list(s) for s in SECTIONS]
for s in SECTIONS:
    if s[0]=='pvp': s[1]='VARIANTE 1 · <b>PvP SOLO</b>'
    if s[0]=='pve': s[1]='VARIANTE 2 · <b>GRUPO PEQUEÑO</b>';s[5]='GRUPO'
    if s[0]=='esc': s[1]='VARIANTE 3 · <b>SUPERVIVENCIA</b>';s[5]='SUPERVIVENCIA'
T='T8_'
STH=T+'HEAD_LEATHER_MORGANA';SA=T+'ARMOR_PLATE_SET1';HELL=T+'ARMOR_LEATHER_HELL';STS=T+'SHOES_LEATHER_MORGANA';LYM=T+'CAPEITEM_FW_LYMHURST'
SCENES={
'hook1':R(C(item(WEP,'Crea-reyes','ENCIMA DEL ENEMIGO',kw='crea',size=150)),C(chip('Golpe heroico: entras','ko',kw='heroico'),chip('Interrumpir: cortas hechizos','bl',kw='interrumpir'),chip('Golpe majestuoso: lanza a todos','gd',kw='majestuoso'))),
'hook2':C(big('<span class="g">3 BUILDS</span> completas',kw='tres'),R(chip('Solo','ko',kw='solitario'),chip('Grupo pequeño','gd',kw='grupo'),chip('Supervivencia','bl',kw='supervivencia'))),
'base1':R(bigsp('Heroic Strike','Q · GOLPE HEROICO',kw='golpe'),C(chip('Carrera con ataque','ko',kw='carrera'),chip('Te da velocidad','ok',kw='velocidad'),spell('Heroic Cleave','Hendidura: giro en área','bl',kw='hendidura'))),
'base2':R(bigsp('Interrupt','INTERRUMPIR',kw='interrumpir'),bigsp('Splitting Slash','CORTE SEPARADOR',kw='corte'),bigsp('Hamstring','PARALIZACIÓN',kw='paralizacion'),bigsp('Parry Strike','GOLPE FUGAZ',kw='fugaz'),bigsp('Iron Will','VOLUNTAD FÉRREA',kw='voluntad')),
'base3':R(bigsp('Majestic Smash','E · GOLPE MAJESTUOSO',kw='majestuoso'),C(chip('Giras la espada','ko',kw='giras'),chip('Lanza por los aires','gd',kw='lanzas'),chip('Rompe formaciones','ok',kw='formacion'))),
'base4':C(big('REGLA DE ORO',kw='regla'),chip('Interrumpir con el hechizo largo','ok',kw='interrumpir',fs=22),chip('Antes, lo gastas sin efecto','gd',kw='antes',fs=20)),
'pvp0':C(big('VARIANTE 1',kw='variante'),chip('PvP en solitario','ko',kw='pvp',fs=22),big2('Pégate y <span class="r">no sueltes</span>',kw='pegarte',a='up')),
'pvp1':R(bigsp('Heroic Strike','Q',kw='q'),bigsp('Interrupt','W',kw='w'),bigsp('Majestic Smash','E',kw='e'),bigsp('Heroic Fighting','PASIVA · LUCHA HEROICA',kw='lucha')),
'pvp2':R(item(STH,'Capucha de acechador','CABEZA',kw='capucha',size=100),item(SA,'Armadura de soldado','PECHO',kw='armadura',size=100),C(chip('La más usada en 28 días','gd',kw='usada'))),
'pvp3':R(item(STS,'Zapatos de acechador','BOTAS',kw='zapatos',size=95),item(LYM,'Capa de Lymhurst','CAPA',kw='capa',size=95)),
'pvp4':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'pvp5':C(big2('EL COMBO',kw='combo'),keys([('1','Heroic Strike','ENTRA','golpe'),('2','Heroic Fighting','CARGA','basicos')],kw='')),
'pvp6':C(big2('EL COMBO',kw='tres'),keys([('3','Interrupt','INTERRUMPE','interrumpir'),('4','Majestic Smash','REMATA','majestuoso')],kw='')),
'pvp7':C(R(zone('amarilla',OK,'Nivel 4-5',kw='cuatro'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('SUSCRÍBETE a RediekYT','ko',kw='suscribete',fs=26),chip('Cada semana, un arma completa','gd',kw='semana',a='up')),
'pve0':C(big('VARIANTE 2',kw='variante'),chip('Grupo pequeño','gd',kw='grupo',fs=22),big2('Rompe <span class="g">formaciones</span>',kw='rompe',a='up')),
'pve1':R(bigsp('Heroic Cleave','Q · HENDIDURA',kw='hendidura'),bigsp('Splitting Slash','W · CORTE SEPARADOR',kw='corte'),C(chip('Golpea a varios','ko',kw='varios'),chip('Daña en línea','bl',kw='linea'))),
'pve2':R(item(STH,'Capucha de acechador','CABEZA',kw='capucha',size=90),item(HELL,'Chaqueta de vándalo','PECHO',kw='chaqueta',size=90),item(STS,'Zapatos de acechador','BOTAS',kw='zapatos',size=90),item(LYM,'Capa de Lymhurst','CAPA',kw='capa',size=90)),
'pve3':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T7_POTION_REVIVE','Poción de gigantismo mayor','POCIÓN',kw='pocion')),
'pve4':C(big2('LA CLAVE',kw='clave'),keys([('1','Heroic Cleave','ENGANCHA','hendidura'),('2','Majestic Smash','LANZA','majestuoso')],kw=''),chip('Tu equipo remata','gd',kw='remata',a='up')),
'pve5':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('Pequeños grupos y capturas','gd',kw='pequenos',a='up')),
'esc0':C(big('VARIANTE 3',kw='variante'),chip('Supervivencia','bl',kw='supervivencia',fs=22),big2('Pelea con <span class="b">desventaja</span>',kw='desventaja',a='up')),
'esc1':R(bigsp('Heroic Strike','Q',kw='q'),bigsp('Parry Strike','W · GOLPE FUGAZ',kw='fugaz'),bigsp('Majestic Smash','E',kw='e'),bigsp('Weakening','PASIVA',kw='debilitamiento')),
'esc2':R(item(STH,'Capucha de acechador','CABEZA',kw='cabeza',size=90),item(SA,'Armadura de soldado','PECHO',kw='pecho',size=90),item(STS,'Zapatos de acechador','BOTAS',kw='pies',size=90),item(LYM,'Capa de Lymhurst','CAPA',kw='capa',size=90)),
'esc3':R(item('T7_MEAL_OMELETTE','Tortilla de cerdo','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'esc4':C(big2('CÓMO SE JUEGA',kw='juega'),keys([('1','Parry Strike','INMUNE','fugaz'),('2','Heroic Strike','ENTRA','heroico'),('3','Majestic Smash','CASTIGA','majestuoso')],kw='')),
'esc5':C(R(zone('roja',OK,'Nivel 4-5',kw='cuatro'),zone('negra','6','Nieblas',kw='nieblas'))),
'err1':C(big('ERRORES <span class="r">COMUNES</span>',kw='errores'),chip('1 · Interrumpir sin hechizo','ko',kw='primero',a='up'),chip('Lo gastas en vano','gd',kw='lanzando',a='up')),
'err2':C(chip('2 · Golpe heroico a ciegas','ko',kw='segundo',fs=22),chip('Acabas en medio del equipo enemigo','gd',kw='acabar',a='up')),
'err3':C(chip('3 · Golpe fugaz es un canal','ko',kw='tercero',fs=22),chip('Si te aturden, lo pierdes','gd',kw='aturden',a='up')),
'err4':C(chip('4 · Golpe majestuoso al principio','ko',kw='cuarto',fs=22),chip('Guárdalo para cuando estén encima','ok',kw='encima',a='up')),
'vs1':C(big2('¿Contra qué armas <span class="r">sufre</span>?',kw='armas'),chip('Duelos en solitario · último mes · igual poder de objeto · albionfreemarket.com','bl',kw='segun',fs=12,a='up'),R(vs('T8_2H_WARBOW','Arco de guerra','35 %','lose',kw='arco'),vs('T8_2H_DUALCROSSBOW_HELL','Lanzasaetas','37 %','lose',kw='lanzasaetas'),vs('T8_2H_SPEAR','Pica','41 %','lose',kw='pica'),vs('T8_2H_ARCANE_RINGPAIR_AVALON','Sonido equilibrado','39 %','lose',kw='sonido'),vs('T8_MAIN_NATURESTAFF_KEEPER','Bastón druida','40 %','lose',kw='druida'),nw=True)),
'vs2':C(R(chip('Armas de rango','ko',kw='rango'),chip('Te castigan antes de llegar','ko',kw='castigan'),chip('35 - 41 % de victorias','gd',kw='casi'))),
'vs3':C(big2('Cuerpo a cuerpo: <span class="v">aguanta</span>',kw='cuerpo'),chip('Por eso entra con velocidad','ok',kw='entrar',a='up')),
'vs4':C(chip('No persigas arcos de frente','ko',kw='arcos',fs=22),chip('Golpe heroico en ángulo','gd',kw='angulo',a='up'),bigsp('Iron Will','VOLUNTAD FÉRREA',kw='voluntad')),
'fin1':C(big('La más sencilla: <span class="g">SOLITARIO</span>',kw='sencilla',c='big2'),R(item(STH,'','',kw='piezas',size=80),item(SA,'','',kw='',size=80),item(STS,'','',kw='',size=80)),chip('Suscríbete a RediekYT','ko',kw='suscribete',a='up')),
'fin2':C(big2('¿Qué arma <span class="g">analizo</span> después?',kw='arma'),chip('Déjalo en los comentarios','gd',kw='comentarios',fs=22,a='up'),chip('SUSCRÍBETE a RediekYT','ko',kw='suscribete',fs=26)),
}
def PG(title,items,note):return {'title':title,'items':items,'note':note}
PANEL={
'pvp':PG('PvP EN SOLITARIO',[[WEP,'ARMA'],['Heroic Strike','Q',1],['Interrupt','W',1],['Majestic Smash','E',1],[STH,'CABEZA'],[SA,'PECHO'],[STS,'BOTAS'],[LYM,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'pve':PG('GRUPO PEQUEÑO',[[WEP,'ARMA'],['Heroic Cleave','Q',1],['Splitting Slash','W',1],['Majestic Smash','E',1],[STH,'CABEZA'],[HELL,'PECHO'],[STS,'BOTAS'],[LYM,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T7_POTION_REVIVE','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'esc':PG('SUPERVIVENCIA',[[WEP,'ARMA'],['Heroic Strike','Q',1],['Parry Strike','W',1],['Majestic Smash','E',1],[STH,'CABEZA'],[SA,'PECHO'],[STS,'BOTAS'],[LYM,'CAPA'],['T7_MEAL_OMELETTE','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Roja 4-5<br>Nieblas 6'),
'base':PG('CREA-REYES',[[WEP,'ARMA'],['Heroic Strike','Q',1],['Interrupt','W',1],['Majestic Smash','E',1]],'E lanza a todos por los aires'),
}
MINI=dict(c1='#6a5a10',c2='#2a2204',g='rgba(255,215,70,.55)',top='3 BUILDS · SOLO · GRUPO · SUPERVIVENCIA',weapon=WEP,
 left=[('SPELL_Heroic_Strike','ENTRA','#ff6b6b'),('SPELL_Interrupt','CORTA','#6fc3ff')],
 right=[('SPELL_Majestic_Smash','LANZA','#ffd23f'),('SPELL_Heroic_Fighting','CARGA','#7dff9a')],
 text='LANZA A <span>TODOS</span>',fs=128)
PUB=dict(title='LANZA A TODOS 👑 | Crea-reyes: 3 Builds PvP, Grupo y Supervivencia | Albion Online',
 desc='El Crea-reyes entra con Golpe heroico, interrumpe hechizos y lanza a todos por los aires con Golpe majestuoso. Te enseño 3 builds (PvP en solitario, grupo pequeño y supervivencia), el combo, los errores más comunes y contra qué armas ganas o pierdes.',
 base='Cómo funciona el Crea-reyes',pvp='PvP en solitario',pve='PvP en grupo pequeño',esc='Supervivencia',
 fuentes='datos del juego (ao-bin-dumps) y albionfreemarket.com (equipo más usado y duelos en solitario); las variantes de grupo y supervivencia son adaptaciones',
 tags='#AlbionOnline #Albion #BuildAlbion #CreaReyes #AlbionPvP #GuiaAlbion')

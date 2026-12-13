import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor'))
from kit import *
WEP='T8_MAIN_SCIMITAR_MORGANA'
BRAND='ALBION ONLINE · HOJA CLARENT'
LINES=[('hook1', 'La Hoja Clarent es la espada que te pone en cualquier pelea: Golpe heroico te mete corriendo, y Corte creciente lanza una onda demoníaca que atraviesa a todos.'),
('hook2', 'Tres builds de un vistazo: solitario, para pelear y no caer. Grupo pequeño, para inmovilizar y debilitar. Y supervivencia, para aguantar y salir. Con el combo, los errores y los duelos.'),
('base1', 'Primero, lo básico. Es una espada de una mano con escudo en la otra. Su Q puede ser Golpe heroico, que corre hacia el enemigo y te da velocidad, o Hendidura heroica, un giro en área.'),
('base2', 'La W cambia según el momento: Ciclón de cuchillas, que gira dañando. Interrumpir, que corta su hechizo. Corte separador, que inmoviliza en línea. Paralización, que combina dos golpes. Golpe fugaz, una postura donde eres inmune. Y Voluntad férrea, que sube tu defensa y tu velocidad.'),
('base3', 'Y la E, Corte creciente: disparas una onda demoníaca que perfora y daña a todos los enemigos de la línea. Es tu daño a distancia.'),
('base4', 'Regla de oro: no uses Golpe fugaz para empezar la pelea. Es tu inmunidad, guárdala para cuando te vayan a pegar fuerte.'),
('pvp0', 'Variante uno: PvP en solitario. Es la build de pelear sin caer.'),
('pvp1', 'En el arma: Q Golpe heroico, W Paralización, E Corte creciente, y de pasiva Lucha heroica: cada pocos golpes ganas una carga de poder.'),
('pvp2', 'En la cabeza, Capucha de acechador, la más usada con la Hoja Clarent en las tres regiones. Activa: Agonía mortal, que sube todo tu daño. Pasiva: Decisiones rápidas.'),
('pvp3', 'En el pecho, Chaqueta de mercenario con Sed de sangre, que te cura al instante. Pasiva: Prontitud. En los pies, Zapatos de asesino con Esquivar. Pasiva: Mente equilibrada. Capa de Contrabandista y Partecaras en la otra mano.'),
('pvp4', 'Comida: guiso de anguila. Poción: curación mayor.'),
('pvp5', 'El combo. Uno: Golpe heroico para entrar con velocidad. Dos: Paralización para combinar dos golpes.'),
('pvp6', 'Tres: Corte creciente para dañar en línea. Cuatro: ataques básicos con Lucha heroica para subir tus cargas.'),
('pvp7', 'Dónde usarla: mundo abierto, mazmorras corruptas y zonas rojas, con equipo de nivel cuatro o cinco. Y si este consejo te ahorra una muerte, suscríbete a RediekYT: cada semana desglosamos un arma completa así.'),
('pve0', 'Variante dos: grupo pequeño. Aquí la Hoja Clarent inmoviliza y debilita al objetivo.'),
('pve1', 'Cambias la Q a Hendidura heroica, para golpear a varios, y la W a Corte separador, que inmoviliza en línea.'),
('pve2', 'Cabeza: Capucha de acechador con Purificación. Pasiva: Decisiones rápidas. Pecho: Chaqueta de mercenario con Escudo Inferno. Pasiva: Prontitud.'),
('pve3', 'Pies: Zapatos de asesino con Esquivar. Pasiva: Mente equilibrada. Capa de Contrabandista. Comida: guiso de ternera. Poción: gigantismo mayor. Y de pasiva del arma, Debilitamiento: cada golpe baja el daño del enemigo.'),
('pve4', 'La clave: Corte separador para inmovilizar, Hendidura heroica sobre el grupo, y los ataques básicos con Debilitamiento para bajar su daño.'),
('pve5', 'Dónde: pequeños grupos de PvP y capturas, con equipo de nivel cuatro o cinco en zonas amarillas y rojas.'),
('esc0', 'Variante tres: supervivencia. Para aguantar y salir.'),
('esc1', 'Q Golpe heroico, W Golpe fugaz, E Corte creciente, y de pasiva Defensa aumentada: más resistencia a todo.'),
('esc2', 'Cabeza: Capucha de acechador con Agonía mortal. Pasiva: Decisiones rápidas. Pecho: Chaqueta de mercenario con Curar heridas. Pasiva: Prontitud.'),
('esc3', 'Pies: Zapatos de asesino con Esquivar. Pasiva: Mente equilibrada. Capa de Contrabandista. Comida: cerdo asado. Poción: curación mayor.'),
('esc4', 'Cómo se juega. Golpe heroico para entrar, Golpe fugaz para ser inmune cuando te peguen, y Corte creciente para castigar desde la línea.'),
('esc5', 'Dónde: mazmorras de solitario, nieblas y zona negra, con nivel seis o más para pelear. Con nivel cuatro, solo para aguantar y salir.'),
('err1', 'Errores comunes. Primero: gastar Golpe fugaz al empezar la pelea.'),
('err2', 'Segundo: olvidar Interrumpir contra magos. Cortar su hechizo cambia el combate.'),
('err3', 'Tercero: pelear contra bastones y arcos de lejos. Te ganan por alcance.'),
('err4', 'Cuarto: no llevar escudo. El Partecaras es la mano más usada con esta espada.'),
('vs1', '¿Y contra qué armas? Según los datos de duelos en solitario del último mes, a igual poder de objeto, la Hoja Clarent sufre contra el Bastón infernal, con un treinta y dos por ciento, el Fuego incontrolable, la Lanza de trinidad, el Perforador de niebla y el Arco de guerra.'),
('vs2', 'Casi siempre entre treinta y dos y treinta y ocho por ciento. Son armas con mucho alcance o mucho daño.'),
('vs3', 'En cambio, gana a los Guantes de peleador, con un sesenta y cinco por ciento, y a la Gran hacha, con un cincuenta y nueve.'),
('vs4', 'Contra las que te ganan, no pelees de lejos: entra con Golpe heroico y usa Golpe fugaz cuando te peguen.'),
('fin1', 'Resumen: para empezar, la de solitario, porque con piezas sencillas ya peleas bien. Y si te ha servido, suscríbete a RediekYT para no perderte el siguiente.'),
('fin2', '¿Qué arma quieres que analice así en el próximo vídeo largo? Déjamelo en los comentarios y suscríbete a RediekYT para más builds.')]
SECTIONS=[list(s) for s in SECTIONS]
for s in SECTIONS:
    if s[0]=='pvp': s[1]='VARIANTE 1 · <b>PvP SOLO</b>'
    if s[0]=='pve': s[1]='VARIANTE 2 · <b>GRUPO PEQUEÑO</b>';s[5]='GRUPO'
    if s[0]=='esc': s[1]='VARIANTE 3 · <b>SUPERVIVENCIA</b>';s[5]='SUPERVIVENCIA'
T='T8_'
STK=T+'HEAD_LEATHER_MORGANA';MJ=T+'ARMOR_LEATHER_SET1';ASH=T+'SHOES_LEATHER_SET3';SMU=T+'CAPEITEM_SMUGGLER';FACE=T+'OFF_SPIKEDSHIELD_MORGANA'
SCENES={
'hook1':R(C(item(WEP,'Hoja Clarent','SIEMPRE EN LA PELEA',kw='clarent',size=150)),C(chip('Golpe heroico: entras','ko',kw='heroico'),chip('Corte creciente: perfora','gd',kw='creciente'))),
'hook2':C(big('<span class="g">3 BUILDS</span> de un vistazo',kw='tres'),R(chip('Solo: pelear sin caer','ko',kw='solitario'),chip('Grupo: inmovilizar','gd',kw='grupo'),chip('Supervivencia: salir','bl',kw='supervivencia')),R(item(STK,'','',kw='',size=70),item(MJ,'','',kw='',size=70),item(ASH,'','',kw='',size=70),item(FACE,'','',kw='',size=70))),
'base1':R(bigsp('Heroic Strike','Q · GOLPE HEROICO',kw='golpe'),C(chip('Corre al enemigo','ko',kw='corre'),spell('Heroic Cleave','Hendidura: giro en área','gd',kw='hendidura'),item(FACE,'Partecaras','MANO IZQUIERDA',kw='escudo',size=70))),
'base2':R(bigsp('Blade Cyclone','CICLÓN',kw='ciclon'),bigsp('Interrupt','INTERRUMPIR',kw='interrumpir'),bigsp('Splitting Slash','CORTE SEPARADOR',kw='separador'),bigsp('Hamstring','PARALIZACIÓN',kw='paralizacion'),bigsp('Parry Strike','GOLPE FUGAZ',kw='fugaz'),bigsp('Iron Will','VOLUNTAD FÉRREA',kw='voluntad')),
'base3':R(bigsp('Crescent Slash','E · CORTE CRECIENTE',kw='corte'),C(chip('Onda demoníaca','ko',kw='onda'),chip('Perfora la línea','gd',kw='perfora'),chip('Daño a distancia','bl',kw='distancia'))),
'base4':C(big('REGLA DE ORO',kw='regla'),chip('Golpe fugaz: inmunidad','ko',kw='fugaz',fs=22),chip('No para empezar la pelea','gd',kw='empezar',fs=20)),
'pvp0':C(big('VARIANTE 1',kw='variante'),chip('PvP en solitario','ko',kw='pvp',fs=22),big2('Pelea sin <span class="r">caer</span>',kw='pelear',a='up')),
'pvp1':R(bigsp('Heroic Strike','Q',kw='q'),bigsp('Hamstring','W',kw='w'),bigsp('Crescent Slash','E',kw='e'),bigsp('Heroic Fighting','PASIVA',kw='pasiva')),
'pvp2':R(item(STK,'Capucha de acechador','CABEZA',kw='capucha',size=100),C(chip('La más usada, 3 regiones','gd',kw='usada'),chip('Agonía mortal: más daño','ko',kw='agonia'),chip('Pasiva: Decisiones rápidas','bl',kw='decisiones'))),
'pvp3':R(item(MJ,'Chaqueta de mercenario','PECHO',kw='chaqueta',size=80),item(ASH,'Zapatos de asesino','BOTAS',kw='zapatos',size=80),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=80),item(FACE,'Partecaras','ESCUDO',kw='partecaras',size=80)),
'pvp4':R(item('T8_MEAL_STEW_FISH','Guiso de anguila','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'pvp5':C(big2('EL COMBO',kw='combo'),keys([('1','Heroic Strike','ENTRA','heroico'),('2','Hamstring','2 GOLPES','paralizacion')],kw='')),
'pvp6':C(big2('EL COMBO',kw='tres'),keys([('3','Crescent Slash','EN LÍNEA','corte'),('4','Heroic Fighting','BÁSICOS','basicos')],kw=''),chip('Sube tus cargas','gd',kw='cargas')),
'pvp7':C(R(zone('amarilla',OK,'Nivel 4-5',kw='cuatro'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('SUSCRÍBETE a RediekYT','ko',kw='suscribete',fs=26),chip('Cada semana, un arma completa','gd',kw='semana',a='up')),
'pve0':C(big('VARIANTE 2',kw='variante'),chip('Grupo pequeño','gd',kw='grupo',fs=22),big2('Inmoviliza y <span class="g">debilita</span>',kw='inmoviliza',a='up')),
'pve1':R(bigsp('Heroic Cleave','Q · HENDIDURA',kw='hendidura'),bigsp('Splitting Slash','W · CORTE SEPARADOR',kw='separador'),C(chip('Golpea a varios','ko',kw='varios'),chip('Inmoviliza en línea','bl',kw='inmoviliza'))),
'pve2':R(item(STK,'Capucha de acechador','CABEZA',kw='cabeza',size=90),item(MJ,'Chaqueta de mercenario','PECHO',kw='pecho',size=90),C(chip('Purificación · Decisiones rápidas','ko',kw='purificacion',fs=15),chip('Escudo Inferno · Prontitud','ok',kw='inferno',fs=16))),
'pve3':R(item(ASH,'Zapatos de asesino','BOTAS',kw='pies',size=80),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=80),item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida',size=80),item('T7_POTION_REVIVE','Gigantismo mayor','POCIÓN',kw='pocion',size=80),spell('Weakening','Debilitamiento: baja su daño','bl',kw='debilitamiento')),
'pve4':C(big2('LA CLAVE',kw='clave'),keys([('1','Splitting Slash','INMOVILIZA','separador'),('2','Heroic Cleave','SOBRE EL GRUPO','hendidura'),('3','Weakening','BÁSICOS','basicos')],kw='')),
'pve5':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('Pequeños grupos y capturas','gd',kw='pequenos',a='up')),
'esc0':C(big('VARIANTE 3',kw='variante'),chip('Supervivencia','bl',kw='supervivencia',fs=22),big2('Aguanta y <span class="b">sal</span>',kw='aguantar',a='up')),
'esc1':R(bigsp('Heroic Strike','Q',kw='q'),bigsp('Parry Strike','W · GOLPE FUGAZ',kw='w'),bigsp('Crescent Slash','E',kw='e'),bigsp('Increased Defense','PASIVA',kw='defensa')),
'esc2':R(item(STK,'Capucha de acechador','CABEZA',kw='cabeza',size=90),item(MJ,'Chaqueta de mercenario','PECHO',kw='pecho',size=90),C(chip('Agonía mortal · Decisiones rápidas','ok',kw='agonia',fs=15),chip('Curar heridas · Prontitud','ko',kw='curar',fs=16))),
'esc3':R(item(ASH,'Zapatos de asesino','BOTAS',kw='pies',size=80),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=80),item('T7_MEAL_ROAST','Cerdo asado','COMIDA',kw='comida',size=80),item('T6_POTION_HEAL','Curación mayor','POCIÓN',kw='pocion',size=80),chip('Esquivar · Mente equilibrada','bl',kw='esquivar',fs=15)),
'esc4':C(big2('CÓMO SE JUEGA',kw='juega'),keys([('1','Heroic Strike','ENTRA','heroico'),('2','Parry Strike','INMUNE','fugaz'),('3','Crescent Slash','CASTIGA','creciente')],kw='')),
'esc5':R(zone('negra','6+','Para pelear',kw='seis'),zone('negra','4','Solo aguantar y salir',kw='cuatro')),
'err1':C(big('ERRORES <span class="r">COMUNES</span>',kw='errores'),chip('1 · Golpe fugaz al empezar','ko',kw='primero',a='up'),chip('Es tu inmunidad','gd',kw='inmunidad',a='up')),
'err2':C(chip('2 · Olvidar Interrumpir','ko',kw='segundo',fs=22),chip('Corta el hechizo de magos','gd',kw='hechizo',a='up')),
'err3':C(chip('3 · Pelear de lejos','ko',kw='tercero',fs=22),chip('Te ganan por alcance','gd',kw='alcance',a='up')),
'err4':C(chip('4 · No llevar escudo','ko',kw='cuarto',fs=22),chip('Partecaras: el más usado','ok',kw='partecaras',a='up')),
'vs1':C(big2('¿Contra qué armas <span class="r">sufre</span>?',kw='armas'),chip('Duelos en solitario · último mes · igual poder de objeto · albionfreemarket.com','bl',kw='segun',fs=12,a='up'),R(vs('T8_2H_INFERNOSTAFF','Bastón infernal','32 %','lose',kw='infernal'),vs('T8_MAIN_FIRESTAFF_KEEPER','Fuego incontrolable','36 %','lose',kw='incontrolable'),vs('T8_2H_TRIDENT_UNDEAD','Lanza de trinidad','37 %','lose',kw='trinidad'),vs('T8_2H_BOW_AVALON','Perforador de niebla','38 %','lose',kw='perforador'),vs('T8_2H_WARBOW','Arco de guerra','38 %','lose',kw='guerra'),nw=True)),
'vs2':C(R(chip('Alcance o mucho daño','ko',kw='alcance'),chip('32 - 38 % de victorias','gd',kw='casi'))),
'vs3':C(big2('Les <span class="v">gana</span> a...',kw='cambio'),R(vs('T8_2H_KNUCKLES_SET1','Guantes de peleador','65 %','win',kw='guantes'),vs('T8_2H_AXE','Gran hacha','59 %','win',kw='hacha'),nw=True)),
'vs4':C(chip('No pelees de lejos','ko',kw='pelees',fs=24),bigsp('Heroic Strike','ENTRA CON GOLPE HEROICO',kw='heroico'),chip('Golpe fugaz cuando te peguen','gd',kw='fugaz',a='up')),
'fin1':C(big('La más sencilla: <span class="g">SOLITARIO</span>',kw='sencilla',c='big2'),R(item(STK,'','',kw='piezas',size=80),item(MJ,'','',kw='',size=80),item(ASH,'','',kw='',size=80)),chip('Suscríbete a RediekYT','ko',kw='suscribete',a='up')),
'fin2':C(big2('¿Qué arma <span class="g">analizo</span> después?',kw='arma'),chip('Déjalo en los comentarios','gd',kw='comentarios',fs=22,a='up'),chip('SUSCRÍBETE a RediekYT','ko',kw='suscribete',fs=26)),
}
def PG(title,items,note):return {'title':title,'items':items,'note':note}
PANEL={
'pvp':PG('PvP EN SOLITARIO',[[WEP,'ARMA'],['Heroic Strike','Q',1],['Hamstring','W',1],['Crescent Slash','E',1],[FACE,'ESCUDO'],[STK,'CABEZA'],[MJ,'PECHO'],[ASH,'BOTAS'],[SMU,'CAPA'],['T8_MEAL_STEW_FISH','COMIDA']],'Amarilla y roja con nivel 4-5'),
'pve':PG('GRUPO PEQUEÑO',[[WEP,'ARMA'],['Heroic Cleave','Q',1],['Splitting Slash','W',1],['Crescent Slash','E',1],[STK,'CABEZA'],[MJ,'PECHO'],[ASH,'BOTAS'],[SMU,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T7_POTION_REVIVE','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'esc':PG('SUPERVIVENCIA',[[WEP,'ARMA'],['Heroic Strike','Q',1],['Parry Strike','W',1],['Crescent Slash','E',1],[STK,'CABEZA'],[MJ,'PECHO'],[ASH,'BOTAS'],[SMU,'CAPA'],['T7_MEAL_ROAST','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Negra 6+ para pelear<br>Nivel 4: aguantar y salir'),
'base':PG('HOJA CLARENT',[[WEP,'ARMA'],['Heroic Strike','Q',1],['Hamstring','W',1],['Crescent Slash','E',1]],'E: Corte creciente<br>Onda que perfora'),
}
MINI=dict(c1='#5a1020',c2='#1c040a',g='rgba(255,70,90,.5)',top='3 BUILDS · SOLO · GRUPO · SUPERVIVENCIA',weapon=WEP,
 left=[('SPELL_Heroic_Strike','ENTRA','#ffd23f'),('SPELL_Parry_Strike','INMUNE','#6fc3ff')],
 right=[('SPELL_Crescent_Slash','PERFORA','#ff6b6b'),('SPELL_Splitting_Slash','INMOVILIZA','#d66bff')],
 text='SIEMPRE EN <span>LA PELEA</span>',fs=108)
PUB=dict(title='SIEMPRE EN LA PELEA ⚔️ | Hoja Clarent: 3 Builds PvP, Grupo y Supervivencia | Albion Online',
 desc='La Hoja Clarent te mete con Golpe heroico y perfora con Corte creciente. Te enseño 3 builds (PvP en solitario, grupo pequeño y supervivencia) con las activas y pasivas de cada pieza, el combo, los errores más comunes y contra qué armas ganas o pierdes.',
 base='Cómo funciona la Hoja Clarent',pvp='PvP en solitario',pve='PvP en grupo pequeño',esc='Supervivencia',
 fuentes='datos del juego (ao-bin-dumps) y albionfreemarket.com (equipo más usado y duelos en solitario, últimos 28 días, a igual poder de objeto); las variantes de grupo y supervivencia son adaptaciones',
 tags='#AlbionOnline #Albion #BuildAlbion #HojaClarent #AlbionPvP #GuiaAlbion')

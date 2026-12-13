import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor'))
from kit import *
WEP='T8_2H_KNUCKLES_SET1'
BRAND='ALBION ONLINE · GUANTES DE PELEADOR'
LINES=[('hook1', 'Los Guantes de peleador son la pelea de puños de Albion: Salto de dragón te mete, Triple patada te mueve, y con cada golpe tu daño sube.'),
('hook2', 'Tres builds de un vistazo: solitario, para pelear y no soltar. Grupo pequeño, para derribar y controlar. Y mazmorras, para limpiar y sobrevivir. Con el combo, los errores y los duelos.'),
('base1', 'Primero, lo básico. Son guantes de dos manos con combos de dos habilidades. Su Q puede ser Salto de dragón, para entrar. Onda de choque, que marca en área. Pasos veloces, con patadas giratorias. O Crear apertura, para empezar combos.'),
('base2', 'La W también cambia: Triple patada, que corre y patea a todos los que cruces. Golpe de revés, que derriba. Oposición, una postura defensiva con contraataque. Y Combo devastador, dos golpes que no se interrumpen.'),
('base3', 'Y la E, Géiser ardiente: golpeas el suelo y liberas un géiser de fuego delante de ti. Es tu daño en área y tu corte de pelea.'),
('base4', 'Regla de oro: guarda el Golpe de revés para el momento justo. Derribar al enemigo es lo que decide la pelea.'),
('pvp0', 'Variante uno: PvP en solitario. Es la build de pelear sin soltar.'),
('pvp1', 'En el arma: Q Salto de dragón, W Triple patada, E Géiser ardiente, y de pasiva Furia fatal: cada golpe sube tu daño.'),
('pvp2', 'En la cabeza, Capucha de asesino, la más usada con los guantes en las tres regiones. Activa: Escudo energizante, que absorbe daño. Pasiva: Meditación.'),
('pvp3', 'En el pecho, Túnica de clérigo con Espíritu infinito, una protección que te sostiene. Pasiva: Agresión. En los pies, Zapatos de asesino con Esquivar. Pasiva: Mente equilibrada. Y Capa de Contrabandista.'),
('pvp4', 'Comida: guiso de anguila. Poción: curación mayor.'),
('pvp5', 'El combo. Uno: Salto de dragón para entrar. Dos: Triple patada para moverte y castigar.'),
('pvp6', 'Tres: Géiser ardiente para el daño en área. Cuatro: ataques básicos con Furia fatal para ir subiendo el daño.'),
('pvp7', 'Dónde usarla: mundo abierto, mazmorras corruptas y zonas rojas, con equipo de nivel cuatro o cinco. Y si este consejo te ahorra una muerte, suscríbete a RediekYT: cada semana desglosamos un arma completa así.'),
('pve0', 'Variante dos: grupo pequeño. Aquí los guantes derriban al objetivo.'),
('pve1', 'Cambias la Q a Onda de choque, que marca en área, y la W a Golpe de revés, que derriba a todos los que golpeas.'),
('pve2', 'Cabeza: Capucha de asesino con Purificación. Pasiva: Meditación. Pecho: Túnica de clérigo con Espíritu infinito. Pasiva: Agresión.'),
('pve3', 'Pies: Zapatos de asesino con Esquivar. Pasiva: Mente equilibrada. Capa de Contrabandista. Comida: guiso de ternera. Poción: gigantismo mayor.'),
('pve4', 'La clave: Onda de choque sobre el grupo enemigo, Golpe de revés para derribar, y Géiser ardiente para rematar. Y la pasiva Difícil de atrapar te protege al usar la W.'),
('pve5', 'Dónde: pequeños grupos de PvP y capturas, con equipo de nivel cuatro o cinco en zonas amarillas y rojas.'),
('esc0', 'Variante tres: mazmorras. Para limpiar rápido y sobrevivir.'),
('esc1', 'Q Pasos veloces, W Oposición, E Géiser ardiente, y de pasiva Deprisa: más velocidad de movimiento.'),
('esc2', 'Cabeza: Capucha de asesino con Escudo energizante. Pasiva: Meditación. Pecho: Túnica de clérigo con Curar heridas. Pasiva: Agresión.'),
('esc3', 'Pies: Zapatos de asesino con Esquivar. Pasiva: Mente equilibrada. Capa de Contrabandista. Comida: cerdo asado. Poción: curación mayor.'),
('esc4', 'Cómo se juega. Pasos veloces para mover y patear en área, Oposición para aguantar y contraatacar, y Géiser ardiente para limpiar.'),
('esc5', 'Dónde: mazmorras de solitario y grupo, con nivel cuatro o cinco en zonas verdes y azules.'),
('err1', 'Errores comunes. Primero: gastar Salto de dragón sin tener el resto del combo listo.'),
('err2', 'Segundo: dejar de pegar. Furia fatal sube con cada golpe, y si paras, pierdes el daño.'),
('err3', 'Tercero: pelear contra lanzas de frente. Te frenan antes de que llegues.'),
('err4', 'Cuarto: no usar Oposición cuando te rodean. Es tu defensa gratis.'),
('vs1', '¿Y contra qué armas? Según los datos de duelos en solitario del último mes, a igual poder de objeto, los Guantes de peleador sufren contra la Lanza de trinidad, con un veintinueve por ciento, el Perforador de niebla, la Calavera maldita y la Lanza de garza.'),
('vs2', 'Casi siempre entre veintinueve y treinta y ocho por ciento. Son armas de lanza o de arco con alcance.'),
('vs3', 'En cambio, ganan a la Gran hacha, con un sesenta y seis por ciento, al Arco susurrante, al Gran bastón de naturaleza, al Arco de Badon y al Arco largo.'),
('vs4', 'Contra las que te ganan, no pelees de lejos: acércate con Salto de dragón y no les dejes espacio.'),
('fin1', 'Resumen: para empezar, la de solitario, porque con piezas sencillas ya peleas bien. Y si te ha servido, suscríbete a RediekYT para no perderte el siguiente.'),
('fin2', '¿Qué arma quieres que analice así en el próximo vídeo largo? Déjamelo en los comentarios y suscríbete a RediekYT para más builds.')]
SECTIONS=[list(s) for s in SECTIONS]
for s in SECTIONS:
    if s[0]=='pvp': s[1]='VARIANTE 1 · <b>PvP SOLO</b>'
    if s[0]=='pve': s[1]='VARIANTE 2 · <b>GRUPO PEQUEÑO</b>';s[5]='GRUPO'
    if s[0]=='esc': s[1]='VARIANTE 3 · <b>MAZMORRAS</b>';s[5]='MAZMORRAS'
T='T8_'
AHOOD=T+'HEAD_LEATHER_SET3';CLR=T+'ARMOR_CLOTH_SET2';ASH=T+'SHOES_LEATHER_SET3';SMU=T+'CAPEITEM_SMUGGLER'
SCENES={
'hook1':R(C(item(WEP,'Guantes de peleador','PELEA SIN SOLTAR',kw='guantes',size=150)),C(chip('Salto de dragón: entras','ko',kw='salto'),chip('Furia fatal: más daño','gd',kw='furia'))),
'hook2':C(big('<span class="g">3 BUILDS</span> de un vistazo',kw='tres'),R(chip('Solo: pelear sin soltar','ko',kw='solitario'),chip('Grupo: derribar y controlar','gd',kw='grupo'),chip('Mazmorras: limpiar','bl',kw='mazmorras')),R(item(AHOOD,'','',kw='',size=70),item(CLR,'','',kw='',size=70),item(ASH,'','',kw='',size=70),item(SMU,'','',kw='',size=70))),
'base1':R(bigsp('Dragon Leap','Q · SALTO DE DRAGÓN',kw='salto'),C(spell('Shockwave','Onda de choque','ko',kw='onda'),spell('Fleet Footwork','Pasos veloces','gd',kw='pasos'),spell('Create Opening','Crear apertura','ok',kw='crear'))),
'base2':R(bigsp('Triple Kick','TRIPLE PATADA',kw='triple'),bigsp('Backhand Strike','GOLPE DE REVÉS',kw='reves'),bigsp('Counter','OPOSICIÓN',kw='oposicion'),bigsp('Devastating Combo','COMBO DEVASTADOR',kw='combo')),
'base3':R(bigsp('Blazing Geyser','E · GÉISER ARDIENTE',kw='geiser'),C(chip('Golpeas el suelo','ko',kw='golpeas'),chip('Géiser de fuego','gd',kw='fuego'),chip('Daño en área','bl',kw='area'))),
'base4':C(big('REGLA DE ORO',kw='regla'),chip('Golpe de revés: derriba','ko',kw='reves',fs=22),chip('Guárdalo para el momento justo','gd',kw='justo',fs=20)),
'pvp0':C(big('VARIANTE 1',kw='variante'),chip('PvP en solitario','ko',kw='pvp',fs=22),big2('Pelea <span class="r">sin soltar</span>',kw='pelear',a='up')),
'pvp1':R(bigsp('Dragon Leap','Q',kw='q'),bigsp('Triple Kick','W',kw='w'),bigsp('Blazing Geyser','E',kw='e'),bigsp('Fatal Fury','PASIVA',kw='pasiva')),
'pvp2':R(item(AHOOD,'Capucha de asesino','CABEZA',kw='capucha',size=100),C(chip('La más usada, 3 regiones','gd',kw='usada'),chip('Escudo energizante','ko',kw='escudo'),chip('Pasiva: Meditación','bl',kw='meditacion'))),
'pvp3':R(item(CLR,'Túnica de clérigo','PECHO',kw='tunica',size=80),item(ASH,'Zapatos de asesino','BOTAS',kw='zapatos',size=80),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=80),C(chip('Espíritu infinito · Agresión','ko',kw='espiritu',fs=15),chip('Esquivar · Mente equilibrada','ok',kw='esquivar',fs=16))),
'pvp4':R(item('T8_MEAL_STEW_FISH','Guiso de anguila','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'pvp5':C(big2('EL COMBO',kw='combo'),keys([('1','Dragon Leap','ENTRA','salto'),('2','Triple Kick','CASTIGA','triple')],kw='')),
'pvp6':C(big2('EL COMBO',kw='tres'),keys([('3','Blazing Geyser','DAÑO EN ÁREA','geiser'),('4','Fatal Fury','BÁSICOS','basicos')],kw=''),chip('Cada golpe sube el daño','gd',kw='sube')),
'pvp7':C(R(zone('amarilla',OK,'Nivel 4-5',kw='cuatro'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('SUSCRÍBETE a RediekYT','ko',kw='suscribete',fs=26),chip('Cada semana, un arma completa','gd',kw='semana',a='up')),
'pve0':C(big('VARIANTE 2',kw='variante'),chip('Grupo pequeño','gd',kw='grupo',fs=22),big2('Derriba al <span class="g">objetivo</span>',kw='derriban',a='up')),
'pve1':R(bigsp('Shockwave','Q · ONDA DE CHOQUE',kw='onda'),bigsp('Backhand Strike','W · GOLPE DE REVÉS',kw='reves'),C(chip('Marca en área','ko',kw='marca'),chip('Derriba a todos','bl',kw='derriba'))),
'pve2':R(item(AHOOD,'Capucha de asesino','CABEZA',kw='cabeza',size=90),item(CLR,'Túnica de clérigo','PECHO',kw='pecho',size=90),C(chip('Purificación · Meditación','ko',kw='purificacion',fs=15),chip('Espíritu infinito · Agresión','ok',kw='espiritu',fs=15))),
'pve3':R(item(ASH,'Zapatos de asesino','BOTAS',kw='pies',size=80),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=80),item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida',size=80),item('T7_POTION_REVIVE','Gigantismo mayor','POCIÓN',kw='pocion',size=80),chip('Esquivar · Mente equilibrada','bl',kw='esquivar',fs=15)),
'pve4':C(big2('LA CLAVE',kw='clave'),keys([('1','Shockwave','ONDA DE CHOQUE','onda'),('2','Backhand Strike','DERRIBA','reves'),('3','Blazing Geyser','REMATA','geiser')],kw=''),chip('Difícil de atrapar protege tu W','gd',kw='dificil',a='up')),
'pve5':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('Pequeños grupos y capturas','gd',kw='pequenos',a='up')),
'esc0':C(big('VARIANTE 3',kw='variante'),chip('Mazmorras','ok',kw='mazmorras',fs=22),big2('Limpia y <span class="g">sobrevive</span>',kw='limpiar',a='up')),
'esc1':R(bigsp('Fleet Footwork','Q · PASOS VELOCES',kw='q'),bigsp('Counter','W · OPOSICIÓN',kw='w'),bigsp('Blazing Geyser','E',kw='e'),bigsp('Rushdown','PASIVA · DEPRISA',kw='deprisa')),
'esc2':R(item(AHOOD,'Capucha de asesino','CABEZA',kw='cabeza',size=90),item(CLR,'Túnica de clérigo','PECHO',kw='pecho',size=90),C(chip('Escudo energizante · Meditación','ok',kw='escudo',fs=15),chip('Curar heridas · Agresión','ko',kw='curar',fs=16))),
'esc3':R(item(ASH,'Zapatos de asesino','BOTAS',kw='pies',size=80),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=80),item('T7_MEAL_ROAST','Cerdo asado','COMIDA',kw='comida',size=80),item('T6_POTION_HEAL','Curación mayor','POCIÓN',kw='pocion',size=80),chip('Esquivar · Mente equilibrada','bl',kw='esquivar',fs=15)),
'esc4':C(big2('CÓMO SE JUEGA',kw='juega'),keys([('1','Fleet Footwork','PATEA EN ÁREA','pasos'),('2','Counter','AGUANTA','oposicion'),('3','Blazing Geyser','LIMPIA','geiser')],kw='')),
'esc5':C(R(zone('verde',OK,'Nivel 4-5',kw='verdes'),zone('azul',OK,'Nivel 4-5',kw='azules')),chip('Mazmorras solo y en grupo','ok',kw='mazmorras',a='up')),
'err1':C(big('ERRORES <span class="r">COMUNES</span>',kw='errores'),chip('1 · Salto sin el resto del combo','ko',kw='primero',a='up'),chip('Te quedas sin entrada','gd',kw='entrada',a='up')),
'err2':C(chip('2 · Dejar de pegar','ko',kw='segundo',fs=22),chip('Furia fatal se pierde','gd',kw='pierde',a='up')),
'err3':C(chip('3 · De frente contra lanzas','ko',kw='tercero',fs=22),chip('Te frenan antes de llegar','gd',kw='frenan',a='up')),
'err4':C(chip('4 · No usar Oposición','ko',kw='cuarto',fs=22),chip('Es tu defensa gratis','ok',kw='gratis',a='up')),
'vs1':C(big2('¿Contra qué armas <span class="r">sufre</span>?',kw='armas'),chip('Duelos en solitario · último mes · igual poder de objeto · albionfreemarket.com','bl',kw='segun',fs=12,a='up'),R(vs('T8_2H_TRIDENT_UNDEAD','Lanza de trinidad','29 %','lose',kw='trinidad'),vs('T8_2H_BOW_AVALON','Perforador de niebla','34 %','lose',kw='perforador'),vs('T8_2H_SKULLORB_HELL','Calavera maldita','36 %','lose',kw='calavera'),vs('T8_MAIN_SPEAR_KEEPER','Lanza de garza','38 %','lose',kw='garza'),nw=True)),
'vs2':C(R(chip('Lanzas y arcos de alcance','ko',kw='lanza'),chip('29 - 38 % de victorias','gd',kw='casi'))),
'vs3':C(big2('Les <span class="v">ganan</span> a...',kw='cambio'),R(vs('T8_2H_AXE','Gran hacha','66 %','win',kw='hacha'),vs('T8_2H_LONGBOW_UNDEAD','Arco susurrante','65 %','win',kw='susurrante'),vs('T8_2H_NATURESTAFF','Gran bastón de naturaleza','62 %','win',kw='naturaleza'),vs('T8_2H_BOW_KEEPER','Arco de Badon','62 %','win',kw='badon'),vs('T8_2H_LONGBOW','Arco largo','61 %','win',kw='arco'),nw=True)),
'vs4':C(chip('No pelees de lejos','ko',kw='pelees',fs=24),bigsp('Dragon Leap','ENTRA CON SALTO',kw='salto'),chip('No les dejes espacio','gd',kw='espacio',a='up')),
'fin1':C(big('La más sencilla: <span class="g">SOLITARIO</span>',kw='sencilla',c='big2'),R(item(AHOOD,'','',kw='piezas',size=80),item(CLR,'','',kw='',size=80),item(ASH,'','',kw='',size=80)),chip('Suscríbete a RediekYT','ko',kw='suscribete',a='up')),
'fin2':C(big2('¿Qué arma <span class="g">analizo</span> después?',kw='arma'),chip('Déjalo en los comentarios','gd',kw='comentarios',fs=22,a='up'),chip('SUSCRÍBETE a RediekYT','ko',kw='suscribete',fs=26)),
}
def PG(title,items,note):return {'title':title,'items':items,'note':note}
PANEL={
'pvp':PG('PvP EN SOLITARIO',[[WEP,'ARMA'],['Dragon Leap','Q',1],['Triple Kick','W',1],['Blazing Geyser','E',1],[AHOOD,'CABEZA'],[CLR,'PECHO'],[ASH,'BOTAS'],[SMU,'CAPA'],['T8_MEAL_STEW_FISH','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'pve':PG('GRUPO PEQUEÑO',[[WEP,'ARMA'],['Shockwave','Q',1],['Backhand Strike','W',1],['Blazing Geyser','E',1],[AHOOD,'CABEZA'],[CLR,'PECHO'],[ASH,'BOTAS'],[SMU,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T7_POTION_REVIVE','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'esc':PG('MAZMORRAS',[[WEP,'ARMA'],['Fleet Footwork','Q',1],['Counter','W',1],['Blazing Geyser','E',1],[AHOOD,'CABEZA'],[CLR,'PECHO'],[ASH,'BOTAS'],[SMU,'CAPA'],['T7_MEAL_ROAST','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Verdes y azules con nivel 4-5'),
'base':PG('GUANTES DE PELEADOR',[[WEP,'ARMA'],['Dragon Leap','Q',1],['Triple Kick','W',1],['Blazing Geyser','E',1]],'E: Géiser ardiente<br>Daño en área'),
}
MINI=dict(c1='#5a2a10',c2='#1c0c04',g='rgba(255,140,50,.5)',top='3 BUILDS · SOLO · GRUPO · MAZMORRAS',weapon=WEP,
 left=[('SPELL_Dragon_Leap','ENTRA','#ffd23f'),('SPELL_Triple_Kick','PATEA','#ff6b6b')],
 right=[('SPELL_Blazing_Geyser','QUEMA','#ff9a3a'),('SPELL_Backhand_Strike','DERRIBA','#6fc3ff')],
 text='PELEA SIN <span>SOLTAR</span>',fs=120)
PUB=dict(title='PELEA SIN SOLTAR 👊 | Guantes de peleador: 3 Builds PvP, Grupo y Mazmorras | Albion Online',
 desc='Los Guantes de peleador te meten con Salto de dragón y suben tu daño con cada golpe. Te enseño 3 builds (PvP en solitario, grupo pequeño y mazmorras) con las activas y pasivas de cada pieza, el combo, los errores más comunes y contra qué armas ganas o pierdes.',
 base='Cómo funcionan los Guantes de peleador',pvp='PvP en solitario',pve='PvP en grupo pequeño',esc='Mazmorras',
 fuentes='datos del juego (ao-bin-dumps) y albionfreemarket.com (equipo más usado y duelos en solitario, últimos 28 días, a igual poder de objeto); las variantes de grupo y mazmorras son adaptaciones',
 tags='#AlbionOnline #Albion #BuildAlbion #GuantesDePeleador #AlbionPvP #GuiaAlbion')

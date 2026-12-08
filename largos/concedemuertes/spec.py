import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor'))
from kit import *
WEP='T8_2H_DUALSICKLE_UNDEAD'
BRAND='ALBION ONLINE · CONCEDEMUERTES'
LINES=[('hook1', 'Los Concedemuertes son las hoces dobles que te vuelven invisible: Golpe fantasmal te lleva hasta el enemigo sin que te vea y le pega con daño mágico.'),
('hook2', 'Tres builds de un vistazo: solitario, para cazar por sorpresa. Grupo pequeño, para marcar al objetivo. Y nieblas, para emboscar y salir. Con el combo, los errores y los duelos.'),
('base1', 'Primero, lo básico. Son dos hoces de dos manos que comparten habilidades de daga. Su Q puede ser Golpe de muerte, un salto con daño en área, Rompearmaduras, que baja la resistencia por cargas, o Espíritu asesino, que te da cargas de daño.'),
('base2', 'La W también cambia: Carrera para moverte, Cuchillas arrojadizas en cono, Corte prohibido que interrumpe y anula su curación, Borde de sombra que aturde, y Corte de cadena para saltar entre enemigos.'),
('base3', 'Y la E, Golpe fantasmal: cargas hacia el enemigo, le haces daño mágico y te vuelves invisible un momento. Es tu entrada por sorpresa.'),
('base4', 'Regla de oro: usa Golpe fantasmal cuando el enemigo no te espere. Si ya te está mirando, lo desperdicias.'),
('pvp0', 'Variante uno: PvP en solitario. Es la build de cazar por sorpresa.'),
('pvp1', 'En el arma: Q Golpe de muerte, W Borde de sombra, E Golpe fantasmal, y de pasiva Cortes profundos.'),
('pvp2', 'En la cabeza, Capucha de acechador, la más usada con los Concedemuertes en los últimos veintiocho días. Activa: Agonía mortal, que sube todo tu daño. Pasiva: Decisiones rápidas.'),
('pvp3', 'En el pecho, Chaqueta de asesino con Emboscada, otra invisibilidad para escapar. Pasiva: Prontitud. En los pies, Zapatos de asesino con Esquivar, que te hace inmune un instante. Pasiva: Mente equilibrada. Y la Capa de Contrabandista.'),
('pvp4', 'Comida: guiso de anguila. Poción: curación mayor.'),
('pvp5', 'El combo. Uno: Golpe fantasmal para entrar invisible. Dos: Borde de sombra para aturdirlo.'),
('pvp6', 'Tres: Golpe de muerte para el daño en área. Cuatro: ataques básicos con Cortes profundos para rematar.'),
('pvp7', 'Dónde usarla: mundo abierto, mazmorras corruptas y zonas rojas, con equipo de nivel cuatro o cinco. Y si este consejo te ahorra una muerte, suscríbete a RediekYT: cada semana desglosamos un arma completa así.'),
('pve0', 'Variante dos: grupo pequeño. Aquí los Concedemuertes eliminan al objetivo marcado.'),
('pve1', 'Cambias la Q a Rompearmaduras, que baja la resistencia por cargas, y la W a Cuchillas arrojadizas, que atraviesan en cono.'),
('pve2', 'Cabeza: Capucha de acechador con Agonía mortal. Pasiva: Decisiones rápidas. Pecho: Chaqueta de vándalo con Aura de robo vital. Pasiva: Mente equilibrada.'),
('pve3', 'Pies: Zapatos de asesino con Esquivar. Pasiva: Prontitud. Capa de Contrabandista. Comida: guiso de ternera. Poción: gigantismo mayor.'),
('pve4', 'La clave: cuatro o cinco cargas de Rompearmaduras antes de que tu grupo suelte el daño, y cierra con Golpe fantasmal.'),
('pve5', 'Dónde: pequeños grupos de PvP y capturas, con equipo de nivel cuatro o cinco en zonas amarillas y rojas.'),
('esc0', 'Variante tres: nieblas. Para emboscar en solitario y salir.'),
('esc1', 'Q Espíritu asesino, W Carrera, E Golpe fantasmal, y de pasiva Drenar sangre: cada golpe te roba vida.'),
('esc2', 'Cabeza: Capucha de acechador con Purificación. Pasiva: Decisiones rápidas. Pecho: Chaqueta de asesino con Emboscada. Pasiva: Prontitud.'),
('esc3', 'Pies: Zapatos de asesino con Esquivar. Pasiva: Mente equilibrada. Capa de Contrabandista. Comida: cerdo asado. Poción: curación mayor.'),
('esc4', 'Cómo emboscar: Golpe fantasmal para entrar invisible, Carrera para seguirlo, y Espíritu asesino para subir el daño con cada carga.'),
('esc5', 'Dónde: nieblas en solitario y zona negra, con nivel seis o más para pelear. Con nivel cuatro, solo para emboscar.'),
('err1', 'Errores comunes. Primero: usar Golpe fantasmal contra alguien que ya te está mirando.'),
('err2', 'Segundo: gastar Espíritu asesino y quedarte con la defensa baja frente a quien te persigue.'),
('err3', 'Tercero: no llevar nunca una habilidad de escape. Un cazador sin salida es una presa.'),
('err4', 'Cuarto: olvidar que Corte prohibido anula la curación. Úsalo contra healers.'),
('vs1', '¿Y contra qué armas? Según los datos de duelos en solitario del último mes, a igual poder de objeto, los Concedemuertes sufren contra la Calavera maldita, con un treinta y dos por ciento, el Bastón infernal, el Bastón de fuego incontrolable, el Grito gélido, el Invocador de luz y el Gran martillo.'),
('vs2', 'Casi siempre entre treinta y dos y treinta y siete por ciento. Son armas de control o de mucho daño.'),
('vs3', 'En cambio, ganan al Romperreinos, a la Espada tallada, a las Manos infernales, al Bastón arcano, al Colmillo demoníaco y a la Gran hacha, todos sobre sesenta por ciento.'),
('vs4', 'Contra las que te ganan, no entres de frente: espera a que gasten su control y aparece con el Golpe fantasmal.'),
('fin1', 'Resumen: para empezar, la de solitario, porque con piezas sencillas ya cazas por sorpresa. Y si te ha servido, suscríbete a RediekYT para no perderte el siguiente.'),
('fin2', '¿Qué arma quieres que analice así en el próximo vídeo largo? Déjamelo en los comentarios y suscríbete a RediekYT para más builds.')]
SECTIONS=[list(s) for s in SECTIONS]
for s in SECTIONS:
    if s[0]=='pvp': s[1]='VARIANTE 1 · <b>PvP SOLO</b>'
    if s[0]=='pve': s[1]='VARIANTE 2 · <b>GRUPO PEQUEÑO</b>';s[5]='GRUPO'
    if s[0]=='esc': s[1]='VARIANTE 3 · <b>NIEBLAS</b>';s[5]='NIEBLAS'
T='T8_'
STK=T+'HEAD_LEATHER_MORGANA';AJ=T+'ARMOR_LEATHER_SET3';HELL=T+'ARMOR_LEATHER_HELL';ASH=T+'SHOES_LEATHER_SET3';SMU=T+'CAPEITEM_SMUGGLER'
SCENES={
'hook1':R(C(item(WEP,'Concedemuertes','INVISIBLE AL ENTRAR',kw='concedemuertes',size=150)),C(chip('Golpe fantasmal: invisible','ko',kw='fantasmal'),chip('Daño mágico','gd',kw='magico'))),
'hook2':C(big('<span class="g">3 BUILDS</span> de un vistazo',kw='tres'),R(chip('Solo: cazar por sorpresa','ko',kw='solitario'),chip('Grupo: marcar al objetivo','gd',kw='grupo'),chip('Nieblas: emboscar y salir','bl',kw='nieblas')),R(item(STK,'','',kw='',size=70),item(AJ,'','',kw='',size=70),item(ASH,'','',kw='',size=70),item(SMU,'','',kw='',size=70))),
'base1':R(bigsp('Deadly Swipe','Q · GOLPE DE MUERTE',kw='golpe'),C(chip('Salto con daño en área','ko',kw='salto'),spell('Sunder Armor','Rompearmaduras','gd',kw='rompearmaduras'),spell('Assassin Spirit','Espíritu asesino','ok',kw='espiritu'))),
'base2':R(bigsp('Dash','CARRERA',kw='carrera'),bigsp('Throwing Blades','CUCHILLAS',kw='cuchillas'),bigsp('Forbidden Stab','CORTE PROHIBIDO',kw='prohibido'),bigsp('Shadow Edge','BORDE DE SOMBRA',kw='borde'),bigsp('Chain Slash','CORTE DE CADENA',kw='cadena')),
'base3':R(bigsp('Ghost Strike','E · GOLPE FANTASMAL',kw='golpe'),C(chip('Cargas al enemigo','ko',kw='cargas'),chip('Daño mágico','gd',kw='magico'),chip('Te vuelves invisible','bl',kw='invisible'))),
'base4':C(big('REGLA DE ORO',kw='regla'),chip('Golpe fantasmal: sorpresa','ko',kw='fantasmal',fs=22),chip('Si ya te miran, se desperdicia','gd',kw='mirando',fs=20)),
'pvp0':C(big('VARIANTE 1',kw='variante'),chip('PvP en solitario','ko',kw='pvp',fs=22),big2('Caza por <span class="r">sorpresa</span>',kw='cazar',a='up')),
'pvp1':R(bigsp('Deadly Swipe','Q',kw='q'),bigsp('Shadow Edge','W',kw='w'),bigsp('Ghost Strike','E',kw='e'),bigsp('Deep Cuts','PASIVA',kw='pasiva')),
'pvp2':R(item(STK,'Capucha de acechador','CABEZA',kw='capucha',size=100),C(chip('El más usado en 28 días','gd',kw='usado'),chip('Agonía mortal: más daño','ko',kw='agonia'),chip('Pasiva: Decisiones rápidas','bl',kw='decisiones'))),
'pvp3':R(item(AJ,'Chaqueta de asesino','PECHO',kw='chaqueta',size=90),item(ASH,'Zapatos de asesino','BOTAS',kw='zapatos',size=90),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=90),C(chip('Emboscada · Prontitud','ko',kw='emboscada',fs=16),chip('Esquivar · Mente equilibrada','ok',kw='esquivar',fs=16))),
'pvp4':R(item('T8_MEAL_STEW_FISH','Guiso de anguila','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'pvp5':C(big2('EL COMBO',kw='combo'),keys([('1','Ghost Strike','ENTRA INVISIBLE','fantasmal'),('2','Shadow Edge','ATURDE','borde')],kw='')),
'pvp6':C(big2('EL COMBO',kw='tres'),keys([('3','Deadly Swipe','DAÑO EN ÁREA','golpe'),('4','Deep Cuts','BÁSICOS','basicos')],kw=''),chip('Y rematas','gd',kw='rematar')),
'pvp7':C(R(zone('amarilla',OK,'Nivel 4-5',kw='cuatro'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('SUSCRÍBETE a RediekYT','ko',kw='suscribete',fs=26),chip('Cada semana, un arma completa','gd',kw='semana',a='up')),
'pve0':C(big('VARIANTE 2',kw='variante'),chip('Grupo pequeño','gd',kw='grupo',fs=22),big2('Elimina al <span class="g">objetivo marcado</span>',kw='eliminan',a='up')),
'pve1':R(bigsp('Sunder Armor','Q · ROMPEARMADURAS',kw='rompearmaduras'),bigsp('Throwing Blades','W · CUCHILLAS',kw='cuchillas'),C(chip('Baja resistencias por carga','ko',kw='baja'),chip('Atraviesan en cono','bl',kw='atraviesan'))),
'pve2':R(item(STK,'Capucha de acechador','CABEZA',kw='cabeza',size=90),item(HELL,'Chaqueta de vándalo','PECHO',kw='pecho',size=90),C(chip('Agonía mortal · Decisiones rápidas','ko',kw='agonia',fs=15),chip('Aura de robo vital · Mente equilibrada','ok',kw='aura',fs=15))),
'pve3':R(item(ASH,'Zapatos de asesino','BOTAS',kw='pies',size=80),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=80),item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida',size=80),item('T7_POTION_REVIVE','Gigantismo mayor','POCIÓN',kw='pocion',size=80),chip('Esquivar · Prontitud','bl',kw='esquivar',fs=16)),
'pve4':C(big2('LA CLAVE',kw='clave'),keys([('1','Sunder Armor','4-5 CARGAS','cargas'),('2','Ghost Strike','FANTASMAL','fantasmal')],kw=''),chip('Antes de que el grupo suelte el daño','gd',kw='grupo',a='up')),
'pve5':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('Pequeños grupos y capturas','gd',kw='pequenos',a='up')),
'esc0':C(big('VARIANTE 3',kw='variante'),chip('Nieblas','bl',kw='nieblas',fs=22),big2('Emboscar y <span class="b">salir</span>',kw='emboscar',a='up')),
'esc1':R(bigsp('Assassin Spirit','Q',kw='q'),bigsp('Dash','W',kw='w'),bigsp('Ghost Strike','E',kw='e'),bigsp('Life Leech','PASIVA · DRENAR',kw='drenar')),
'esc2':R(item(STK,'Capucha de acechador','CABEZA',kw='cabeza',size=90),item(AJ,'Chaqueta de asesino','PECHO',kw='pecho',size=90),C(chip('Purificación · Decisiones rápidas','ok',kw='purificacion',fs=15),chip('Emboscada · Prontitud','ko',kw='emboscada',fs=16))),
'esc3':R(item(ASH,'Zapatos de asesino','BOTAS',kw='pies',size=80),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=80),item('T7_MEAL_ROAST','Cerdo asado','COMIDA',kw='comida',size=80),item('T6_POTION_HEAL','Curación mayor','POCIÓN',kw='pocion',size=80),chip('Esquivar · Mente equilibrada','bl',kw='esquivar',fs=15)),
'esc4':C(big2('EMBOSCAR',kw='emboscar'),keys([('1','Ghost Strike','ENTRA INVISIBLE','fantasmal'),('2','Dash','SIGUE','carrera'),('3','Assassin Spirit','MÁS DAÑO','espiritu')],kw='')),
'esc5':R(zone('negra','6+','Para pelear',kw='seis'),zone('negra','4','Solo emboscar',kw='cuatro')),
'err1':C(big('ERRORES <span class="r">COMUNES</span>',kw='errores'),chip('1 · Fantasmal con alguien mirándote','ko',kw='primero',a='up'),chip('Pierdes la sorpresa','gd',kw='ya',a='up')),
'err2':C(chip('2 · Espíritu asesino y defensa baja','ko',kw='segundo',fs=22),chip('Cuidado si te persiguen','gd',kw='persiguen',a='up')),
'err3':C(chip('3 · Sin habilidad de escape','ko',kw='tercero',fs=22),chip('Un cazador sin salida es presa','ok',kw='presa',a='up')),
'err4':C(chip('4 · Olvidar Corte prohibido','ko',kw='cuarto',fs=22),spell('Forbidden Stab','Anula la curación: úsalo contra healers','ok',kw='healers')),
'vs1':C(big2('¿Contra qué armas <span class="r">sufre</span>?',kw='armas'),chip('Duelos en solitario · último mes · igual poder de objeto · albionfreemarket.com','bl',kw='segun',fs=12,a='up'),R(vs('T8_2H_SKULLORB_HELL','Calavera maldita','32 %','lose',kw='calavera'),vs('T8_2H_INFERNOSTAFF','Bastón infernal','35 %','lose',kw='infernal'),vs('T8_MAIN_FIRESTAFF_KEEPER','Fuego incontrolable','35 %','lose',kw='incontrolable'),vs('T8_MAIN_FROSTSTAFF_AVALON','Grito gélido','35 %','lose',kw='gelido'),vs('T8_2H_SHAPESHIFTER_AVALON','Invocador de luz','36 %','lose',kw='invocador'),vs('T8_2H_HAMMER','Gran martillo','37 %','lose',kw='martillo'),nw=True)),
'vs2':C(R(chip('Control o mucho daño','ko',kw='control'),chip('32 - 37 % de victorias','gd',kw='casi'))),
'vs3':C(big2('Les <span class="v">ganan</span> a...',kw='cambio'),R(vs('T8_2H_AXE_AVALON','Romperreinos','61 %','win',kw='romperreinos'),vs('T8_2H_CLEAVER_HELL','Espada tallada','61 %','win',kw='espada'),vs('T8_2H_KNUCKLES_HELL','Manos infernales','60 %','win',kw='manos'),vs('T8_MAIN_ARCANESTAFF','Bastón arcano','60 %','win',kw='arcano'),vs('T8_MAIN_DAGGER_HELL','Colmillo demoníaco','60 %','win',kw='colmillo'),vs('T8_2H_AXE','Gran hacha','60 %','win',kw='hacha'),nw=True)),
'vs4':C(chip('No entres de frente','ko',kw='entres',fs=24),chip('Espera a que gasten su control','gd',kw='gasten',a='up'),bigsp('Ghost Strike','APARECE CON FANTASMAL',kw='fantasmal')),
'fin1':C(big('La más sencilla: <span class="g">SOLITARIO</span>',kw='sencilla',c='big2'),R(item(STK,'','',kw='piezas',size=80),item(AJ,'','',kw='',size=80),item(ASH,'','',kw='',size=80)),chip('Suscríbete a RediekYT','ko',kw='suscribete',a='up')),
'fin2':C(big2('¿Qué arma <span class="g">analizo</span> después?',kw='arma'),chip('Déjalo en los comentarios','gd',kw='comentarios',fs=22,a='up'),chip('SUSCRÍBETE a RediekYT','ko',kw='suscribete',fs=26)),
}
def PG(title,items,note):return {'title':title,'items':items,'note':note}
PANEL={
'pvp':PG('PvP EN SOLITARIO',[[WEP,'ARMA'],['Deadly Swipe','Q',1],['Shadow Edge','W',1],['Ghost Strike','E',1],[STK,'CABEZA'],[AJ,'PECHO'],[ASH,'BOTAS'],[SMU,'CAPA'],['T8_MEAL_STEW_FISH','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'pve':PG('GRUPO PEQUEÑO',[[WEP,'ARMA'],['Sunder Armor','Q',1],['Throwing Blades','W',1],['Ghost Strike','E',1],[STK,'CABEZA'],[HELL,'PECHO'],[ASH,'BOTAS'],[SMU,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T7_POTION_REVIVE','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'esc':PG('NIEBLAS · EMBOSCADA',[[WEP,'ARMA'],['Assassin Spirit','Q',1],['Dash','W',1],['Ghost Strike','E',1],[STK,'CABEZA'],[AJ,'PECHO'],[ASH,'BOTAS'],[SMU,'CAPA'],['T7_MEAL_ROAST','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Nieblas y negra: 6+ para pelear<br>Nivel 4: solo emboscar'),
'base':PG('CONCEDEMUERTES',[[WEP,'ARMA'],['Deadly Swipe','Q',1],['Dash','W',1],['Ghost Strike','E',1]],'E: Golpe fantasmal<br>Invisible al entrar'),
}
MINI=dict(c1='#14385a',c2='#05101c',g='rgba(90,170,255,.5)',top='3 BUILDS · SOLO · GRUPO · NIEBLAS',weapon=WEP,
 left=[('SPELL_Ghost_Strike','INVISIBLE','#6fc3ff'),('SPELL_Deadly_Swipe','ENTRA','#ff6b6b')],
 right=[('SPELL_Shadow_Edge','ATURDE','#ffd23f'),('SPELL_Sunder_Armor','ROMPE','#d66bff')],
 text='ENTRA SIN QUE <span>TE VEAN</span>',fs=112)
PUB=dict(title='ENTRA SIN QUE TE VEAN 👻 | Concedemuertes: 3 Builds PvP, Grupo y Nieblas | Albion Online',
 desc='Los Concedemuertes te vuelven invisible al entrar con Golpe fantasmal y pegan con daño mágico. Te enseño 3 builds (PvP en solitario, grupo pequeño y nieblas) con las activas y pasivas de cada pieza, el combo, los errores más comunes y contra qué armas ganas o pierdes.',
 base='Cómo funcionan los Concedemuertes',pvp='PvP en solitario',pve='PvP en grupo pequeño',esc='Nieblas y emboscada',
 fuentes='datos del juego (ao-bin-dumps) y albionfreemarket.com (equipo más usado y duelos en solitario, últimos 28 días); las variantes de grupo y nieblas son adaptaciones de builds de daga de la comunidad',
 tags='#AlbionOnline #Albion #BuildAlbion #Concedemuertes #AlbionPvP #GuiaAlbion')

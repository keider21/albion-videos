import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor'))
from kit import *
WEP='T8_2H_CLAWPAIR'
BRAND='ALBION ONLINE · GARRAS'
LINES=[
("hook1","Las Garras son el arma de dos manos para los que quieren explotar a una sola víctima: Destripar la deja inmóvil mientras la abres en canal. Y tienen más combinaciones de habilidades que casi ninguna otra."),
("hook2","Te enseño tres builds, PvP en solitario, grupo pequeño y nieblas, el combo, los errores y contra qué armas gana o pierde."),
("base1","Primero, lo básico. Son unas garras de asesino con muchas opciones. La Q puede ser Golpe de muerte, un salto con daño en área, Rompearmaduras, que baja las resistencias del enemigo por cargas, o Espíritu asesino, que te da cargas de daño."),
("base2","La W también cambia: Carrera para moverte y subir tu daño, Cuchillas arrojadizas en cono, Corte prohibido que interrumpe y anula su curación, Borde de sombra que aturde y te lleva detrás, o Corte de cadena para saltar entre enemigos."),
("base3","Y la E, Destripar: fijas al enemigo en su sitio, lo inmovilizas mientras canalizas y le haces daño cada pocos instantes, interrumpiendo sus hechizos una y otra vez."),
("base4","Regla de oro: no lances Destripar si no tienes cerca a nadie que te interrumpa. Es una canalización, y si te aturden, la pierdes."),
("pvp0","Variante uno: PvP en solitario. Es la build de pegar fuerte y rápido."),
("pvp1","En el arma: Q Golpe de muerte, W Carrera, E Destripar, y de pasiva Cortes profundos."),
("pvp2","En la cabeza, Hábito de diablo, el más usado con Garras en los últimos veintiocho días. En el pecho, Chaqueta de asesino."),
("pvp3","En los pies, Zapatos de cazador, para correr más. Y la Capa demoníaca."),
("pvp4","Comida: guiso de anguila de agua podrida. Poción: curación mayor."),
("pvp5","El combo. Uno: Golpe de muerte para entrar y tirar daño en área. Dos: Carrera para subir tu daño y pegarte a él."),
("pvp6","Tres: ataques básicos para que salgan los Cortes profundos. Cuatro: Destripar para dejarlo clavado y rematar."),
("pvp7","Dónde usarla: mundo abierto, mazmorras corruptas y nieblas en solitario, con equipo de nivel cuatro o cinco en zonas amarillas y rojas."),
("pve0","Variante dos: grupo pequeño. Aquí las Garras presionan al objetivo que tu equipo marca."),
("pve1","Cambias la Q a Rompearmaduras, que baja las resistencias del enemigo con cada carga, y la W a Cuchillas arrojadizas, que atraviesan a todos en cono."),
("pve2","Cabeza: Capucha de asesino. Pecho: Chaqueta de vándalo. Pies: Sandalias reales. Capa de Contrabandista."),
("pve3","Comida: guiso de ternera. Poción: gigantismo mayor."),
("pve4","La clave: pon cuatro o cinco cargas de Rompearmaduras antes de que tu grupo suelte el daño, y cierra con Destripar."),
("pve5","Dónde: pequeños grupos de PvP y capturas, con equipo de nivel cuatro o cinco en zonas amarillas y rojas."),
("esc0","Variante tres: nieblas. Para emboscar en solitario y salir."),
("esc1","Q Espíritu asesino, W Borde de sombra, E Destripar, y de pasiva Drenar sangre: cada golpe te roba vida."),
("esc2","Cabeza: Hábito de diablo. Pecho: Chaqueta de asesino. Pies: Zapatos de asesino. Capa de muerto viviente."),
("esc3","Comida: cerdo asado. Poción: curación mayor."),
("esc4","Cómo emboscar: el Borde de sombra aturde y te pone detrás, y ahí encadenas Destripar. Con Espíritu asesino puesto, el daño sube con cada carga."),
("esc5","Dónde: nieblas en solitario y zona negra, con nivel seis o más para pelear. Con nivel cuatro, solo para emboscar."),
("err1","Errores comunes. Primero: lanzar Destripar sin asegurarte de que nadie te va a aturdir."),
("err2","Segundo: gastar Espíritu asesino y quedarte con la defensa baja frente a enemigos que te persiguen."),
("err3","Tercero: ir con una sola variante a todos los combates. Las Garras cambian mucho según tus habilidades."),
("err4","Cuarto: olvidar que Corte prohibido anula la curación. Úsalo contra healers."),
("vs1","¿Y contra qué armas? Según los datos de duelos en solitario del último mes, a igual poder de objeto, las Garras sufren contra el Martillo de la tumba, el Invocador oscuro, la Daga, la Claymore, los Guantes de peleador y las Dos espadas."),
("vs2","Casi siempre entre treinta y cinco y cuarenta y tres por ciento de victorias. Son armas que te controlan o te pegan más fuerte."),
("vs3","En cambio, ganan a las Patas de oso, hasta un cincuenta y seis por ciento, y a los Concedemuertes, hasta un sesenta."),
("vs4","Contra las que te ganan, no pelees de frente: entra con el Borde de sombra o el Golpe de muerte cuando hayan gastado su control."),
("fin1","Resumen: para empezar, la variante de solitario, porque con piezas sencillas ya haces mucho daño."),
("fin2","¿Qué arma quieres que analice así en el próximo vídeo largo? Déjamelo en los comentarios y suscríbete."),
]
SECTIONS=[list(s) for s in SECTIONS]
for s in SECTIONS:
    if s[0]=='pvp': s[1]='VARIANTE 1 · <b>PvP SOLO</b>'
    if s[0]=='pve': s[1]='VARIANTE 2 · <b>GRUPO PEQUEÑO</b>';s[5]='GRUPO'
    if s[0]=='esc': s[1]='VARIANTE 3 · <b>NIEBLAS</b>';s[5]='NIEBLAS'
T='T8_'
FIEND=T+'HEAD_CLOTH_HELL';AJ=T+'ARMOR_LEATHER_SET3';HUNT=T+'SHOES_LEATHER_SET2';DEMON=T+'CAPEITEM_DEMON'
AHOOD=T+'HEAD_LEATHER_SET3';HELL=T+'ARMOR_LEATHER_HELL';ROYS=T+'SHOES_CLOTH_ROYAL';SMU=T+'CAPEITEM_SMUGGLER'
ASH=T+'SHOES_LEATHER_SET3';UND=T+'CAPEITEM_UNDEAD'
SCENES={
'hook1':R(C(item(WEP,'Garras','UNA VÍCTIMA, SIN ESCAPE',kw='garras',size=150)),C(chip('Destripar: la inmoviliza','ko',kw='destripar'),chip('Muchas combinaciones','gd',kw='combinaciones'))),
'hook2':C(big('<span class="g">3 BUILDS</span> completas',kw='tres'),R(chip('Solo','ko',kw='solitario'),chip('Grupo pequeño','gd',kw='grupo'),chip('Nieblas','bl',kw='nieblas'))),
'base1':R(bigsp('Deadly Swipe','Q · GOLPE DE MUERTE',kw='golpe'),C(chip('Salto con daño en área','ko',kw='salto'),spell('Sunder Armor','Rompearmaduras','gd',kw='rompearmaduras'),spell('Assassin Spirit','Espíritu asesino','ok',kw='espiritu'))),
'base2':R(bigsp('Dash','CARRERA',kw='carrera'),bigsp('Throwing Blades','CUCHILLAS',kw='cuchillas'),bigsp('Forbidden Stab','CORTE PROHIBIDO',kw='prohibido'),bigsp('Shadow Edge','BORDE DE SOMBRA',kw='borde'),bigsp('Chain Slash','CORTE DE CADENA',kw='cadena')),
'base3':R(bigsp('Disembowel','E · DESTRIPAR',kw='destripar'),C(chip('Fija e inmoviliza','ko',kw='fijas'),chip('Daño cada pocos instantes','gd',kw='daño'),chip('Interrumpe sus hechizos','bl',kw='interrumpiendo'))),
'base4':C(big('REGLA DE ORO',kw='regla'),chip('Destripar es canalización','ko',kw='canalizacion',fs=22),chip('Si te aturden, la pierdes','gd',kw='aturden',fs=20)),
'pvp0':C(big('VARIANTE 1',kw='variante'),chip('PvP en solitario','ko',kw='pvp',fs=22),big2('Pega <span class="r">fuerte y rápido</span>',kw='pegar',a='up')),
'pvp1':R(bigsp('Deadly Swipe','Q',kw='q'),bigsp('Dash','W',kw='w'),bigsp('Disembowel','E',kw='e'),bigsp('Deep Cuts','PASIVA',kw='pasiva')),
'pvp2':R(item(FIEND,'Hábito de diablo','CABEZA',kw='habito',size=100),item(AJ,'Chaqueta de asesino','PECHO',kw='chaqueta',size=100),C(chip('El más usado en 28 días','gd',kw='usado'))),
'pvp3':R(item(HUNT,'Zapatos de cazador','BOTAS',kw='zapatos',size=95),item(DEMON,'Capa demoníaca','CAPA',kw='capa',size=95)),
'pvp4':R(item('T8_MEAL_STEW_FISH','Guiso de anguila','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'pvp5':C(big2('EL COMBO',kw='combo'),keys([('1','Deadly Swipe','GOLPE','golpe'),('2','Dash','CARRERA','carrera')],kw='')),
'pvp6':C(big2('EL COMBO',kw='tres'),keys([('3','Deep Cuts','BÁSICOS','basicos'),('4','Disembowel','DESTRIPAR','destripar')],kw=''),chip('Y rematas','gd',kw='rematar')),
'pvp7':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),R(chip('Mundo abierto','ko',kw='mundo',a='up'),chip('Mazmorras corruptas','gd',kw='corruptas',a='up'),chip('Nieblas','bl',kw='nieblas',a='up'))),
'pve0':C(big('VARIANTE 2',kw='variante'),chip('Grupo pequeño','gd',kw='grupo',fs=22),big2('Presiona al <span class="g">objetivo marcado</span>',kw='presionan',a='up')),
'pve1':R(bigsp('Sunder Armor','Q · ROMPEARMADURAS',kw='rompearmaduras'),bigsp('Throwing Blades','W · CUCHILLAS',kw='cuchillas'),C(chip('Baja resistencias por carga','ko',kw='baja'),chip('Atraviesan en cono','bl',kw='atraviesan'))),
'pve2':R(item(AHOOD,'Capucha de asesino','CABEZA',kw='capucha',size=90),item(HELL,'Chaqueta de vándalo','PECHO',kw='chaqueta',size=90),item(ROYS,'Sandalias reales','BOTAS',kw='sandalias',size=90),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=90)),
'pve3':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T7_POTION_REVIVE','Poción de gigantismo mayor','POCIÓN',kw='pocion')),
'pve4':C(big2('LA CLAVE',kw='clave'),keys([('1','Sunder Armor','4-5 CARGAS','cargas'),('2','Disembowel','DESTRIPAR','destripar')],kw=''),chip('Antes de que el grupo suelte el daño','gd',kw='grupo',a='up')),
'pve5':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('Pequeños grupos y capturas','gd',kw='pequenos',a='up')),
'esc0':C(big('VARIANTE 3',kw='variante'),chip('Nieblas','bl',kw='nieblas',fs=22),big2('Emboscar y <span class="b">salir</span>',kw='emboscar',a='up')),
'esc1':R(bigsp('Assassin Spirit','Q',kw='q'),bigsp('Shadow Edge','W',kw='w'),bigsp('Disembowel','E',kw='e'),bigsp('Life Leech','PASIVA · DRENAR',kw='drenar')),
'esc2':R(item(FIEND,'Hábito de diablo','CABEZA',kw='cabeza',size=90),item(AJ,'Chaqueta de asesino','PECHO',kw='pecho',size=90),item(ASH,'Zapatos de asesino','BOTAS',kw='pies',size=90),item(UND,'Capa de muerto viviente','CAPA',kw='capa',size=90)),
'esc3':R(item('T7_MEAL_ROAST','Cerdo asado','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'esc4':C(big2('EMBOSCAR',kw='emboscar'),keys([('1','Shadow Edge','ATURDE','borde'),('2','Disembowel','DESTRIPAR','destripar')],kw=''),chip('Espíritu asesino: más daño por carga','ok',kw='espiritu',a='up')),
'esc5':R(zone('negra','6+','Para pelear',kw='seis'),zone('negra','4','Solo emboscar',kw='cuatro')),
'err1':C(big('ERRORES <span class="r">COMUNES</span>',kw='errores'),chip('1 · Destripar sin asegurarte','ko',kw='primero',a='up'),chip('Si te aturdes, se corta','gd',kw='aturde',a='up')),
'err2':C(chip('2 · Espíritu asesino y defensa baja','ko',kw='segundo',fs=22),chip('Cuidado si te persiguen','gd',kw='persiguen',a='up')),
'err3':C(chip('3 · Una sola variante para todo','ko',kw='tercero',fs=22),chip('Cambia según tus habilidades','ok',kw='cambian',a='up')),
'err4':C(chip('4 · Olvidar Corte prohibido','ko',kw='cuarto',fs=22),spell('Forbidden Stab','Anula la curación: úsalo contra healers','ok',kw='healers')),
'vs1':C(big2('¿Contra qué armas <span class="r">sufre</span>?',kw='armas'),chip('Duelos en solitario · último mes · igual poder de objeto · albionfreemarket.com','bl',kw='segun',fs=12,a='up'),R(vs('T8_2H_HAMMER_UNDEAD','Martillo de la tumba','35 %','lose',kw='martillo'),vs('T8_MAIN_CURSEDSTAFF_AVALON','Invocador oscuro','41 %','lose',kw='invocador'),vs('T8_MAIN_DAGGER','Daga','40 %','lose',kw='daga'),vs('T8_2H_CLAYMORE','Claymore','40 %','lose',kw='claymore'),vs('T8_2H_KNUCKLES_SET1','Guantes de peleador','39 %','lose',kw='guantes'),vs('T8_2H_DUALSWORD','Dos espadas','43 %','lose',kw='espadas'),nw=True)),
'vs2':C(R(chip('Te controlan','ko',kw='controlan'),chip('Pegan más fuerte','ko',kw='pegan'),chip('35 - 43 % de victorias','gd',kw='casi'))),
'vs3':C(big2('Les <span class="v">gana</span> a...',kw='cambio'),R(vs('T8_2H_DUALAXE_KEEPER','Patas de oso','56 %','win',kw='patas'),vs('T8_2H_DUALSICKLE_UNDEAD','Concedemuertes','60 %','win',kw='concedemuertes'),nw=True)),
'vs4':C(chip('No pelees de frente','ko',kw='pelees',fs=24),chip('Entra cuando gasten su control','gd',kw='entra',a='up'),bigsp('Shadow Edge','BORDE DE SOMBRA O GOLPE',kw='borde')),
'fin1':C(big('La más sencilla: <span class="g">SOLITARIO</span>',kw='sencilla',c='big2'),R(item(FIEND,'','',kw='piezas',size=80),item(AJ,'','',kw='',size=80),item(HUNT,'','',kw='',size=80)),chip('Mucho daño con piezas simples','ok',kw='daño',a='up')),
'fin2':C(big2('¿Qué arma <span class="g">analizo</span> después?',kw='arma'),chip('Déjalo en los comentarios','gd',kw='comentarios',fs=22,a='up'),chip('Suscríbete','ko',kw='suscribete',fs=24)),
}
def PG(title,items,note):return {'title':title,'items':items,'note':note}
PANEL={
'pvp':PG('PvP EN SOLITARIO',[[WEP,'ARMA'],['Deadly Swipe','Q',1],['Dash','W',1],['Disembowel','E',1],[FIEND,'CABEZA'],[AJ,'PECHO'],[HUNT,'BOTAS'],[DEMON,'CAPA'],['T8_MEAL_STEW_FISH','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'pve':PG('GRUPO PEQUEÑO',[[WEP,'ARMA'],['Sunder Armor','Q',1],['Throwing Blades','W',1],['Disembowel','E',1],[AHOOD,'CABEZA'],[HELL,'PECHO'],[ROYS,'BOTAS'],[SMU,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T7_POTION_REVIVE','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'esc':PG('NIEBLAS · EMBOSCADA',[[WEP,'ARMA'],['Assassin Spirit','Q',1],['Shadow Edge','W',1],['Life Leech','PASIVA',1],[FIEND,'CABEZA'],[AJ,'PECHO'],[ASH,'BOTAS'],[UND,'CAPA'],['T7_MEAL_ROAST','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Nieblas y negra: 6+ para pelear<br>Nivel 4: solo emboscar'),
'base':PG('LAS GARRAS',[[WEP,'ARMA'],['Deadly Swipe','Q',1],['Dash','W',1],['Disembowel','E',1]],'E: Destripar<br>Es una canalización'),
}
MINI=dict(c1='#5a1a6a',c2='#1c0626',g='rgba(220,90,255,.5)',top='3 BUILDS · SOLO · GRUPO · NIEBLAS',weapon=WEP,
 left=[('SPELL_Deadly_Swipe','ENTRA','#ff6b6b'),('SPELL_Dash','PEGA','#ffd23f')],
 right=[('SPELL_Disembowel','DESTRIPA','#d66bff'),('SPELL_Shadow_Edge','ATURDE','#6fc3ff')],
 text='DESTRIPA A <span>UNO</span>',fs=128)
PUB=dict(title='DESTRIPA A UNO 🐾 | Garras: 3 Builds PvP, Grupo y Nieblas | Albion Online',
 desc='Las Garras fijan al enemigo con Destripar y lo abren en canal. Te enseño 3 builds (PvP en solitario, grupo pequeño y nieblas), el combo, los errores más comunes y contra qué armas ganas o pierdes.',
 base='Cómo funcionan las Garras',pvp='PvP en solitario',pve='PvP en grupo pequeño',esc='Nieblas y emboscada',
 fuentes='datos del juego (ao-bin-dumps) y albionfreemarket.com (equipo más usado y duelos en solitario); las variantes de grupo y nieblas son adaptaciones de builds de daga y garras de la comunidad',
 tags='#AlbionOnline #Albion #BuildAlbion #Garras #AlbionPvP #GuiaAlbion')

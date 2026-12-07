import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor'))
from kit import *
WEP='T8_MAIN_NATURESTAFF_KEEPER'
BRAND='ALBION ONLINE · BASTÓN DRUIDA'
LINES=[
("hook1","El Bastón druida es el healer de naturaleza más sencillo de Albion: curas por carga, levantas enemigos en línea y con él puedes hacer mazmorras en solitario. Y también se puede usar para PvP."),
("hook2","Te enseño tres builds, solo en mazmorras, PvP en solitario y grupo, el combo, los errores y contra qué armas gana o pierde."),
("base1","Primero, lo básico. Su Q, Rejuvenecimiento, pone cargas de curación sobre un aliado, y cada carga cura poco a poco. Si no tienes aliados, puedes usar Crecimiento de espinas, que hace daño en área y explota con tus ataques básicos."),
("base2","La W te da muchas opciones: Semillas de zarza lanza una línea que levanta a los enemigos, Revitalizar cura y devuelve energía, y Protección de la naturaleza sube las resistencias de un aliado."),
("base3","La E, Semilla espiritual, planta una semilla en un aliado y le cura mucha vida pasados unos segundos. Es tu cura de emergencia."),
("base4","Regla de oro: no cures a lo loco. Reparte cargas antes del golpe y deja las semillas para cuando de verdad haga falta."),
("pvp0","Variante uno: mazmorras en solitario. Es la build para farmear sin grupo."),
("pvp1","En el arma: Q Crecimiento de espinas, W Semillas de zarza, E Semilla espiritual, y de pasiva Calma, que te da resistencia cada pocos hechizos. En la otra mano, la Antorcha."),
("pvp2","En la cabeza, Hábito de mago, o de clérigo si prefieres más aguante. Pecho: Chaqueta de mercenario."),
("pvp3","En los pies, Botas de soldado con Sprint rejuvenecedor. Y la capa de Thetford, que lanza una cadena de relámpagos con tus ataques."),
("pvp4","Comida: guiso de ternera. Poción: curación mayor."),
("pvp5","Cómo se juega. Uno: Crecimiento de espinas en el grupo de enemigos. Dos: ataques básicos para que exploten."),
("pvp6","Tres: Semillas de zarza para levantarlos y ganar tiempo. Cuatro: la E si te bajan de la mitad de vida."),
("pvp7","Dónde usarla: mazmorras en solitario, nivel cuatro o cinco en zonas verdes y azules, y con nivel seis o más en las amarillas y rojas."),
("pve0","Variante dos: PvP en solitario. Aquí el druida aguanta y te saca del apuro."),
("pve1","En el arma: Q Crecimiento de espinas, W Protección de la naturaleza para tu propia resistencia, E Semilla espiritual. En la otra mano, el Muisak."),
("pve2","Cabeza: Capucha de asesino. Pecho: Chaqueta de asesino con Escudo del infierno. Botas reales con Sprint rejuvenecedor."),
("pve3","Comida: guiso de ternera. Poción: gigantismo mayor."),
("pve4","Cómo se juega. Hazles daño con las espinas, protégete con la W cuando te peguen fuerte y cúrate con la semilla en ti mismo."),
("pve5","Dónde: mundo abierto en solitario y zonas rojas, con nivel cuatro o cinco. No esperes ganar a las armas más fuertes de duelo."),
("esc0","Variante tres: apoyo a un grupo. Aquí sí eres un healer completo."),
("esc1","Q Rejuvenecimiento, W Cura purificadora, que cura a varios aliados según las cargas, E Semilla espiritual. Pasiva Caridad llena de adrenalina."),
("esc2","En la otra mano, el Invocanieblas. Cabeza: Hábito de clérigo. Pecho: Túnica de clérigo. Botas de soldado."),
("esc3","Comida: guiso de ternera. Poción: curación mayor."),
("esc4","Cómo se juega. Reparte cargas de Rejuvenecimiento antes de que empiece la pelea y usa la Cura purificadora cuando todos estén cargados."),
("esc5","Dónde: grupos pequeños y mazmorras de grupo, con nivel cuatro o cinco en zonas amarillas y rojas."),
("err1","Errores comunes. Primero: gastar las cargas de golpe, sin esperar a que se acumulen."),
("err2","Segundo: dejar la Semilla espiritual para el final. Tarda unos segundos en curar, así que ponla antes de que bajen demasiado."),
("err3","Tercero: ir de frente contra armas de control. Eres un healer, no un tanque."),
("err4","Cuarto: no usar nunca la Protección de la naturaleza. Es tu mejor defensa."),
("vs1","¿Y contra qué armas? Según los datos de duelos del último mes, a igual poder de objeto, el Bastón druida sufre contra la Hoja doble fantasma, la Daga, la Claymore, el Invocador de luz, el Martillo de la tumba, la Lanza de trinidad y la Ballesta pesada."),
("vs2","Casi siempre entre treinta y cinco y cuarenta por ciento de victorias. Son armas que te matan rápido o te controlan."),
("vs3","En cambio, gana a los otros bastones de naturaleza, al Bastón de hielo y al Bastón de fuego."),
("vs4","Si te enfrentas a una de las que te ganan, no pelees: usa la capa, las botas y huye hacia tu grupo."),
("fin1","Resumen: para empezar, la variante de mazmorras en solitario, porque se hace con piezas baratas y te da plata."),
("fin2","¿Qué arma quieres que analice así en el próximo vídeo largo? Déjamelo en los comentarios y suscríbete."),
]
SECTIONS=[list(s) for s in SECTIONS]
for s in SECTIONS:
    if s[0]=='pvp': s[1]='VARIANTE 1 · <b>MAZMORRAS SOLO</b>';s[5]='MAZMORRAS'
    if s[0]=='pve': s[1]='VARIANTE 2 · <b>PvP SOLO</b>';s[5]='PvP SOLO'
    if s[0]=='esc': s[1]='VARIANTE 3 · <b>APOYO</b>';s[5]='APOYO'
T='T8_'
TORCH=T+'OFF_TORCH';MAGE=T+'HEAD_CLOTH_SET3';MERC=T+'ARMOR_LEATHER_SET1';SOL=T+'SHOES_PLATE_SET1';THET=T+'CAPEITEM_FW_THETFORD'
MUI=T+'OFF_DEMONSKULL_HELL';AHOOD=T+'HEAD_LEATHER_SET3';AJ=T+'ARMOR_LEATHER_SET3';ROY=T+'SHOES_LEATHER_ROYAL'
HORN=T+'OFF_HORN_KEEPER';CLE=T+'HEAD_CLOTH_SET2';CROBE=T+'ARMOR_CLOTH_SET2'
SCENES={
'hook1':R(C(item(WEP,'Bastón druida','HEALER DE NATURALEZA',kw='druida',size=150)),C(chip('Curas por carga','ok',kw='curas'),chip('Levanta en línea','bl',kw='levantas'),chip('Mazmorras en solitario','gd',kw='solitario'))),
'hook2':C(big('<span class="g">3 BUILDS</span> completas',kw='tres'),R(chip('Mazmorras','ok',kw='mazmorras'),chip('PvP solo','ko',kw='pvp'),chip('Apoyo','bl',kw='grupo'))),
'base1':R(bigsp('Rejuvenation','Q · REJUVENECIMIENTO',kw='rejuvenecimiento'),C(chip('Cargas de curación','ok',kw='cargas'),chip('Cada carga cura poco a poco','gd',kw='cura'),spell('Thorn Growth','Espinas: daño en área','ko',kw='espinas'))),
'base2':R(bigsp('Brambleseed','SEMILLAS DE ZARZA',kw='semillas'),bigsp('Revitalize','REVITALIZAR',kw='revitalizar'),bigsp('Protection of Nature','PROTECCIÓN',kw='proteccion')),
'base3':R(bigsp('Spiritual Seed','E · SEMILLA ESPIRITUAL',kw='semilla'),C(chip('Cura mucha vida','ok',kw='cura'),chip('Tarda unos segundos','gd',kw='segundos'),chip('Tu cura de emergencia','bl',kw='emergencia'))),
'base4':C(big('REGLA DE ORO',kw='regla'),chip('Reparte cargas antes del golpe','ok',kw='reparte',fs=22),chip('Semillas solo cuando hacen falta','gd',kw='semillas',fs=20)),
'pvp0':C(big('VARIANTE 1',kw='variante'),chip('Mazmorras en solitario','ok',kw='mazmorras',fs=22),big2('Farmea <span class="g">sin grupo</span>',kw='farmear',a='up')),
'pvp1':R(bigsp('Thorn Growth','Q',kw='q'),bigsp('Brambleseed','W',kw='w'),bigsp('Spiritual Seed','E',kw='e'),bigsp('Calmness','PASIVA · CALMA',kw='calma'),item(TORCH,'Antorcha','OTRA MANO',kw='antorcha',size=90)),
'pvp2':R(item(MAGE,'Hábito de mago','CABEZA',kw='mago',size=95),item(CLE,'Hábito de clérigo','O CLÉRIGO',kw='clerigo',size=95),item(MERC,'Chaqueta de mercenario','PECHO',kw='chaqueta',size=95)),
'pvp3':R(item(SOL,'Botas de soldado','BOTAS',kw='botas',size=95),item(THET,'Capa de Thetford','CAPA',kw='thetford',size=95),C(spell('Rejuvenating Sprint','Sprint rejuvenecedor','bl',kw='sprint'),chip('Cadena de relámpagos','ko',kw='relampagos'))),
'pvp4':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'pvp5':C(big2('CÓMO SE JUEGA',kw='juega'),keys([('1','Thorn Growth','ESPINAS','espinas'),('2','Calmness','BÁSICOS','basicos')],kw='')),
'pvp6':C(big2('CÓMO SE JUEGA',kw='tres'),keys([('3','Brambleseed','ZARZA','semillas'),('4','Spiritual Seed','SEMILLA','semilla')],kw=''),chip('Si bajas de la mitad','gd',kw='mitad')),
'pvp7':C(R(zone('verde',OK,'Nivel 4-5',kw='verdes'),zone('amarilla',OK,'Nivel 6+',kw='amarillas'),zone('roja',OK,'Nivel 6+',kw='rojas')),chip('Mazmorras en solitario','ok',kw='mazmorras',a='up')),
'pve0':C(big('VARIANTE 2',kw='variante'),chip('PvP en solitario','ko',kw='pvp',fs=22),big2('Aguanta y <span class="b">sobrevive</span>',kw='aguanta',a='up')),
'pve1':R(bigsp('Thorn Growth','Q',kw='q'),bigsp('Protection of Nature','W · PROTECCIÓN',kw='proteccion'),bigsp('Spiritual Seed','E',kw='e'),item(MUI,'Muisak','OTRA MANO',kw='muisak',size=90)),
'pve2':R(item(AHOOD,'Capucha de asesino','CABEZA',kw='capucha',size=90),item(AJ,'Chaqueta de asesino','PECHO',kw='chaqueta',size=90),item(ROY,'Botas reales','BOTAS',kw='botas',size=90),C(spell('Inferno Shield','Escudo del infierno','ko',kw='escudo'))),
'pve3':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T7_POTION_REVIVE','Poción de gigantismo mayor','POCIÓN',kw='pocion')),
'pve4':C(big2('CÓMO SE JUEGA',kw='juega'),keys([('1','Thorn Growth','ESPINAS','dano'),('2','Protection of Nature','PROTÉGETE','protegete'),('3','Spiritual Seed','CÚRATE','curate')],kw='')),
'pve5':C(R(zone('roja',OK,'Nivel 4-5',kw='rojas'),zone('negra','No','Duelos fuertes',kw='esperes')),chip('No ganes a lo bruto','ko',kw='ganar',a='up')),
'esc0':C(big('VARIANTE 3',kw='variante'),chip('Apoyo a un grupo','bl',kw='apoyo',fs=22),big2('El <span class="g">healer</span> completo',kw='healer',a='up')),
'esc1':R(bigsp('Rejuvenation','Q',kw='q'),bigsp('Cleanse Heal','W · CURA PURIFICADORA',kw='purificadora'),bigsp('Spiritual Seed','E',kw='e'),bigsp('Adrenaline Driven Charity','PASIVA',kw='caridad')),
'esc2':R(item(HORN,'Invocanieblas','OTRA MANO',kw='invocanieblas',size=90),item(CLE,'Hábito de clérigo','CABEZA',kw='cabeza',size=90),item(CROBE,'Túnica de clérigo','PECHO',kw='pecho',size=90),item(SOL,'Botas de soldado','BOTAS',kw='botas',size=90)),
'esc3':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'esc4':C(big2('CÓMO SE JUEGA',kw='juega'),keys([('1','Rejuvenation','CARGAS','reparte'),('2','Cleanse Heal','CURA','purificadora')],kw=''),chip('Cargas antes de la pelea','gd',kw='empiece',a='up')),
'esc5':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('Grupos pequeños y mazmorras','gd',kw='pequenos',a='up')),
'err1':C(big('ERRORES <span class="r">COMUNES</span>',kw='errores'),chip('1 · Gastar las cargas de golpe','ko',kw='primero',a='up'),chip('Deja que se acumulen','gd',kw='acumulen',a='up')),
'err2':C(chip('2 · Semilla al final','ko',kw='segundo',fs=22),chip('Ponla antes de que bajen','ok',kw='antes',a='up'),spell('Spiritual Seed','Tarda unos segundos','bl',kw='tarda')),
'err3':C(chip('3 · Ir de frente contra control','ko',kw='tercero',fs=22),chip('Eres healer, no tanque','gd',kw='tanque',a='up')),
'err4':C(chip('4 · No usar la Protección','ko',kw='cuarto',fs=22),spell('Protection of Nature','Es tu mejor defensa','ok',kw='defensa')),
'vs1':C(big2('¿Contra qué armas <span class="r">sufre</span>?',kw='armas'),chip('Duelos · último mes · igual poder de objeto · albionfreemarket.com','bl',kw='segun',fs=12,a='up'),R(vs('T8_2H_DOUBLEBLADEDSTAFF_CRYSTAL','Hoja doble fantasma','37 %','lose',kw='hoja'),vs('T8_MAIN_DAGGER','Daga','39 %','lose',kw='daga'),vs('T8_2H_CLAYMORE','Claymore','40 %','lose',kw='claymore'),vs('T8_2H_SHAPESHIFTER_AVALON','Invocador de luz','33 %','lose',kw='invocador'),vs('T8_2H_HAMMER_UNDEAD','Martillo de la tumba','36 %','lose',kw='martillo'),vs('T8_2H_TRIDENT_UNDEAD','Lanza de trinidad','35 %','lose',kw='lanza'),vs('T8_2H_CROSSBOWLARGE','Ballesta pesada','35 %','lose',kw='ballesta'),nw=True)),
'vs2':C(R(chip('Te matan rápido','ko',kw='matan'),chip('Te controlan','ko',kw='controlan'),chip('35 - 40 % de victorias','gd',kw='casi'))),
'vs3':C(big2('Le <span class="v">gana</span> a...',kw='cambio'),R(vs('T8_2H_NATURESTAFF','Bastones de naturaleza','59-64 %','win',kw='naturaleza'),vs('T8_MAIN_FROSTSTAFF','Bastón de hielo','58 %','win',kw='hielo'),vs('T8_MAIN_FIRESTAFF','Bastón de fuego','57 %','win',kw='fuego'),nw=True)),
'vs4':C(chip('No pelees','ko',kw='pelees',fs=24),chip('Capa y botas: huye al grupo','gd',kw='capa',a='up'),bigsp('Rejuvenating Sprint','HUYE',kw='huye')),
'fin1':C(big('La más barata: <span class="g">MAZMORRAS SOLO</span>',kw='barata',c='big2'),R(item(MAGE,'','',kw='piezas',size=80),item(MERC,'','',kw='',size=80),item(SOL,'','',kw='',size=80)),chip('Piezas baratas y plata','ok',kw='plata',a='up')),
'fin2':C(big2('¿Qué arma <span class="g">analizo</span> después?',kw='arma'),chip('Déjalo en los comentarios','gd',kw='comentarios',fs=22,a='up'),chip('Suscríbete','ko',kw='suscribete',fs=24)),
}
def PG(title,items,note):return {'title':title,'items':items,'note':note}
PANEL={
'pvp':PG('MAZMORRAS EN SOLITARIO',[[WEP,'ARMA'],['Thorn Growth','Q',1],['Brambleseed','W',1],['Spiritual Seed','E',1],[TORCH,'OTRA'],[MAGE,'CABEZA'],[MERC,'PECHO'],[SOL,'BOTAS'],[THET,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Verdes y azules 4-5<br>Amarillas y rojas 6+'),
'pve':PG('PvP EN SOLITARIO',[[WEP,'ARMA'],['Thorn Growth','Q',1],['Protection of Nature','W',1],['Spiritual Seed','E',1],[MUI,'OTRA'],[AHOOD,'CABEZA'],[AJ,'PECHO'],[ROY,'BOTAS'],['T8_MEAL_STEW','COMIDA'],['T7_POTION_REVIVE','POCIÓN']],'Mundo abierto y rojas 4-5'),
'esc':PG('APOYO A UN GRUPO',[[WEP,'ARMA'],['Rejuvenation','Q',1],['Cleanse Heal','W',1],['Spiritual Seed','E',1],[HORN,'OTRA'],[CLE,'CABEZA'],[CROBE,'PECHO'],[SOL,'BOTAS'],['T8_MEAL_STEW','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Amarillas y rojas 4-5'),
'base':PG('BASTÓN DRUIDA',[[WEP,'ARMA'],['Rejuvenation','Q',1],['Brambleseed','W',1],['Spiritual Seed','E',1]],'Cargas de curación<br>Semilla espiritual: cura de emergencia'),
}
MINI=dict(c1='#1d5a2a',c2='#082a12',g='rgba(80,255,120,.5)',top='3 BUILDS · MAZMORRAS · PvP · APOYO',weapon=WEP,
 left=[('SPELL_Thorn_Growth','ESPINAS','#7dff9a'),('SPELL_Brambleseed','LEVANTA','#ffd23f')],
 right=[('SPELL_Spiritual_Seed','CURA','#4fe0a0'),('SPELL_Protection_of_Nature','PROTEGE','#6fc3ff')],
 text='MAZMORRAS <span>SIN GRUPO</span>',fs=110)
PUB=dict(title='MAZMORRAS SIN GRUPO 🌿 | Bastón Druida: 3 Builds (Solo, PvP y Apoyo) | Albion Online',
 desc='El Bastón druida cura por cargas, levanta enemigos en línea y sirve para mazmorras en solitario. Te enseño 3 builds (mazmorras solo, PvP en solitario y apoyo a un grupo), el combo, los errores más comunes y contra qué armas ganas o pierdes.',
 base='Cómo funciona el Bastón druida',pvp='Mazmorras en solitario',pve='PvP en solitario',esc='Apoyo a un grupo',
 fuentes='metabattle.com, guías de la comunidad (2025) adaptadas, y albionfreemarket.com (equipo más usado y matchups)',
 tags='#AlbionOnline #Albion #BuildAlbion #BastonDruida #AlbionPvE #GuiaAlbion #Healer')

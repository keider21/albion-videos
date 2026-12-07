import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor'))
from kit import *
WEP='T8_2H_SHAPESHIFTER_SET1'
BRAND='ALBION ONLINE · BASTÓN DE MERODEADOR'
LINES=[
("hook1","El Bastón de merodeador es un mago que se convierte en Pantera sombría. Tira daño a distancia, arrastra enemigos hacia ti y cuando se acercan, te transformas y los cazas. Y casi no tiene cruces malos en duelos."),
("hook2","Te enseño tres builds, PvP en solitario, grupo y mazmorras, el combo, los errores y contra qué armas gana o pierde."),
("base1","Primero, lo básico. Es un bastón de dos manos de cambiaformas. En forma humana, su Q puede ser Proyectil inestable, un disparo mágico, Choque de pulsos, una onda frente a ti que baja las resistencias, o Materia adaptativa, daño en área con escudo."),
("base2","La W también cambia: Deriva posicional arrastra hasta varios enemigos hacia ti, Distorsión deja una nube de daño, Atadura móvil ata a un aliado o enemigo, y Polimorfo transforma al primer jugador golpeado."),
("base3","Y la E, Transformación de Pantera sombría: te conviertes en pantera, con más salud y movilidad, y cazas a quien tengas cerca. Es el corazón del arma."),
("base4","Regla de oro: no te transformes si no hay presa cerca. Haz daño en forma humana y entra con la pantera cuando el enemigo ya no tenga escapatoria."),
("pvp0","Variante uno: PvP en solitario. Es la build de tirar daño y cazar."),
("pvp1","En el arma: Q Proyectil inestable, W Deriva posicional, E Transformación de Pantera sombría, y de pasiva Bestia alterada, que te da más salud al transformarte."),
("pvp2","En la cabeza, Casco real, el más usado con este bastón en los últimos veintiocho días. En el pecho, Armadura de valor."),
("pvp3","En los pies, Zapatos de tenacidad. Y la Capa de Contrabandista."),
("pvp4","Comida: guiso de anguila. Poción: curación mayor."),
("pvp5","El combo. Uno: Proyectil inestable para tirar daño a distancia. Dos: Deriva posicional para arrastrar al enemigo hacia ti."),
("pvp6","Tres: Transformación de Pantera sombría. Cuatro: ataques con la pantera para rematar. Y cuando se acabe, vuelves a empezar con el proyectil."),
("pvp7","Dónde usarla: mundo abierto, mazmorras corruptas y zonas rojas, con equipo de nivel cuatro o cinco."),
("pve0","Variante dos: grupo. Aquí el merodeador agrupa y castiga."),
("pve1","Cambias la Q a Choque de pulsos, que baja las resistencias del enemigo, y la W a Atadura móvil, para mantener a tu tanque cerca o atar al objetivo."),
("pve2","Cabeza: Casco real. Pecho: Armadura de valor. Pies: Zapatos de tenacidad. Capa de Contrabandista."),
("pve3","Comida: guiso de ternera. Poción: gigantismo mayor."),
("pve4","La clave: Choque de pulsos primero, para que todo tu equipo pegue más fuerte, y luego la pantera sobre el objetivo marcado."),
("pve5","Dónde: pequeños grupos de PvP y capturas, con equipo de nivel cuatro o cinco en zonas amarillas y rojas."),
("esc0","Variante tres: mazmorras. Para limpiar grupos de bichos."),
("esc1","Q Materia adaptativa, W Distorsión, E Transformación de Pantera sombría, y de pasiva Poder innato, que carga tu transformación al dañar."),
("esc2","Cabeza: Casco real. Pecho: Armadura de valor. Pies: Zapatos de tenacidad. Capa de Contrabandista."),
("esc3","Comida: tortilla de cerdo. Poción: curación mayor."),
("esc4","Cómo se juega. Distorsión en el grupo de bichos, Materia adaptativa para dañar y escudarte, y la pantera cuando queden pocos."),
("esc5","Dónde: mazmorras de solitario y grupo, con nivel cuatro o cinco en zonas verdes y azules."),
("err1","Errores comunes. Primero: transformarte en cuanto puedes, sin esperar a tener a alguien cerca."),
("err2","Segundo: usar Deriva posicional sin saber qué hay detrás de ti. Arrastras a quien no quieres."),
("err3","Tercero: olvidar la pasiva. Poder innato carga la transformación en forma humana, así que no te quedes parado."),
("err4","Cuarto: transformarte con poca vida. Bestia alterada ayuda, pero no te hace inmortal."),
("vs1","¿Y contra qué armas? Según los datos de duelos en solitario del último mes, a igual poder de objeto, el Bastón de merodeador casi no pierde: el único cruce malo es contra el Invocador oscuro, con un cuarenta y uno por ciento."),
("vs2","Eso lo convierte en una de las armas más seguras para duelos."),
("vs3","Gana al Arco de Badon, hasta un sesenta y siete por ciento, al Arco largo, al Bastón sagrado, a las Patas de oso, a la Espada tallada y al Bastón de infortunio."),
("vs4","Contra el Invocador oscuro, no pelees lejos: arrástralo con Deriva posicional y cierra con la pantera."),
("fin1","Resumen: para empezar, la de mazmorras, porque con piezas sencillas ya limpias y sacas plata. Y si te ha servido, suscríbete ahora para no perderte el siguiente vídeo."),
("fin2","¿Qué arma quieres que analice así en el próximo vídeo largo? Déjamelo en los comentarios y suscríbete para más builds."),
]
SECTIONS=[list(s) for s in SECTIONS]
for s in SECTIONS:
    if s[0]=='pvp': s[1]='VARIANTE 1 · <b>PvP SOLO</b>'
    if s[0]=='pve': s[1]='VARIANTE 2 · <b>GRUPO</b>';s[5]='GRUPO'
    if s[0]=='esc': s[1]='VARIANTE 3 · <b>MAZMORRAS</b>';s[5]='MAZMORRAS'
T='T8_'
ROYH=T+'HEAD_PLATE_ROYAL';VAL=T+'ARMOR_PLATE_AVALON';TEN=T+'SHOES_LEATHER_AVALON';SMU=T+'CAPEITEM_SMUGGLER'
SCENES={
'hook1':R(C(item(WEP,'Bastón de merodeador','MAGO Y PANTERA',kw='merodeador',size=150)),C(chip('Daño a distancia','ko',kw='distancia'),chip('Arrastra enemigos','bl',kw='arrastra'),chip('Pantera sombría','gd',kw='pantera'),chip('Casi sin cruces malos','ok',kw='cruces'))),
'hook2':C(big('<span class="g">3 BUILDS</span> completas',kw='tres'),R(chip('Solo','ko',kw='solitario'),chip('Grupo','gd',kw='grupo'),chip('Mazmorras','ok',kw='mazmorras'))),
'base1':R(bigsp('Unstable Projectile','Q · PROYECTIL INESTABLE',kw='proyectil'),C(spell('Pulse Shock','Choque de pulsos','bl',kw='choque'),spell('Adapting Matter','Materia adaptativa','ok',kw='materia'))),
'base2':R(bigsp('Positional Drift','DERIVA',kw='deriva'),bigsp('Distortion','DISTORSIÓN',kw='distorsion'),bigsp('Tether Shift','ATADURA',kw='atadura'),bigsp('Polymorph','POLIMORFO',kw='polimorfo')),
'base3':R(bigsp('Shadow Panther Transformation','E · PANTERA SOMBRÍA',kw='transformacion'),C(chip('Más salud y movilidad','ok',kw='salud'),chip('Cazas a quien esté cerca','ko',kw='cazas'),chip('El corazón del arma','gd',kw='corazon'))),
'base4':C(big('REGLA DE ORO',kw='regla'),chip('Sin presa cerca, no te transformes','ko',kw='transformes',fs=22),chip('Daño humano, luego la pantera','gd',kw='entra',fs=20)),
'pvp0':C(big('VARIANTE 1',kw='variante'),chip('PvP en solitario','ko',kw='pvp',fs=22),big2('Tira daño y <span class="r">caza</span>',kw='cazar',a='up')),
'pvp1':R(bigsp('Unstable Projectile','Q',kw='q'),bigsp('Positional Drift','W',kw='w'),bigsp('Shadow Panther Transformation','E',kw='e'),bigsp('Altered Beast','PASIVA',kw='bestia')),
'pvp2':R(item(ROYH,'Casco real','CABEZA',kw='casco',size=100),item(VAL,'Armadura de valor','PECHO',kw='armadura',size=100),C(chip('El más usado en 28 días','gd',kw='usado'))),
'pvp3':R(item(TEN,'Zapatos de tenacidad','BOTAS',kw='zapatos',size=95),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=95)),
'pvp4':R(item('T8_MEAL_STEW_FISH','Guiso de anguila','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'pvp5':C(big2('EL COMBO',kw='combo'),keys([('1','Unstable Projectile','DAÑO','proyectil'),('2','Positional Drift','ARRASTRA','deriva')],kw='')),
'pvp6':C(big2('EL COMBO',kw='tres'),keys([('3','Shadow Panther Transformation','PANTERA','transformacion'),('4','Altered Beast','REMATA','ataques')],kw=''),chip('Y vuelves a empezar','gd',kw='empezar',a='up')),
'pvp7':C(R(zone('amarilla',OK,'Nivel 4-5',kw='cuatro'),zone('roja',OK,'Nivel 4-5',kw='rojas')),R(chip('Mundo abierto','ko',kw='mundo',a='up'),chip('Mazmorras corruptas','gd',kw='corruptas',a='up'))),
'pve0':C(big('VARIANTE 2',kw='variante'),chip('Grupo','gd',kw='grupo',fs=22),big2('Agrupa y <span class="g">castiga</span>',kw='castiga',a='up')),
'pve1':R(bigsp('Pulse Shock','Q · CHOQUE',kw='choque'),bigsp('Tether Shift','W · ATADURA',kw='atadura'),C(chip('Baja resistencias','ko',kw='baja'),chip('Ata aliado u objetivo','bl',kw='tanque'))),
'pve2':R(item(ROYH,'Casco real','CABEZA',kw='cabeza',size=90),item(VAL,'Armadura de valor','PECHO',kw='pecho',size=90),item(TEN,'Zapatos de tenacidad','BOTAS',kw='pies',size=90),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=90)),
'pve3':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T7_POTION_REVIVE','Poción de gigantismo mayor','POCIÓN',kw='pocion')),
'pve4':C(big2('LA CLAVE',kw='clave'),keys([('1','Pulse Shock','BAJA RESISTENCIAS','choque'),('2','Shadow Panther Transformation','PANTERA','pantera')],kw=''),chip('Todo tu equipo pega más fuerte','gd',kw='equipo',a='up')),
'pve5':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('Pequeños grupos y capturas','gd',kw='pequenos',a='up')),
'esc0':C(big('VARIANTE 3',kw='variante'),chip('Mazmorras','ok',kw='mazmorras',fs=22),big2('Limpia <span class="g">rápido</span>',kw='limpiar',a='up')),
'esc1':R(bigsp('Adapting Matter','Q · MATERIA',kw='materia'),bigsp('Distortion','W · DISTORSIÓN',kw='distorsion'),bigsp('Shadow Panther Transformation','E',kw='e'),bigsp('Innate Power','PASIVA',kw='poder')),
'esc2':R(item(ROYH,'Casco real','CABEZA',kw='cabeza',size=90),item(VAL,'Armadura de valor','PECHO',kw='pecho',size=90),item(TEN,'Zapatos de tenacidad','BOTAS',kw='pies',size=90),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=90)),
'esc3':R(item('T7_MEAL_OMELETTE','Tortilla de cerdo','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'esc4':C(big2('CÓMO SE JUEGA',kw='juega'),keys([('1','Distortion','NUBE','distorsion'),('2','Adapting Matter','DAÑA Y ESCUDA','materia'),('3','Shadow Panther Transformation','PANTERA','pantera')],kw='')),
'esc5':C(R(zone('verde',OK,'Nivel 4-5',kw='verdes'),zone('azul',OK,'Nivel 4-5',kw='azules')),chip('Mazmorras solo y en grupo','ok',kw='mazmorras',a='up')),
'err1':C(big('ERRORES <span class="r">COMUNES</span>',kw='errores'),chip('1 · Transformarte sin presa cerca','ko',kw='primero',a='up'),chip('Espera a tener a alguien','gd',kw='alguien',a='up')),
'err2':C(chip('2 · Deriva sin mirar atrás','ko',kw='segundo',fs=22),chip('Arrastras a quien no quieres','gd',kw='arrastras',a='up')),
'err3':C(chip('3 · Olvidar la pasiva','ko',kw='tercero',fs=22),spell('Innate Power','Carga la transformación al dañar','ok',kw='carga')),
'err4':C(chip('4 · Transformarte con poca vida','ko',kw='cuarto',fs=22),chip('No te hace inmortal','gd',kw='inmortal',a='up')),
'vs1':C(big2('¿Contra qué armas <span class="r">sufre</span>?',kw='armas'),chip('Duelos en solitario · último mes · igual poder de objeto · albionfreemarket.com','bl',kw='segun',fs=12,a='up'),R(vs('T8_MAIN_CURSEDSTAFF_AVALON','Invocador oscuro','41 %','lose',kw='invocador'),nw=True)),
'vs2':C(chip('Casi no pierde','ok',kw='seguras',fs=26),chip('Una de las más seguras en duelos','gd',kw='seguras',a='up')),
'vs3':C(big2('Le <span class="v">gana</span> a...',kw='cambio'),R(vs('T8_2H_BOW_KEEPER','Arco de Badon','67 %','win',kw='badon'),vs('T8_2H_LONGBOW','Arco largo','63 %','win',kw='largo'),vs('T8_MAIN_HOLYSTAFF','Bastón sagrado','61 %','win',kw='sagrado'),vs('T8_2H_DUALAXE_KEEPER','Patas de oso','62 %','win',kw='patas'),vs('T8_2H_CLEAVER_HELL','Espada tallada','60 %','win',kw='tallada'),vs('T8_2H_NATURESTAFF_HELL','Bastón de infortunio','64 %','win',kw='infortunio'),nw=True)),
'vs4':C(chip('Contra el Invocador oscuro','ko',kw='invocador',fs=22),chip('No pelees lejos','gd',kw='pelees',a='up'),bigsp('Positional Drift','ARRÁSTRALO Y PANTERA',kw='arrastralo')),
'fin1':C(big('La más sencilla: <span class="g">MAZMORRAS</span>',kw='sencilla',c='big2'),R(item(ROYH,'','',kw='piezas',size=80),item(VAL,'','',kw='',size=80),item(TEN,'','',kw='',size=80)),chip('Suscríbete ahora para el siguiente','ko',kw='suscribete',a='up')),
'fin2':C(big2('¿Qué arma <span class="g">analizo</span> después?',kw='arma'),chip('Déjalo en los comentarios','gd',kw='comentarios',fs=22,a='up'),chip('SUSCRÍBETE para más builds','ko',kw='suscribete',fs=26)),
}
def PG(title,items,note):return {'title':title,'items':items,'note':note}
PANEL={
'pvp':PG('PvP EN SOLITARIO',[[WEP,'ARMA'],['Unstable Projectile','Q',1],['Positional Drift','W',1],['Shadow Panther Transformation','E',1],[ROYH,'CABEZA'],[VAL,'PECHO'],[TEN,'BOTAS'],[SMU,'CAPA'],['T8_MEAL_STEW_FISH','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'pve':PG('GRUPO',[[WEP,'ARMA'],['Pulse Shock','Q',1],['Tether Shift','W',1],['Shadow Panther Transformation','E',1],[ROYH,'CABEZA'],[VAL,'PECHO'],[TEN,'BOTAS'],[SMU,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T7_POTION_REVIVE','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'esc':PG('MAZMORRAS',[[WEP,'ARMA'],['Adapting Matter','Q',1],['Distortion','W',1],['Shadow Panther Transformation','E',1],[ROYH,'CABEZA'],[VAL,'PECHO'],[TEN,'BOTAS'],[SMU,'CAPA'],['T7_MEAL_OMELETTE','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Verdes y azules con nivel 4-5'),
'base':PG('BASTÓN DE MERODEADOR',[[WEP,'ARMA'],['Unstable Projectile','Q',1],['Positional Drift','W',1],['Shadow Panther Transformation','E',1]],'E: Pantera sombría'),
}
MINI=dict(c1='#3a1a6a',c2='#12062a',g='rgba(170,100,255,.55)',top='3 BUILDS · SOLO · GRUPO · MAZMORRAS',weapon=WEP,
 left=[('SPELL_Unstable_Projectile','DAÑA','#c78bff'),('SPELL_Positional_Drift','ARRASTRA','#6fc3ff')],
 right=[('SPELL_Shadow_Panther_Transformation','CAZA','#ff6bd0'),('SPELL_Innate_Power','CARGA','#ffd23f')],
 text='CASI NO <span>PIERDE</span>',fs=128)
PUB=dict(title='CASI NO PIERDE 🐆 | Bastón de merodeador: 3 Builds PvP, Grupo y Mazmorras | Albion Online',
 desc='El Bastón de merodeador tira daño, arrastra enemigos y se transforma en Pantera sombría, y casi no tiene cruces malos en duelos. Te enseño 3 builds (PvP en solitario, grupo y mazmorras), el combo, los errores más comunes y contra qué armas ganas o pierdes.',
 base='Cómo funciona el Bastón de merodeador',pvp='PvP en solitario',pve='Grupo',esc='Mazmorras',
 fuentes='datos del juego (ao-bin-dumps) y albionfreemarket.com (equipo más usado y duelos en solitario); las variantes de grupo y mazmorras son adaptaciones',
 tags='#AlbionOnline #Albion #BuildAlbion #Merodeador #AlbionPvP #GuiaAlbion')

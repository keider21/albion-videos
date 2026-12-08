import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor'))
from kit import *
WEP='T8_2H_DUALAXE_KEEPER'
BRAND='ALBION ONLINE · PATAS DE OSO'
LINES=[
("hook1","Las Patas de oso son las hachas dobles de los que no quieren ser controlados: Corte al ras te hace inmune a todo el control mientras saltas, y Carrera de batalla te cura al aterrizar."),
("hook2","Te enseño tres builds, PvP en solitario, grupo pequeño y mazmorras, el combo, los errores y contra qué armas gana o pierde."),
("base1","Primero, lo básico. Son dos hachas de dos manos. Su Q puede ser Golpe desgarrador, que aplica sangrado, Vuelta desgarradora, un giro en área, o Furia desgarradora, un combo de dos golpes."),
("base2","La W cambia según el momento: Corte mortal baja la resistencia del enemigo, Aumento de adrenalina sube tu daño y tu velocidad, Carrera de batalla te lanza y te cura, y Cuchillas enfurecidas te rodean con daño mágico."),
("base3","Y la E, Corte al ras: saltas en una dirección y eres inmune a todos los efectos de control mientras dura. Es tu escape y tu entrada."),
("base4","Regla de oro: guarda Corte al ras para cuando te vayan a controlar. Si lo gastas para entrar, te quedas sin defensa."),
("pvp0","Variante uno: PvP en solitario. Es la build de pegar sin que te controlen."),
("pvp1","En el arma: Q Golpe desgarrador, W Carrera de batalla, E Corte al ras, y de pasiva Drenar sangre, que te roba vida con cada golpe."),
("pvp2","En la cabeza, Hábito de diablo, el más usado con las Patas de oso en los últimos veintiocho días. En el pecho, Chaqueta de asesino."),
("pvp3","En los pies, Sandalias reales. Y la Capa de muerto viviente."),
("pvp4","Comida: guiso de ternera. Poción: curación mayor."),
("pvp5","El combo. Uno: Carrera de batalla para entrar y curarte al aterrizar. Dos: Golpe desgarrador para poner sangrado."),
("pvp6","Tres: ataques básicos con Drenar sangre. Cuatro: Corte al ras cuando intenten controlarte, y sigues pegando."),
("pvp7","Dónde usarla: mundo abierto, mazmorras corruptas y zonas rojas, con equipo de nivel cuatro o cinco. Y si este consejo te ahorra una muerte, suscríbete a RediekYT: cada semana desglosamos un arma completa así."),
("pve0","Variante dos: grupo pequeño. Aquí las Patas de oso se meten sin miedo al control."),
("pve1","Cambias la Q a Vuelta desgarradora, para golpear a varios, y la W a Corte mortal, para bajar la resistencia del objetivo."),
("pve2","Cabeza: Capucha de asesino. Pecho: Chaqueta de asesino. Pies: Sandalias reales. Capa de Lymhurst."),
("pve3","Comida: guiso de ternera. Poción: gigantismo mayor."),
("pve4","La clave: Corte mortal primero, para que todo tu equipo pegue más fuerte, y luego Vuelta desgarradora sobre el grupo."),
("pve5","Dónde: pequeños grupos de PvP y capturas, con equipo de nivel cuatro o cinco en zonas amarillas y rojas."),
("esc0","Variante tres: mazmorras. Para limpiar grupos de bichos rápido."),
("esc1","Q Furia desgarradora, W Cuchillas enfurecidas, E Corte al ras, y de pasiva Defensa aumentada."),
("esc2","Cabeza: Hábito de erudito. Pecho: Chaqueta de mercenario. Pies: Sandalias reales. Capa de Lymhurst."),
("esc3","Comida: tortilla de cerdo. Poción: curación mayor."),
("esc4","Cómo se juega. Furia desgarradora en el grupo, Cuchillas enfurecidas para el daño constante, y Corte al ras para salir si te rodean."),
("esc5","Dónde: mazmorras de solitario y grupo, con nivel cuatro o cinco en zonas verdes y azules."),
("err1","Errores comunes. Primero: gastar Corte al ras al principio de la pelea. Es tu botón anti control."),
("err2","Segundo: usar Carrera de batalla sin enemigos cerca. Solo te cura si aterrizas junto a uno."),
("err3","Tercero: ir de frente contra lanzas. Te frenan antes de llegar."),
("err4","Cuarto: no usar Cuchillas enfurecidas en mazmorras. Son daño gratis."),
("vs1","¿Y contra qué armas? Según los datos de duelos en solitario del último mes, a igual poder de objeto, las Patas de oso sufren contra el Martillo de la tumba, la Hoja doble fantasma, la Pica, el Bastón infernal y la Lanza de trinidad."),
("vs2","Casi siempre entre treinta y dos y treinta y seis por ciento. Son armas pesadas o de lanza que te frenan."),
("vs3","En cambio, ganan al Romperreinos, con un sesenta y cuatro por ciento, y también al Arco susurrante, al Bastón de infortunio, al Colmillo demoníaco y a la Daga doble."),
("vs4","Contra las que te ganan, no pelees de frente: usa Corte al ras para esquivar su control y entra por el lado."),
("fin1","Resumen: para empezar, la de mazmorras, porque con piezas sencillas ya limpias y sacas plata. Y si te ha servido, suscríbete a RediekYT para no perderte el siguiente."),
("fin2","¿Qué arma quieres que analice así en el próximo vídeo largo? Déjamelo en los comentarios y suscríbete a RediekYT para más builds."),
]
SECTIONS=[list(s) for s in SECTIONS]
for s in SECTIONS:
    if s[0]=='pvp': s[1]='VARIANTE 1 · <b>PvP SOLO</b>'
    if s[0]=='pve': s[1]='VARIANTE 2 · <b>GRUPO PEQUEÑO</b>';s[5]='GRUPO'
    if s[0]=='esc': s[1]='VARIANTE 3 · <b>MAZMORRAS</b>';s[5]='MAZMORRAS'
T='T8_'
FIEND=T+'HEAD_CLOTH_HELL';AJ=T+'ARMOR_LEATHER_SET3';ROYS=T+'SHOES_CLOTH_ROYAL';UND=T+'CAPEITEM_UNDEAD';LYM=T+'CAPEITEM_FW_LYMHURST'
AHOOD=T+'HEAD_LEATHER_SET3';SCH=T+'HEAD_CLOTH_SET1';MJ=T+'ARMOR_LEATHER_SET1'
SCENES={
'hook1':R(C(item(WEP,'Patas de oso','SIN CONTROL',kw='patas',size=150)),C(chip('Corte al ras: inmune al control','ok',kw='corte'),chip('Carrera: te cura','gd',kw='carrera'))),
'hook2':C(big('<span class="g">3 BUILDS</span> completas',kw='tres'),R(chip('Solo','ko',kw='solitario'),chip('Grupo pequeño','gd',kw='grupo'),chip('Mazmorras','ok',kw='mazmorras'))),
'base1':R(bigsp('Rending Strike','Q · GOLPE DESGARRADOR',kw='golpe'),C(chip('Aplica sangrado','ko',kw='sangrado'),spell('Rending Spin','Vuelta: giro en área','bl',kw='vuelta'),spell('Rending Rage','Furia: combo de 2','ok',kw='furia'))),
'base2':R(bigsp('Deadly Chop','CORTE MORTAL',kw='corte'),bigsp('Adrenaline Boost','ADRENALINA',kw='adrenalina'),bigsp('Battle Rush','CARRERA',kw='carrera'),bigsp('Raging Blades','CUCHILLAS',kw='cuchillas')),
'base3':R(bigsp('Razor Cut','E · CORTE AL RAS',kw='corte'),C(chip('Saltas en una dirección','ko',kw='saltas'),chip('Inmune a todo control','ok',kw='inmune'),chip('Escape y entrada','bl',kw='escape'))),
'base4':C(big('REGLA DE ORO',kw='regla'),chip('Corte al ras: guárdalo','ok',kw='guarda',fs=22),chip('Para cuando te controlen','gd',kw='controlen',fs=22)),
'pvp0':C(big('VARIANTE 1',kw='variante'),chip('PvP en solitario','ko',kw='pvp',fs=22),big2('Pega sin que te <span class="r">controlen</span>',kw='pegar',a='up')),
'pvp1':R(bigsp('Rending Strike','Q',kw='q'),bigsp('Battle Rush','W',kw='w'),bigsp('Razor Cut','E',kw='e'),bigsp('Life Leech','PASIVA · DRENAR',kw='drenar')),
'pvp2':R(item(FIEND,'Hábito de diablo','CABEZA',kw='habito',size=100),item(AJ,'Chaqueta de asesino','PECHO',kw='chaqueta',size=100),C(chip('El más usado en 28 días','gd',kw='usado'))),
'pvp3':R(item(ROYS,'Sandalias reales','BOTAS',kw='sandalias',size=95),item(UND,'Capa de muerto viviente','CAPA',kw='capa',size=95)),
'pvp4':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'pvp5':C(big2('EL COMBO',kw='combo'),keys([('1','Battle Rush','ENTRA Y CURA','carrera'),('2','Rending Strike','SANGRADO','golpe')],kw='')),
'pvp6':C(big2('EL COMBO',kw='tres'),keys([('3','Life Leech','BÁSICOS','basicos'),('4','Razor Cut','SI TE CONTROLAN','corte')],kw='')),
'pvp7':C(R(zone('amarilla',OK,'Nivel 4-5',kw='cuatro'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('SUSCRÍBETE a RediekYT','ko',kw='suscribete',fs=26),chip('Cada semana, un arma completa','gd',kw='semana',a='up')),
'pve0':C(big('VARIANTE 2',kw='variante'),chip('Grupo pequeño','gd',kw='grupo',fs=22),big2('Se mete sin miedo al <span class="g">control</span>',kw='mete',a='up')),
'pve1':R(bigsp('Rending Spin','Q · VUELTA',kw='vuelta'),bigsp('Deadly Chop','W · CORTE MORTAL',kw='corte'),C(chip('Golpea a varios','ko',kw='varios'),chip('Baja la resistencia','bl',kw='resistencia'))),
'pve2':R(item(AHOOD,'Capucha de asesino','CABEZA',kw='capucha',size=90),item(AJ,'Chaqueta de asesino','PECHO',kw='chaqueta',size=90),item(ROYS,'Sandalias reales','BOTAS',kw='sandalias',size=90),item(LYM,'Capa de Lymhurst','CAPA',kw='capa',size=90)),
'pve3':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T7_POTION_REVIVE','Poción de gigantismo mayor','POCIÓN',kw='pocion')),
'pve4':C(big2('LA CLAVE',kw='clave'),keys([('1','Deadly Chop','CORTE MORTAL','corte'),('2','Rending Spin','VUELTA','vuelta')],kw=''),chip('Todo tu equipo pega más','gd',kw='equipo',a='up')),
'pve5':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('Pequeños grupos y capturas','gd',kw='pequenos',a='up')),
'esc0':C(big('VARIANTE 3',kw='variante'),chip('Mazmorras','ok',kw='mazmorras',fs=22),big2('Limpia <span class="g">rápido</span>',kw='limpiar',a='up')),
'esc1':R(bigsp('Rending Rage','Q · FURIA',kw='furia'),bigsp('Raging Blades','W · CUCHILLAS',kw='cuchillas'),bigsp('Razor Cut','E',kw='e'),bigsp('Increased Defense','PASIVA',kw='defensa')),
'esc2':R(item(SCH,'Hábito de erudito','CABEZA',kw='habito',size=90),item(MJ,'Chaqueta de mercenario','PECHO',kw='chaqueta',size=90),item(ROYS,'Sandalias reales','BOTAS',kw='sandalias',size=90),item(LYM,'Capa de Lymhurst','CAPA',kw='capa',size=90)),
'esc3':R(item('T7_MEAL_OMELETTE','Tortilla de cerdo','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'esc4':C(big2('CÓMO SE JUEGA',kw='juega'),keys([('1','Rending Rage','FURIA','furia'),('2','Raging Blades','CUCHILLAS','cuchillas'),('3','Razor Cut','SALE','salir')],kw='')),
'esc5':C(R(zone('verde',OK,'Nivel 4-5',kw='verdes'),zone('azul',OK,'Nivel 4-5',kw='azules')),chip('Mazmorras solo y en grupo','ok',kw='mazmorras',a='up')),
'err1':C(big('ERRORES <span class="r">COMUNES</span>',kw='errores'),chip('1 · Corte al ras al principio','ko',kw='primero',a='up'),chip('Es tu botón anti control','gd',kw='control',a='up')),
'err2':C(chip('2 · Carrera sin enemigos cerca','ko',kw='segundo',fs=22),chip('Solo cura si aterrizas junto a uno','gd',kw='cura',a='up')),
'err3':C(chip('3 · De frente contra lanzas','ko',kw='tercero',fs=22),chip('Te frenan antes de llegar','gd',kw='frenan',a='up')),
'err4':C(chip('4 · No usar las Cuchillas','ko',kw='cuarto',fs=22),chip('Son daño gratis','ok',kw='gratis',a='up')),
'vs1':C(big2('¿Contra qué armas <span class="r">sufre</span>?',kw='armas'),chip('Duelos en solitario · último mes · igual poder de objeto · albionfreemarket.com','bl',kw='segun',fs=12,a='up'),R(vs('T8_2H_HAMMER_UNDEAD','Martillo de la tumba','35 %','lose',kw='martillo'),vs('T8_2H_DOUBLEBLADEDSTAFF_CRYSTAL','Hoja doble fantasma','36 %','lose',kw='hoja'),vs('T8_2H_SPEAR','Pica','36 %','lose',kw='pica'),vs('T8_2H_INFERNOSTAFF','Bastón infernal','34 %','lose',kw='infernal'),vs('T8_2H_TRIDENT_UNDEAD','Lanza de trinidad','32 %','lose',kw='trinidad'),nw=True)),
'vs2':C(R(chip('Armas pesadas o de lanza','ko',kw='pesadas'),chip('Te frenan','ko',kw='frenan'),chip('32 - 36 % de victorias','gd',kw='casi'))),
'vs3':C(big2('Les <span class="v">ganan</span> a...',kw='cambio'),R(vs('T8_2H_AXE_AVALON','Romperreinos','64 %','win',kw='romperreinos'),vs('T8_2H_LONGBOW_UNDEAD','Arco susurrante','61 %','win',kw='susurrante'),vs('T8_2H_NATURESTAFF_HELL','Bastón de infortunio','60 %','win',kw='infortunio'),vs('T8_MAIN_DAGGER_HELL','Colmillo demoníaco','59 %','win',kw='colmillo'),vs('T8_2H_DAGGERPAIR','Daga doble','57 %','win',kw='daga'),nw=True)),
'vs4':C(chip('No pelees de frente','ko',kw='pelees',fs=24),chip('Corte al ras: esquiva su control','gd',kw='esquivar',a='up'),chip('Entra por el lado','bl',kw='lado',a='up')),
'fin1':C(big('La más sencilla: <span class="g">MAZMORRAS</span>',kw='sencilla',c='big2'),R(item(SCH,'','',kw='piezas',size=80),item(MJ,'','',kw='',size=80),item(ROYS,'','',kw='',size=80)),chip('Suscríbete a RediekYT','ko',kw='suscribete',a='up')),
'fin2':C(big2('¿Qué arma <span class="g">analizo</span> después?',kw='arma'),chip('Déjalo en los comentarios','gd',kw='comentarios',fs=22,a='up'),chip('SUSCRÍBETE a RediekYT','ko',kw='suscribete',fs=26)),
}
def PG(title,items,note):return {'title':title,'items':items,'note':note}
PANEL={
'pvp':PG('PvP EN SOLITARIO',[[WEP,'ARMA'],['Rending Strike','Q',1],['Battle Rush','W',1],['Razor Cut','E',1],[FIEND,'CABEZA'],[AJ,'PECHO'],[ROYS,'BOTAS'],[UND,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'pve':PG('GRUPO PEQUEÑO',[[WEP,'ARMA'],['Rending Spin','Q',1],['Deadly Chop','W',1],['Razor Cut','E',1],[AHOOD,'CABEZA'],[AJ,'PECHO'],[ROYS,'BOTAS'],[LYM,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T7_POTION_REVIVE','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'esc':PG('MAZMORRAS',[[WEP,'ARMA'],['Rending Rage','Q',1],['Raging Blades','W',1],['Razor Cut','E',1],[SCH,'CABEZA'],[MJ,'PECHO'],[ROYS,'BOTAS'],[LYM,'CAPA'],['T7_MEAL_OMELETTE','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Verdes y azules con nivel 4-5'),
'base':PG('PATAS DE OSO',[[WEP,'ARMA'],['Rending Strike','Q',1],['Battle Rush','W',1],['Razor Cut','E',1]],'E: inmune al control'),
}
MINI=dict(c1='#5a3a10',c2='#221204',g='rgba(255,170,60,.55)',top='3 BUILDS · SOLO · GRUPO · MAZMORRAS',weapon=WEP,
 left=[('SPELL_Rending_Strike','SANGRA','#ff6b6b'),('SPELL_Battle_Rush','CURA','#7dff9a')],
 right=[('SPELL_Razor_Cut','INMUNE','#ffd23f'),('SPELL_Adrenaline_Boost','ADRENALINA','#ff9a3a')],
 text='NADIE TE <span>CONTROLA</span>',fs=124)
PUB=dict(title='NADIE TE CONTROLA 🐻 | Patas de oso: 3 Builds PvP, Grupo y Mazmorras | Albion Online',
 desc='Las Patas de oso te hacen inmune al control con Corte al ras y te curan con Carrera de batalla. Te enseño 3 builds (PvP en solitario, grupo pequeño y mazmorras), el combo, los errores más comunes y contra qué armas ganas o pierdes.',
 base='Cómo funcionan las Patas de oso',pvp='PvP en solitario',pve='PvP en grupo pequeño',esc='Mazmorras',
 fuentes='datos del juego (ao-bin-dumps) y albionfreemarket.com (equipo más usado y duelos en solitario); las variantes de grupo y mazmorras son adaptaciones',
 tags='#AlbionOnline #Albion #BuildAlbion #PatasDeOso #AlbionPvP #GuiaAlbion')

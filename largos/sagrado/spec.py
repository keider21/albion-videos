import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor'))
from kit import *
WEP='T8_MAIN_HOLYSTAFF'
BRAND='ALBION ONLINE · BASTÓN SAGRADO'
LINES=[
("hook1","El Bastón sagrado es el healer clásico de Albion: curaciones directas, Rayo sagrado que te mantiene sobre un aliado y una Oración desesperada que lo salva cuando está casi muerto."),
("hook2","Te enseño tres builds, healer de grupo, apoyo con daño y mazmorras, el combo, los errores y contra qué armas gana o pierde."),
("base1","Primero, lo básico. Es un bastón de una mano, y casi siempre se usa con el Invocanieblas en la otra. Su Q, Curación generosa, cura a un aliado y le sube la cura recibida. También puedes elegir Aniquilar, un daño en área, o Luz sagrada, una cura en área."),
("base2","La W te da más herramientas: Pulso sagrado cura y daña a la vez, Rayo sagrado es un canal que cura mucho pero te ralentiza, Bendición sagrada sube la armadura de un aliado, y Orbe sagrada es una cura a distancia. Y Resurrección levanta a un aliado caído."),
("base3","La E, Oración desesperada, cura a un aliado según su salud actual: cuanta menos tenga, más le cura. Es tu botón de emergencia."),
("base4","Regla de oro: no uses la Oración desesperada con aliados casi llenos. Guárdala para quien baja del treinta por ciento."),
("pvp0","Variante uno: healer de grupo. Es la build para pelear con un equipo."),
("pvp1","En el arma: Q Curación generosa, W Rayo sagrado, E Oración desesperada, y de pasiva Caridad llena de adrenalina. En la otra mano, el Invocanieblas."),
("pvp2","En la cabeza, Hábito real, el más usado con este bastón en los últimos veintiocho días. En el pecho, Túnica de clérigo."),
("pvp3","En los pies, Zapatos de mercenario. Y la capa de Lymhurst."),
("pvp4","Comida: guiso de ternera. Poción: curación mayor."),
("pvp5","Cómo se juega. Uno: Curación generosa al aliado que va a recibir el golpe. Dos: Rayo sagrado mientras se mantiene a tu alcance."),
("pvp6","Tres: Oración desesperada cuando baje del treinta por ciento. Y siempre, mira dónde está tu equipo y quédate cerca."),
("pvp7","Dónde usarla: grupos pequeños, capturas y zonas rojas, con equipo de nivel cuatro o cinco."),
("pve0","Variante dos: apoyo con daño. Aquí curas y también pegas."),
("pve1","Cambias la Q a Aniquilar, para dañar en área, y la W a Pulso sagrado, que cura a tu aliado y daña a los enemigos cercanos."),
("pve2","Cabeza: Hábito de clérigo. Pecho: Túnica de clérigo. Pies: Zapatos de caminanieblas. Capa de Lymhurst."),
("pve3","Comida: guiso de ternera. Poción: gigantismo mayor."),
("pve4","La clave: Aniquilar para empujar al grupo enemigo, Pulso sagrado para curar y dañar a la vez, y Oración desesperada en emergencias."),
("pve5","Dónde: pequeños grupos de PvP y mazmorras de grupo, con equipo de nivel cuatro o cinco en zonas amarillas y rojas."),
("esc0","Variante tres: mazmorras. Para mantener vivo a un grupo mientras pega."),
("esc1","Q Luz sagrada para curar en área, W Bendición sagrada para subir la armadura del tanque, E Oración desesperada, y pasiva Caridad llena de adrenalina."),
("esc2","Cabeza: Hábito de clérigo. Pecho: Túnica de clérigo. Pies: Zapatos de mercenario. Y el Invocanieblas."),
("esc3","Comida: tortilla de cerdo. Poción: curación mayor."),
("esc4","Cómo se juega. Bendición sagrada al tanque antes de la pelea, Luz sagrada cuando todos reciben daño, y Oración para quien baja demasiado."),
("esc5","Dónde: mazmorras de grupo, con nivel cuatro o cinco en zonas verdes y azules."),
("err1","Errores comunes. Primero: usar Rayo sagrado con enemigos cerca, porque te ralentiza y te cazan."),
("err2","Segundo: gastar la Oración desesperada demasiado pronto."),
("err3","Tercero: curar a quien no está recibiendo daño y no ver al aliado que está en peligro."),
("err4","Cuarto: no llevar nunca nada de movilidad. Un healer inmóvil es un healer muerto."),
("vs1","¿Y contra qué armas? Según los datos de duelos en solitario del último mes, a igual poder de objeto, el Bastón sagrado sufre muchísimo contra la Claymore, con un veintisiete por ciento de victorias, la Lanza de trinidad, la Ballesta pesada, las Manos infernales y el Buscador de grial."),
("vs2","Casi siempre entre veintisiete y treinta y siete por ciento. Son armas que te matan antes de que cures."),
("vs3","En cambio, gana al Gran bastón natural, hasta un setenta por ciento, al Bastón natural, al Bastón de hielo, a la Vara, al Bastón ígneo y a la Gran hacha."),
("vs4","Contra las que te ganan, no pelees solo: quédate detrás de tu tanque y deja que tu equipo las frene."),
("fin1","Resumen: para empezar, la de mazmorras, porque con piezas sencillas ya mantienes vivo a un grupo y sacas plata."),
("fin2","¿Qué arma quieres que analice así en el próximo vídeo largo? Déjamelo en los comentarios y suscríbete."),
]
SECTIONS=[list(s) for s in SECTIONS]
for s in SECTIONS:
    if s[0]=='pvp': s[1]='VARIANTE 1 · <b>HEALER DE GRUPO</b>';s[5]='HEALER'
    if s[0]=='pve': s[1]='VARIANTE 2 · <b>APOYO CON DAÑO</b>';s[5]='APOYO'
    if s[0]=='esc': s[1]='VARIANTE 3 · <b>MAZMORRAS</b>';s[5]='MAZMORRAS'
T='T8_'
HORN=T+'OFF_HORN_KEEPER';RCOWL=T+'HEAD_CLOTH_ROYAL';CROBE=T+'ARMOR_CLOTH_SET2';MSH=T+'SHOES_LEATHER_SET1';LYM=T+'CAPEITEM_FW_LYMHURST'
CCOWL=T+'HEAD_CLOTH_SET2';FEYSH=T+'SHOES_LEATHER_FEY'
SCENES={
'hook1':R(C(item(WEP,'Bastón sagrado','HEALER CLÁSICO',kw='sagrado',size=150)),C(chip('Curación directa','ok',kw='curaciones'),chip('Rayo sagrado','bl',kw='rayo'),chip('Oración: salva al caído','gd',kw='oracion'))),
'hook2':C(big('<span class="g">3 BUILDS</span> completas',kw='tres'),R(chip('Healer','ok',kw='healer'),chip('Apoyo con daño','gd',kw='apoyo'),chip('Mazmorras','bl',kw='mazmorras'))),
'base1':R(bigsp('Generous Heal','Q · CURACIÓN GENEROSA',kw='curacion'),C(chip('Sube la cura recibida','ok',kw='sube'),spell('Smite','Aniquilar: daño en área','ko',kw='aniquilar'),spell('Holy Flash','Luz sagrada: cura en área','bl',kw='luz'))),
'base2':R(bigsp('Sacred Pulse','PULSO SAGRADO',kw='pulso'),bigsp('Holy Beam','RAYO SAGRADO',kw='rayo'),bigsp('Holy Blessing','BENDICIÓN',kw='bendicion'),bigsp('Reawaken','RESURRECCIÓN',kw='resurreccion')),
'base3':R(bigsp('Desperate Prayer','E · ORACIÓN DESESPERADA',kw='oracion'),C(chip('Cura según su salud actual','ok',kw='segun'),chip('Menos vida: más cura','gd',kw='menos'),chip('Botón de emergencia','ko',kw='emergencia'))),
'base4':C(big('REGLA DE ORO',kw='regla'),chip('No con aliados casi llenos','ko',kw='uses',fs=22),chip('Guárdala bajo el 30 %','gd',kw='guardala',fs=22)),
'pvp0':C(big('VARIANTE 1',kw='variante'),chip('Healer de grupo','ok',kw='healer',fs=22),big2('Pelea con tu <span class="g">equipo</span>',kw='pelear',a='up')),
'pvp1':R(bigsp('Generous Heal','Q',kw='q'),bigsp('Holy Beam','W',kw='w'),bigsp('Desperate Prayer','E',kw='e'),bigsp('Adrenaline Driven Charity','PASIVA',kw='caridad'),item(HORN,'Invocanieblas','OTRA MANO',kw='invocanieblas',size=90)),
'pvp2':R(item(RCOWL,'Hábito real','CABEZA',kw='habito',size=100),item(CROBE,'Túnica de clérigo','PECHO',kw='tunica',size=100),C(chip('El más usado en 28 días','gd',kw='usado'))),
'pvp3':R(item(MSH,'Zapatos de mercenario','BOTAS',kw='zapatos',size=95),item(LYM,'Capa de Lymhurst','CAPA',kw='capa',size=95)),
'pvp4':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'pvp5':C(big2('CÓMO SE JUEGA',kw='juega'),keys([('1','Generous Heal','AL QUE RECIBE','curacion'),('2','Holy Beam','MANTÉN','rayo')],kw='')),
'pvp6':C(big2('CÓMO SE JUEGA',kw='tres'),keys([('3','Desperate Prayer','BAJO 30 %','oracion')],kw=''),chip('Quédate cerca de tu equipo','gd',kw='cerca',a='up')),
'pvp7':C(R(zone('amarilla',OK,'Nivel 4-5',kw='cuatro'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('Grupos pequeños y capturas','gd',kw='capturas',a='up')),
'pve0':C(big('VARIANTE 2',kw='variante'),chip('Apoyo con daño','gd',kw='apoyo',fs=22),big2('Curas y <span class="r">pegas</span>',kw='pegas',a='up')),
'pve1':R(bigsp('Smite','Q · ANIQUILAR',kw='aniquilar'),bigsp('Sacred Pulse','W · PULSO SAGRADO',kw='pulso'),C(chip('Cura y daña a la vez','ok',kw='cura'))),
'pve2':R(item(CCOWL,'Hábito de clérigo','CABEZA',kw='habito',size=90),item(CROBE,'Túnica de clérigo','PECHO',kw='tunica',size=90),item(FEYSH,'Zapatos de caminanieblas','BOTAS',kw='zapatos',size=90),item(LYM,'Capa de Lymhurst','CAPA',kw='capa',size=90)),
'pve3':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T7_POTION_REVIVE','Poción de gigantismo mayor','POCIÓN',kw='pocion')),
'pve4':C(big2('LA CLAVE',kw='clave'),keys([('1','Smite','EMPUJA','aniquilar'),('2','Sacred Pulse','CURA Y DAÑA','pulso'),('3','Desperate Prayer','EMERGENCIA','oracion')],kw='')),
'pve5':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('Pequeños grupos y mazmorras de grupo','gd',kw='pequenos',a='up')),
'esc0':C(big('VARIANTE 3',kw='variante'),chip('Mazmorras','bl',kw='mazmorras',fs=22),big2('Mantén vivo al <span class="g">grupo</span>',kw='mantener',a='up')),
'esc1':R(bigsp('Holy Flash','Q · LUZ',kw='luz'),bigsp('Holy Blessing','W · BENDICIÓN',kw='bendicion'),bigsp('Desperate Prayer','E',kw='e'),bigsp('Adrenaline Driven Charity','PASIVA',kw='caridad')),
'esc2':R(item(CCOWL,'Hábito de clérigo','CABEZA',kw='cabeza',size=90),item(CROBE,'Túnica de clérigo','PECHO',kw='pecho',size=90),item(MSH,'Zapatos de mercenario','BOTAS',kw='pies',size=90),item(HORN,'Invocanieblas','OTRA MANO',kw='invocanieblas',size=90)),
'esc3':R(item('T7_MEAL_OMELETTE','Tortilla de cerdo','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'esc4':C(big2('CÓMO SE JUEGA',kw='juega'),keys([('1','Holy Blessing','AL TANQUE','bendicion'),('2','Holy Flash','TODOS','luz'),('3','Desperate Prayer','EL QUE BAJA','oracion')],kw='')),
'esc5':C(R(zone('verde',OK,'Nivel 4-5',kw='verdes'),zone('azul',OK,'Nivel 4-5',kw='azules')),chip('Mazmorras de grupo','ok',kw='mazmorras',a='up')),
'err1':C(big('ERRORES <span class="r">COMUNES</span>',kw='errores'),chip('1 · Rayo sagrado con enemigos cerca','ko',kw='primero',a='up'),chip('Te ralentiza y te cazan','gd',kw='ralentiza',a='up')),
'err2':C(chip('2 · Oración demasiado pronto','ko',kw='segundo',fs=22),spell('Desperate Prayer','Guárdala para emergencias','ok',kw='gastar')),
'err3':C(chip('3 · Curar a quien no recibe daño','ko',kw='tercero',fs=22),chip('Mira quién está en peligro','gd',kw='peligro',a='up')),
'err4':C(chip('4 · Sin movilidad','ko',kw='cuarto',fs=22),chip('Healer inmóvil = muerto','gd',kw='muerto',a='up')),
'vs1':C(big2('¿Contra qué armas <span class="r">sufre</span>?',kw='armas'),chip('Duelos en solitario · último mes · igual poder de objeto · albionfreemarket.com','bl',kw='segun',fs=12,a='up'),R(vs('T8_2H_CLAYMORE','Claymore','27 %','lose',kw='claymore'),vs('T8_2H_TRIDENT_UNDEAD','Lanza de trinidad','31 %','lose',kw='trinidad'),vs('T8_2H_CROSSBOWLARGE','Ballesta pesada','34 %','lose',kw='ballesta'),vs('T8_2H_KNUCKLES_HELL','Manos infernales','29 %','lose',kw='manos'),vs('T8_2H_QUARTERSTAFF_AVALON','Buscador de grial','31 %','lose',kw='buscador'),nw=True)),
'vs2':C(R(chip('Te matan antes de curar','ko',kw='matan'),chip('27 - 37 % de victorias','gd',kw='casi'))),
'vs3':C(big2('Le <span class="v">gana</span> a...',kw='cambio'),R(vs('T8_2H_NATURESTAFF','Gran bastón natural','70 %','win',kw='gran'),vs('T8_MAIN_NATURESTAFF','Bastón natural','65 %','win',kw='natural'),vs('T8_MAIN_FROSTSTAFF','Bastón de hielo','62 %','win',kw='hielo'),vs('T8_2H_QUARTERSTAFF','Vara','60 %','win',kw='vara'),vs('T8_MAIN_FIRESTAFF','Bastón ígneo','58 %','win',kw='igneo'),vs('T8_2H_AXE','Gran hacha','58 %','win',kw='hacha'),nw=True)),
'vs4':C(chip('No pelees solo','ko',kw='pelees',fs=24),chip('Detrás de tu tanque','gd',kw='detras',a='up'),chip('Que tu equipo las frene','bl',kw='equipo',a='up')),
'fin1':C(big('La más sencilla: <span class="g">MAZMORRAS</span>',kw='sencilla',c='big2'),R(item(CCOWL,'','',kw='piezas',size=80),item(CROBE,'','',kw='',size=80),item(MSH,'','',kw='',size=80)),chip('Mantienes vivo a un grupo y sacas plata','ok',kw='plata',a='up')),
'fin2':C(big2('¿Qué arma <span class="g">analizo</span> después?',kw='arma'),chip('Déjalo en los comentarios','gd',kw='comentarios',fs=22,a='up'),chip('Suscríbete','ko',kw='suscribete',fs=24)),
}
def PG(title,items,note):return {'title':title,'items':items,'note':note}
PANEL={
'pvp':PG('HEALER DE GRUPO',[[WEP,'ARMA'],['Generous Heal','Q',1],['Holy Beam','W',1],['Desperate Prayer','E',1],[HORN,'OTRA'],[RCOWL,'CABEZA'],[CROBE,'PECHO'],[MSH,'BOTAS'],[LYM,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'pve':PG('APOYO CON DAÑO',[[WEP,'ARMA'],['Smite','Q',1],['Sacred Pulse','W',1],['Desperate Prayer','E',1],[CCOWL,'CABEZA'],[CROBE,'PECHO'],[FEYSH,'BOTAS'],[LYM,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T7_POTION_REVIVE','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'esc':PG('MAZMORRAS',[[WEP,'ARMA'],['Holy Flash','Q',1],['Holy Blessing','W',1],['Desperate Prayer','E',1],[HORN,'OTRA'],[CCOWL,'CABEZA'],[CROBE,'PECHO'],[MSH,'BOTAS'],['T7_MEAL_OMELETTE','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Verdes y azules con nivel 4-5'),
'base':PG('BASTÓN SAGRADO',[[WEP,'ARMA'],['Generous Heal','Q',1],['Sacred Pulse','W',1],['Desperate Prayer','E',1]],'E cura más cuanta menos vida tenga'),
}
MINI=dict(c1='#7a6a1a',c2='#2a2406',g='rgba(255,230,90,.55)',top='3 BUILDS · HEALER · APOYO · MAZMORRAS',weapon=WEP,
 left=[('SPELL_Generous_Heal','CURA','#7dff9a'),('SPELL_Holy_Beam','MANTIENE','#ffd23f')],
 right=[('SPELL_Desperate_Prayer','SALVA','#fff27a'),('SPELL_Holy_Blessing','PROTEGE','#6fc3ff')],
 text='SALVA AL <span>CAÍDO</span>',fs=128)
PUB=dict(title='SALVA AL CAÍDO ✨ | Bastón sagrado: 3 Builds de Healer, Apoyo y Mazmorras | Albion Online',
 desc='El Bastón sagrado cura, mantiene y salva a tus aliados con la Oración desesperada. Te enseño 3 builds (healer de grupo, apoyo con daño y mazmorras), el combo, los errores más comunes y contra qué armas ganas o pierdes.',
 base='Cómo funciona el Bastón sagrado',pvp='Healer de grupo',pve='Apoyo con daño',esc='Mazmorras',
 fuentes='datos del juego (ao-bin-dumps) y albionfreemarket.com (equipo más usado y duelos en solitario); las variantes de apoyo y mazmorras son adaptaciones de guías de healer',
 tags='#AlbionOnline #Albion #BuildAlbion #BastonSagrado #Healer #GuiaAlbion')

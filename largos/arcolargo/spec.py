import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor'))
from kit import *
WEP='T8_2H_LONGBOW'
BRAND='ALBION ONLINE · ARCO LARGO'
LINES=[
("hook1","El Arco largo es el arco más versátil de Albion: dispara en cono, perfora a todos en línea, ralentiza con cada ataque y su Lluvia de flechas cubre una zona entera."),
("hook2","Te enseño tres builds, PvP en solitario, grupo pequeño y mazmorras, el combo, los errores y contra qué armas gana o pierde."),
("base1","Primero, lo básico. Es un arco de dos manos. Su Q puede ser Multidisparo, una descarga de flechas en cono, Disparo mortal, una flecha que perfora a todos los enemigos, o Flecha envenenada, daño más veneno."),
("base2","La W te da más opciones: Rayo de luz marca una zona y cae después, Disparo helado ralentiza y te empuja hacia atrás, Disparo rápido reinicia tus habilidades, y Flechas explosivas encanta tus próximas flechas."),
("base3","La E, Lluvia de flechas: canalizas y disparas ráfagas al aire que aterrizan en la zona. Es tu daño de área sostenido."),
("base4","Regla de oro: usa el Disparo helado para ganar distancia, no para pegar. Tu daño viene de los ataques básicos con Flechas penetrantes y de la Q."),
("pvp0","Variante uno: PvP en solitario. Es la build de mantener la distancia y castigar."),
("pvp1","En el arma: Q Disparo mortal, W Disparo helado, E Lluvia de flechas, y de pasiva Veneno lento, que ralentiza con cada ataque."),
("pvp2","En la cabeza, Casco de soldado, el más usado en Asia y Europa en los últimos veintiocho días. En el pecho, Túnica de clérigo."),
("pvp3","En los pies, Zapatos de acechador. Y la Capa de Contrabandista."),
("pvp4","Comida: guiso de anguila. Poción: curación mayor."),
("pvp5","El combo. Uno: Disparo mortal para pegar a distancia. Dos: ataques básicos para ralentizar con Veneno lento."),
("pvp6","Tres: Disparo helado cuando se acerque, para ganar distancia. Cuatro: Lluvia de flechas sobre su zona de huida."),
("pvp7","Dónde usarla: mundo abierto, mazmorras corruptas y zonas rojas, con equipo de nivel cuatro o cinco. Y si este consejo te ahorra una muerte, suscríbete a RediekYT: cada semana desglosamos un arma completa así."),
("pve0","Variante dos: grupo pequeño. Aquí el arco pega a distancia con área."),
("pve1","Cambias la Q a Multidisparo, para pegar a varios en cono, y la W a Flechas explosivas, que añaden daño en área a tus ataques."),
("pve2","Cabeza: Capucha de asesino. Pecho: Túnica de clérigo. Pies: Zapatos de acechador. Capa de Lymhurst."),
("pve3","Comida: guiso de ternera. Poción: gigantismo mayor."),
("pve4","La clave: Flechas explosivas antes de la pelea, Multidisparo sobre el grupo enemigo y Lluvia de flechas para el resto."),
("pve5","Dónde: pequeños grupos de PvP y capturas, con equipo de nivel cuatro o cinco en zonas amarillas y rojas."),
("esc0","Variante tres: mazmorras. Para limpiar grupos de bichos a distancia."),
("esc1","Q Multidisparo, W Rayo de luz, E Lluvia de flechas, y de pasiva Flechas penetrantes, que baja la defensa del objetivo."),
("esc2","Cabeza: Capucha de asesino. Pecho: Túnica de clérigo. Pies: Zapatos de acechador. Capa de Contrabandista."),
("esc3","Comida: tortilla de cerdo. Poción: curación mayor."),
("esc4","Cómo se juega. Rayo de luz sobre el grupo de bichos, Multidisparo para dañar en cono y Lluvia de flechas cuando se amontonen."),
("esc5","Dónde: mazmorras de solitario y grupo, con nivel cuatro o cinco en zonas verdes y azules."),
("err1","Errores comunes. Primero: pegar sin mantener la distancia. Un arco cerca es un arco muerto."),
("err2","Segundo: gastar Disparo helado sin necesidad y quedarte sin escape."),
("err3","Tercero: canalizar la Lluvia de flechas con un enemigo encima. Te cortan el canal."),
("err4","Cuarto: ir de frente contra armas de lanza o martillo. Te alcanzan antes de que dispares."),
("vs1","¿Y contra qué armas? Según los datos de duelos en solitario del último mes, a igual poder de objeto, el Arco largo sufre contra la Lanza de trinidad, con un treinta y uno por ciento, el Sonido equilibrado, la Claymore, el Martillo de la tumba, la Repetidora de desconsuelo y la Ballesta pesada."),
("vs2","Casi siempre entre treinta y uno y treinta y cuatro por ciento. Son armas que te alcanzan o te pegan más fuerte."),
("vs3","En cambio, gana al Bastón natural, hasta un sesenta y uno por ciento, al Bastón flamígero, al Bastón de luna sangrienta y al Bastón druida."),
("vs4","Contra las que te ganan, no pelees de frente: usa el Disparo helado para ganar distancia y la Lluvia de flechas para frenarlas."),
("fin1","Resumen: para empezar, la de mazmorras, porque con piezas sencillas ya limpias a distancia y sacas plata. Y si te ha servido, suscríbete a RediekYT para no perderte el siguiente."),
("fin2","¿Qué arma quieres que analice así en el próximo vídeo largo? Déjamelo en los comentarios y suscríbete a RediekYT para más builds."),
]
SECTIONS=[list(s) for s in SECTIONS]
for s in SECTIONS:
    if s[0]=='pvp': s[1]='VARIANTE 1 · <b>PvP SOLO</b>'
    if s[0]=='pve': s[1]='VARIANTE 2 · <b>GRUPO PEQUEÑO</b>';s[5]='GRUPO'
    if s[0]=='esc': s[1]='VARIANTE 3 · <b>MAZMORRAS</b>';s[5]='MAZMORRAS'
T='T8_'
SOLH=T+'HEAD_PLATE_SET1';CROBE=T+'ARMOR_CLOTH_SET2';STS=T+'SHOES_LEATHER_MORGANA';SMU=T+'CAPEITEM_SMUGGLER';LYM=T+'CAPEITEM_FW_LYMHURST';AHOOD=T+'HEAD_LEATHER_SET3'
SCENES={
'hook1':R(C(item(WEP,'Arco largo','EL MÁS VERSÁTIL',kw='largo',size=150)),C(chip('Cono y perfora','ko',kw='cono'),chip('Ralentiza cada ataque','bl',kw='ralentiza'),chip('Lluvia de flechas','gd',kw='lluvia'))),
'hook2':C(big('<span class="g">3 BUILDS</span> completas',kw='tres'),R(chip('Solo','ko',kw='solitario'),chip('Grupo pequeño','gd',kw='grupo'),chip('Mazmorras','ok',kw='mazmorras'))),
'base1':R(bigsp('Multishot','Q · MULTIDISPARO',kw='multidisparo'),C(spell('Deadly Shot','Disparo mortal: perfora','ko',kw='mortal'),spell('Poisoned Arrow','Flecha envenenada','ok',kw='envenenada'))),
'base2':R(bigsp('Ray of Light','RAYO DE LUZ',kw='rayo'),bigsp('Frost Shot','DISPARO HELADO',kw='helado'),bigsp('Speed Shot','DISPARO RÁPIDO',kw='rapido'),bigsp('Explosive Arrows','EXPLOSIVAS',kw='explosivas')),
'base3':R(bigsp('Rain of Arrows','E · LLUVIA DE FLECHAS',kw='lluvia'),C(chip('Canalizas','bl',kw='canalizas'),chip('Ráfagas al aire','ko',kw='rafagas'),chip('Daño de área sostenido','gd',kw='sostenido'))),
'base4':C(big('REGLA DE ORO',kw='regla'),chip('Disparo helado: para ganar distancia','ok',kw='helado',fs=20),chip('El daño viene de básicos y Q','gd',kw='dano',fs=20)),
'pvp0':C(big('VARIANTE 1',kw='variante'),chip('PvP en solitario','ko',kw='pvp',fs=22),big2('Distancia y <span class="r">castigo</span>',kw='castigar',a='up')),
'pvp1':R(bigsp('Deadly Shot','Q',kw='q'),bigsp('Frost Shot','W',kw='w'),bigsp('Rain of Arrows','E',kw='e'),bigsp('Slow Poison','PASIVA · VENENO LENTO',kw='veneno')),
'pvp2':R(item(SOLH,'Casco de soldado','CABEZA',kw='casco',size=100),item(CROBE,'Túnica de clérigo','PECHO',kw='tunica',size=100),C(chip('Lo más usado en 28 días','gd',kw='usado'))),
'pvp3':R(item(STS,'Zapatos de acechador','BOTAS',kw='zapatos',size=95),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=95)),
'pvp4':R(item('T8_MEAL_STEW_FISH','Guiso de anguila','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'pvp5':C(big2('EL COMBO',kw='combo'),keys([('1','Deadly Shot','PEGA','mortal'),('2','Slow Poison','RALENTIZA','basicos')],kw='')),
'pvp6':C(big2('EL COMBO',kw='tres'),keys([('3','Frost Shot','DISTANCIA','helado'),('4','Rain of Arrows','LLUVIA','lluvia')],kw='')),
'pvp7':C(R(zone('amarilla',OK,'Nivel 4-5',kw='cuatro'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('SUSCRÍBETE a RediekYT','ko',kw='suscribete',fs=26),chip('Cada semana, un arma completa','gd',kw='semana',a='up')),
'pve0':C(big('VARIANTE 2',kw='variante'),chip('Grupo pequeño','gd',kw='grupo',fs=22),big2('Pega a distancia <span class="g">con área</span>',kw='area',a='up')),
'pve1':R(bigsp('Multishot','Q · MULTIDISPARO',kw='multidisparo'),bigsp('Explosive Arrows','W · EXPLOSIVAS',kw='explosivas'),C(chip('Cono sobre varios','ko',kw='cono'),chip('Daño en área','bl',kw='area'))),
'pve2':R(item(AHOOD,'Capucha de asesino','CABEZA',kw='capucha',size=90),item(CROBE,'Túnica de clérigo','PECHO',kw='tunica',size=90),item(STS,'Zapatos de acechador','BOTAS',kw='zapatos',size=90),item(LYM,'Capa de Lymhurst','CAPA',kw='capa',size=90)),
'pve3':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T7_POTION_REVIVE','Poción de gigantismo mayor','POCIÓN',kw='pocion')),
'pve4':C(big2('LA CLAVE',kw='clave'),keys([('1','Explosive Arrows','ANTES','explosivas'),('2','Multishot','AL GRUPO','multidisparo'),('3','Rain of Arrows','EL RESTO','lluvia')],kw='')),
'pve5':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('Pequeños grupos y capturas','gd',kw='pequenos',a='up')),
'esc0':C(big('VARIANTE 3',kw='variante'),chip('Mazmorras','ok',kw='mazmorras',fs=22),big2('Limpia a <span class="g">distancia</span>',kw='limpiar',a='up')),
'esc1':R(bigsp('Multishot','Q',kw='q'),bigsp('Ray of Light','W · RAYO DE LUZ',kw='rayo'),bigsp('Rain of Arrows','E',kw='e'),bigsp('Piercing Arrows','PASIVA · PENETRANTES',kw='penetrantes')),
'esc2':R(item(AHOOD,'Capucha de asesino','CABEZA',kw='cabeza',size=90),item(CROBE,'Túnica de clérigo','PECHO',kw='pecho',size=90),item(STS,'Zapatos de acechador','BOTAS',kw='pies',size=90),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=90)),
'esc3':R(item('T7_MEAL_OMELETTE','Tortilla de cerdo','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'esc4':C(big2('CÓMO SE JUEGA',kw='juega'),keys([('1','Ray of Light','SOBRE EL GRUPO','rayo'),('2','Multishot','CONO','multidisparo'),('3','Rain of Arrows','AMONTONADOS','lluvia')],kw='')),
'esc5':C(R(zone('verde',OK,'Nivel 4-5',kw='verdes'),zone('azul',OK,'Nivel 4-5',kw='azules')),chip('Mazmorras solo y en grupo','ok',kw='mazmorras',a='up')),
'err1':C(big('ERRORES <span class="r">COMUNES</span>',kw='errores'),chip('1 · Pegar sin distancia','ko',kw='primero',a='up'),chip('Un arco cerca es un arco muerto','gd',kw='muerto',a='up')),
'err2':C(chip('2 · Gastar el Disparo helado','ko',kw='segundo',fs=22),chip('Te quedas sin escape','gd',kw='escape',a='up')),
'err3':C(chip('3 · Lluvia con enemigo encima','ko',kw='tercero',fs=22),chip('Te cortan el canal','gd',kw='corta',a='up')),
'err4':C(chip('4 · De frente contra lanza o martillo','ko',kw='cuarto',fs=22),chip('Te alcanzan antes de disparar','gd',kw='alcanzan',a='up')),
'vs1':C(big2('¿Contra qué armas <span class="r">sufre</span>?',kw='armas'),chip('Duelos en solitario · último mes · igual poder de objeto · albionfreemarket.com','bl',kw='segun',fs=12,a='up'),R(vs('T8_2H_TRIDENT_UNDEAD','Lanza de trinidad','31 %','lose',kw='trinidad'),vs('T8_2H_ARCANE_RINGPAIR_AVALON','Sonido equilibrado','33 %','lose',kw='sonido'),vs('T8_2H_CLAYMORE','Claymore','34 %','lose',kw='claymore'),vs('T8_2H_HAMMER_UNDEAD','Martillo de la tumba','34 %','lose',kw='martillo'),vs('T8_2H_REPEATINGCROSSBOW_UNDEAD','Repetidora de desconsuelo','32 %','lose',kw='repetidora'),vs('T8_2H_CROSSBOWLARGE','Ballesta pesada','33 %','lose',kw='ballesta'),nw=True)),
'vs2':C(R(chip('Te alcanzan','ko',kw='alcanzan'),chip('Pegan más fuerte','ko',kw='pegan'),chip('31 - 34 % de victorias','gd',kw='casi'))),
'vs3':C(big2('Le <span class="v">gana</span> a...',kw='cambio'),R(vs('T8_MAIN_NATURESTAFF','Bastón natural','61 %','win',kw='natural'),vs('T8_2H_INFERNOSTAFF_MORGANA','Bastón flamígero','60 %','win',kw='flamigero'),vs('T8_2H_SHAPESHIFTER_MORGANA','Luna sangrienta','59 %','win',kw='luna'),vs('T8_MAIN_NATURESTAFF_KEEPER','Bastón druida','56 %','win',kw='druida'),nw=True)),
'vs4':C(chip('No pelees de frente','ko',kw='pelees',fs=24),chip('Disparo helado: distancia','bl',kw='helado',a='up'),chip('Lluvia: frénalas','ok',kw='lluvia',a='up')),
'fin1':C(big('La más sencilla: <span class="g">MAZMORRAS</span>',kw='sencilla',c='big2'),R(item(AHOOD,'','',kw='piezas',size=80),item(CROBE,'','',kw='',size=80),item(STS,'','',kw='',size=80)),chip('Suscríbete a RediekYT','ko',kw='suscribete',a='up')),
'fin2':C(big2('¿Qué arma <span class="g">analizo</span> después?',kw='arma'),chip('Déjalo en los comentarios','gd',kw='comentarios',fs=22,a='up'),chip('SUSCRÍBETE a RediekYT','ko',kw='suscribete',fs=26)),
}
def PG(title,items,note):return {'title':title,'items':items,'note':note}
PANEL={
'pvp':PG('PvP EN SOLITARIO',[[WEP,'ARMA'],['Deadly Shot','Q',1],['Frost Shot','W',1],['Rain of Arrows','E',1],[SOLH,'CABEZA'],[CROBE,'PECHO'],[STS,'BOTAS'],[SMU,'CAPA'],['T8_MEAL_STEW_FISH','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'pve':PG('GRUPO PEQUEÑO',[[WEP,'ARMA'],['Multishot','Q',1],['Explosive Arrows','W',1],['Rain of Arrows','E',1],[AHOOD,'CABEZA'],[CROBE,'PECHO'],[STS,'BOTAS'],[LYM,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T7_POTION_REVIVE','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'esc':PG('MAZMORRAS',[[WEP,'ARMA'],['Multishot','Q',1],['Ray of Light','W',1],['Rain of Arrows','E',1],[AHOOD,'CABEZA'],[CROBE,'PECHO'],[STS,'BOTAS'],[SMU,'CAPA'],['T7_MEAL_OMELETTE','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Verdes y azules con nivel 4-5'),
'base':PG('ARCO LARGO',[[WEP,'ARMA'],['Multishot','Q',1],['Frost Shot','W',1],['Rain of Arrows','E',1]],'E: Lluvia de flechas'),
}
MINI=dict(c1='#1d5a2a',c2='#082a12',g='rgba(90,255,130,.5)',top='3 BUILDS · SOLO · GRUPO · MAZMORRAS',weapon=WEP,
 left=[('SPELL_Deadly_Shot','PERFORA','#ff6b6b'),('SPELL_Frost_Shot','DISTANCIA','#6fc3ff')],
 right=[('SPELL_Rain_of_Arrows','LLUVIA','#7dff9a'),('SPELL_Multishot','CONO','#ffd23f')],
 text='LLUVIA DE <span>FLECHAS</span>',fs=124)
PUB=dict(title='LLUVIA DE FLECHAS 🏹 | Arco largo: 3 Builds PvP, Grupo y Mazmorras | Albion Online',
 desc='El Arco largo dispara en cono, perfora en línea y cubre zonas con la Lluvia de flechas. Te enseño 3 builds (PvP en solitario, grupo pequeño y mazmorras), el combo, los errores más comunes y contra qué armas ganas o pierdes.',
 base='Cómo funciona el Arco largo',pvp='PvP en solitario',pve='PvP en grupo pequeño',esc='Mazmorras',
 fuentes='datos del juego (ao-bin-dumps) y albionfreemarket.com (equipo más usado y duelos en solitario); las variantes de grupo y mazmorras son adaptaciones',
 tags='#AlbionOnline #Albion #BuildAlbion #ArcoLargo #AlbionPvP #GuiaAlbion')

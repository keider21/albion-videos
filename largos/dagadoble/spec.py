import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor'))
from kit import *
WEP='T8_2H_DAGGERPAIR'
BRAND='ALBION ONLINE · DAGA DOBLE'
LINES=[
("hook1","La Daga doble es el arma de los que buscan el one shot: acumulas cargas de Espíritu asesino o de Rompearmaduras, y Rebanacuellos las convierte en un golpe devastador. Es la que más daño pega de un solo golpe."),
("hook2","Te enseño tres builds, PvP en solitario, grupo pequeño y nieblas, el combo, los errores y contra qué armas gana o pierde."),
("base1","Primero, lo básico. Son dos dagas de dos manos. Su Q puede ser Golpe de muerte, un salto con daño en área, Rompearmaduras, que baja la resistencia del enemigo con cada carga, o Espíritu asesino, que te da cargas de daño."),
("base2","La W te da muchas opciones: Carrera para moverte y subir tu daño, Cuchillas arrojadizas en cono, Corte prohibido que interrumpe y anula su curación, Borde de sombra que aturde y te lleva detrás, y Corte de cadena para saltar entre enemigos."),
("base3","Y la E, Rebanacuellos: un golpe devastador cuyo daño depende de las cargas que tengas, ya sean de Espíritu asesino o de Rompearmaduras. Es el corazón del one shot."),
("base4","Regla de oro: no lances Rebanacuellos sin cargas. Prepara el golpe con Rompearmaduras, o con Espíritu asesino, y solo entonces remata."),
("pvp0","Variante uno: PvP en solitario. Es la build del one shot."),
("pvp1","En el arma: Q Rompearmaduras, W Borde de sombra, E Rebanacuellos, y de pasiva Cortes profundos."),
("pvp2","En la cabeza, Hábito de diablo, el más usado con la Daga doble en los últimos veintiocho días. En el pecho, Chaqueta de asesino."),
("pvp3","En los pies, Zapatos de vándalo. Y la Capa de Morgana."),
("pvp4","Comida: guiso de anguila. Poción: curación mayor."),
("pvp5","El combo. Uno: Borde de sombra para aturdirlo y colocarte a su espalda. Dos: Rompearmaduras varias veces para bajarle la resistencia."),
("pvp6","Tres: Rebanacuellos con las cargas puestas, para el golpe devastador. Y si no muere, Carrera para escapar o rematar."),
("pvp7","Dónde usarla: mundo abierto, mazmorras corruptas y zonas rojas, con equipo de nivel cuatro o cinco. Y si este consejo te ahorra una muerte, suscríbete a RediekYT: cada semana desglosamos un arma completa así."),
("pve0","Variante dos: grupo pequeño. Aquí la Daga doble elimina al objetivo que tu equipo marca."),
("pve1","Cambias la Q a Espíritu asesino, que te da cargas con el tiempo, y la W a Cuchillas arrojadizas, que atraviesan a todos en cono."),
("pve2","Cabeza: Capucha de acechador. Pecho: Chaqueta de asesino. Pies: Zapatos de vándalo. Capa de Thetford."),
("pve3","Comida: guiso de ternera. Poción: gigantismo mayor."),
("pve4","La clave: activa Espíritu asesino antes de la pelea, deja que se carguen, y entra con Rebanacuellos sobre el objetivo marcado."),
("pve5","Dónde: pequeños grupos de PvP y capturas, con equipo de nivel cuatro o cinco en zonas amarillas y rojas."),
("esc0","Variante tres: nieblas. Para emboscar en solitario y salir."),
("esc1","Q Golpe de muerte, W Carrera, E Rebanacuellos, y de pasiva Drenar sangre: cada golpe te roba vida."),
("esc2","Cabeza: Capucha de acechador. Pecho: Chaqueta de asesino. Pies: Zapatos de vándalo. Capa de Morgana."),
("esc3","Comida: cerdo asado. Poción: curación mayor."),
("esc4","Cómo emboscar: entra con Golpe de muerte, Carrera para seguirle, y remata con Rebanacuellos. Si se complica, Carrera te saca de la pelea."),
("esc5","Dónde: nieblas en solitario y zona negra, con nivel seis o más para pelear. Con nivel cuatro, solo para emboscar."),
("err1","Errores comunes. Primero: lanzar Rebanacuellos sin cargas. Pega mucho menos."),
("err2","Segundo: perseguir a un enemigo que te ve. El one shot funciona cuando te sorprende."),
("err3","Tercero: gastar todas las habilidades antes de Rebanacuellos y quedarte sin escape."),
("err4","Cuarto: olvidar que Corte prohibido interrumpe. Úsalo contra healers y magos."),
("vs1","¿Y contra qué armas? Según los datos de duelos en solitario del último mes, a igual poder de objeto, la Daga doble sufre contra el Martillo de la tumba, la Lanza de trinidad, la Pica, el Arco de guerra, la Lanza de garza y el Grito gélido."),
("vs2","Casi siempre entre veintiocho y treinta y cinco por ciento de victorias. Son armas de lanza o de control que te frenan antes del one shot."),
("vs3","En cambio, gana al Bastón sagrado, hasta un sesenta y uno por ciento, al Perforador de niebla, al Crea-reyes, al Bastón natural, al Bastón de maldición y a la Daga."),
("vs4","Contra las que te ganan, no entres de frente: espera a que gasten su control y aparece con el Borde de sombra."),
("fin1","Resumen: para empezar, la de solitario, porque con piezas sencillas ya consigues el one shot. Y si te ha servido, suscríbete a RediekYT para no perderte el siguiente."),
("fin2","¿Qué arma quieres que analice así en el próximo vídeo largo? Déjamelo en los comentarios y suscríbete a RediekYT para más builds."),
]
SECTIONS=[list(s) for s in SECTIONS]
for s in SECTIONS:
    if s[0]=='pvp': s[1]='VARIANTE 1 · <b>PvP SOLO</b>'
    if s[0]=='pve': s[1]='VARIANTE 2 · <b>GRUPO PEQUEÑO</b>';s[5]='GRUPO'
    if s[0]=='esc': s[1]='VARIANTE 3 · <b>NIEBLAS</b>';s[5]='NIEBLAS'
T='T8_'
FIEND=T+'HEAD_CLOTH_HELL';AJ=T+'ARMOR_LEATHER_SET3';HSH=T+'SHOES_LEATHER_HELL';MORG=T+'CAPEITEM_MORGANA';THE=T+'CAPEITEM_FW_THETFORD';STH=T+'HEAD_LEATHER_MORGANA'
SCENES={
'hook1':R(C(item(WEP,'Daga doble','ONE SHOT',kw='doble',size=150)),C(chip('Cargas: Espíritu o Rompearmaduras','ko',kw='cargas'),chip('Rebanacuellos: golpe devastador','gd',kw='rebanacuellos'),chip('El mayor daño de un golpe','bl',kw='mayor'))),
'hook2':C(big('<span class="g">3 BUILDS</span> completas',kw='tres'),R(chip('Solo','ko',kw='solitario'),chip('Grupo pequeño','gd',kw='grupo'),chip('Nieblas','bl',kw='nieblas'))),
'base1':R(bigsp('Deadly Swipe','Q · GOLPE DE MUERTE',kw='golpe'),C(chip('Salto con daño en área','ko',kw='salto'),spell('Sunder Armor','Rompearmaduras: baja resistencia','gd',kw='rompearmaduras'),spell('Assassin Spirit','Espíritu asesino: cargas','ok',kw='espiritu'))),
'base2':R(bigsp('Dash','CARRERA',kw='carrera'),bigsp('Throwing Blades','CUCHILLAS',kw='cuchillas'),bigsp('Forbidden Stab','CORTE PROHIBIDO',kw='prohibido'),bigsp('Shadow Edge','BORDE DE SOMBRA',kw='borde'),bigsp('Chain Slash','CORTE DE CADENA',kw='cadena')),
'base3':R(bigsp('Slit Throat','E · REBANACUELLOS',kw='rebanacuellos'),C(chip('Golpe devastador','ko',kw='devastador'),chip('Más cargas, más daño','gd',kw='cargas'),chip('El corazón del one shot','ok',kw='corazon'))),
'base4':C(big('REGLA DE ORO',kw='regla'),chip('Sin cargas, no hay Rebanacuellos','ko',kw='lances',fs=22),chip('Prepara y luego remata','gd',kw='prepara',fs=20)),
'pvp0':C(big('VARIANTE 1',kw='variante'),chip('PvP en solitario','ko',kw='pvp',fs=22),big2('La build del <span class="r">one shot</span>',kw='shot',a='up')),
'pvp1':R(bigsp('Sunder Armor','Q',kw='q'),bigsp('Shadow Edge','W',kw='w'),bigsp('Slit Throat','E',kw='e'),bigsp('Deep Cuts','PASIVA',kw='pasiva')),
'pvp2':R(item(FIEND,'Hábito de diablo','CABEZA',kw='habito',size=100),item(AJ,'Chaqueta de asesino','PECHO',kw='chaqueta',size=100),C(chip('El más usado en 28 días','gd',kw='usado'))),
'pvp3':R(item(HSH,'Zapatos de vándalo','BOTAS',kw='zapatos',size=95),item(MORG,'Capa de Morgana','CAPA',kw='capa',size=95)),
'pvp4':R(item('T8_MEAL_STEW_FISH','Guiso de anguila','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'pvp5':C(big2('EL COMBO',kw='combo'),keys([('1','Shadow Edge','ATURDE','borde'),('2','Sunder Armor','BAJA DEFENSA','rompearmaduras')],kw='')),
'pvp6':C(big2('EL COMBO',kw='tres'),keys([('3','Slit Throat','GOLPE DEVASTADOR','rebanacuellos'),('4','Dash','ESCAPA O REMATA','carrera')],kw='')),
'pvp7':C(R(zone('amarilla',OK,'Nivel 4-5',kw='cuatro'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('SUSCRÍBETE a RediekYT','ko',kw='suscribete',fs=26),chip('Cada semana, un arma completa','gd',kw='semana',a='up')),
'pve0':C(big('VARIANTE 2',kw='variante'),chip('Grupo pequeño','gd',kw='grupo',fs=22),big2('Elimina al <span class="g">marcado</span>',kw='elimina',a='up')),
'pve1':R(bigsp('Assassin Spirit','Q · ESPÍRITU ASESINO',kw='espiritu'),bigsp('Throwing Blades','W · CUCHILLAS',kw='cuchillas'),C(chip('Cargas con el tiempo','ok',kw='cargas'),chip('Atraviesan en cono','bl',kw='atraviesan'))),
'pve2':R(item(STH,'Capucha de acechador','CABEZA',kw='capucha',size=90),item(AJ,'Chaqueta de asesino','PECHO',kw='chaqueta',size=90),item(HSH,'Zapatos de vándalo','BOTAS',kw='zapatos',size=90),item(THE,'Capa de Thetford','CAPA',kw='capa',size=90)),
'pve3':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T7_POTION_REVIVE','Poción de gigantismo mayor','POCIÓN',kw='pocion')),
'pve4':C(big2('LA CLAVE',kw='clave'),keys([('1','Assassin Spirit','ANTES','activa'),('2','Slit Throat','AL MARCADO','rebanacuellos')],kw=''),chip('Deja que se carguen','gd',kw='carguen',a='up')),
'pve5':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('Pequeños grupos y capturas','gd',kw='pequenos',a='up')),
'esc0':C(big('VARIANTE 3',kw='variante'),chip('Nieblas','bl',kw='nieblas',fs=22),big2('Emboscar y <span class="b">salir</span>',kw='emboscar',a='up')),
'esc1':R(bigsp('Deadly Swipe','Q',kw='q'),bigsp('Dash','W',kw='w'),bigsp('Slit Throat','E',kw='e'),bigsp('Life Leech','PASIVA · DRENAR',kw='drenar')),
'esc2':R(item(STH,'Capucha de acechador','CABEZA',kw='cabeza',size=90),item(AJ,'Chaqueta de asesino','PECHO',kw='pecho',size=90),item(HSH,'Zapatos de vándalo','BOTAS',kw='pies',size=90),item(MORG,'Capa de Morgana','CAPA',kw='capa',size=90)),
'esc3':R(item('T7_MEAL_ROAST','Cerdo asado','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'esc4':C(big2('EMBOSCAR',kw='emboscar'),keys([('1','Deadly Swipe','ENTRA','entra'),('2','Dash','SIGUE','carrera'),('3','Slit Throat','REMATA','rebanacuellos')],kw=''),chip('Si se complica, Carrera te saca','bl',kw='saca',a='up')),
'esc5':R(zone('negra','6+','Para pelear',kw='seis'),zone('negra','4','Solo emboscar',kw='cuatro')),
'err1':C(big('ERRORES <span class="r">COMUNES</span>',kw='errores'),chip('1 · Rebanacuellos sin cargas','ko',kw='primero',a='up'),chip('Pega mucho menos','gd',kw='menos',a='up')),
'err2':C(chip('2 · Perseguir a quien te ve','ko',kw='segundo',fs=22),chip('El one shot es sorpresa','ok',kw='sorprende',a='up')),
'err3':C(chip('3 · Gastar todo antes de rematar','ko',kw='tercero',fs=22),chip('Guarda un escape','ok',kw='escape',a='up')),
'err4':C(chip('4 · Olvidar Corte prohibido','ko',kw='cuarto',fs=22),spell('Forbidden Stab','Interrumpe: úsalo contra healers','ok',kw='healers')),
'vs1':C(big2('¿Contra qué armas <span class="r">sufre</span>?',kw='armas'),chip('Duelos en solitario · último mes · igual poder de objeto · albionfreemarket.com','bl',kw='segun',fs=12,a='up'),R(vs('T8_2H_HAMMER_UNDEAD','Martillo de la tumba','32 %','lose',kw='martillo'),vs('T8_2H_TRIDENT_UNDEAD','Lanza de trinidad','28 %','lose',kw='trinidad'),vs('T8_2H_SPEAR','Pica','34 %','lose',kw='pica'),vs('T8_2H_WARBOW','Arco de guerra','34 %','lose',kw='arco'),vs('T8_MAIN_SPEAR_KEEPER','Lanza de garza','28 %','lose',kw='garza'),vs('T8_MAIN_FROSTSTAFF_AVALON','Grito gélido','28 %','lose',kw='gelido'),nw=True)),
'vs2':C(R(chip('Armas de lanza o control','ko',kw='lanza'),chip('Te frenan antes del one shot','ko',kw='frenan'),chip('28 - 35 % de victorias','gd',kw='casi'))),
'vs3':C(big2('Le <span class="v">gana</span> a...',kw='cambio'),R(vs('T8_MAIN_HOLYSTAFF','Bastón sagrado','61 %','win',kw='sagrado'),vs('T8_2H_BOW_AVALON','Perforador de niebla','60 %','win',kw='perforador'),vs('T8_2H_CLAYMORE_AVALON','Crea-reyes','59 %','win',kw='crea'),vs('T8_2H_NATURESTAFF','Bastón natural','59 %','win',kw='natural'),vs('T8_MAIN_CURSEDSTAFF','Maldición','58 %','win',kw='maldicion'),vs('T8_MAIN_DAGGER','Daga','56 %','win',kw='daga'),nw=True)),
'vs4':C(chip('No entres de frente','ko',kw='entres',fs=24),chip('Espera a que gasten su control','gd',kw='espera',a='up'),bigsp('Shadow Edge','APARECE CON EL BORDE',kw='aparece')),
'fin1':C(big('La más sencilla: <span class="g">SOLITARIO</span>',kw='sencilla',c='big2'),R(item(FIEND,'','',kw='piezas',size=80),item(AJ,'','',kw='',size=80),item(HSH,'','',kw='',size=80)),chip('Suscríbete a RediekYT','ko',kw='suscribete',a='up')),
'fin2':C(big2('¿Qué arma <span class="g">analizo</span> después?',kw='arma'),chip('Déjalo en los comentarios','gd',kw='comentarios',fs=22,a='up'),chip('SUSCRÍBETE a RediekYT','ko',kw='suscribete',fs=26)),
}
def PG(title,items,note):return {'title':title,'items':items,'note':note}
PANEL={
'pvp':PG('PvP EN SOLITARIO',[[WEP,'ARMA'],['Sunder Armor','Q',1],['Shadow Edge','W',1],['Slit Throat','E',1],[FIEND,'CABEZA'],[AJ,'PECHO'],[HSH,'BOTAS'],[MORG,'CAPA'],['T8_MEAL_STEW_FISH','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'pve':PG('GRUPO PEQUEÑO',[[WEP,'ARMA'],['Assassin Spirit','Q',1],['Throwing Blades','W',1],['Slit Throat','E',1],[STH,'CABEZA'],[AJ,'PECHO'],[HSH,'BOTAS'],[THE,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T7_POTION_REVIVE','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'esc':PG('NIEBLAS · EMBOSCADA',[[WEP,'ARMA'],['Deadly Swipe','Q',1],['Dash','W',1],['Life Leech','PASIVA',1],[STH,'CABEZA'],[AJ,'PECHO'],[HSH,'BOTAS'],[MORG,'CAPA'],['T7_MEAL_ROAST','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Nieblas y negra: 6+ para pelear<br>Nivel 4: solo emboscar'),
'base':PG('DAGA DOBLE',[[WEP,'ARMA'],['Sunder Armor','Q',1],['Shadow Edge','W',1],['Slit Throat','E',1]],'E: Rebanacuellos<br>Más cargas, más daño'),
}
MINI=dict(c1='#5a1a6a',c2='#1c0626',g='rgba(220,90,255,.5)',top='3 BUILDS · SOLO · GRUPO · NIEBLAS',weapon=WEP,
 left=[('SPELL_Shadow_Edge','ATURDE','#6fc3ff'),('SPELL_Sunder_Armor','ROMPE','#ffd23f')],
 right=[('SPELL_Slit_Throat','ONE SHOT','#ff4f6e'),('SPELL_Dash','ESCAPA','#7dff9a')],
 text='ONE SHOT <span>GARANTIZADO</span>',fs=104)
PUB=dict(title='ONE SHOT 💀 | Daga doble: 3 Builds PvP, Grupo y Nieblas | Albion Online',
 desc='La Daga doble acumula cargas y las convierte en un golpe devastador con Rebanacuellos. Te enseño 3 builds (PvP en solitario, grupo pequeño y nieblas), el combo, los errores más comunes y contra qué armas ganas o pierdes.',
 base='Cómo funciona la Daga doble',pvp='PvP en solitario',pve='PvP en grupo pequeño',esc='Nieblas y emboscada',
 fuentes='datos del juego (ao-bin-dumps) y albionfreemarket.com (equipo más usado y duelos en solitario); las variantes de grupo y nieblas son adaptaciones',
 tags='#AlbionOnline #Albion #BuildAlbion #DagaDoble #AlbionPvP #GuiaAlbion')

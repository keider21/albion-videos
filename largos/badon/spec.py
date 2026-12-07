import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor'))
from kit import *
WEP='T8_2H_BOW_KEEPER'
BRAND='ALBION ONLINE · ARCO DE BADON'
LINES=[
("hook1","El Arco de Badon te deja kitear, ralentizar y rematar con una tormenta que explota sobre el enemigo. Es el arco para ganar solo en las nieblas y las mazmorras corruptas."),
("hook2","Te enseño tres builds para solo en nieblas, para PvP en grupo y para PvE, el combo, los errores y contra qué armas gana o pierde."),
("base1","Primero, lo básico. Es un arco de dos manos, a distancia, y todo se trata de mantener la distancia mientras acumulas daño."),
("base2","La Q puede ser Flecha envenenada, que envenena al enemigo, o Disparo mortal, que atraviesa a todos y baja sus resistencias."),
("base3","La W puede ser Disparo helado, que ralentiza, Rayo de luz, que inmoviliza en el suelo, o Flechas explosivas, que dan daño en área en tus auto ataques."),
("base4","Y la E, Tormenta furiosa: una flecha de tormenta que explota al golpear y hace daño en área. Ojo: no inmoviliza por sí sola."),
("base5","Y como pasiva, Flechas penetrantes: cada auto ataque baja la defensa del enemigo. O Enérgico, para recuperar energía."),
("base6","Regla de oro: la Tormenta furiosa solo se forma al impactar a un enemigo. No la lances al suelo vacío."),
("pvp0","Variante uno: solo en nieblas y mazmorras corruptas. Esta es la build de kitear."),
("pvp1","En el arma: Q Flecha envenenada, W Disparo helado, E Tormenta furiosa, y de pasiva, Flechas penetrantes."),
("pvp2","En la cabeza, Hábito de pureza con Rayo avaloniano, un rayo largo, y Agresión de pasiva."),
("pvp3","En el pecho, Chaqueta de asesino con Emboscada, que te hace invisible un momento, y Mente equilibrada."),
("pvp4","En los pies, Botas de soldado con Sprint rejuvenecedor y Dureza. Y la capa de muerto viviente, que te vuelve invisible si tu vida baja mucho."),
("pvp5","Comida: tortilla de cerdo. Poción: curación mayor."),
("pvp6","El combo. Uno: Flecha envenenada a la máxima distancia. Dos: auto ataques mientras se acerca."),
("pvp7","Tres: Disparo helado cuando se comprometa a moverse. Cuatro: Tormenta furiosa sobre el enemigo ralentizado. Cinco: Rayo avaloniano."),
("pvp8","Rodea la tormenta sin entrar en ella, y usa la Emboscada para recolocarte o recuperar habilidades."),
("pvp9","Dónde usarla: nieblas en solitario, mazmorras corruptas, mundo abierto y profundidades, con equipo de nivel cuatro o cinco en zonas amarillas y rojas."),
("pve0","Variante dos: PvP en grupo. Aquí no hay una build universal: te adaptas a tu sanador y a tu frente."),
("pve1","Cambias la Q a Disparo mortal, para bajar resistencias, y la W a Rayo de luz o Flechas explosivas. La E sigue siendo Tormenta furiosa."),
("pve2","Cabeza: Hábito de pureza. Pecho: Túnica de clérigo, para defensa. Pies: Sandalias de pureza, para reposicionarte."),
("pve3","Capa de Caerleon, para repetir la Q, o la de Thetford para más daño. Poción: resistencia o gigantismo mayor, contra ráfagas."),
("pve4","El plan: espera a que tu frente junte o ralentice al enemigo, pon el Disparo mortal, coloca el Rayo de luz en su camino y dispara la Tormenta sobre el grupo inmovilizado."),
("pve5","Ataca siempre desde detrás de tu frente y recolócate antes de que contraataquen."),
("esc0","Variante tres: PvE en grupo y mazmorras. Mismo arco, para limpiar mobs."),
("esc1","Q Disparo mortal, que baja las resistencias de los monstruos. W Flechas explosivas, daño en área con tus auto ataques."),
("esc2","E Tormenta furiosa, que daña a grupos e interrumpe lanzamientos. Y la pasiva Enérgico, para repetir habilidades."),
("esc3","Para el equipo, una build de mazmorra de la comunidad: Capucha de asesino, Chaqueta real con Estandarte real, Zapatos de mercenario y Capa demoníaca."),
("esc4","Comida: tortilla de cerdo, que reduce los tiempos de espera. Poción: curación mayor."),
("esc5","Dónde: mazmorras de grupo, farmeo en mundo abierto y grupos fijos. Es menos eficaz contra enemigos que no paran de moverse y contra jefes que necesitan daño sostenido a un objetivo."),
("err1","Errores comunes. Primero: disparar la Tormenta furiosa al suelo vacío. Solo se forma si golpea a un enemigo."),
("err2","Segundo: esperar que inmovilice. La Tormenta no inmoviliza ni aturde, usa el Rayo de luz o el Disparo helado."),
("err3","Tercero: gastar el Disparo helado demasiado pronto, y quedarte dentro de la tormenta."),
("err4","Cuarto: usar la Emboscada solo para hacer daño, y olvidarte de la energía en peleas largas."),
("vs1","¿Y contra qué armas? Según los datos de duelos en solitario del último mes, a igual poder de objeto, el Arco de Badon sufre contra la Lanza de trinidad, la Claymore, la Ballesta pesada, el Portador del alba, el Bastón de merodeador y el Grito gélido."),
("vs2","Casi siempre entre veintinueve y treinta y seis por ciento de victorias. Son armas que te alcanzan o te frenan antes de que puedas kitear."),
("vs3","En cambio, gana a menudo al Romperreinos, la Falce de cristal, el Bastón flamígero, el Perforador de niebla, el Bastón natural y la Espada ancha, entre un cincuenta y ocho y un sesenta y ocho por ciento."),
("vs4","Contra las que te ganan, rompe la línea de visión y no dejes que te lleguen: ralentízalas con el Disparo helado."),
("fin1","Resumen: si vas a empezar, la más barata es la de solo en nieblas, porque con piezas sencillas ya haces plata para pagar las otras dos."),
("fin2","¿Qué arma quieres que analice así en el próximo vídeo largo? Déjamelo en los comentarios y suscríbete."),
]
SECTIONS=[list(s) for s in SECTIONS]
for s in SECTIONS:
    if s[0]=='pvp': s[1]='VARIANTE 1 · <b>SOLO · NIEBLAS</b>';s[5]='NIEBLAS'
    if s[0]=='pve': s[1]='VARIANTE 2 · <b>PvP EN GRUPO</b>';s[5]='GRUPO'
    if s[0]=='esc': s[1]='VARIANTE 3 · <b>PvE</b>';s[5]='PvE'
T='T8_'
COWL=T+'HEAD_CLOTH_AVALON';ASJ=T+'ARMOR_LEATHER_SET3';SOLD=T+'SHOES_PLATE_SET1';UND=T+'CAPEITEM_UNDEAD';CLER=T+'ARMOR_CLOTH_SET2';PUR=T+'SHOES_CLOTH_AVALON';CAER=T+'CAPEITEM_FW_CAERLEON';THET=T+'CAPEITEM_FW_THETFORD'
AHOOD=T+'HEAD_LEATHER_SET3';RJ=T+'ARMOR_LEATHER_ROYAL';MSH=T+'SHOES_LEATHER_SET1';DEM=T+'CAPEITEM_DEMON';OMEL='T7_MEAL_OMELETTE'
SCENES={
'hook1':R(C(item(WEP,'Arco de Badon','KITEAR',kw='arco',size=150)),C(chip('Kitea','bl',kw='kitear'),chip('Ralentiza','gd',kw='ralentizar'),chip('Tormenta que explota','ko',kw='tormenta'))),
'hook2':C(big('<span class="g">3 BUILDS</span> completas',kw='tres'),R(chip('Solo nieblas','bl',kw='solo'),chip('PvP en grupo','gd',kw='grupo'),chip('PvE','ok',kw='pve'))),
'base1':R(item(WEP,'Arco de Badon','ARCO 2 MANOS',kw='arco',size=120),chip('Mantén la distancia','bl',kw='distancia')),
'base2':R(bigsp('Poisoned Arrow','Q · FLECHA ENVENENADA',kw='flecha'),bigsp('Deadly Shot','Q · DISPARO MORTAL',kw='disparo')),
'base3':R(bigsp('Frost Shot','W · DISPARO HELADO',kw='helado'),bigsp('Ray of Light','RAYO DE LUZ',kw='rayo'),bigsp('Explosive Arrows','FLECHAS EXPLOSIVAS',kw='flechas')),
'base4':R(bigsp('Raging Storm','E · TORMENTA FURIOSA',kw='tormenta'),C(chip('Explota al golpear','ko',kw='explota'),chip('Daño en área','gd',kw='area'),chip('No inmoviliza','bl',kw='inmoviliza'))),
'base5':R(bigsp('Piercing Arrows','FLECHAS PENETRANTES',kw='flechas'),bigsp('Energetic','ENÉRGICO',kw='energico')),
'base6':C(big('REGLA DE ORO',kw='regla'),chip('La E solo se forma al impactar','ok',kw='tormenta',fs=22),chip('No al suelo vacío','ko',kw='suelo',fs=20)),
'pvp0':C(big('VARIANTE 1',kw='variante'),chip('Solo · Nieblas · Corruptas','bl',kw='solo',fs=22),big2('La build de <span class="b">kitear</span>',kw='kitear',a='up')),
'pvp1':R(bigsp('Poisoned Arrow','Q',kw='q'),bigsp('Frost Shot','W',kw='w'),bigsp('Raging Storm','E',kw='e'),bigsp('Piercing Arrows','PASIVA',kw='pasiva')),
'pvp2':R(item(COWL,'Hábito de pureza','CABEZA',kw='habito'),C(spell('Avalonian Beam','Rayo avaloniano','bl',kw='rayo'),spell('Aggression','Agresión','gd',kw='agresion'))),
'pvp3':R(item(ASJ,'Chaqueta de asesino','PECHO',kw='chaqueta'),C(spell('Ambush','Emboscada: invisible','ok',kw='emboscada'),spell('Balanced Mind','Mente equilibrada','gd',kw='mente'))),
'pvp4':R(item(SOLD,'Botas de soldado','BOTAS',kw='botas',size=95),item(UND,'Capa de muerto viviente','CAPA',kw='capa',size=95),C(spell('Rejuvenating Sprint','Sprint rejuvenecedor','bl',kw='sprint'),spell('Vanisher','Desvanecer','ok',kw='invisible'))),
'pvp5':R(item(OMEL,'Tortilla de cerdo','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'pvp6':C(big2('EL COMBO',kw='combo'),keys([('1','Poisoned Arrow','VENENO','flecha'),('2','Poisoned Arrow','AUTO','auto')],kw='')),
'pvp7':C(big2('EL COMBO',kw='tres'),keys([('3','Frost Shot','HELADO','helado'),('4','Raging Storm','TORMENTA','tormenta'),('5','Avalonian Beam','RAYO','rayo')],kw='')),
'pvp8':R(spell('Raging Storm','Rodea la tormenta','ko',kw='rodea'),spell('Ambush','Recoloca con Emboscada','ok',kw='emboscada')),
'pvp9':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),R(chip('Nieblas solo','bl',kw='nieblas',a='up'),chip('Mazmorras corruptas','gd',kw='corruptas',a='up'),chip('Mundo abierto','ko',kw='mundo',a='up'))),
'pve0':C(big('VARIANTE 2',kw='variante'),chip('PvP en grupo','gd',kw='grupo',fs=22),big2('Adáptate a tu <span class="g">sanador</span>',kw='adaptas',a='up')),
'pve1':R(bigsp('Deadly Shot','Q · DISPARO MORTAL',kw='disparo'),bigsp('Ray of Light','W · RAYO DE LUZ',kw='rayo'),bigsp('Raging Storm','E',kw='tormenta')),
'pve2':R(item(COWL,'Hábito de pureza','CABEZA',kw='habito',size=90),item(CLER,'Túnica de clérigo','PECHO',kw='tunica',size=90),item(PUR,'Sandalias de pureza','BOTAS',kw='sandalias',size=90)),
'pve3':R(item(CAER,'Capa de Caerleon','CAPA',kw='caerleon',size=90),item(THET,'Capa de Thetford','ALT.',kw='thetford',size=90),item('T7_POTION_STONESKIN','Resistencia mayor','POCIÓN',kw='resistencia',size=90)),
'pve4':C(big2('EL PLAN',kw='plan'),keys([('1','Deadly Shot','DISPARO','pon'),('2','Ray of Light','RAYO','coloca'),('3','Raging Storm','TORMENTA','dispara')],kw=''),chip('Tu frente junta al enemigo','bl',kw='frente',a='up')),
'pve5':R(chip('Ataca desde detrás del frente','ok',kw='detras'),chip('Recolócate antes del contraataque','gd',kw='recolocate')),
'esc0':C(big('VARIANTE 3',kw='variante'),chip('PvE · Grupo y mazmorras','ok',kw='pve',fs=22),big2('Limpiar <span class="g">mobs</span>',kw='limpiar',a='up')),
'esc1':R(bigsp('Deadly Shot','Q · BAJA RESISTENCIAS',kw='disparo'),bigsp('Explosive Arrows','W · FLECHAS EXPLOSIVAS',kw='flechas')),
'esc2':R(bigsp('Raging Storm','E · TORMENTA',kw='tormenta'),C(chip('Daño a grupos','ko',kw='grupos'),chip('Interrumpe lanzamientos','bl',kw='interrumpe')),bigsp('Energetic','ENÉRGICO',kw='energico')),
'esc3':R(item(AHOOD,'Capucha de asesino','CABEZA',kw='capucha',size=90),item(RJ,'Chaqueta real','PECHO',kw='chaqueta',size=90),item(MSH,'Zapatos de mercenario','BOTAS',kw='zapatos',size=90),item(DEM,'Capa demoníaca','CAPA',kw='capa',size=90)),
'esc4':R(item(OMEL,'Tortilla de cerdo','COMIDA',kw='tortilla'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'esc5':C(R(chip('Mazmorras de grupo','gd',kw='mazmorras',a='up'),chip('Mundo abierto','gd',kw='farmeo',a='up'),chip('Grupos fijos','gd',kw='fijos',a='up')),R(chip('Peor con enemigos que no paran','ko',kw='moverse',a='up'),chip('Peor con jefes','ko',kw='jefes',a='up'))),
'err1':C(big('ERRORES <span class="r">COMUNES</span>',kw='errores'),chip('1 · Tormenta al suelo vacío','ko',kw='primero',a='up'),spell('Raging Storm','Solo se forma al impactar','gd',kw='solo')),
'err2':C(chip('2 · Esperar que inmovilice','ko',kw='segundo',fs=22),R(spell('Ray of Light','Rayo de luz','bl',kw='rayo'),spell('Frost Shot','Disparo helado','bl',kw='helado'))),
'err3':C(chip('3 · Helado demasiado pronto','ko',kw='tercero',fs=22),chip('Y quedarte dentro de la tormenta','gd',kw='dentro',a='up')),
'err4':C(chip('4 · Emboscada solo para dañar','ko',kw='cuarto',fs=22),chip('No olvides la energía','gd',kw='energia',a='up')),
'vs1':C(big2('¿Contra qué armas <span class="r">sufre</span>?',kw='armas'),chip('Duelos en solitario · último mes · igual poder de objeto · albionfreemarket.com','bl',kw='segun',fs=12,a='up'),R(vs('T8_2H_TRIDENT_UNDEAD','Lanza de trinidad','29-35 %','lose',kw='trinidad'),vs('T8_2H_CLAYMORE','Claymore','31-36 %','lose',kw='claymore'),vs('T8_2H_CROSSBOWLARGE','Ballesta pesada','32-33 %','lose',kw='ballesta'),vs('T8_MAIN_SPEAR_LANCE_AVALON','Portador del alba','36 %','lose',kw='portador'),vs('T8_2H_SHAPESHIFTER_SET1','Merodeador','36 %','lose',kw='merodeador'),vs('T8_MAIN_FROSTSTAFF_AVALON','Grito gélido','34 %','lose',kw='grito'),nw=True)),
'vs2':C(R(chip('Te alcanzan','ko',kw='alcanzan'),chip('Te frenan antes de kitear','ko',kw='frenan'),chip('29 - 36 % de victorias','gd',kw='casi'))),
'vs3':C(big2('Le <span class="v">gana</span> a...',kw='cambio'),R(vs('T8_2H_AXE_AVALON','Romperreinos','68 %','win',kw='romperreinos'),vs('T8_2H_SCYTHE_CRYSTAL','Falce de cristal','65 %','win',kw='falce'),vs('T8_2H_INFERNOSTAFF_MORGANA','Bastón flamígero','61-66 %','win',kw='flamigero'),vs('T8_2H_BOW_AVALON','Perforador de niebla','64 %','win',kw='perforador'),vs('T8_MAIN_NATURESTAFF','Bastón natural','60 %','win',kw='natural'),vs('T8_MAIN_SWORD','Espada ancha','59 %','win',kw='espada'),nw=True)),
'vs4':C(chip('Rompe la línea de visión','ko',kw='rompe',fs=22),chip('No dejes que te lleguen','gd',kw='dejes',a='up'),bigsp('Frost Shot','RALENTÍZALAS',kw='ralentizalas')),
'fin1':C(big('La más barata: <span class="g">SOLO EN NIEBLAS</span>',kw='barata',c='big2'),R(item(COWL,'','',kw='piezas',size=80),item(SOLD,'','',kw='',size=80),item('T6_POTION_HEAL','','',kw='',size=80)),chip('Haces plata para las otras dos','ok',kw='plata',a='up')),
'fin2':C(big2('¿Qué arma <span class="g">analizo</span> después?',kw='arma'),chip('Déjalo en los comentarios','gd',kw='comentarios',fs=22,a='up'),chip('Suscríbete','ko',kw='suscribete',fs=24)),
}
def PG(title,items,note):return {'title':title,'items':items,'note':note}
PANEL={
'pvp':PG('SOLO · NIEBLAS',[[WEP,'ARMA'],['Poisoned Arrow','Q',1],['Frost Shot','W',1],['Raging Storm','E',1],[COWL,'CABEZA'],[ASJ,'PECHO'],[SOLD,'BOTAS'],[UND,'CAPA'],[OMEL,'COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Nieblas, corruptas y mundo abierto<br>Nivel 4-5 en amarilla y roja'),
'pve':PG('PvP EN GRUPO',[[WEP,'ARMA'],['Deadly Shot','Q',1],['Ray of Light','W',1],['Raging Storm','E',1],[COWL,'CABEZA'],[CLER,'PECHO'],[PUR,'BOTAS'],[CAER,'CAPA'],['T7_POTION_STONESKIN','POCIÓN']],'Adáptate a tu sanador y frente'),
'esc':PG('PvE · GRUPO',[[WEP,'ARMA'],['Deadly Shot','Q',1],['Explosive Arrows','W',1],['Energetic','PASIVA',1],[AHOOD,'CABEZA'],[RJ,'PECHO'],[MSH,'BOTAS'],[DEM,'CAPA'],[OMEL,'COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Mazmorras de grupo y farmeo'),
'base':PG('EL ARCO DE BADON',[[WEP,'ARMA'],['Poisoned Arrow','Q',1],['Frost Shot','W',1],['Raging Storm','E',1],['Piercing Arrows','PASIVA',1]],'Mantén la distancia<br>La E se forma al impactar'),
}
MINI=dict(c1='#1a5a4a',c2='#06201a',g='rgba(70,230,170,.55)',top='3 BUILDS · SOLO · GRUPO · PvE',weapon=WEP,
 left=[('SPELL_Poisoned_Arrow','VENENO','#7ff0b0'),('SPELL_Frost_Shot','RALENTIZA','#6fc3ff')],
 right=[('SPELL_Raging_Storm','EXPLOTA','#ffd23f'),('SPELL_Ambush','DESAPARECE','#c78bff')],
 text='KITEA Y <span>EXPLOTA</span>',fs=128)
PUB=dict(title='KITEA Y EXPLOTA 🏹 | Arco de Badon: 3 Builds Solo, Grupo y PvE | Albion Online',
 desc='El Arco de Badon te deja kitear, ralentizar y rematar con una tormenta que explota sobre el enemigo. Te enseño 3 builds (solo en nieblas y corruptas, PvP en grupo y PvE), el combo, los errores más comunes y contra qué armas ganas o pierdes.',
 base='Cómo funciona el arco',pvp='Solo en nieblas y corruptas',pve='PvP en grupo',esc='PvE en grupo',
 fuentes='metabattle.com (Bow of Badon Solo Mists & Corrupted Dungeons), heaven-guardian.com (guía del Arco de Badon, 2026) y albionfreemarket.com (equipo más usado, build de mazmorra de la comunidad y matchups)',
 tags='#AlbionOnline #Albion #BuildAlbion #ArcoDeBadon #AlbionPvP #GuiaAlbion #Arco')

import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor'))
from kit import *
WEP='T8_MAIN_FIRESTAFF'
BRAND='ALBION ONLINE · BASTÓN ÍGNEO'
LINES=[
("hook1","El Bastón ígneo tiene una Flecha ígnea sin tiempo de espera, un muro que te salva de los que te persiguen y una Pirorráfaga que castiga de golpe. Es un mago fácil de jugar con mucho daño."),
("hook2","Te enseño tres builds: solo en nieblas y corruptas, una versión mejorada para PvP y una para limpiar monstruos en las nieblas. El combo, los errores y contra qué armas gana o pierde."),
("base1","Primero, lo básico. Es un bastón de una mano de daño mágico a distancia. Y no se mueve mucho: ese es su punto débil."),
("base2","La Q, Flecha ígnea, es tu daño principal: no tiene tiempo de espera, incendia al enemigo y acumula un daño con el tiempo hasta cinco veces."),
("base3","La W, Muro llameante, crea un muro de fuego frente a ti. Quema a quien lo cruza y te separa del que te persigue. Puedes atravesarlo para esquivar."),
("base4","Y la E, Pirorráfaga: canalizas un segundo, hace mucho daño en poco tiempo y golpea a los enemigos cercanos en cuatro metros."),
("base5","La pasiva, Atacante agresivo, te hace lanzar más rápido después de cada cuatro hechizos."),
("base6","Regla de oro: tres Flechas ígneas y luego Pirorráfaga. Así activas siempre la pasiva."),
("pvp0","Variante uno: solo en nieblas y mazmorras corruptas. Esta es la build de la guía de Metabattle."),
("pvp1","En el arma: Q Flecha ígnea, W Muro llameante, E Pirorráfaga y de pasiva, Atacante agresivo. En la otra mano, el Libro de hechizos de Rosalía."),
("pvp2","En la cabeza, Capucha de cazador con Contraataque: sube tu resistencia y refleja daño. Con Mente equilibrada, para más daño."),
("pvp3","En el pecho, Túnica de clérigo con Espíritu infinito, un escudo que te hace inmune tras el siguiente golpe, y Agresión."),
("pvp4","En los pies, Botas de soldado con Sprint rejuvenecedor, que te cura mientras corres, y Dureza. Y la capa de guardián: Berserker sube tu daño cuando tu vida baja."),
("pvp5","Comida: tortilla de cerdo, que reduce los tiempos de espera. Poción: gigantismo mayor."),
("pvp6","El combo. Flecha ígnea, Explosión de llamas, Flecha ígnea, Pirorráfaga, y otra vez Flecha ígnea, para mantener el ritmo de la pasiva."),
("pvp7","Usa el Muro llameante solo para defenderte: pon el muro entre tú y el que te persigue."),
("pvp8","Dónde usarla: nieblas en solitario, mazmorras corruptas, mundo abierto y profundidades, con equipo de nivel cuatro o cinco en zonas amarillas y rojas."),
("pve0","Variante dos: la versión mejorada para PvP. Cambias algunas piezas por otras más caras."),
("pve1","Túnica de escamas feéricas en lugar de la de clérigo: su habilidad, Magia salvaje, hace que tengas casi un segundo Muro llameante."),
("pve2","En la cabeza, Hábito de sectario o Casco de guardián. En los pies, Botas de soldado con Espíritu viajero, para más movilidad."),
("pve3","La capa de Morgana, con Marca del cuervo. Es más cara y gasta energía rápido, así que lleva poción de energía mayor."),
("pve4","Lo más usado en PvP por los jugadores de este bastón es la Túnica de clérigo, entre el cincuenta y el sesenta por ciento, con Capucha de cazador o Casco de guardián."),
("pve5","Dónde: PvP en mundo abierto y nieblas, con nivel cuatro o cinco en zonas amarillas y rojas."),
("esc0","Variante tres: limpiar monstruos en las nieblas."),
("esc1","En la Q cambias a Campo ardiente, un orbe ardiente que daña en área y limpia grupos. La W sigue siendo Muro llameante, y la E, Pirorráfaga."),
("esc2","Cuidado con la Pirorráfaga: golpea a los enemigos cercanos y puede atraer a todo un grupo de monstruos."),
("esc3","Mismo equipo que la primera variante: Capucha de cazador, Túnica de clérigo, Botas de soldado y capa de guardián."),
("esc4","Dónde: nieblas, mazmorras corruptas y profundidades, siempre con cuidado de la movilidad."),
("err1","Errores comunes. Primero: lanzar el Muro llameante para atacar. Es un muro defensivo, úsalo para escapar."),
("err2","Segundo: no encadenar tres Flechas ígneas y la Pirorráfaga. Pierdes el impulso de la pasiva."),
("err3","Tercero: quedarte quieto. El bastón se mueve poco y te alcanzan los que te persiguen. Usa Sprint rejuvenecedor y el Muro."),
("err4","Cuarto: usar la poción de curación cuando tienes un gigante activo. Con más vida máxima, cura menos."),
("vs1","¿Y contra qué armas? Según los datos de duelos en solitario del último mes, a igual poder de objeto, el Bastón ígneo sufre contra la Lanza de trinidad, la Ballesta pesada, la Lanza de garza y la Hoja doble fantasma."),
("vs2","Casi siempre entre veintitrés y treinta y seis por ciento de victorias. Son armas que te alcanzan o te frenan antes de que lances."),
("vs3","En cambio, gana a menudo al Bastón natural, al Perforador de niebla, al Arco susurrante, a la Gran hacha y al Hacha de guerra, entre un cincuenta y seis y un sesenta y cuatro por ciento."),
("vs4","Contra las que te ganan, no dejes que te lleguen: pon el muro y sigue disparando."),
("fin1","Resumen: si vas a empezar, la más barata es la de solo en nieblas, porque con piezas sencillas ya haces plata para pagar las otras dos."),
("fin2","¿Qué arma quieres que analice así en el próximo vídeo largo? Déjamelo en los comentarios y suscríbete."),
]
SECTIONS=[list(s) for s in SECTIONS]
for s in SECTIONS:
    if s[0]=='pvp': s[1]='VARIANTE 1 · <b>SOLO · NIEBLAS</b>';s[5]='NIEBLAS'
    if s[0]=='pve': s[1]='VARIANTE 2 · <b>PvP MEJORADA</b>';s[5]='MEJORADA'
    if s[0]=='esc': s[1]='VARIANTE 3 · <b>LIMPIAR MOBS</b>';s[5]='MOBS'
T='T8_'
HUNT=T+'HEAD_LEATHER_SET2';CLER=T+'ARMOR_CLOTH_SET2';SOLD=T+'SHOES_PLATE_SET1';KEEP=T+'CAPEITEM_KEEPER';BOOK=T+'OFF_BOOK';OMEL='T7_MEAL_OMELETTE'
FEY=T+'ARMOR_CLOTH_FEY';MORG=T+'CAPEITEM_MORGANA';CULT=T+'HEAD_CLOTH_MORGANA';GUARD=T+'HEAD_PLATE_SET3'
SCENES={
'hook1':R(C(item(WEP,'Bastón ígneo','MAGO DE FUEGO',kw='baston',size=150)),C(chip('Flecha ígnea sin espera','ko',kw='flecha'),chip('Muro que te salva','bl',kw='muro'),chip('Pirorráfaga','gd',kw='pirorrafaga'))),
'hook2':C(big('<span class="g">3 BUILDS</span> completas',kw='tres'),R(chip('Solo nieblas','bl',kw='solo'),chip('PvP mejorada','gd',kw='mejorada'),chip('Limpiar mobs','ok',kw='limpiar'))),
'base1':R(item(WEP,'Bastón ígneo','1 MANO',kw='baston',size=120),C(chip('Daño mágico a distancia','ko',kw='mágico'),chip('Poca movilidad','ko',kw='mueve'))),
'base2':R(bigsp('Fire Bolt','Q · FLECHA ÍGNEA',kw='flecha'),C(chip('Sin tiempo de espera','ok',kw='espera'),chip('Incendia','ko',kw='incendia'),chip('Acumula hasta 5','gd',kw='cinco'))),
'base3':R(bigsp('Wall of Flames','W · MURO LLAMEANTE',kw='muro'),C(chip('Quema a quien lo cruza','ko',kw='quema'),chip('Te separa del que te persigue','bl',kw='separa'),chip('Puedes atravesarlo','ok',kw='atravesarlo'))),
'base4':R(bigsp('Pyroblast','E · PIRORRÁFAGA',kw='pirorrafaga'),C(chip('Canalizas 1 s','gd',kw='canalizas'),chip('Mucho daño','ko',kw='daño'),chip('Golpea a 4 m','bl',kw='cuatro'))),
'base5':R(bigsp('Aggressive Caster','PASIVA · ATACANTE AGRESIVO',kw='atacante'),chip('Lanzas más rápido cada 4 hechizos','gd',kw='cuatro')),
'base6':C(big('REGLA DE ORO',kw='regla'),keys([('1','Fire Bolt','FLECHA','flechas'),('2','Fire Bolt','FLECHA',None),('3','Fire Bolt','FLECHA',None),('4','Pyroblast','PIRORRÁFAGA','pirorrafaga')],kw='')),
'pvp0':C(big('VARIANTE 1',kw='variante'),chip('Solo · Nieblas · Corruptas','bl',kw='solo',fs=22),big2('La build de <span class="r">Metabattle</span>',kw='metabattle',a='up')),
'pvp1':R(bigsp('Fire Bolt','Q',kw='q'),bigsp('Wall of Flames','W',kw='w'),bigsp('Pyroblast','E',kw='e'),bigsp('Aggressive Caster','PASIVA',kw='pasiva'),item(BOOK,'Libro de Rosalía','OTRA MANO',kw='libro',size=90)),
'pvp2':R(item(HUNT,'Capucha de cazador','CABEZA',kw='capucha'),C(spell('Retaliate','Contraataque','bl',kw='contraataque'),chip('Refleja daño','ko',kw='refleja'),spell('Balanced Mind','Mente equilibrada','gd',kw='mente'))),
'pvp3':R(item(CLER,'Túnica de clérigo','PECHO',kw='tunica'),C(spell('Everlasting Spirit','Espíritu infinito','ok',kw='infinito'),spell('Aggression','Agresión','gd',kw='agresion'))),
'pvp4':R(item(SOLD,'Botas de soldado','BOTAS',kw='botas',size=95),item(KEEP,'Capa de guardián','CAPA',kw='capa',size=95),C(spell('Rejuvenating Sprint','Sprint rejuvenecedor','bl',kw='sprint'),spell('Berserk','Berserker: + daño','ko',kw='berserker'))),
'pvp5':R(item(OMEL,'Tortilla de cerdo','COMIDA',kw='comida'),item('T7_POTION_REVIVE','Poción de gigantismo mayor','POCIÓN',kw='pocion')),
'pvp6':C(big2('EL COMBO',kw='combo'),keys([('1','Fire Bolt','FLECHA','flecha'),('2','Flame Blast','EXPLOSIÓN','explosion'),('3','Fire Bolt','FLECHA',None),('4','Pyroblast','PIRORRÁFAGA','pirorrafaga'),('5','Fire Bolt','FLECHA','otra')],kw='')),
'pvp7':R(bigsp('Wall of Flames','MURO ENTRE TÚ Y EL QUE TE PERSIGUE',kw='muro'),chip('Solo defensa','bl',kw='defenderte')),
'pvp8':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),R(chip('Nieblas solo','bl',kw='nieblas',a='up'),chip('Corruptas','gd',kw='corruptas',a='up'),chip('Mundo abierto · Profundidades','ko',kw='mundo',a='up'))),
'pve0':C(big('VARIANTE 2',kw='variante'),chip('PvP · Versión mejorada','gd',kw='mejorada',fs=22),big2('Piezas más caras, <span class="g">más poder</span>',kw='caras',a='up')),
'pve1':R(item(FEY,'Túnica de escamas feéricas','PECHO',kw='tunica',size=110),C(spell('Wild Magic','Magia salvaje','ko',kw='magia'),chip('Casi un 2º Muro llameante','ok',kw='segundo'))),
'pve2':R(item(CULT,'Hábito de sectario','CABEZA',kw='habito',size=90),item(GUARD,'Casco de guardián','ALT.',kw='casco',size=90),item(SOLD,'Botas de soldado','BOTAS',kw='botas',size=90),C(spell('Wanderlust','Espíritu viajero','bl',kw='viajero'))),
'pve3':R(item(MORG,'Capa de Morgana','CAPA',kw='morgana'),C(spell('Mark of the Raven','Marca del cuervo','ko',kw='marca'),chip('Gasta energía rápido','gd',kw='energia'),item('T6_POTION_ENERGY','Energía mayor','POCIÓN',kw='pocion',size=80))),
'pve4':R(item(CLER,'Túnica de clérigo','LA MÁS USADA',kw='tunica'),C(chip('50-60 % de los jugadores','gd',kw='sesenta'),chip('Capucha de cazador o casco de guardián','bl',kw='capucha'))),
'pve5':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('Mundo abierto y nieblas','ko',kw='mundo',a='up')),
'esc0':C(big('VARIANTE 3',kw='variante'),chip('Nieblas · PvE','ok',kw='nieblas',fs=22),big2('Limpiar <span class="g">monstruos</span>',kw='limpiar',a='up')),
'esc1':R(bigsp('Burning Field','Q · CAMPO ARDIENTE',kw='campo'),bigsp('Wall of Flames','W',kw='w'),bigsp('Pyroblast','E',kw='e')),
'esc2':C(spell('Pyroblast','Golpea a los cercanos','ko',kw='golpea'),chip('Puede atraer a todo el grupo','gd',kw='atraer',fs=20)),
'esc3':R(item(HUNT,'','CABEZA',kw='capucha',size=85),item(CLER,'','PECHO',kw='tunica',size=85),item(SOLD,'','BOTAS',kw='botas',size=85),item(KEEP,'','CAPA',kw='capa',size=85)),
'esc4':C(R(chip('Nieblas','bl',kw='nieblas',a='up'),chip('Corruptas','gd',kw='corruptas',a='up'),chip('Profundidades','ko',kw='profundidades',a='up')),chip('Cuidado con la movilidad','ko',kw='movilidad',a='up')),
'err1':C(big('ERRORES <span class="r">COMUNES</span>',kw='errores'),chip('1 · Muro para atacar','ko',kw='primero',a='up'),spell('Wall of Flames','Es defensivo: úsalo para escapar','bl',kw='defensivo')),
'err2':C(chip('2 · No encadenar 3 flechas + E','ko',kw='segundo',fs=22),spell('Aggressive Caster','Pierdes el impulso','gd',kw='pierdes')),
'err3':C(chip('3 · Quedarte quieto','ko',kw='tercero',fs=22),R(spell('Rejuvenating Sprint','Sprint','bl',kw='sprint'),spell('Wall of Flames','Muro','bl',kw='muro'))),
'err4':C(chip('4 · Curarte con el gigante activo','ko',kw='cuarto',fs=22),chip('Más vida máxima: cura menos','gd',kw='maxima',a='up')),
'vs1':C(big2('¿Contra qué armas <span class="r">sufre</span>?',kw='armas'),chip('Duelos en solitario · último mes · igual poder de objeto · albionfreemarket.com','bl',kw='segun',fs=12,a='up'),R(vs('T8_2H_TRIDENT_UNDEAD','Lanza de trinidad','23-31 %','lose',kw='trinidad'),vs('T8_2H_CROSSBOWLARGE','Ballesta pesada','33-36 %','lose',kw='ballesta'),vs('T8_MAIN_SPEAR_KEEPER','Lanza de garza','32-36 %','lose',kw='garza'),vs('T8_2H_DOUBLEBLADEDSTAFF_CRYSTAL','Hoja doble fantasma','36 %','lose',kw='hoja'),nw=True)),
'vs2':C(R(chip('Te alcanzan','ko',kw='alcanzan'),chip('Te frenan antes de lanzar','ko',kw='frenan'),chip('23 - 36 % de victorias','gd',kw='casi'))),
'vs3':C(big2('Le <span class="v">gana</span> a...',kw='cambio'),R(vs('T8_MAIN_NATURESTAFF','Bastón natural','64 %','win',kw='natural'),vs('T8_2H_BOW_AVALON','Perforador de niebla','64 %','win',kw='perforador'),vs('T8_2H_LONGBOW_UNDEAD','Arco susurrante','60-63 %','win',kw='susurrante'),vs('T8_2H_AXE','Gran hacha','57 %','win',kw='gran'),vs('T8_MAIN_AXE','Hacha de guerra','56 %','win',kw='hacha'),nw=True)),
'vs4':C(chip('No dejes que te lleguen','ko',kw='dejes',fs=24),spell('Wall of Flames','Pon el muro y sigue disparando','bl',kw='muro')),
'fin1':C(big('La más barata: <span class="g">SOLO EN NIEBLAS</span>',kw='barata',c='big2'),R(item(HUNT,'','',kw='piezas',size=80),item(SOLD,'','',kw='',size=80),item('T7_POTION_REVIVE','','',kw='',size=80)),chip('Haces plata para las otras dos','ok',kw='plata',a='up')),
'fin2':C(big2('¿Qué arma <span class="g">analizo</span> después?',kw='arma'),chip('Déjalo en los comentarios','gd',kw='comentarios',fs=22,a='up'),chip('Suscríbete','ko',kw='suscribete',fs=24)),
}
def PG(title,items,note):return {'title':title,'items':items,'note':note}
PANEL={
'pvp':PG('SOLO · NIEBLAS',[[WEP,'ARMA'],['Fire Bolt','Q',1],['Wall of Flames','W',1],['Pyroblast','E',1],[BOOK,'OTRA'],[HUNT,'CABEZA'],[CLER,'PECHO'],[SOLD,'BOTAS'],[KEEP,'CAPA'],[OMEL,'COMIDA'],['T7_POTION_REVIVE','POCIÓN']],'Nieblas, corruptas y mundo abierto<br>Nivel 4-5 en amarilla y roja'),
'pve':PG('PvP MEJORADA',[[WEP,'ARMA'],['Fire Bolt','Q',1],['Wall of Flames','W',1],['Pyroblast','E',1],[CULT,'CABEZA'],[FEY,'PECHO'],[SOLD,'BOTAS'],[MORG,'CAPA'],[OMEL,'COMIDA'],['T6_POTION_ENERGY','POCIÓN']],'Más cara: más energía y movilidad'),
'esc':PG('LIMPIAR MOBS · NIEBLAS',[[WEP,'ARMA'],['Burning Field','Q',1],['Wall of Flames','W',1],['Pyroblast','E',1],[HUNT,'CABEZA'],[CLER,'PECHO'],[SOLD,'BOTAS'],[KEEP,'CAPA']],'Nieblas, corruptas y profundidades<br>Cuidado: atrae grupos'),
'base':PG('EL BASTÓN ÍGNEO',[[WEP,'ARMA'],['Fire Bolt','Q',1],['Wall of Flames','W',1],['Pyroblast','E',1],['Aggressive Caster','PASIVA',1]],'3 flechas + Pirorráfaga<br>Poca movilidad'),
}
MINI=dict(c1='#7a2a08',c2='#2a0e04',g='rgba(255,140,30,.6)',top='3 BUILDS · SOLO · PvP · MOBS',weapon=WEP,
 left=[('SPELL_Fire_Bolt','SIN ESPERA','#ff9a3a'),('SPELL_Wall_of_Flames','TE SALVA','#6fc3ff')],
 right=[('SPELL_Pyroblast','EXPLOTA','#ff5a3a'),('SPELL_Everlasting_Spirit','INMUNE','#7ff0b0')],
 text='FUEGO <span>SIN ESPERA</span>',fs=128)
PUB=dict(title='FUEGO SIN ESPERA 🔥 | Bastón ígneo: 3 Builds PvP, Mejorada y PvE | Albion Online',
 desc='El Bastón ígneo tiene una Flecha ígnea sin tiempo de espera, un muro que te salva y una Pirorráfaga que castiga de golpe. Te enseño 3 builds (solo en nieblas y corruptas, PvP mejorada y limpiar monstruos en las nieblas), el combo, los errores más comunes y contra qué armas ganas o pierdes.',
 base='Cómo funciona el bastón',pvp='Solo en nieblas y corruptas',pve='PvP mejorada',esc='Limpiar monstruos en nieblas',
 fuentes='metabattle.com (1H Fire Staff Mists & Corrupted Dungeons PvP) y albionfreemarket.com (equipo más usado, builds de la comunidad y matchups)',
 tags='#AlbionOnline #Albion #BuildAlbion #BastónÍgneo #AlbionPvP #GuiaAlbion #Fuego')

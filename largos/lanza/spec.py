import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor'))
from kit import *
WEP='T8_MAIN_SPEAR'
BRAND='ALBION ONLINE · LANZA DEL ANCIANO'
LINES=[('hook1', 'La Lanza del anciano es el arma que no deja escapar a nadie: Arpón te trae al enemigo, y Carga temeraria lo lanza por los aires.'),
('hook2', 'Tres builds de un vistazo: solitario, para perseguir y rematar. Grupo pequeño, para ralentizar y controlar. Y nieblas, para sobrevivir y salir. Con el combo, los errores y los duelos.'),
('base1', 'Primero, lo básico. Es una lanza de una mano con antorcha en la otra. Su Q puede ser Golpe acuchillador, una línea de daño que ralentiza, o Lanza espiritual, que aumenta tu alcance y tu daño.'),
('base2', 'La W cambia mucho: Bosque de lanzas, una ráfaga en cono. Enfoque interno, que combina habilidades. Lisiar, que ralentiza. Rotación deflectora, para defenderte. Empalador, una lanza gigante del suelo. Y Arpón, que arrastra al enemigo hacia ti.'),
('base3', 'Y la E, Carga temeraria: corres hacia delante y lanzas por los aires a todos los que cruces. Es tu entrada y tu corte de huida.'),
('base4', 'Regla de oro: no gastes la Carga temeraria al empezar. Guárdala para cuando el enemigo intente huir o para escapar tú.'),
('pvp0', 'Variante uno: PvP en solitario. Es la build de perseguir y rematar.'),
('pvp1', 'En el arma: Q Golpe acuchillador, W Lisiar, E Carga temeraria, y de pasiva Veneno lento: cada golpe ralentiza.'),
('pvp2', 'En la cabeza, Capucha de acechador, la más usada con la lanza en Asia. Activa: Agonía mortal, que sube todo tu daño. Pasiva: Decisiones rápidas.'),
('pvp3', 'En el pecho, Chaqueta de asesino con Emboscada. Pasiva: Prontitud. En los pies, Zapatos de asesino con Esquivar. Pasiva: Mente equilibrada. Capa de Contrabandista y antorcha.'),
('pvp4', 'Comida: guiso de anguila. Poción: curación mayor.'),
('pvp5', 'El combo. Uno: Lisiar para ralentizarlo. Dos: Golpe acuchillador para dañar en línea.'),
('pvp6', 'Tres: ataques básicos con Veneno lento. Cuatro: Carga temeraria para lanzarlo por los aires o escapar.'),
('pvp7', 'Dónde usarla: mundo abierto, mazmorras corruptas y zonas rojas, con equipo de nivel cuatro o cinco. Y si este consejo te ahorra una muerte, suscríbete a RediekYT: cada semana desglosamos un arma completa así.'),
('pve0', 'Variante dos: grupo pequeño. Aquí la lanza controla y ralentiza al objetivo.'),
('pve1', 'Cambias la Q a Lanza espiritual, para más alcance, y la W a Empalador, una lanza gigante que castiga a quien se queda quieto.'),
('pve2', 'Cabeza: Hábito de erudito con Escudo energizante. Pasiva: Agresión. Pecho: Chaqueta de asesino con Emboscada. Pasiva: Prontitud.'),
('pve3', 'Pies: Botas de soldado con Sprint rejuvenecedor. Pasiva: Dureza. Capa de Contrabandista. Comida: guiso de ternera. Poción: gigantismo mayor.'),
('pve4', 'La clave: Lanza espiritual primero para pegar desde lejos, Empalador sobre el objetivo, y Carga temeraria para sacarlo de la pelea.'),
('pve5', 'Dónde: pequeños grupos de PvP y capturas, con equipo de nivel cuatro o cinco en zonas amarillas y rojas.'),
('esc0', 'Variante tres: nieblas. Para sobrevivir y salir.'),
('esc1', 'Q Golpe acuchillador, W Arpón, E Carga temeraria, y de pasiva Drenar sangre: cada golpe te roba vida.'),
('esc2', 'Cabeza: Capucha de acechador con Purificación. Pasiva: Decisiones rápidas. Pecho: Chaqueta de asesino con Emboscada. Pasiva: Prontitud.'),
('esc3', 'Pies: Botas de soldado con Esquivar. Pasiva: Dureza. Capa de Contrabandista. Comida: cerdo asado. Poción: curación mayor.'),
('esc4', 'Cómo sobrevivir: Arpón para traer al más peligroso, Golpe acuchillador para ralentizarlo, y Carga temeraria para salir.'),
('esc5', 'Dónde: nieblas en solitario y zona negra, con nivel seis o más para pelear. Con nivel cuatro, solo para sobrevivir.'),
('err1', 'Errores comunes. Primero: gastar Carga temeraria al principio y quedarte sin salida.'),
('err2', 'Segundo: usar el Arpón sin saber quién viene detrás. Puedes traer al enemigo a tu grupo, pero también a ti a un problema.'),
('err3', 'Tercero: pelear de frente contra bastones de mucho daño. Te ganan de lejos.'),
('err4', 'Cuarto: no aprovechar la antorcha. Es tu segunda mano y cambia el combate.'),
('vs1', '¿Y contra qué armas? Según los datos de duelos en solitario del último mes, a igual poder de objeto, la Lanza del anciano sufre contra el Bastón infernal, con un treinta y seis por ciento, la Lanza de trinidad, el Invocador de luz, el Bastón de maldición de vida y la Pica.'),
('vs2', 'Casi siempre entre treinta y seis y cuarenta y dos por ciento. Son armas de mucho daño o de lanza que te frenan.'),
('vs3', 'En cambio, gana a la Gran hacha, con un sesenta y cuatro por ciento, al Arco susurrante, a los Martillos de forja y al Crea-reyes.'),
('vs4', 'Contra las que te ganan, no entres de frente: usa Arpón para traerlos y Carga temeraria para escapar.'),
('fin1', 'Resumen: para empezar, la de solitario, porque con piezas sencillas ya persigues y rematas. Y si te ha servido, suscríbete a RediekYT para no perderte el siguiente.'),
('fin2', '¿Qué arma quieres que analice así en el próximo vídeo largo? Déjamelo en los comentarios y suscríbete a RediekYT para más builds.')]
SECTIONS=[list(s) for s in SECTIONS]
for s in SECTIONS:
    if s[0]=='pvp': s[1]='VARIANTE 1 · <b>PvP SOLO</b>'
    if s[0]=='pve': s[1]='VARIANTE 2 · <b>GRUPO PEQUEÑO</b>';s[5]='GRUPO'
    if s[0]=='esc': s[1]='VARIANTE 3 · <b>NIEBLAS</b>';s[5]='NIEBLAS'
T='T8_'
STK=T+'HEAD_LEATHER_MORGANA';AJ=T+'ARMOR_LEATHER_SET3';ASH=T+'SHOES_LEATHER_SET3';SMU=T+'CAPEITEM_SMUGGLER';TORCH=T+'OFF_TORCH';SCH=T+'HEAD_CLOTH_SET1';SOL=T+'SHOES_PLATE_SET1'
SCENES={
'hook1':R(C(item(WEP,'Lanza del anciano','NADIE ESCAPA',kw='lanza',size=150)),C(chip('Arpón: lo traes','ko',kw='arpon'),chip('Carga: lo lanzas al aire','gd',kw='carga'))),
'hook2':C(big('<span class="g">3 BUILDS</span> de un vistazo',kw='tres'),R(chip('Solo: perseguir y rematar','ko',kw='solitario'),chip('Grupo: ralentizar y controlar','gd',kw='grupo'),chip('Nieblas: sobrevivir y salir','bl',kw='nieblas')),R(item(STK,'','',kw='',size=70),item(AJ,'','',kw='',size=70),item(ASH,'','',kw='',size=70),item(TORCH,'','',kw='',size=70))),
'base1':R(bigsp('Lunging Strike','Q · GOLPE ACUCHILLADOR',kw='golpe'),C(chip('Línea de daño y ralentiza','ko',kw='linea'),spell('Spirit Spear','Lanza espiritual: más alcance','ok',kw='espiritual'),item(TORCH,'Antorcha','MANO IZQUIERDA',kw='antorcha',size=70))),
'base2':R(bigsp('Forest of Spears','BOSQUE DE LANZAS',kw='bosque'),bigsp('Inner Focus','ENFOQUE INTERNO',kw='enfoque'),bigsp('Cripple','LISIAR',kw='lisiar'),bigsp('Deflecting Spin','ROTACIÓN',kw='rotacion'),bigsp('Impaler','EMPALADOR',kw='empalador'),bigsp('Harpoon','ARPÓN',kw='arpon')),
'base3':R(bigsp('Reckless Charge','E · CARGA TEMERARIA',kw='carga'),C(chip('Corres hacia delante','ko',kw='corres'),chip('Lanzas por el aire','gd',kw='lanzas'),chip('Entrada y huida','bl',kw='huida'))),
'base4':C(big('REGLA DE ORO',kw='regla'),chip('Carga temeraria: guárdala','ko',kw='guardala',fs=22),chip('Para cuando huya o para escapar tú','gd',kw='escapar',fs=20)),
'pvp0':C(big('VARIANTE 1',kw='variante'),chip('PvP en solitario','ko',kw='pvp',fs=22),big2('Persigue y <span class="r">remata</span>',kw='perseguir',a='up')),
'pvp1':R(bigsp('Lunging Strike','Q',kw='q'),bigsp('Cripple','W',kw='w'),bigsp('Reckless Charge','E',kw='e'),bigsp('Slow Poison','PASIVA',kw='pasiva')),
'pvp2':R(item(STK,'Capucha de acechador','CABEZA',kw='capucha',size=100),C(chip('Más usada en Asia','gd',kw='usada'),chip('Agonía mortal: más daño','ko',kw='agonia'),chip('Pasiva: Decisiones rápidas','bl',kw='decisiones'))),
'pvp3':R(item(AJ,'Chaqueta de asesino','PECHO',kw='chaqueta',size=80),item(ASH,'Zapatos de asesino','BOTAS',kw='zapatos',size=80),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=80),C(chip('Emboscada · Prontitud','ko',kw='emboscada',fs=16),chip('Esquivar · Mente equilibrada','ok',kw='esquivar',fs=16))),
'pvp4':R(item('T8_MEAL_STEW_FISH','Guiso de anguila','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'pvp5':C(big2('EL COMBO',kw='combo'),keys([('1','Cripple','RALENTIZA','lisiar'),('2','Lunging Strike','DAÑO EN LÍNEA','golpe')],kw='')),
'pvp6':C(big2('EL COMBO',kw='tres'),keys([('3','Slow Poison','BÁSICOS','basicos'),('4','Reckless Charge','LO LANZAS','carga')],kw=''),chip('O escapas','gd',kw='escapar')),
'pvp7':C(R(zone('amarilla',OK,'Nivel 4-5',kw='cuatro'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('SUSCRÍBETE a RediekYT','ko',kw='suscribete',fs=26),chip('Cada semana, un arma completa','gd',kw='semana',a='up')),
'pve0':C(big('VARIANTE 2',kw='variante'),chip('Grupo pequeño','gd',kw='grupo',fs=22),big2('Ralentiza y <span class="g">controla</span>',kw='controla',a='up')),
'pve1':R(bigsp('Spirit Spear','Q · LANZA ESPIRITUAL',kw='lanza'),bigsp('Impaler','W · EMPALADOR',kw='empalador'),C(chip('Más alcance','ko',kw='alcance'),chip('Castiga al que se queda quieto','bl',kw='quieto'))),
'pve2':R(item(SCH,'Hábito de erudito','CABEZA',kw='cabeza',size=90),item(AJ,'Chaqueta de asesino','PECHO',kw='pecho',size=90),C(chip('Escudo energizante · Agresión','ko',kw='escudo',fs=15),chip('Emboscada · Prontitud','ok',kw='emboscada',fs=16))),
'pve3':R(item(SOL,'Botas de soldado','BOTAS',kw='pies',size=80),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=80),item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida',size=80),item('T7_POTION_REVIVE','Gigantismo mayor','POCIÓN',kw='pocion',size=80),chip('Sprint rejuvenecedor · Dureza','bl',kw='sprint',fs=15)),
'pve4':C(big2('LA CLAVE',kw='clave'),keys([('1','Spirit Spear','DESDE LEJOS','espiritual'),('2','Impaler','EMPALADOR','empalador'),('3','Reckless Charge','LO SACAS','carga')],kw='')),
'pve5':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('Pequeños grupos y capturas','gd',kw='pequenos',a='up')),
'esc0':C(big('VARIANTE 3',kw='variante'),chip('Nieblas','bl',kw='nieblas',fs=22),big2('Sobrevive y <span class="b">sal</span>',kw='sobrevivir',a='up')),
'esc1':R(bigsp('Lunging Strike','Q',kw='q'),bigsp('Harpoon','W',kw='w'),bigsp('Reckless Charge','E',kw='e'),bigsp('Life Leech','PASIVA · DRENAR',kw='drenar')),
'esc2':R(item(STK,'Capucha de acechador','CABEZA',kw='cabeza',size=90),item(AJ,'Chaqueta de asesino','PECHO',kw='pecho',size=90),C(chip('Purificación · Decisiones rápidas','ok',kw='purificacion',fs=15),chip('Emboscada · Prontitud','ko',kw='emboscada',fs=16))),
'esc3':R(item(SOL,'Botas de soldado','BOTAS',kw='pies',size=80),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=80),item('T7_MEAL_ROAST','Cerdo asado','COMIDA',kw='comida',size=80),item('T6_POTION_HEAL','Curación mayor','POCIÓN',kw='pocion',size=80),chip('Esquivar · Dureza','bl',kw='esquivar',fs=15)),
'esc4':C(big2('SOBREVIVIR',kw='sobrevivir'),keys([('1','Harpoon','TRAES AL PELIGROSO','arpon'),('2','Lunging Strike','RALENTIZA','golpe'),('3','Reckless Charge','SALES','salir')],kw='')),
'esc5':R(zone('negra','6+','Para pelear',kw='seis'),zone('negra','4','Solo sobrevivir',kw='cuatro')),
'err1':C(big('ERRORES <span class="r">COMUNES</span>',kw='errores'),chip('1 · Carga al principio','ko',kw='primero',a='up'),chip('Te quedas sin salida','gd',kw='salida',a='up')),
'err2':C(chip('2 · Arpón sin mirar quién viene','ko',kw='segundo',fs=22),chip('Puedes traerte un problema','gd',kw='problema',a='up')),
'err3':C(chip('3 · De frente contra bastones','ko',kw='tercero',fs=22),chip('Te ganan de lejos','gd',kw='lejos',a='up')),
'err4':C(chip('4 · Ignorar la antorcha','ko',kw='cuarto',fs=22),chip('Cambia el combate','ok',kw='cambia',a='up')),
'vs1':C(big2('¿Contra qué armas <span class="r">sufre</span>?',kw='armas'),chip('Duelos en solitario · último mes · igual poder de objeto · albionfreemarket.com','bl',kw='segun',fs=12,a='up'),R(vs('T8_2H_INFERNOSTAFF','Bastón infernal','36 %','lose',kw='infernal'),vs('T8_2H_TRIDENT_UNDEAD','Lanza de trinidad','36 %','lose',kw='trinidad'),vs('T8_2H_SHAPESHIFTER_AVALON','Invocador de luz','38 %','lose',kw='invocador'),vs('T8_MAIN_CURSEDSTAFF_UNDEAD','Maldición de vida','39 %','lose',kw='maldicion'),vs('T8_2H_SPEAR','Pica','42 %','lose',kw='pica'),nw=True)),
'vs2':C(R(chip('Mucho daño o te frenan','ko',kw='control'),chip('36 - 42 % de victorias','gd',kw='casi'))),
'vs3':C(big2('Les <span class="v">gana</span> a...',kw='cambio'),R(vs('T8_2H_AXE','Gran hacha','64 %','win',kw='hacha'),vs('T8_2H_LONGBOW_UNDEAD','Arco susurrante','62 %','win',kw='susurrante'),vs('T8_2H_DUALHAMMER_HELL','Martillos de forja','61 %','win',kw='martillos'),vs('T8_2H_CLAYMORE_AVALON','Crea-reyes','63 %','win',kw='creareyes'),nw=True)),
'vs4':C(chip('No entres de frente','ko',kw='entres',fs=24),bigsp('Harpoon','ARPÓN: LOS TRAES',kw='arpon'),chip('Carga temeraria: escapas','gd',kw='escapas',a='up')),
'fin1':C(big('La más sencilla: <span class="g">SOLITARIO</span>',kw='sencilla',c='big2'),R(item(STK,'','',kw='piezas',size=80),item(AJ,'','',kw='',size=80),item(ASH,'','',kw='',size=80)),chip('Suscríbete a RediekYT','ko',kw='suscribete',a='up')),
'fin2':C(big2('¿Qué arma <span class="g">analizo</span> después?',kw='arma'),chip('Déjalo en los comentarios','gd',kw='comentarios',fs=22,a='up'),chip('SUSCRÍBETE a RediekYT','ko',kw='suscribete',fs=26)),
}
def PG(title,items,note):return {'title':title,'items':items,'note':note}
PANEL={
'pvp':PG('PvP EN SOLITARIO',[[WEP,'ARMA'],['Lunging Strike','Q',1],['Cripple','W',1],['Reckless Charge','E',1],[TORCH,'MANO IZQ.'],[STK,'CABEZA'],[AJ,'PECHO'],[ASH,'BOTAS'],[SMU,'CAPA'],['T8_MEAL_STEW_FISH','COMIDA']],'Amarilla y roja con nivel 4-5'),
'pve':PG('GRUPO PEQUEÑO',[[WEP,'ARMA'],['Spirit Spear','Q',1],['Impaler','W',1],['Reckless Charge','E',1],[SCH,'CABEZA'],[AJ,'PECHO'],[SOL,'BOTAS'],[SMU,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T7_POTION_REVIVE','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'esc':PG('NIEBLAS · SOBREVIVIR',[[WEP,'ARMA'],['Lunging Strike','Q',1],['Harpoon','W',1],['Reckless Charge','E',1],[STK,'CABEZA'],[AJ,'PECHO'],[SOL,'BOTAS'],[SMU,'CAPA'],['T7_MEAL_ROAST','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Nieblas y negra: 6+ para pelear<br>Nivel 4: solo sobrevivir'),
'base':PG('LANZA DEL ANCIANO',[[WEP,'ARMA'],['Lunging Strike','Q',1],['Cripple','W',1],['Reckless Charge','E',1]],'E: Carga temeraria<br>Entrada y huida'),
}
MINI=dict(c1='#1a4a2a',c2='#06140b',g='rgba(90,255,150,.45)',top='3 BUILDS · SOLO · GRUPO · NIEBLAS',weapon=WEP,
 left=[('SPELL_Harpoon','LO TRAE','#7dff9a'),('SPELL_Cripple','RALENTIZA','#ffd23f')],
 right=[('SPELL_Reckless_Charge','LO LANZA','#ff6b6b'),('SPELL_Impaler','EMPALA','#6fc3ff')],
 text='NADIE <span>ESCAPA</span>',fs=130)
PUB=dict(title='NADIE ESCAPA 🔱 | Lanza del anciano: 3 Builds PvP, Grupo y Nieblas | Albion Online',
 desc='La Lanza del anciano trae al enemigo con Arpón y lo lanza por los aires con Carga temeraria. Te enseño 3 builds (PvP en solitario, grupo pequeño y nieblas) con las activas y pasivas de cada pieza, el combo, los errores más comunes y contra qué armas ganas o pierdes.',
 base='Cómo funciona la Lanza del anciano',pvp='PvP en solitario',pve='PvP en grupo pequeño',esc='Nieblas y supervivencia',
 fuentes='datos del juego (ao-bin-dumps) y albionfreemarket.com (equipo más usado y duelos en solitario, últimos 28 días, a igual poder de objeto); las variantes de grupo y nieblas son adaptaciones',
 tags='#AlbionOnline #Albion #BuildAlbion #LanzaDelAnciano #AlbionPvP #GuiaAlbion')

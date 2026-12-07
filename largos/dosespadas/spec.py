import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor'))
from kit import *
WEP='T8_2H_DUALSWORD'
BRAND='ALBION ONLINE · DOS ESPADAS'
LINES=[
("hook1","Las Dos espadas son el arma de los que no quieren soltar el combate: Remolino de hojas te hace inmune mientras giras, Ciclón de cuchillas te mueve por todo el campo y casi cualquier rango tiene problemas contigo."),
("hook2","Te enseño tres builds, PvP en solitario, grupo pequeño y supervivencia, el combo, los errores y contra qué armas gana o pierde."),
("base1","Primero, lo básico. Son dos espadas de dos manos que comparten muchas habilidades de espada. Su Q puede ser Golpe heroico, una carrera con ataque que te da velocidad, o Hendidura heroica, un giro en área."),
("base2","La W también cambia: Ciclón de cuchillas gira hacia una dirección y hace daño en el camino, Interrumpir corta los hechizos del rival, Corte separador agrieta el suelo en línea, Golpe fugaz te hace inmune mientras canalizas."),
("base3","Y la E, Remolino de hojas: saltas hacia una posición y te vuelves inmune a todo mientras giras, haciendo daño a los que te rodean. Es tu mejor herramienta de entrada o de escape."),
("base4","Regla de oro: no uses Remolino de hojas al azar. Úsalo cuando vayas a recibir un golpe fuerte, para aguantarlo y devolverlo."),
("pvp0","Variante uno: PvP en solitario. Es la build de moverte y castigar."),
("pvp1","En el arma: Q Golpe heroico, W Ciclón de cuchillas, E Remolino de hojas, y de pasiva Cortes profundos, que aplica hemorragia."),
("pvp2","En la cabeza, Capucha de cazador, la más usada con las Dos espadas en los últimos veintiocho días. En el pecho, Chaqueta de mercenario."),
("pvp3","En los pies, Zapatos de asesino. Y la Capa de Contrabandista."),
("pvp4","Comida: guiso de ternera. Poción: curación mayor."),
("pvp5","El combo. Uno: Golpe heroico para entrar con velocidad. Dos: ataques básicos para cargar la hemorragia."),
("pvp6","Tres: Ciclón de cuchillas para moverte a su espalda. Cuatro: Remolino de hojas cuando te ataquen, para aguantar su golpe."),
("pvp7","Dónde usarla: mundo abierto, mazmorras corruptas y zonas rojas, con equipo de nivel cuatro o cinco. Y si este consejo te ahorra una muerte, suscríbete a RediekYT: cada semana desglosamos un arma completa así."),
("pve0","Variante dos: grupo pequeño. Aquí las Dos espadas se meten y castigan al que esté atrás."),
("pve1","Cambias la Q a Hendidura heroica, para golpear a varios, y la W a Interrumpir, para cortar los hechizos del healer."),
("pve2","Cabeza: Hábito de diablo. Pecho: Chaqueta de mercenario. Pies: Zapatos de asesino. Capa de Thetford."),
("pve3","Comida: guiso de ternera. Poción: gigantismo mayor."),
("pve4","La clave: Hendidura heroica para enganchar a varios, Interrumpir al healer y Remolino de hojas para aguantar el daño."),
("pve5","Dónde: pequeños grupos de PvP y capturas, con equipo de nivel cuatro o cinco en zonas amarillas y rojas."),
("esc0","Variante tres: supervivencia. Para pelear cuando vas con desventaja."),
("esc1","Q Golpe heroico, W Golpe fugaz, E Remolino de hojas, y de pasiva Debilitamiento, que reduce el daño que hace el enemigo."),
("esc2","Cabeza: Capucha de cazador. Pecho: Chaqueta de mercenario. Pies: Zapatos de asesino. Capa de Contrabandista."),
("esc3","Comida: tortilla de cerdo. Poción: curación mayor."),
("esc4","Cómo se juega. Golpe fugaz para ser inmune mientras el rival gasta habilidades, Remolino de hojas para entrar y salir, y Golpe heroico para castigar."),
("esc5","Dónde: mundo abierto y zonas rojas con nivel cuatro o cinco, y nieblas con nivel seis."),
("err1","Errores comunes. Primero: gastar Remolino de hojas sin que te vayan a golpear."),
("err2","Segundo: usar Ciclón de cuchillas hacia una pared o sin saber dónde acabas."),
("err3","Tercero: olvidar que Golpe fugaz es un canal. Si te aturden, lo pierdes."),
("err4","Cuarto: perseguir a un arco por la espalda sin cortarle el camino."),
("vs1","¿Y contra qué armas? Según los datos de duelos en solitario del último mes, a igual poder de objeto, las Dos espadas sufren contra el Martillo Relámpago, la Calavera maldita, el Martillo de la tumba, la Lanza de trinidad y la Lanza de garza."),
("vs2","Casi siempre entre treinta y cuatro y cuarenta por ciento de victorias. Son armas pesadas o de lanza que te frenan."),
("vs3","En cambio, ganan al Arco de lamentaciones, hasta un sesenta y nueve por ciento, al Arco largo, a los Guanteletes de púas, al Bastón de luna sangrienta, a la Gran hacha y al Perforador de niebla."),
("vs4","Contra las que te ganan, no pelees de frente: usa el Ciclón para rodear y el Remolino para aguantar su golpe fuerte."),
("fin1","Resumen: para empezar, la de solitario, porque con piezas sencillas ya peleas en cualquier zona. Y si te ha servido, suscríbete a RediekYT para no perderte el siguiente."),
("fin2","¿Qué arma quieres que analice así en el próximo vídeo largo? Déjamelo en los comentarios y suscríbete a RediekYT para más builds."),
]
SECTIONS=[list(s) for s in SECTIONS]
for s in SECTIONS:
    if s[0]=='pvp': s[1]='VARIANTE 1 · <b>PvP SOLO</b>'
    if s[0]=='pve': s[1]='VARIANTE 2 · <b>GRUPO PEQUEÑO</b>';s[5]='GRUPO'
    if s[0]=='esc': s[1]='VARIANTE 3 · <b>SUPERVIVENCIA</b>';s[5]='SUPERVIVENCIA'
T='T8_'
HH=T+'HEAD_LEATHER_SET2';MJ=T+'ARMOR_LEATHER_SET1';ASH=T+'SHOES_LEATHER_SET3';SMU=T+'CAPEITEM_SMUGGLER';THE=T+'CAPEITEM_FW_THETFORD';FIEND=T+'HEAD_CLOTH_HELL'
SCENES={
'hook1':R(C(item(WEP,'Dos espadas','NO SUELTAN EL COMBATE',kw='dos',size=150)),C(chip('Remolino: inmune','ok',kw='remolino'),chip('Ciclón: te mueves','bl',kw='ciclon'),chip('Pocos cruces malos','gd',kw='rango'))),
'hook2':C(big('<span class="g">3 BUILDS</span> completas',kw='tres'),R(chip('Solo','ko',kw='solitario'),chip('Grupo pequeño','gd',kw='grupo'),chip('Supervivencia','bl',kw='supervivencia'))),
'base1':R(bigsp('Heroic Strike','Q · GOLPE HEROICO',kw='golpe'),C(chip('Carrera con ataque','ko',kw='carrera'),chip('Te da velocidad','ok',kw='velocidad'),spell('Heroic Cleave','Hendidura: giro en área','bl',kw='hendidura'))),
'base2':R(bigsp('Blade Cyclone','CICLÓN',kw='ciclon'),bigsp('Interrupt','INTERRUMPIR',kw='interrumpir'),bigsp('Splitting Slash','CORTE SEPARADOR',kw='corte'),bigsp('Parry Strike','GOLPE FUGAZ',kw='fugaz')),
'base3':R(bigsp('Spinning Blades','E · REMOLINO DE HOJAS',kw='remolino'),C(chip('Saltas a una posición','ko',kw='saltas'),chip('Inmune mientras giras','ok',kw='inmune'),chip('Entrada o escape','bl',kw='escape'))),
'base4':C(big('REGLA DE ORO',kw='regla'),chip('Remolino cuando va a llegar el golpe fuerte','ok',kw='golpe',fs=20),chip('Aguántalo y devuélvelo','gd',kw='devuelvelo',fs=20)),
'pvp0':C(big('VARIANTE 1',kw='variante'),chip('PvP en solitario','ko',kw='pvp',fs=22),big2('Muévete y <span class="r">castiga</span>',kw='moverte',a='up')),
'pvp1':R(bigsp('Heroic Strike','Q',kw='q'),bigsp('Blade Cyclone','W',kw='w'),bigsp('Spinning Blades','E',kw='e'),bigsp('Deep Cuts','PASIVA · CORTES',kw='cortes')),
'pvp2':R(item(HH,'Capucha de cazador','CABEZA',kw='capucha',size=100),item(MJ,'Chaqueta de mercenario','PECHO',kw='chaqueta',size=100),C(chip('La más usada en 28 días','gd',kw='usada'))),
'pvp3':R(item(ASH,'Zapatos de asesino','BOTAS',kw='zapatos',size=95),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=95)),
'pvp4':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'pvp5':C(big2('EL COMBO',kw='combo'),keys([('1','Heroic Strike','ENTRA','golpe'),('2','Deep Cuts','HEMORRAGIA','basicos')],kw='')),
'pvp6':C(big2('EL COMBO',kw='tres'),keys([('3','Blade Cyclone','A SU ESPALDA','ciclon'),('4','Spinning Blades','AGUANTA','remolino')],kw='')),
'pvp7':C(R(zone('amarilla',OK,'Nivel 4-5',kw='cuatro'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('SUSCRÍBETE a RediekYT','ko',kw='suscribete',fs=26),chip('Cada semana, un arma completa','gd',kw='semana',a='up')),
'pve0':C(big('VARIANTE 2',kw='variante'),chip('Grupo pequeño','gd',kw='grupo',fs=22),big2('Castiga al que está <span class="g">atrás</span>',kw='atras',a='up')),
'pve1':R(bigsp('Heroic Cleave','Q · HENDIDURA',kw='hendidura'),bigsp('Interrupt','W · INTERRUMPIR',kw='interrumpir'),C(chip('Golpea a varios','ko',kw='varios'),chip('Corta al healer','bl',kw='healer'))),
'pve2':R(item(FIEND,'Hábito de diablo','CABEZA',kw='habito',size=90),item(MJ,'Chaqueta de mercenario','PECHO',kw='chaqueta',size=90),item(ASH,'Zapatos de asesino','BOTAS',kw='zapatos',size=90),item(THE,'Capa de Thetford','CAPA',kw='capa',size=90)),
'pve3':R(item('T8_MEAL_STEW','Guiso de ternera','COMIDA',kw='comida'),item('T7_POTION_REVIVE','Poción de gigantismo mayor','POCIÓN',kw='pocion')),
'pve4':C(big2('LA CLAVE',kw='clave'),keys([('1','Heroic Cleave','ENGANCHA','hendidura'),('2','Interrupt','AL HEALER','interrumpir'),('3','Spinning Blades','AGUANTA','remolino')],kw='')),
'pve5':C(R(zone('amarilla',OK,'Nivel 4-5',kw='amarillas'),zone('roja',OK,'Nivel 4-5',kw='rojas')),chip('Pequeños grupos y capturas','gd',kw='pequenos',a='up')),
'esc0':C(big('VARIANTE 3',kw='variante'),chip('Supervivencia','bl',kw='supervivencia',fs=22),big2('Pelea con <span class="b">desventaja</span>',kw='desventaja',a='up')),
'esc1':R(bigsp('Heroic Strike','Q',kw='q'),bigsp('Parry Strike','W · GOLPE FUGAZ',kw='fugaz'),bigsp('Spinning Blades','E',kw='e'),bigsp('Weakening','PASIVA',kw='debilitamiento')),
'esc2':R(item(HH,'Capucha de cazador','CABEZA',kw='cabeza',size=90),item(MJ,'Chaqueta de mercenario','PECHO',kw='pecho',size=90),item(ASH,'Zapatos de asesino','BOTAS',kw='pies',size=90),item(SMU,'Capa de Contrabandista','CAPA',kw='capa',size=90)),
'esc3':R(item('T7_MEAL_OMELETTE','Tortilla de cerdo','COMIDA',kw='comida'),item('T6_POTION_HEAL','Poción de curación mayor','POCIÓN',kw='pocion')),
'esc4':C(big2('CÓMO SE JUEGA',kw='juega'),keys([('1','Parry Strike','INMUNE','fugaz'),('2','Spinning Blades','ENTRA Y SALE','remolino'),('3','Heroic Strike','CASTIGA','heroico')],kw='')),
'esc5':C(R(zone('roja',OK,'Nivel 4-5',kw='cuatro'),zone('negra','6','Nieblas',kw='nieblas'))),
'err1':C(big('ERRORES <span class="r">COMUNES</span>',kw='errores'),chip('1 · Remolino sin recibir golpe','ko',kw='primero',a='up'),chip('Lo gastas en vano','gd',kw='golpear',a='up')),
'err2':C(chip('2 · Ciclón a ciegas','ko',kw='segundo',fs=22),chip('Mira dónde acabas','gd',kw='acabas',a='up')),
'err3':C(chip('3 · Golpe fugaz es un canal','ko',kw='tercero',fs=22),chip('Si te aturden, lo pierdes','gd',kw='aturden',a='up')),
'err4':C(chip('4 · Perseguir arcos por la espalda','ko',kw='cuarto',fs=22),chip('Córtales el camino','ok',kw='camino',a='up')),
'vs1':C(big2('¿Contra qué armas <span class="r">sufre</span>?',kw='armas'),chip('Duelos en solitario · último mes · igual poder de objeto · albionfreemarket.com','bl',kw='segun',fs=12,a='up'),R(vs('T8_2H_HAMMER_CRYSTAL','Martillo Relámpago','34 %','lose',kw='relampago'),vs('T8_2H_SKULLORB_HELL','Calavera maldita','34 %','lose',kw='calavera'),vs('T8_2H_HAMMER_UNDEAD','Martillo de la tumba','37 %','lose',kw='tumba'),vs('T8_2H_TRIDENT_UNDEAD','Lanza de trinidad','37 %','lose',kw='trinidad'),vs('T8_MAIN_SPEAR_KEEPER','Lanza de garza','39 %','lose',kw='garza'),nw=True)),
'vs2':C(R(chip('Armas pesadas o de lanza','ko',kw='pesadas'),chip('Te frenan','ko',kw='frenan'),chip('34 - 40 % de victorias','gd',kw='casi'))),
'vs3':C(big2('Les <span class="v">ganan</span> a...',kw='cambio'),R(vs('T8_2H_BOW_HELL','Arco de lamentaciones','69 %','win',kw='lamentaciones'),vs('T8_2H_LONGBOW','Arco largo','63 %','win',kw='largo'),vs('T8_2H_KNUCKLES_SET3','Guanteletes de púas','63 %','win',kw='guanteletes'),vs('T8_2H_SHAPESHIFTER_MORGANA','Luna sangrienta','63 %','win',kw='luna'),vs('T8_2H_AXE','Gran hacha','62 %','win',kw='gran'),vs('T8_2H_BOW_AVALON','Perforador de niebla','61 %','win',kw='perforador'),nw=True)),
'vs4':C(chip('No pelees de frente','ko',kw='pelees',fs=24),chip('Ciclón: rodéalos','bl',kw='ciclon',a='up'),chip('Remolino: aguanta su golpe fuerte','ok',kw='remolino',a='up')),
'fin1':C(big('La más sencilla: <span class="g">SOLITARIO</span>',kw='sencilla',c='big2'),R(item(HH,'','',kw='piezas',size=80),item(MJ,'','',kw='',size=80),item(ASH,'','',kw='',size=80)),chip('Suscríbete a RediekYT','ko',kw='suscribete',a='up')),
'fin2':C(big2('¿Qué arma <span class="g">analizo</span> después?',kw='arma'),chip('Déjalo en los comentarios','gd',kw='comentarios',fs=22,a='up'),chip('SUSCRÍBETE a RediekYT','ko',kw='suscribete',fs=26)),
}
def PG(title,items,note):return {'title':title,'items':items,'note':note}
PANEL={
'pvp':PG('PvP EN SOLITARIO',[[WEP,'ARMA'],['Heroic Strike','Q',1],['Blade Cyclone','W',1],['Spinning Blades','E',1],[HH,'CABEZA'],[MJ,'PECHO'],[ASH,'BOTAS'],[SMU,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'pve':PG('GRUPO PEQUEÑO',[[WEP,'ARMA'],['Heroic Cleave','Q',1],['Interrupt','W',1],['Spinning Blades','E',1],[FIEND,'CABEZA'],[MJ,'PECHO'],[ASH,'BOTAS'],[THE,'CAPA'],['T8_MEAL_STEW','COMIDA'],['T7_POTION_REVIVE','POCIÓN']],'Amarilla y roja con nivel 4-5'),
'esc':PG('SUPERVIVENCIA',[[WEP,'ARMA'],['Heroic Strike','Q',1],['Parry Strike','W',1],['Spinning Blades','E',1],[HH,'CABEZA'],[MJ,'PECHO'],[ASH,'BOTAS'],[SMU,'CAPA'],['T7_MEAL_OMELETTE','COMIDA'],['T6_POTION_HEAL','POCIÓN']],'Roja 4-5<br>Nieblas 6'),
'base':PG('DOS ESPADAS',[[WEP,'ARMA'],['Heroic Strike','Q',1],['Blade Cyclone','W',1],['Spinning Blades','E',1]],'E: inmune mientras giras'),
}
MINI=dict(c1='#6a1020',c2='#2a0610',g='rgba(255,70,90,.55)',top='3 BUILDS · SOLO · GRUPO · SUPERVIVENCIA',weapon=WEP,
 left=[('SPELL_Heroic_Strike','ENTRA','#ff6b6b'),('SPELL_Blade_Cyclone','MUEVE','#6fc3ff')],
 right=[('SPELL_Spinning_Blades','INMUNE','#ffd23f'),('SPELL_Deep_Cuts','SANGRA','#ff4f6e')],
 text='INMUNE <span>Y LETAL</span>',fs=128)
PUB=dict(title='INMUNE Y LETAL ⚔️ | Dos espadas: 3 Builds PvP, Grupo y Supervivencia | Albion Online',
 desc='Las Dos espadas te hacen inmune con Remolino de hojas y te mueven con Ciclón de cuchillas. Te enseño 3 builds (PvP en solitario, grupo pequeño y supervivencia), el combo, los errores más comunes y contra qué armas ganas o pierdes.',
 base='Cómo funcionan las Dos espadas',pvp='PvP en solitario',pve='PvP en grupo pequeño',esc='Supervivencia',
 fuentes='datos del juego (ao-bin-dumps) y albionfreemarket.com (equipo más usado y duelos en solitario); las variantes de grupo y supervivencia son adaptaciones',
 tags='#AlbionOnline #Albion #BuildAlbion #DosEspadas #AlbionPvP #GuiaAlbion')

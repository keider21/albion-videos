# Niveles de desbloqueo y energía: Guantes de peleador

Fuente principal: datos del juego, https://github.com/ao-data/ao-bin-dumps (volcado del 26-nov-2026): `achievements.json` (plantilla COMBAT_BASE), `items.json`, `spells.json`, `characters.json`.
Coincide con fragmentos de buscador de https://wiki.albiononline.com/wiki/Mastery (todas las habilidades al nivel 85; T5 al 10), https://wiki.albiononline.com/wiki/Sword (Weakening al 6) y https://www.albioncodex.com/guides/albion-online-destiny-board-planning (tiers al 10, 30, 60 y 100). La wiki dio 403 al abrirla: no se leyó entera.

## Regla general (todas las armas con plantilla COMBAT_BASE)
El nivel es el de la MAESTRÍA del arma en el Tablero del Destino (nodo de los guantes de guerra), no el de la especialización.
En los guantes, las habilidades son las mismas de T4 a T8: subir el tier del arma no abre habilidades. En T3 hay menos.

| Para equipar | T4 | T5 | T6 | T7 | T8 |
|---|---|---|---|---|---|
| Nivel de maestría | 1 | 10 | 30 | 60 | 100 |

Etiqueta `@tag` del hechizo en items.json -> nivel: sin etiqueta = desde el principio, C=3, B=6, D=15, E=20, F=40, G=50, H=70, I=85.
(La etiqueta A, la de la E, no tiene nivel asignado y el hechizo figura como desbloqueado de serie.)

## Guantes de peleador
| Habilidad | Ranura | Nivel | Energía | Recarga |
|---|---|---|---|---|
| Crear apertura | Q | desde el principio | 1,2 | - |
| Salto de dragón | Q | desde el principio | 3 | 4 s |
| Pasos veloces | Q | 15 | 3 | 2 s |
| Onda de choque | Q | 70 | 4 | 3,5 s |
| Triple patada | W | desde el principio | 11 | 18 s |
| Golpe de revés | W | 3 | 10 % de la barra | 15 s |
| Oposición | W | 40 | 9 % de la barra | 15 s |
| Combo devastador | W | 85 | 15 | 12 s |
| Géiser ardiente | E | desde el principio | 15 | 15 s |
| Furia fatal | Pasiva | desde el principio | - | - |
| Rabia | Pasiva | 6 | - | - |
| Deprisa | Pasiva | 20 | - | - |
| Difícil de atrapar | Pasiva | 50 | - | - |

Las habilidades y pasivas de cabeza, pecho y botas de estas builds no tienen nivel de desbloqueo.

## Qué pide cada variante
- V1 solitario: nivel 85 (Combo devastador) y 20 (Deprisa). Mientras tanto: Golpe de revés (3) y Furia fatal.
- V2 grupo: nivel 70 (Onda de choque) y 50 (Difícil de atrapar). Mientras tanto: Salto de dragón y Furia fatal.
- V3 "barata para empezar": tal como está pide nivel 40 (Oposición) y 15 (Pasos veloces). NO sirve para quien empieza. Propuesta desde nivel 3: Q Salto de dragón, W Golpe de revés (o Triple patada desde el principio), E Géiser ardiente, pasiva Furia fatal. Luego Pasos veloces al 15 y Oposición al 40.
- Arma "de nivel 6 o 7" no es barata para empezar: T6 pide maestría 30 y T7 pide 60. Para empezar, T4; T5 al nivel 10.

## Energía (maná)
Base del personaje: 120 de energía y 1,5 por segundo. El poder de objeto puede escalar los costes fijos: usar las cifras como orientación.
Gasto mínimo de una rotación (una Q + W + E), sobre 120:
- V1: 3 + 15 + 15 = 33, y Espíritu infinito cuesta otro 15 % (18): unos 51, más del 40 % de la barra. Es la que más gasta.
- V2: 4 + 12 + 15 = 31, y Sed de sangre 10: unos 41.
- V3 actual: 3 + 11 + 15 = 29. Con la propuesta: 3 + 12 + 15 = 30.
Conclusión (cálculo, no prueba en partida): en un duelo corto llega; en peleas largas o mazmorras, repetir la Q sin parar vacía la barra.

Consejos que salen de los datos:
- Escudo energizante (cabeza, gratis) absorbe daño Y devuelve parte de la energía que te falta: úsalo con la barra baja, no llena. La Capucha de asesino, la de mercenario y el Hábito de clérigo lo tienen. V3 ya lo lleva.
- Pasiva Eficiencia: -12 % de coste en las túnicas de clérigo y de erudito, -6 % en el Hábito de clérigo. Es el cambio si te quedas sin energía, a costa de Agresión.
- Regeneración extra de energía del pecho: clérigo 14 %, erudito 12 %, chaqueta de mercenario 6 %.
- Existe la Poción de energía (T2, T4 y T6), pero ocupa el sitio de la de veneno o curación.

## Otras correcciones al guion
- Géiser ardiente, si golpea al menos a un enemigo, REINICIA la recarga de la Q. Falta en el guion y es clave: acierta la E y vuelve a usar Salto de dragón.
- Meditación no reinicia de golpe: acelera la recarga mientras te quedas quieto canalizando, hasta 3 s. Úsala cuando no te puedan pegar.
- Espíritu infinito: ventana de 1,5 s; si recibes daño en ella, eres inmune 3 s y tu daño sube un 20 %. Se usa justo antes del golpe, no después.

## Guías consultadas (builds, no texto)
- https://metabattle.com/albion/Brawler_Gloves_Solo_PvP_Build (editada en julio de 2025; dice estar al día para el parche del 3-sep-2025). Combo: Salto de dragón x3, poción de veneno, Corte veloz, Combo devastador, Géiser ardiente, Espíritu infinito, Meditación. Consejo: fuerza que el rival gaste su Espíritu infinito antes de canalizar Meditación. Alternativas: botas de Hellion y poción de curación mayor.
- https://haplogamingchef.blogspot.com/2026/02/albion-online-high-mobility-brawler-gloves-playstyle-guide.html (blog, menos fiable). Consejos: mete 1 o 2 básicos entre habilidades para mantener Deprisa; veneno justo antes del burst; Túnica de mago como alternativa.
- Ninguna de las dos habla de energía ni de niveles.

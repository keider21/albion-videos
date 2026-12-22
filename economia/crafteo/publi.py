import json
T=json.load(open('tiempos.json'));f=lambda i:'%d:%02d'%divmod(int(T[i][0]),60)
C=[('0:00','¿Ganas o pierdes?')]+[(f(i),n) for i,n in (('serie','La C de CRAFT'),('base_refinar','Lo básico: refinar, craftear y desbloquear'),('p1','Paso 1: qué fabricar'),('p2','Paso 2: el coste real'),('p3','Paso 3: la ciudad y la devolución'),('p4','Paso 4: el foco'),('p5','Paso 5: dónde vender'),('cuenta','La cuenta completa'),('diarios','El extra: los diarios'),('errores','4 errores que cuestan plata'),('plan','Si empiezas hoy'))]
open('publicacion.md','w').write(f'''# Publicación (YouTube, largo)

## Título
DEJA DE PERDER PLATA CRAFTEANDO 🔨 | Guía de Crafteo en 5 Pasos: la C de CRAFT | Albion Online

## Descripción
La misma túnica te puede hacer perder 1.034 de plata o ganar 1.645: todo depende de dónde la fabricas y dónde la vendes. En este vídeo te enseño a hacer la cuenta antes de craftear, en 5 pasos: qué fabricar, cuánto cuesta de verdad, en qué ciudad, si usar foco y dónde vender. Sirve con Premium y sin Premium.

Este es el primer vídeo de la serie del camino CRAFT: Crafteo, Reventa, Agricultura, Farmeo y Transporte.

⏱️ Capítulos
{chr(10).join(a+' '+b for a,b in C)}

📊 Precios medios de Europa del 14 al 21 de diciembre de 2026 (Albion Online Data). Cambian cada día y en cada servidor: haz tu propia cuenta.
Bonos, foco, impuestos y tasas: datos del juego (ao-bin-dumps). Guía de referencia: "Cómo craftear en Albion Online" de JackFyah.
Imágenes oficiales de Albion Online © Sandbox Interactive. Contenido no oficial.

📲 Sigue el canal de RediekYT Albion Online en WhatsApp: https://whatsapp.com/channel/0029VbEMxdk4inokjimMIr0C

💬 ¿Qué camino hago después: Reventa, Agricultura, Farmeo o Transporte?

#AlbionOnline #Albion #Crafteo

## Etiquetas
albion online, albion online español, crafteo albion online, como craftear en albion online, guia crafteo albion, ganar plata albion online, silver albion online, foco albion online, devolucion de recursos albion, mercado negro albion, caerleon, albion sin premium, bonos de ciudad albion, economia albion online, diarios albion online, albion online principiantes, albion 2026

## Comentario fijado
¿Qué camino quieres que haga después: Reventa, Agricultura, Farmeo o Transporte? Te leo 👇
''')

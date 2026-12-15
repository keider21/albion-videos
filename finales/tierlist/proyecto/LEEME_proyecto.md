# Proyecto tier list v2 (120 armas, sin audio)
- gen.py (semilla 20261214) lee data.json + builds.json + build_names.json y escribe orden.json, cfg.json (textos y tiempos), spec.json (escenas), tier.html, guion.txt y publicacion_tier_list.md.
- cfg.json: "words" (cada palabra con inicio s y fin e en segundos, y su linea) y "lines" (inicio/fin de cada linea del guion). Para poner voz hay que rehacer esos tiempos con el TTS y volver a render.
- render.js (Edge/playwright-core, 960x540 x2, 30 fps) pinta tier.html cuadro a cuadro con window.render(t) y ffmpeg libx264 crf 28; render_all.sh lo hace en 3 trozos paralelos (~25 min) y los une.
- Los subtitulos estan QUEMADOS en la imagen (los pinta tier.html desde cfg.json); para separarlos, quitar el bloque de #sub o poner un flag.
- Faltan a proposito (no se suben): ico/<ID>.png (render.albiononline.com/v1/item/<ID>.png?size=217), ref/*.jpg|jpeg (fondos de la biblioteca de Albion: pvp_combate, mazmorra_oscura, corr_07, pvp_grupo, corr_02, dragon, mapa_mundo) y motor_largo.html solo aporta el CSS.
- scrape2.js / duelos.js: datos de albionfreemarket.com (tier list Americas solo y /builds/weapons/<arma>).

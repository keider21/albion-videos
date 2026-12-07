# python3 pub.py <carpeta_arma> -> publicacion.md (título, descripción con capítulos, hashtags)
import sys,os,json,importlib.util
H=os.path.abspath(sys.argv[1]);sp=importlib.util.spec_from_file_location('spec',H+'/spec.py');S=importlib.util.module_from_spec(sp);sp.loader.exec_module(S)
P=S.PUB;cap=dict(json.load(open(H+'/capitulos.json')))
fmt=lambda s:'%d:%02d'%(int(s//60),int(s%60))
names={'hook':'Intro','base':P['base'],'pvp':'Variante 1: '+P['pvp'],'pve':'Variante 2: '+P['pve'],'esc':'Variante 3: '+P['esc'],'err':'Errores comunes','vs':'Contra qué armas ganas y pierdes','fin':'Resumen'}
chs='\n'.join(f"{fmt(0 if k=='hook' else cap[k])} {names[k]}" for k in names if k in cap)
txt=f"""# Publicación (pendiente de tu OK)

**Título:** {P['title']}

**Descripción:**
{P['desc']}

⏱️ Capítulos
{chs}

Fuentes: datos del juego (ao-bin-dumps), {P['fuentes']} y albionfreemarket.com (duelos en solitario, últimos 28 días, a igual poder de objeto).
Música: original, generada para el canal.
Albion Online es marca de Sandbox Interactive. Contenido no oficial.

💬 ¿Qué arma quieres que analice en el próximo vídeo largo?

{P['tags']}
"""
open(H+'/publicacion.md','w',encoding='utf8').write(txt);print(txt)

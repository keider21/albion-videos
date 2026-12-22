# python3 pub.py <carpeta_arma> -> publicacion.md (título, descripción con capítulos, hashtags)
import sys,os,json,importlib.util
H=os.path.abspath(sys.argv[1]);sp=importlib.util.spec_from_file_location('spec',H+'/spec.py');S=importlib.util.module_from_spec(sp);sp.loader.exec_module(S)
P=S.PUB;cap=dict(json.load(open(H+'/capitulos.json')))
OFF=float(os.environ.get('OFF','1'))  # 1 s de miniatura al inicio del vídeo
fmt=lambda s:'%d:%02d'%(int((s+OFF)//60),int((s+OFF)%60))
names={'hook':'Intro','base':P['base'],'pvp':'Variante 1: '+P['pvp'],'pve':'Variante 2: '+P['pve'],'esc':'Variante 3: '+P['esc'],'err':'Errores comunes','vs':'Contra qué armas ganas y pierdes','fin':'Resumen'}
chs='\n'.join(f"{'0:00' if k=='hook' else fmt(cap[k])} {names[k]}" for k in names if k in cap)
txt=f"""# Publicación (pendiente de tu OK)

**Título:** {P['title']}

**Descripción:**
{P['desc']}

⏱️ Capítulos
{chs}

Fuentes: {P['fuentes']}.
Música: original, generada para el canal.
Albion Online es marca de Sandbox Interactive. Contenido no oficial.

💬 ¿Qué arma quieres que analice en el próximo vídeo largo?

{P['tags']}
"""
open(H+'/publicacion.md','w',encoding='utf8').write(txt);print(txt)

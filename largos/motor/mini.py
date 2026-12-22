# python3 mini.py <carpeta_arma>  -> miniatura.png (1280x720). Usa MINI en spec.py
import sys,os,json,importlib.util,subprocess
H=os.path.abspath(sys.argv[1]);sp=importlib.util.spec_from_file_location('spec',H+'/spec.py');S=importlib.util.module_from_spec(sp);sp.loader.exec_module(S)
M=S.MINI
side=lambda cls,items:'<div class="side %s">%s</div>'%(cls,''.join('<div class="b"><img src="ico/%s.png" style="border-color:%s;%s">%s</div>'%(i,c,'border-radius:50%' if i.startswith('SPELL_') else '',t) for i,t,c in items))
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1280px;height:720px;overflow:hidden;font-family:Inter,'Segoe UI',sans-serif;background:radial-gradient(circle at 50% 45%,{M['c1']} 0%,{M['c2']} 50%,#07040a 85%);color:#fff;position:relative}}
.bgi{{position:absolute;inset:0;background:url(ref/{M.get('bg','pvp_combate.jpg')}) center/cover;filter:brightness(.28) blur(3px);opacity:.8}}
.glow{{position:absolute;left:50%;top:40px;width:470px;height:470px;margin-left:-235px;border-radius:50%;background:radial-gradient(circle,{M['g']} 0%,transparent 70%)}}
.wep{{position:absolute;left:50%;top:60px;width:430px;margin-left:-215px;filter:drop-shadow(0 0 30px {M['g']}) drop-shadow(0 20px 30px #000)}}
.t{{position:absolute;left:0;right:0;bottom:36px;text-align:center;font-weight:900;font-size:{M.get('fs',128)}px;letter-spacing:-3px;line-height:1;text-shadow:0 8px 0 #000,0 0 40px #000;-webkit-text-stroke:3px #000}}
.t span{{color:#ffd23f}}
.side{{position:absolute;top:120px;display:flex;flex-direction:column;gap:22px}}
.b{{display:flex;align-items:center;gap:14px;font-weight:900;font-size:40px;text-shadow:0 4px 0 #000;-webkit-text-stroke:1.5px #000}}
.b img{{width:110px;height:110px;border-radius:22px;border:5px solid;background:#1e0810;box-shadow:0 10px 30px #000}}
.l{{left:40px}}.r{{right:40px;align-items:flex-end}}.r .b{{flex-direction:row-reverse}}
.top{{position:absolute;top:18px;left:0;right:0;text-align:center;font-weight:900;font-size:34px;letter-spacing:4px;color:#ffe3c0;text-shadow:0 3px 0 #000}}
</style></head><body><div class="bgi"></div><div class="glow"></div>
<div class="top">{M['top']}</div>
<img class="wep" src="ico/{M['weapon']}.png">
{side('l',M['left'])}{side('r',M['right'])}
<div class="t">{M['text']}</div>
</body></html>'''
open(H+'/mini.html','w',encoding='utf8').write(html)
js=f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1280,height:720}}}});await p.goto('file://{H}/mini.html');await p.waitForTimeout(800);await p.screenshot({{path:'{H}/miniatura.png'}});await b.close()}})()"
open('/tmp/mini_shot.js','w').write(js);subprocess.run(['node','/tmp/mini_shot.js'],check=True);print('ok')

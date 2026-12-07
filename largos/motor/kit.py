# Constructores de escenas (JSON) para el motor largo.html
def R(*c,nw=False): return {'t':'row','c':list(c),'nw':nw}
def C(*c): return {'t':'col','c':list(c)}
def item(id,name='',sub='',kw=None,size=110): return {'t':'item','id':id,'name':name,'sub':sub,'kw':kw,'size':size}
def spell(n,txt,cls='ko',kw=None): return {'t':'spell','n':n,'txt':txt,'cls':cls,'kw':kw}
def chip(txt,cls='gd',kw=None,fs=18,a='stamp'): return {'t':'chip','txt':txt,'cls':cls,'kw':kw,'fs':fs,'a':a}
def big(html,kw=None,a='stamp',c='big'): return {'t':'big','html':html,'kw':kw,'a':a,'c':c}
def big2(html,kw=None,a='stamp'): return big(html,kw,a,'big2')
def bigsp(n,cap,kw=None): return {'t':'bigsp','n':n,'cap':cap,'kw':kw}
def keys(arr,kw=''): return {'t':'keys','arr':arr,'kw':kw}   # arr: (letra,spell,etiqueta,kw)
def zone(z,mark,txt,kw=None): return {'t':'zone','z':z,'mark':mark,'txt':txt,'kw':kw}
def vs(id,name,pc,cls,kw=None): return {'t':'vs','id':id,'name':name,'pc':pc,'cls':cls,'kw':kw}
OK='<span class="v">SÍ</span>'
SEC_PVP=('pvp','VARIANTE 1 · <b>PvP</b>','pvp_combate.jpg',0,['#ff6b6b','#b3122e','rgba(220,30,60,.35)'],'PVP')
SEC_PVE=('pve','VARIANTE 2 · <b>FAMA / PvE</b>','mazmorra_oscura.jpg',140,['#ffd36b','#b8860b','rgba(230,170,40,.35)'],'FAMA')
SEC_ESC=('esc','VARIANTE 3 · <b>ESCAPE</b>','mapa_mundo.jpg',200,['#6fc3ff','#1d5fa8','rgba(60,140,230,.35)'],'ESCAPE')
SEC_INTRO=('hook','INTRO','pvp_combate.jpg',20,['#ff9a6b','#b34512','rgba(230,100,30,.35)'],'INTRO')
SEC_BASE=('base','CÓMO FUNCIONA','corr_07.jpeg',-30,['#c78bff','#5a1fa8','rgba(140,70,230,.35)'],'BASE')
SEC_ERR=('err','ERRORES Y COUNTERS','pvp_grupo.jpg',60,['#7ff0b0','#1d8a55','rgba(50,200,120,.3)'],'ERRORES')
SEC_VS=('vs','CONTRA QUÉ ARMAS','pvp_grupo.jpg',300,['#ff8fd0','#a81d6a','rgba(230,60,150,.35)'],'ARMAS')
SEC_FIN=('fin','RESUMEN','mapa_mundo.jpg',100,['#ffe08a','#a87a1d','rgba(230,190,60,.35)'],'FIN')
SECTIONS=[SEC_INTRO,SEC_BASE,SEC_PVP,SEC_PVE,SEC_ESC,SEC_ERR,SEC_VS,SEC_FIN]

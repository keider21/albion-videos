import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor'))
from kit import *
WEP='T8_2H_CLAYMORE'
BRAND='ALBION ONLINE · REDIEKYT'
LINES=[("fin1","Si esto te sirvió, suscríbete a RediekYT: cada semana desglosamos un arma completa así."),]
SECTIONS=[list(s) for s in SECTIONS]
SCENES={'fin1':C(big2('¿Te sirvió? <span class="g">SUSCRÍBETE</span>',kw='sirvio'),chip('a RediekYT','ko',kw='rediekyt',fs=34),chip('Cada semana, un arma completa','gd',kw='semana',a='up'))}
PANEL={'fin':{'title':'REDIEKYT','items':[[WEP,'ARMA']],'note':'Suscríbete<br>Cada semana, un arma'}}
MINI={}
PUB={}

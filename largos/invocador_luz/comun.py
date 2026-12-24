# dibujos comunes al largo y al Short
def pinta_cargas():
    for n,on in (('carga_on',1),('carga_off',0)):
        S=4;z=60*S;im=Image.new('RGBA',(z,z),(0,0,0,0));d=ImageDraw.Draw(im);c=z//2
        if on:
            for r in range(30,0,-1): d.ellipse([c-r*S,c-r*S,c+r*S,c+r*S],fill=(255,190+int((30-r)*1.8),60+int((30-r)*5),min(255,int((30-r)*7))))
        p=lambda k:[(c,c-k*S),(c+k*S*.8,c),(c,c+k*S),(c-k*S*.8,c)]
        d.polygon(p(24),fill=(214,172,86,255));d.polygon(p(20),fill=(255,226,120,255) if on else (30,24,30,255))
        if on: d.polygon(p(11),fill=(255,250,225,255))
        im.resize((180,180),Image.LANCZOS).save(f'{M}/{n}.png');hechos.add(n+'.png')
def barra(n,w,h,c):
    im=Image.new('RGBA',(w*2,h*2),(0,0,0,0));ImageDraw.Draw(im).rounded_rectangle([0,0,w*2-1,h*2-1],h//2,fill=rgb(c)+(255,),outline=(20,14,16,255),width=3);im.save(f'{M}/{n}.png');hechos.add(n+'.png');return n+'.png'
def cargas(x,y,s,a,E,ts,paso=None):
    """cinco cargas; ts = instantes en que se encienden"""
    paso=paso or s+6
    for k in range(5):
        on=ts[k] if k<len(ts) else None
        if on is None or on>a: img('carga_off.png',a,on or E,x+k*paso,y,s,5)
        if on is not None: img('carga_on.png',max(on,a),E,x+k*paso,y,s,6,entrada='golpe',dur=.3,late=.05);on>a and son('pop',on,.35)
def gasta(x,y,s,a,E,quita,paso=None):
    """empieza con cinco y se apagan en los instantes quita"""
    paso=paso or s+6
    for k in range(5):
        j=4-k;f=quita[j] if j<len(quita) else None
        if not f or f>a: img('carga_on.png',a,f or E,x+k*paso,y,s,6,entrada='golpe',dur=.3)
        if f: img('carga_off.png',f,E,x+k*paso,y,s,5,entrada='fundido',dur=.2)

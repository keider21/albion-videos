# Traduce al español los rótulos ingleses de las capturas oficiales (borra el texto y escribe encima)
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
R='/home/user/r/facciones/refs/'
FT=[f for f in ('/tmp/fuente.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf')]
import os
FT=next(f for f in FT if os.path.exists(f))
# archivo: [(caja x0,y0,x1,y1, texto, tamaño)]
T={'arca_armas':[(128,294,330,390,'Arca de\narmas',38)],
'campamento_faccion_2':[(4,66,250,140,'Campamento\nmediano',30),(425,50,680,128,'Campamento\npequeño',30)],
'campana_rangos':[(95,4,290,82,'Resumen de\ncampaña',28),(480,4,680,82,'Resumen\npersonal',28),(375,378,620,432,'Informe semanal',26)],
'carreta_transporte':[(574,60,800,160,'Transporte\nde Facción',34),(250,272,500,370,'Menú de\ndestinos',36)],
'cofre_campamento':[(105,322,235,378,'Cofre',38),(355,232,670,335,'Progreso del\ncampamento',34)],
'cofre_campamento_2':[(605,80,800,195,'Cofre de\nfacción',36)],
'horas_asedio':[(385,245,640,410,'Horas de\nasedio',54)],
'puesto_avanzado':[(410,170,605,226,'Puestos\navanzados',30)],
'puesto_avanzado_2':[(565,105,755,205,'Aro de\nprogreso',36)],
'asedio_fortaleza_2':[(40,275,330,435,'Defensa de\nla fortaleza',46)],
'tienda_faccion':[(238,50,510,90,'Tu rango y tus puntos',20),(262,116,385,154,'Objetos',20),(178,196,305,234,'Precio en puntos',20),(240,362,455,402,'Reputación necesaria',20)]}
for n,L in T.items():
    a=cv2.imread(R+n+'.jpg');m=np.zeros(a.shape[:2],'uint8')
    for x0,y0,x1,y1,*_ in L:
        s=a[y0:y1,x0:x1].astype(int);b,g,r=s[...,0],s[...,1],s[...,2]
        k=((r>175)&(g>165)&(b>125)&(r-b<95)).astype('uint8')
        m[y0:y1,x0:x1]=cv2.dilate(k,np.ones((9,9),'uint8'))
    o=cv2.inpaint(a,m,5,cv2.INPAINT_TELEA);im=Image.fromarray(o[...,::-1]).resize((1600,round(a.shape[0]*2)),Image.LANCZOS);d=ImageDraw.Draw(im)
    for x0,y0,x1,y1,t,z in L:
        f=ImageFont.truetype(FT,z*2*0.86);d.multiline_text((x0+x1,y0+y1),t,font=f,fill=(250,236,205),anchor='mm',align='center',spacing=6,stroke_width=6,stroke_fill=(20,12,8))
    im.save(f'fuente_img/{n}.jpg',quality=90)

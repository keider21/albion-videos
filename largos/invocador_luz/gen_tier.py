# Proyecto por capas "Tier list 1 contra 1". Uso: python3 gen_tier.py <carpeta>
import guion
src=open('gen_orig.py').read()
exec(src[:src.index('# ---- fondos ----')].replace("'gancho2','resumen','base_consejo','p1_datos','p2_impuesto','sub_mitad','p4_sin','p5_riesgo','cuenta_aviso'","'gancho3','met3','niveles','aviso','sub_mitad','tS','s1b','truco'").replace('else .3)\n',"else 2.8 if i=='resumen' else .3)\n"))
D=json.load(open('congelado.json'));AR={o['es']:o for o in D['armas']}
def tier(w):
    r=int(w+.5);return 'S' if r>=60 else 'A' if r>=55 else 'B' if r>=50 else 'C' if r>=45 else 'D' if r>=40 else 'E'
CT=dict(S='#ff4d3d',A='#ff9a3c',B='#f0c630',C='#4cc46a',D='#4aa3ff',E='#9aa0ae')
pc=lambda o:f"{int(o['wr']+.5)} %"
def arma(n): return 'T8_'+AR[n]['id']
def qn(i,frase,n=0,d=.08):
    """instante en que se dice una frase de una o varias palabras"""
    P=[lim(p[0]) for p in V[i][3]];f=[lim(x) for x in frase.split()]
    h=[k for k in range(len(P)-len(f)+1) if P[k:k+len(f)]==f]
    if len(h)<=n: raise SystemExit(f'no está "{frase}" {n} en {i}: {P}')
    return V[i][2]+V[i][3][h[n]][1]-d
# ---- fondos: siempre combate o el tema de la escena ----
B=[('gancho1','radiant_wilds_28'),('gancho2','into_the_fray_31'),('met1','wild_blood_31'),('met2','crystal_raiders_30'),('niveles','corr_05'),('aviso','into_the_fray_25'),('tE','baston_14'),('f_daga2','into_the_fray_31'),('tD','wild_blood_32'),('f_maldito','baston_15'),('tC1','crystal_raiders_31'),('tC2','baston_14'),('f_igneo','corr_05'),('f_warbow','radiant_wilds_28'),('tB','wild_blood_30'),('f_dos','into_the_fray_31'),('sub_mitad','crystal_raiders_30'),('tA1','wild_blood_32'),('tA2','crystal_raiders_31'),('f_clay','radiant_wilds_28'),('f_garza','into_the_fray_31'),('tS','corr_05'),('s9','radiant_wilds_28'),('s8','wild_blood_24'),('s7','into_the_fray_31'),('s6','wild_blood_30'),('s5','baston_15'),('s4','crystal_raiders_30'),('s3','baston_14'),('s2','corr_01'),('s1','wild_blood_25'),('server','realm_divided_27'),('barato','crystal_raiders_31'),('truco','crystal_raiders_30'),('resumen','corr_05'),('cierre','radiant_wilds_28'),('cierre_sub','into_the_fray_31')]
for k,(i,n) in enumerate(B):
    p=f'fuente_img/{n}.jpeg';a=V[i][0] if k else 0;b=V[B[k+1][0]][0]+.6 if k+1<len(B) else TOTAL
    if n+'.jpeg' not in hechos: shutil.copy(p,M);hechos.add(n+'.jpeg')
    im=Image.open(p);w=1040;h=w*im.height/im.width
    if h<590: w=round(590*im.width/im.height);h=590
    img(n+'.jpeg',a,min(b,TOTAL),-(w-960)//2,-round((h-540)/2),w,0,brillo=36,sat=95,entrada='fundido',dur=.6,zoomlento=.05,pan=40 if k%2 else -40)
def png(n,arr): Image.fromarray(arr).save(f'{M}/{n}.png');hechos.add(n+'.png')
band=np.zeros((90,960,4),'uint8');band[...,3]=(np.minimum(1,np.arange(90)/55)*190).astype('uint8')[:,None];png('banda',band);img('banda.png',1,TOTAL,0,450,960,1,entrada='',dur=.1)
Image.new('RGBA',(960,5),(214,172,86,255)).save(M+'/progreso.png');hechos.add('progreso.png');img('progreso.png',0,TOTAL,0,535,960,8,desliza=960)
yy,xx=np.mgrid[0:540,0:960];g=np.clip(1-(((xx-480)/520)**2+((yy-270)/300)**2),0,1)*190
f=np.empty((540,960,4),'uint8');f[...,:3]=(255,214,120);f[...,3]=g;png('destello',f)
if os.path.exists('miniatura.png'): img('miniatura.png',0,1,0,0,960,12,entrada='',dur=.1)
def cab(i,t,tam=36,fl=False):
    S,E=se(i)
    if fl: img('destello.png',S,S+.5,0,0,960,2,salida='fundido',dur=.45);son('impacto',S,.35)
    tit(t,S,E,40,24,880,tam);return S,E
def letra(t,a,b,x,y,l,capa=3):
    caja(a,b,x,y,l,l,CT[t],capa,fill=True,entrada='golpe',dur=.35);tit(t,a,b,x,y+l*.14,l,round(l*.62),False,'#ffffff',capa+1)
def ic(n,a,b,x,y,w,capa=5): return img(arma(n) if n in AR else n,a,b,x,y,w,capa,entrada='golpe',dur=.35,sombra=14)
# ===== GANCHO =====
S,E=se('gancho1');L1='Invocador de luz';o=AR[L1]
caja(S,E,70,90,330,330,CT['S'],3,entrada='golpe',dur=.35);ic(L1,S,E,95,115,280);son('impacto',S,.35)
a=q('gancho1','64');tit('64 DE CADA 100',a,E,420,105,500,48,False,'#ffe08a');txt('duelos parejos ganados',a,E,420,166,500,24);son('pop',a,.5)
a=q('gancho1','1.000');tit('+1.000 MUERTES',a,E,420,220,500,48,False,'#ff6a5c');txt('en uno contra uno',a,E,420,281,500,24);son('pop',a,.5)
a=qn('gancho1','número uno');cajat('NÚMERO 1 DE ALBION',a,E,430,340,480,72,34,CT['S'],4,fill=True,titulo=True);son('impacto',a,.35)
S,E=cab('gancho2','TIER LIST 1 CONTRA 1',50);a=q('gancho2','200.000')
tit('+200.000',a,E,80,120,800,110,False,'#ffe08a');son('impacto',a,.4);txt('batallas de uno contra uno, contadas una por una',a+.3,E,80,256,800,28)
for w,x,c in (('Europa',190,'#4aa3ff'),('Américas',500,VERDE)): a=q('gancho2',w);cajat(w.upper(),a,E,x,326,270,84,34,c,4,fill=True,titulo=True);son('pop',a,.5)
S,E=cab('gancho3','80 ARMAS: BUSCA LA TUYA',42)
for k,t_ in enumerate('EDCBAS'): letra(t_,S+.5+k*.22,E,80+k*138,110,112);son('pop',S+.5+k*.22,.35)
a=qn('gancho3','contra quién gana');cajat('✓  A QUIÉN LE GANA',a,E,70,270,400,80,30,VERDE,4,fill=True);son('pop',a,.45)
a=qn('gancho3','contra quién pierde');cajat('✗  CON QUIÉN PIERDE',a,E,490,270,400,80,30,ROJO,4,fill=True);son('pop',a,.45)
# ===== MÉTODO =====
S,E=cab('met1','SIN AYUDAS',48,True);foto('wild_blood_31',S+.1,E,40,110,500)
for w,t_,c,y,fl in (('ayudas','Muertes con ayudas',ROJO,120,0),('pegó','Alguien más pegó',ROJO,194,0),('curó','Alguien más curó',ROJO,268,0),('solo','SOLO 1 CONTRA 1',VERDE,342,1)):
    a=q('met1',w);cajat(('✓  ' if fl else '✗  ')+t_,a,E,570,y,350,62,24,c,4,fill=bool(fl),entrada='derecha',dur=.35);son('pop',a,.45)
S,E=cab('met2','EL PODER DE OBJETO DECIDE',40)
for k,(n_,ip,c) in enumerate((('T8_ARMOR_PLATE_SET1','1.450',VERDE),('T4_ARMOR_PLATE_SET1','1.100',ROJO))):
    x=70+k*560;caja(S+.3+k*.3,E,x,110,260,250,c,3,entrada='golpe',dur=.35);img(n_,S+.3+k*.3,E,x+50,120,160,5,entrada='golpe',dur=.35,sombra=14);tit(ip,S+.3+k*.3,E,x,284,260,42);txt('poder de objeto',S+.3+k*.3,E,x,330,260,17)
tit('VS',S+.5,E,330,190,300,64,False,'#ffffff');a=q('met2','300');txt('ventaja de más de 300',a,E,330,270,300,20,'#ffe08a')
a=q('met2','97 %');cajat('EL DE MÁS PODER GANA EL 97 %',a,E,130,376,700,66,32,VERDE,5,fill=True);son('impacto',a,.4)
S,E=cab('met3','SOLO DUELOS PAREJOS',44)
for w,big,t_,c,x in (('100','±100','puntos de diferencia, o menos',CRAFT,45),('96.000','≈ 96.000','duelos parejos',VERDE,345),('300','300+','duelos por arma, como mínimo',ORO,645)):
    a=q('met3',w);caja(a,E,x,140,270,220,c,3,entrada='abajo',dur=.35);tit(big,a,E,x,180,270,52,False,'#ffe08a');txt(t_,a,E,x+25,266,220,24);son('pop',a,.5)
# ===== NIVELES =====
S,E=cab('niveles','CÓMO SE LEE',42);a=q('niveles','50 %');b=qn('niveles','de 60')
cajat('50 %  =  MONEDA AL AIRE',a,b,180,200,600,100,40,ORO,4,fill=True);son('pop',a,.5)
for k,(t_,fr,n,r) in enumerate((('S','de 60',0,'60 % o más'),('A','de 55',0,'55 a 59 %'),('B','desde 50',0,'50 a 54 %'),('C','desde 45',0,'45 a 49 %'),('D','desde 40',0,'40 a 44 %'),('E','debajo de 40',0,'menos de 40 %'))):
    a=qn('niveles',fr,n);x=95+(k//3)*400;y=100+k%3*108;letra(t_,a,E,x,y,96);cajat(r,a,E,x+108,y+14,260,68,28,CT[t_],3);son('pop',a,.45)
txt('porcentaje de duelos parejos ganados, redondeado',b,E,40,428,880,16)
S,E=cab('aviso','ABAJO NO ES «MALA»',44)
for w,n_,t_,c,x in (('sola','T8_2H_LONGBOW','Sola, pierde más duelos',ROJO,60),('curar','T8_MAIN_NATURESTAFF','Hecha para curar',VERDE,350),('grupo','T8_2H_BOW_AVALON','Hecha para el grupo',CT['D'],640)):
    a=q('aviso',w);caja(a,E,x,120,260,270,c,3,entrada='abajo',dur=.35);img(n_,a,E,x+50,135,160,5,entrada='golpe',dur=.35,sombra=14,flota=3);txt(t_,a,E,x+10,312,240,24,CLARO,5,True);son('pop',a,.45)
# ===== TABLAS POR NIVEL =====
def tabla(i,t,nombres,cols=5,sub=''):
    S,E=se(i);img('destello.png',S,S+.5,0,0,960,2,salida='fundido',dur=.45);son('impacto',S,.35)
    letra(t,S,E,30,18,72);tit(f'TIER {t}'+sub,S,E,110,30,600,44)
    r={'S':'60 % o más','A':'55 a 59 %','B':'50 a 54 %','C':'45 a 49 %','D':'40 a 44 %','E':'menos de 40 %'}[t];cajat(r,S,E,690,28,240,52,24,CT[t],3)
    filas=-(-len(nombres)//cols);w=(900-(cols-1)*8)//cols;h=(336-(filas-1)*8)//filas
    for k,n in enumerate(nombres):
        o=AR[n];assert tier(o['wr'])==t,(n,o['wr'],t)
        a=qn(i,n);f_=k//cols;m=min(cols,len(nombres)-f_*cols);x=30+(900-m*w-(m-1)*8)//2+(k%cols)*(w+8);y=104+f_*(h+8)
        tam=12 if w<130 else 15;cab_=int((w-12)/(tam*.6));ln=1;ac=0
        for p in n.split():
            if ac and ac+1+len(p)>cab_: ln+=1;ac=len(p)
            else: ac+=len(p)+(ac>0)
        hn=ln*tam*1.15;s=round(min(h-hn-34,w-30,100))
        caja(a,E,x,y,w,h,CT[t],3,entrada='golpe',dur=.3);ic(n,a,E,round(x+(w-s)/2),y+4,s)
        txt(n,a,E,x+5,y+h-28-hn,w-10,tam);txt(pc(o),a,E,x+5,y+h-27,w-10,19,'#ffe08a',6,True);son('pop',a,.4)
tabla('tE','E',['Perforador de niebla','Bastón natural','Gran hacha','Colmillo demoníaco','Arco largo','Arco susurrante','Daga doble','Bastón flamígero','Bastón de luna sangrienta','Crea-reyes'])
tabla('tD','D',['Bastón druida','Hacha de guerra','Ballesta','Patas de oso','Ballesta ligera','Guantes de peleador','Bastón de doble filo','Bastón maldito','Bastón de hielo','Guadaña infernal'])
tabla('tC1','C',['Gemelas asesinas','Hoja Clarent','Maza','Bastón de infortunio','Bastón ígneo','Arco de Badon','Espada tallada','Bastón de brujería','Garras'],sub=' · 1')
tabla('tC2','C',['Espada ancha','Gran bastón natural','Gran bastón ígneo','Brazales de batalla','Daga','Arco de guerra','Concedemuertes','Bastón de monje negro','Sangradora','Arco'],sub=' · 2')
tabla('tB','B',['Dos espadas','Bastón arcano','Bastón de criatura infernal','Martillos de forja','Bastón sagrado','Bastón demoníaco','Lanzasaetas','Invocador oscuro','Bastón salvaje','Lanza','Zarpas osunas','Bastón infernal','Bastón de fuego incontrolable'],7)
tabla('tA1','A',['Claymore','Bastón ártico','Vara','Ballesta pesada','Martillo largo','Manos infernales','Desintegradoras de Luz','Pica','Calavera maldita'],sub=' · 1')
tabla('tA2','A',['Bastón de Caminallamas','Gran martillo','Puños de Avalon','Bastón de maldición de vida','Lanza de garza','Gran bastón de hielo','Brazales de Fuerza Pulsante','Juradores','Bastón de Forjacorteza','Hoja doble fantasma'],sub=' · 2')
# ===== FICHAS: arma + rivales =====
def rival(i,a,E,x,y,n,frac,gana,w=210,h=150):
    c=VERDE if gana else ROJO;caja(a,E,x,y,w,h,c,3,entrada='golpe',dur=.3);tf=26 if h>150 else 20;tn=20 if w>190 and len(n)<19 and h>150 else 16 if w>160 else 13 if w>115 else 12
    s_=round(min(w-16,h-tf-tn*(2.6 if len(n)*tn*.56>w-10 else 1.5)-16));ic(n,a,E,round(x+(w-s_)/2),y+6,s_)
    dos=len(n)*tn*.56>w-10;txt(n,a,E,x+4,y+h-tf-14-tn*1.15*(2 if dos else 1),w-8,tn);txt(frac,a,E,x+4,y+h-tf-10,w-8,tf,'#8ff0a4' if gana else '#ff9a8f',6,True);son('pop',a,.45)
def fila_r(i,l,E,y,h,gana,x0=284,W=640):
    """tira con el rótulo y tarjetas grandes; l: (instante, rival, texto)"""
    if not l: return
    n=len(l);w=min(260 if h>200 else 210,(W-(n-1)*8)//n);T_=n*w+(n-1)*8
    cajat('LE GANA A' if gana else 'PIERDE CON',l[0][0],E,x0,y,max(T_,130),30,16,VERDE if gana else ROJO,4,fill=True)
    for k,(a,r,tx) in enumerate(l): rival(i,a,E,x0+k*(w+8),y+34,r,tx,gana,w,h-34)
def lado(i,n,S,E,x=36,y=104,w=230,h=332,extra=None):
    o=AR[n];t=tier(o['wr']);caja(S,E,x,y,w,h,CT[t],3,entrada='izquierda',dur=.35);img(arma(n),S,E,x+25,y+8,w-50,5,entrada='golpe',dur=.35,sombra=18,flota=4)
    txt(n,S,E,x+6,y+w-32,w-12,21 if len(n)<15 else 17 if len(n)<17 else 16 if len(n)<19 else 14,CLARO,5,True);tit(pc(o),S,E,x+4,y+w+8,w-60,42,False,'#ffe08a');letra(t,S,E,x+w-64,y+w+6,50,4);txt('duelos parejos ganados',S,E,x+4,y+w+64,w-8,15)
def ficha(i,n,items,tam=38,alto=290):
    """items: (frase,n,rival,texto,gana)"""
    S,E=cab(i,n.upper(),tam);lado(i,n,S,E)
    g=[z for z in items if z[4]];p=[z for z in items if not z[4]]
    G_,P_=[[(qn(i,fr,m),r,tx) for fr,m,r,tx,ok in l] for l in (g,p)]
    if g and p: fila_r(i,G_,E,104,162,1);fila_r(i,P_,E,274,162,0)
    else: fila_r(i,G_ or P_,E,104,alto,bool(g))
    return S,E
ficha('f_largo','Arco largo',[('Lanza de trinidad',0,'Lanza de trinidad','9 de 10',0),('Claymore',0,'Claymore','8 de 10',0)])
ficha('f_daga2','Daga doble',[('Concedemuertes',0,'Concedemuertes','3 de 4',0),('Lanza',0,'Lanza','3 de 4',0)])
S,E=ficha('f_hacha','Hacha de guerra',[('Bastón infernal',0,'Bastón infernal','8 de 10',0)],alto=178)
a=q('f_hacha','12.000');cajat('≈ 12.000 muertes: la que más muere',a,E,284,360,640,60,26,ROJO,4,fill=True);son('impacto',a,.35)
a=qn('f_hacha','segunda arma');cajat('2.ª más usada',a,E,284,290,640,58,26,ORO,4);son('pop',a,.4)
S,E=ficha('f_maldito','Bastón maldito',[('Ballesta pesada',0,'Ballesta pesada','48 de 53',0)],alto=178)
a=q('f_maldito','53');cajat('53 duelos parejos',a,E,284,290,640,58,26,ORO,4);a=q('f_maldito','5');cajat('El maldito ganó 5',a,E,284,360,640,60,28,ROJO,4,fill=True);son('impacto',a,.35)
ficha('f_igneo','Bastón ígneo',[('Hachas de guerra',0,'Hacha de guerra','7 de 10',1),('Lanza de trinidad',0,'Lanza de trinidad','7 de 10',0)])
ficha('f_warbow','Arco de guerra',[('la Daga y',0,'Daga','7 de 10',1),('Daga doble',0,'Daga doble','7 de 10',1),('Portador del alba',0,'Portador del alba','7 de 10',0)])
ficha('f_concede','Concedemuertes',[('Gran bastón de hielo',0,'Gran bastón de hielo','7 de 10',0),('Arco Cruzacielos',0,'Arco Cruzacielos','7 de 10',0)])
ficha('f_dos','Dos espadas',[('Arco largo',0,'Arco largo','3 de 4',1),('Sonido equilibrado',0,'Sonido equilibrado','7 de 10',0),('Lanza de trinidad',0,'Lanza de trinidad','7 de 10',0),('Martillo de la tumba',0,'Martillo de la tumba','7 de 10',0)])
S,E=se('f_lanza');tit('LANZA Y LANZASAETAS',S,E,40,24,880,38)
m=qn('f_lanza','con lanzasaetas')
for n,A_,x,rs in (('Lanza',S,36,(('Dagas dobles','Daga doble','3 de 4',1),('Grito gélido','Grito gélido','2 de 3',0))),('Lanzasaetas',m,496,(('Martillo de la tumba','Martillo de la tumba','3 de 4',0),))):
    lado('f_lanza',n,A_,E,x)
    for k,(fr,r,tx,ok) in enumerate(rs):
        a=qn('f_lanza',fr);y=104+k*170;rival('f_lanza',a,E,x+240,y,r,tx,ok,190,162);txt('GANA' if ok else 'PIERDE',a,E,x+244,y+8,56,12,'#8ff0a4' if ok else '#ff9a8f',7,True)
S,E=se('f_clay');tit('VARA Y CLAYMORE',S,E,40,24,880,38);m=qn('f_clay','la claymore')
a=qn('f_clay','vara y')
cajat('Las 10 armas más usadas',S,m,230,90,500,54,26,ORO,4)
for k,n in enumerate(sorted(AR,key=lambda z:-(AR[z]['TK']+AR[z]['TD']))[:10]):
    o=AR[n];t=tier(o['wr']);x=52+(k%5)*174;y=156+(k//5)*146;s_=S+.3+k*.12;caja(s_,m,x,y,160,138,CT[t],3,entrada='golpe',dur=.3);ic(n,s_,m,x+34,y+4,90);txt(n,s_,m,x+4,y+92,152,14);txt(f'Tier {t}',s_,m,x+4,y+110,152,17,'#ffe08a',6,True)
    if n in('Vara','Claymore'): caja(a,m,x,y,160,138,CT[t],2,fill=True,entrada='golpe',dur=.3);son('pop',a,.5)
lado('f_clay','Claymore',m,E)
fila_r('f_clay',[(qn('f_clay',z),z,'8 de 10') for z in ('Arco largo','Bastón maldito','Bastón druida')],E,104,162,1);fila_r('f_clay',[(qn('f_clay','Martillo de la tumba'),'Martillo de la tumba','6 de 10')],E,274,162,0)
ficha('f_vara','Vara',[('Arco largo',0,'Arco largo','8 de 10',1),('Ballesta ligera',0,'Ballesta ligera','3 de 4',1),('Martillo de la tumba',0,'Martillo de la tumba','6 de 10',0)])
S,E=ficha('f_garza','Lanza de garza',[('Lanza de trinidad',0,'Lanza de trinidad','7 de 10',1)],alto=200);a=q('f_garza','respuesta');cajat('LA RESPUESTA A LA TRINIDAD',a-.6,E,284,310,640,70,32,VERDE,4,fill=True);son('impacto',a-.6,.35)
def sus(i):
    S,E=se(i);tit('SUSCRÍBETE',S,E,40,84,640,64);son('impacto',S,.35)
    for w_,n,t_,x in (('suscríbete','suscribirse','Suscríbete',190),('dale','me_gusta','Dale like',390)): a=q(i,w_);caja(a,E,x,176,170,180,CRAFT,3,entrada='golpe',dur=.3);img(n,a,E,x+40,188,90,4,entrada='golpe',dur=.35,late=.05,sombra=14);txt(t_,a,E,x+5,306,160,22);son('pop',a,.5)
    img('keider_avatar_recortado',S+.2,E,660,110,300,2,entrada='derecha',dur=.4,sombra=18);return S,E
sus('sub_mitad')
# ===== TIER S =====
S,E=se('tS');img('destello.png',S,S+.6,0,0,960,2,salida='fundido',dur=.5);son('impacto',S,.5);letra('S',S,E,380,40,200,4);tit('SOLO 9 ARMAS',q('tS','nueve'),E,80,262,800,64);cajat('60 % DE VICTORIAS O MÁS',q('tS','60 %'),E,200,356,560,72,32,CT['S'],4,fill=True)
TS=[('s9','Arco Cruzacielos','Skys_Fury','Furia del Cielo','saltas',(('indetectable','Te vuelves indetectable'),('flechas','Disparas flechas de relámpago')),(('Concedemuertes','7 de 10'),('Hacha de guerra','7 de 10')),(('Lanza','2 de 3'),)),
('s8','Bastón de merodeador','Shadow_Panther_Transformation','Pantera sombría','pantera',(('invisible','Invisible para los jugadores'),('enemigos','Si no hay enemigos cerca')),(('Arco de guerra','7 de 10'),('Hacha de guerra','7 de 10')),()),
('s7','Lanza de trinidad','Spectral_Trident','Tridente espectral','saltas',(('daño','No recibes daño en el aire'),('inmovilizas','Al caer, inmovilizas')),(('Arco largo','9 de 10'),('Hacha de guerra','3 de 4')),(('Lanza de garza','7 de 10'),('Grito gélido','6 de 10'),('Portador del alba','6 de 10'))),
('s6','Grito gélido','Glacial_Prison','Prisión glacial','campo',(('frena','El campo frena al enemigo'),('congelado','Si no sale, queda congelado')),(('Bastón ígneo','2 de 3'),('Arco de guerra','2 de 3')),()),
('s5','Sonido equilibrado','Dark_Sphere','Esfera oscura','esfera',(('daño','Aura pegada: hace daño'),('ralentiza','Y ralentiza')),(('Dos espadas','7 de 10'),),(('Lanza de trinidad','2 de 3'),)),
('s4','Portador del alba','Breakthrough','Ruptura','corres',(('frenar','Nadie te puede frenar'),('mejoras','Le quitas sus mejoras')),(('Arco de guerra','7 de 10'),('Lanza de trinidad','6 de 10')),()),
('s3','Buscador de grial','Soul_Shaker','Agitador de almas','golpea',(('muro','Deja un muro de energía'),('inmovilizado','Quien lo toca, se queda quieto')),(('Arco de guerra','3 de 4'),),()),
('s2','Martillo de la tumba','Grasp_of_the_Undead','Agarrón de muerto viviente','mano',(('aturde','Aturde'),('vida','Baja la vida máxima')),(('Hacha de guerra','3 de 4'),('Dos espadas','7 de 10')),()),
('s1','Invocador de luz','Dawnbird_Transformation','Ave del Alba','ave',(('alto','Ataque alto y mucha energía'),('inmovilizar','En el aire, nadie te inmoviliza')),(),())]
def fs(i,n,sp,hab,w0,ex,g,p):
    S,E=se(i);k=int(i[1]);img('destello.png',S,S+.5,0,0,960,2,salida='fundido',dur=.45);son('impacto',S,.4)
    tit(f'{k} · {n.upper()}',S,E,40,24,880,40 if len(n)<21 else 36);E2=V['s1b'][1] if i=='s1' else E
    lado(i,n,S,E2);a=q(i,w0);solo=not g
    caja(a,E2,284,104,640,150,CRAFT,3,entrada='derecha',dur=.35);img('SPELL_'+sp,a,E2,298,116,126,5,entrada='golpe',dur=.35,sombra=14);son('pop',a,.5)
    txt('E · '+hab,a,E2,436,114,480,24,'#ffe08a',5,True)
    for j,(w,t_) in enumerate(ex): b=q(i,w);cajat(t_,b,E2,440,152+j*48,470,44,20,ORO,4,entrada='derecha',dur=.3);son('pop',b,.35)
    N=len(g)+len(p)
    if N:
        w=min(200,(640-(16 if p else 0)-8*(N-1))//N);x=284
        for l,ok in ((g,1),(p,0)):
            if l: W_l=len(l)*w+(len(l)-1)*8;fila_r(i,[(qn(i,r),r,tx) for r,tx in l],E,262,174,ok,x,W_l);x+=W_l+16
for z in TS: fs(*z)
o=AR['Invocador de luz'];S,E=se('s1');a=q('s1','64 %');cajat('64 % DE VICTORIAS',a,E,284,290,640,84,42,CT['S'],4,fill=True,titulo=True);son('impacto',a,.45)
S,E=se('s1b');tit('1 · INVOCADOR DE LUZ',S,E,40,24,880,40)
b=q('s1b','ningún');fila_r('s1b',[(qn('s1b',r),r,'7 de 10') for r in ('Bastón ígneo','Arco de guerra','Vara')],b,262,174,1)
cajat('NINGÚN ARMA LE GANA\n(con al menos 40 duelos parejos entre las dos)',b,q('s1b','defensa'),284,280,640,110,25,VERDE,4,fill=True);son('impacto',b,.4)
cajat('CUIDADO: defensa baja al transformarte',q('s1b','defensa'),E,284,300,640,80,28,ROJO,4,fill=True);son('pop',q('s1b','defensa'),.5)
# ===== SERVIDOR =====
S,E=cab('server','¿Y EN TU SERVIDOR?',42)
for k,(n,r) in enumerate((('Lanza de trinidad',(('AMÉRICAS','68 %','68 %',0,VERDE),('EUROPA','57 %','57',0,'#4aa3ff'))),('Lanza de garza',(('AMÉRICAS','48 %','48',0,VERDE),('EUROPA','60 %','60',0,'#4aa3ff'))))):
    a=qn('server',n);x=50+k*440;caja(a,E,x,104,420,330,CRAFT,3,entrada='abajo',dur=.35);ic(n,a,E,x+20,116,130);txt(n,a,E,x+150,160,262,23,CLARO,5,True);son('pop',a,.4)
    for j,(s_,t_,w,m,c) in enumerate(r): b=q('server',w,m);caja(b,E,x+16,258+j*86,388,78,c,4,entrada='derecha',dur=.3);txt(s_,b,E,x+26,284+j*86,200,24,CLARO,5,True);tit(t_,b,E,x+230,274+j*86,160,42,False,'#ffe08a');son('pop',b,.45)
# ===== BARATO =====
S,E=cab('barato','¿CON CUÁL EMPIEZO?',42)
a=qn('barato','Invocador de luz');caja(a,E,40,104,210,300,ROJO,3,entrada='golpe',dur=.35);img('T4_2H_SHAPESHIFTER_AVALON',a,E,65,114,160,5,entrada='golpe',dur=.35,sombra=14);txt('Invocador de luz',a,E,45,282,200,18);b=q('barato','100.000');tit('+100.000',b,E,40,318,210,34,False,'#ff9a8f');son('pop',b,.45)
for k,(n,id_,w,p) in enumerate((('Martillo de la tumba','2H_HAMMER_UNDEAD','3.500','≈ 3.500'),('Ballesta pesada','2H_CROSSBOWLARGE','4.000','≈ 4.000'),('Gran bastón de hielo','2H_FROSTSTAFF','5.000','≈ 5.000'))):
    a=qn('barato',n);x=272+k*220;t=tier(AR[n]['wr']);caja(a,E,x,104,210,300,VERDE,3,entrada='golpe',dur=.35);img('T4_'+id_,a,E,x+25,114,160,5,entrada='golpe',dur=.35,sombra=14);txt(n,a,E,x+5,282,200,18);tit(p,q('barato',w),E,x,318,210,34,False,'#6fe08a');letra(t,qn('barato','entre la A'),E,x+158,110,46,6);son('pop',a,.45)
txt('Precio medio en tier 4, servidor de Europa. Mira el de tu servidor.',S+.5,E,40,416,880,17)
# ===== TRUCO =====
S,E=cab('truco','EL TRUCO QUE MÁS GANA',42);a=q('truco','100 a 200')
caja(a,E,60,110,400,290,VERDE,3,entrada='izquierda',dur=.35);tit('+100 a 200',a,E,60,140,400,50,False,'#6fe08a');txt('de poder de objeto',a,E,60,206,400,22);b=q('truco','8 de cada 10');cajat('Ganas casi 8 de 10',b,E,85,280,350,80,30,VERDE,4,fill=True);son('pop',a,.45);son('impacto',b,.35)
a=q('truco','300');caja(a,E,500,110,400,290,ROJO,3,entrada='derecha',dur=.35);tit('−300',a,E,500,140,400,50,False,'#ff9a8f');txt('si el otro te los saca',a,E,500,206,400,22);b=q('truco','pelees');cajat('No pelees: vete',b,E,525,280,350,80,30,ROJO,4,fill=True);son('pop',a,.45);son('impacto',b,.35)
# ===== TABLA COMPLETA =====
W_,H_=1840,860;tb=Image.new('RGBA',(W_,H_),(16,12,20,238));dr=ImageDraw.Draw(tb)
from PIL import ImageFont
import glob
fT=ImageFont.truetype('/tmp/f/tit.ttf',70);fP=ImageFont.truetype('/tmp/f/tit.ttf',21);y=6
FI={t:[n for n in sorted(AR,key=lambda z:-AR[z]['wr']) if tier(AR[n]['wr'])==t] for t in 'SABCDE'}
hh=(H_-12)//6
for t in 'SABCDE':
    dr.rounded_rectangle([6,y+3,110,y+hh-3],12,fill=CT[t]);dr.text((58,y+hh/2),t,font=fT,fill='white',anchor='mm',stroke_width=3,stroke_fill='black');dr.line([6,y+hh,W_-6,y+hh],fill=(214,172,86,255),width=2)
    n_=len(FI[t]);s=min(108,(W_-130)//max(n_,1)-3)
    for k,n in enumerate(FI[t]):
        im=Image.open(f'ico/{arma(n)}.png').convert('RGBA').resize((s,s),Image.LANCZOS);x=122+k*(s+3);tb.alpha_composite(im,(x,y+(hh-s-24)//2));dr.text((x+s/2,y+(hh+s)//2+1),pc(AR[n]),font=fP,fill='#ffe08a',anchor='mm')
    y+=hh
dr.rectangle([0,0,W_-1,H_-1],outline=(214,172,86,255),width=5);tb.save(M+'/tabla.png');tb.save('tabla.png');hechos.add('tabla.png')
S,E=cab('resumen','LAS 80 ARMAS · 1 CONTRA 1',32);son('impacto',S,.35);img('tabla.png',S+.1,E+.0,50,64,860,4,entrada='zoom',dur=.35,sombra=20)
# ===== CIERRE =====
S,E=cab('cierre','¿EN QUÉ TIER QUEDÓ TU ARMA?',38)
for k,t_ in enumerate('SABCDE'): letra(t_,S+.2+k*.12,E,80+k*138,110,112)
img('comentar',qn('cierre','los comentarios'),E,400,250,160,6,entrada='golpe',dur=.35,late=.05)
sus('cierre_sub')
t=0
while t<TOTAL-1: add(tipo='audio',src=media('musica_epica_75s.wav'),ini=t,fin=min(t+59.1,TOTAL),vol=.07,capa=13);t+=57.5
for l in L:
    if l.get('fx') and not l['fx'].get('entrada',1): l['fx'].pop('entrada');l['fx'].pop('dur',None)
L.sort(key=lambda x:x['ini'])
json.dump(L,open(OUT+'/extras.json','w'),ensure_ascii=False,indent=0)
json.dump({'lines':[],'words':[],'total':round(TOTAL,1),'ancho':960,'alto':540},open(OUT+'/cfg.json','w'));open(OUT+'/ajustes.json','w').write('{}')
json.dump({i:[round(v[0],2),round(v[1],2)] for i,v in V.items()},open('tiempos.json','w'),indent=0)
print(len(L),'capas',round(TOTAL,1),'s')

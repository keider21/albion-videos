# Arregla los nombres partidos del largo tierlist_1v1. Uso: python arreglo_largo.py <extras.json>
import json,sys,shutil
p=sys.argv[1];T={'Hacha de guerra':17,'Arco Cruzacielos':17,'Invocador de luz':17,'Bastón de merodeador':14,'Martillo de la tumba':14}
shutil.copy(p,p.replace('extras.json','extras_antes.json'));L=json.load(open(p,encoding='utf-8'));n=0
for l in L:
    if l['tipo']=='texto' and l['w']==218 and l['texto'] in T: l['tam']=T[l['texto']];n+=1
json.dump(L,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=0);print(n,'capas cambiadas (deben ser 5)')

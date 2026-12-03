from fea_edlib import *
B='../bases/'; O='../out/'
K=(33,33,35); BX=(242,234,228)
L=[[('Atualize sua técnica de','mb',K)],
   [('preenchimento labial','mb',K),(' e conheça as','mr',K)],
   [('15 técnicas','mb',K),(' para aplicar já na sua','mr',K)],
   [('próxima consulta, evitando:','mr',K)]]
for fmt,box,x,cap,b0,p in [('feed',(68,502,762,687),93,23,549,38),('story',(92,978,812,1169),117,23,1026,39)]:
    im=Image.open(B+f'ads13_{fmt}.png').convert('RGB')
    fill(im,box,BX)
    for i,l in enumerate(L): line(im,x,b0+i*p,l,cap,'l')
    im.save(O+f'est_jan27_mpl_012_{fmt}.png')

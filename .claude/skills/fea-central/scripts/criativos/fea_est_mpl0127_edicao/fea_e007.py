from fea_edlib import *
B='../bases/'; O='../out/'
LW=(240,240,240); R=(255,19,54)
L=[[('Oportunidade única de ','rb',LW),('aprender','rb',R)],
   [('15 técnicas','rb',R),(' diferenciadas, com planejamento','rb',LW)],
   [('tridimensional, para aplicar já na','rb',LW)],
   [('sua próxima consulta.','rb',LW)]]
for fmt,box,cap,b0,p,cx in [('feed',(160,380,920,560),27,417,42,540),('story',(120,835,960,1045),33,877,50,546)]:
    im=Image.open(B+f'ads15_{fmt}.png').convert('RGB')
    inpaint(im,box,thr=45,dil=5,rad=9)
    for i,l in enumerate(L): line(im,cx,b0+i*p,l,cap,'c')
    im.save(O+f'est_jan27_mpl_007_{fmt}.png')

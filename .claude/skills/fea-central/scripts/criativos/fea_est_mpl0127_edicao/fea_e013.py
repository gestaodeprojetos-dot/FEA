from fea_edlib import *
B='../bases/'; O='../out/'
W=(240,234,228)
T=[('Esta é a sua oportunidade de atualizar sua técnica, com anatomia baseada em ','ml',W),('cadáveres frescos','msb',W),(' e ','ml',W),('técnica tridimensional,','msb',W),(' para aplicar com segurança já na sua próxima consulta.','ml',W)]
LL=[[('Esta é a sua oportunidade de atualizar sua técnica,','ml',W)],[('com anatomia baseada em ','ml',W),('cadáveres frescos','msb',W),(' e','ml',W)],[('técnica tridimensional,','msb',W),(' para aplicar com segurança','ml',W)],[('já na sua próxima consulta.','ml',W)]]
for fmt,box,cap,b0,p,maxw,cx in [('feed',(150,780,935,880),17,797,28,690,540),('story',(95,1328,990,1447),21,1352,37,830,544)]:
    im=Image.open(B+f'ads11_{fmt}.png').convert('RGB')
    inpaint(im,box,thr=60,dil=5,rad=9)
    for i,l in enumerate(LL): line(im,cx,b0+i*p,l,cap,'c')
    im.save(O+f'est_jan27_mpl_013_{fmt}.png')

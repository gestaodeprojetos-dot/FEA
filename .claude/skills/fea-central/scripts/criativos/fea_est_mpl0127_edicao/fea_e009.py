from fea_edlib import *
B='../bases/'; O='../out/'
W=(240,234,228); R=(255,19,54)
for fmt,box,c1,b1,c2,b2,cx in [('feed',(200,550,895,690),66,623,34,682,546),('story',(130,1082,960,1250),80,1170,40,1240,546)]:
    im=Image.open(B+f'ads10_{fmt}.png').convert('RGB')
    inpaint(im,box,thr=60,dil=7,rad=12)
    line(im,cx,b1,[('PARA ','gm',W),('DOMINAR','gm',R)],c1,'c',track=-4)
    line(im,cx,b2,[('O PREENCHIMENTO LABIAL','gm',W)],c2,'c',track=-2)
    im.save(O+f'est_jan27_mpl_009_{fmt}.png')

from fea_edlib import *
B='../bases/'; O='../out/'
CW=(243,238,231)
for fmt,box,r,cap,base in [('feed',(352,896,470,945),465,27,930),('story',(336,1364,463,1416),458,29,1401)]:
    im=Image.open(B+f'ads16_{fmt}.png').convert('RGB')
    inpaint(im,box,thr=40,dil=5,rad=9)
    line(im,r,base,[('Toque','g',CW)],cap,'r')
    im.save(O+f'est_jan27_mpl_001_{fmt}.png')

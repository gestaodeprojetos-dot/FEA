from fea_edlib import *
import sys
B='../bases/'; O='../out/'
RED=(255,19,54); DK=(25,20,23)
fk=sys.argv[1] if len(sys.argv)>1 else 'pj'
for fmt,box,cap,b1,b2,cx in [('feed',(200,385,890,572),57,460,544,546),('story',(180,805,905,1000),61,886,976,546)]:
    im=Image.open(B+f'ads21_{fmt}.png').convert('RGB')
    inpaint(im,box,thr=70,dil=7,rad=12)
    line(im,cx,b1,[('Dia ',fk,DK),('26 de janeiro,',fk,RED)],cap,'c')
    line(im,cx,b2,[('às 20h',fk,RED)],cap,'c')
    im.save(O+f'est_jan27_mpl_006_{fmt}.png')

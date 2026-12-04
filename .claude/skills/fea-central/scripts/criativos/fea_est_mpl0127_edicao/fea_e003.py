from fea_edlib import *
B='../bases/'; O='../out/'
import os; os.makedirs(O,exist_ok=True)
RED=(255,19,54); PK=(255,170,173); W=(255,255,255)
for fmt,box,cap,base in [('feed',(250,703,846,744),20,734),('story',(199,1076,874,1123),23,1111)]:
    im=Image.open(B+f'ads18_{fmt}.png').convert('RGB')
    fill(im,box,RED)
    line(im,(box[0]+box[2])/2,base,[('26 DE JAN ÀS 20H I ','mr',W),('AO VIVO NO ZOOM','mr',PK)],cap,'c',track=0)
    im.save(O+f'est_jan27_mpl_003_{fmt}.png')

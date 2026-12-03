# Arte do ingresso MPL 01/27: troca a data do ingresso da MPL 11/26 (ing_old.png). Uso: python3 fea_mpl0127_ingresso.py Bold 26/01 'Ingresso - MPL 0127.png'
# Rodar na pasta com as artes-base baixadas do Drive. Fontes: variável FEA_FONTS (Montserrat.ttf, Sora.ttf).
import numpy as np, math, sys
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
import os; FD=os.environ.get('FEA_FONTS','fonts/')
wt=sys.argv[1]; new=sys.argv[2]; out=sys.argv[3]
im=Image.open('ing_old.png').convert('RGBA'); a=np.array(im).astype(int)
ang=math.degrees(math.atan2(9,161)); cx,cy=545,612
fill=(218,206,199)
# erase old digits in original space
x0,x1,y0,y1=536,642,582,634
m=a[y0:y1,x0:x1,:3].max(2)<205
m=ndimage.binary_dilation(m,iterations=2)
sub=a[y0:y1,x0:x1].copy(); sub[m,:3]=fill; a[y0:y1,x0:x1]=sub
base=Image.fromarray(a.astype(np.uint8))
# measure cap height for size: digits height 26.5 px
def F(s):
    f=ImageFont.truetype(FD+'Montserrat.ttf',s); f.set_variation_by_name(wt); return f
S=6
for s10 in range(300,500):
    s=s10/10
    bb=F(s*S).getbbox('19/11')
    hh=(F(s*S).getbbox('1')[3]-F(s*S).getbbox('1')[1])/S
    if hh>=26.5: break
f=F(s*S); print('size',s,'w 19/11',(bb[2]-bb[0])/S)
W,H=1080*1,1920
lay=Image.new('RGBA',(400*S,200*S),(0,0,0,0)); d=ImageDraw.Draw(lay)
# deskewed target: ink-left x=543, baseline y=627 (relative to center cx,cy). Place in layer coords with origin offset (ox,oy)=(cx-200, cy-100)
ox,oy=cx-200,cy-100
bbn=f.getbbox(new,anchor='ls')
d.text(((543-ox)*S-bbn[0],(627-oy)*S),new,font=f,fill=(12,12,12,255),anchor='ls')
lay=lay.resize((400,200),Image.LANCZOS)
lay=lay.rotate(ang,resample=Image.BICUBIC,center=(200,100))
base.alpha_composite(lay,(ox,oy))
base.save(out)
base.convert('RGB').crop((400,570,720,690)).resize((960,360),Image.LANCZOS).save(out.replace('.png','_zoom.png'))

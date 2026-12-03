# Imagem de API 05 (Inscrições abertas) MPL 01/27: limpa textos da API 01 da MPL 11/26 (api01_old.png) e escreve o novo texto.
# Rodar na pasta com as artes-base baixadas do Drive. Fontes: variável FEA_FONTS (Montserrat.ttf, Sora.ttf).
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
import os; FD=os.environ.get('FEA_FONTS','fonts/')
im=Image.open('api01_old.png').convert('RGB'); a=np.array(im).astype(np.float32)
bg=np.array([234,219,214],np.float32)
H,W=a.shape[:2]
# mask of logo + texts on the left
mask=np.zeros((H,W),bool)
for x0,x1,y0,y1 in [(60,400,60,250),(80,598,370,484),(76,410,472,562),(76,362,834,984)]:
    r=a[y0:y1,x0:x1]
    d=((r[...,0]-r[...,1])>45)|(r.max(2)<170)
    mask[y0:y1,x0:x1]|=d
mask=ndimage.binary_dilation(mask,iterations=5)
# protect person: don't touch pixels far right of 600 in text bands
keep=(~mask).astype(np.float32)
fill=np.zeros_like(a)
for c in range(3):
    num=cv2.GaussianBlur(a[...,c]*keep,(0,0),25); den=cv2.GaussianBlur(keep,(0,0),25)
    fill[...,c]=num/np.maximum(den,1e-3)
rng=np.random.default_rng(1); noise=rng.normal(0,1.2,a.shape).astype(np.float32)
out=np.where(mask[...,None],fill+noise,a)
img=Image.fromarray(out.clip(0,255).astype(np.uint8))
img.save('api05_clean.png')
def F(s,w='Regular'):
    f=ImageFont.truetype(FD+'Sora.ttf',s); f.set_variation_by_name(w); return f
def draw_tr(d,x,y,t,f,fill,tr):
    for ch in t:
        d.text((x,y),ch,font=f,fill=fill,anchor='ls'); x+=f.getlength(ch)*tr
    return x
d=ImageDraw.Draw(img)
RED=(255,46,75); PINK=(255,85,112); TEAL=(0,50,60)
big=F(88); tr=0.967
# fit width <= 520 for INSCRIÇÕES
s=88
while sum(F(s).getlength(c) for c in 'INSCRIÇÕES')*tr>505: s-=1
big=F(s); print('size',s)
draw_tr(d,84,461,'INSCRIÇÕES',big,RED,tr)
draw_tr(d,84,554,'ABERTAS!',big,PINK,tr)
sm=F(45)
for i,(t,c) in enumerate([('TOQUE NO LINK',RED),('E GARANTA',TEAL),('A SUA VAGA.',TEAL)]):
    draw_tr(d,82,873+i*53,t,sm,c,tr)
img.save('05. Inscrições abertas.png')
img.resize((540,540)).save('api05_s.jpg')

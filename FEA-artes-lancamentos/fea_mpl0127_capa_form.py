# Capa do formulário de pesquisa MPL 01/27 (3200x800): logo da MPL + foto do Dr. (api05_clean.png gerado pelo fea_mpl0127_api05.py).
# Rodar na pasta com as artes-base baixadas do Drive. Fontes: variável FEA_FONTS (Montserrat.ttf, Sora.ttf).
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
W,H=3200,800
src=Image.open('api05_clean.png').convert('RGB')
# fundo: cor do fundo das imagens da masterclass, com leve luz atrás do Dr.
bgc=np.array([234,219,214],np.float32)
yy,xx=np.mgrid[0:H,0:W]
glow=np.exp(-(((xx-2500)/900.0)**2+((yy-250)/600.0)**2))
bg=bgc[None,None,:]+glow[...,None]*np.array([10,12,12],np.float32)
img=Image.fromarray(bg.clip(0,255).astype(np.uint8)).convert('RGBA')
# foto do Dr. (mesma das imagens de API, ensaio de estúdio)
crop=src.crop((470,70,1080,1080)); s=800/crop.height*1.0
crop=crop.resize((int(crop.width*s),int(crop.height*s)),Image.LANCZOS).convert('RGBA')
cw,ch=crop.size
m=np.ones((ch,cw),np.float32)
fe=170
for x in range(fe): m[:,x]*= (x/fe)**1.5
for x in range(fe//2): m[:,cw-1-x]*= ((x)/(fe//2))**1.2
crop.putalpha(Image.fromarray((m*255).astype(np.uint8)))
X=W-cw-260
img.alpha_composite(crop,(X,0))
# fundo à direita da foto: estende com a cor da borda
logo=Image.open('logo.png').convert('RGBA'); lw=1250
l=logo.resize((lw,int(logo.height*lw/logo.width)),Image.LANCZOS)
img.alpha_composite(l,(1150-lw//2,H//2-l.height//2))
img.convert('RGB').save('FEA-capa-formulario-preenchimento-labial.png')
img.convert('RGB').resize((1600,400)).save('form_s.jpg')

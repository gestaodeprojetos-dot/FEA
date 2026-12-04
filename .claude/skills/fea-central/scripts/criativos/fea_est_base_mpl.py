# Tema MPL (Masterclass em Preenchimento Labial): mesmo motor do fea_est_base, acento vermelho e logo MPL
import json,re,numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
from fea_mk_common import cleancut, D
MF='/tmp/claude-0/-home-user-FEA/f6894fde-2d52-509f-b7f2-a41d4e7cfe5c/scratchpad/trab/fonts/Montserrat.ttf'
from fontTools.ttLib import TTFont
_CM=set(TTFont(MF)['cmap'].getBestCmap().keys())
SYM='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def F(sz,w='Regular',txt=None):
  if txt and any(ord(ch) not in _CM for ch in txt if not ch.isspace()):
    return ImageFont.truetype(SYM,int(sz*0.9))
  f=ImageFont.truetype(MF,int(sz)); f.set_variation_by_name(w); return f
G=(255,19,54); WH=(242,243,242); BG=(9,6,7); RED=(226,48,48); YEL=(250,204,21)
import os
LOGO=Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fea_est_mpl0127_edicao','FEA-logo-mpl-dark.png')).convert('RGBA')
def base(W,H,glow=(0.78,0.35)):
  y,x=np.mgrid[0:H,0:W].astype(float)
  cx,cy=glow[0]*W,glow[1]*H; r=np.sqrt((x-cx)**2+(y-cy)**2)/(0.75*max(W,H))
  k=np.clip(1-r,0,1)**2
  a=np.zeros((H,W,3)); 
  for i,(b,g) in enumerate(zip(BG,(52,8,16))): a[...,i]=b+(g-b)*k
  return Image.fromarray(a.astype(np.uint8)).convert('RGBA')
def corner(img):
  W,H=img.size; s=W*0.24
  lay=Image.new('RGBA',img.size,(0,0,0,0)); d=ImageDraw.Draw(lay)
  s=W*0.16
  d.polygon([(W,H-s*1.3),(W,H),(W-s*0.5,H)],fill=(255,19,54,235))
  glow=lay.filter(ImageFilter.GaussianBlur(22)); img.alpha_composite(glow); img.alpha_composite(lay)
  return img
def logo(img,w,x,y,anchor='l'):
  l=LOGO.resize((int(w),int(LOGO.height*w/LOGO.width)),Image.LANCZOS)
  if anchor=='c': x=x-l.width/2
  img.alpha_composite(l,(int(x),int(y))); return y+l.height
# texto rico: lista de (texto, cor, peso)
def layout(segs,size,maxw,lh=1.25):
  words=[]
  for t,c,w in segs:
    for i,p in enumerate(re.split(r'(\s+)',t)):
      if p=='' : continue
      words.append((p,c,w))
  lines=[[]];cw=0
  for p,c,w in words:
    f=F(size,w,p); wl=f.getlength(p)
    if p.isspace():
      if lines[-1]: lines[-1].append((p,c,w,wl)); cw+=wl
      continue
    if cw+wl>maxw and lines[-1]:
      while lines[-1] and lines[-1][-1][0].isspace(): cw-=lines[-1].pop()[3]
      lines.append([]); cw=0
    lines[-1].append((p,c,w,wl)); cw+=wl
  while lines[-1] and lines[-1][-1][0].isspace(): lines[-1].pop()
  return lines
def draw_rich(img,segs,x,y,size,maxw,align='l',lh=1.25):
  d=ImageDraw.Draw(img); lines=layout(segs,size,maxw)
  for ln in lines:
    tw=sum(p[3] for p in ln); xx=x if align=='l' else x-tw/2
    for p,c,w,wl in ln:
      ff=F(size,w,p); d.text((xx,y+(size*0.08 if ff.path==SYM else 0)),p,font=ff,fill=c,anchor='la'); xx+=wl
    y+=size*lh
  return y
def rich_h(segs,size,maxw,lh=1.25): return len(layout(segs,size,maxw))*size*lh
def button(img,text,x,y,size,anchor='l',fill=False,sub=None):
  d=ImageDraw.Draw(img); f=F(size,'Bold'); tw=f.getlength(text)
  fs=F(size*0.85,'Regular'); sw=fs.getlength(sub) if sub else 0
  w=max(tw,sw)+size*2.4; h=size*(2.9 if sub else 2.3)
  if anchor=='c': x=x-w/2
  if fill: d.rounded_rectangle((x,y,x+w,y+h),radius=h/2,fill=G)
  else: d.rounded_rectangle((x,y,x+w,y+h),radius=h/2,outline=G,width=max(2,int(size/9)))
  tc=(255,255,255) if fill else G
  if sub:
    d.text((x+w/2,y+h*0.37),text,font=f,fill=tc,anchor='mm'); d.text((x+w/2,y+h*0.67),sub,font=fs,fill=WH,anchor='mm')
  else: d.text((x+w/2,y+h/2),text,font=f,fill=tc,anchor='mm')
  return y+h
def aovivo(img,x,y,size):
  d=ImageDraw.Draw(img); d.ellipse((x,y+size*0.3,x+size*0.45,y+size*0.75),fill=RED)
  d.text((x+size*0.7,y),'AO VIVO',font=F(size,'SemiBold'),fill=WH)
def person(img,name,h,cx,top,fade=(0.78,0.98),gray=False):
  p=cleancut(name)
  if gray:
    al_=p.getchannel('A'); p=p.convert('L').convert('RGBA'); p.putalpha(al_)
  s=h/p.height; p=p.resize((int(p.width*s),int(p.height*s)),Image.LANCZOS)
  a=np.array(p.getchannel('A')).astype(float); H=a.shape[0]
  y=np.arange(H)[:,None]/H; k=np.clip((fade[1]-y)/(fade[1]-fade[0]),0,1); a*=k
  p.putalpha(Image.fromarray(a.astype(np.uint8)))
  img.alpha_composite(p,(int(cx-p.width/2),int(top))); return img
def segs_from(line,normal=WH,boldc=G,w='Regular',bw='Bold'):
  return [(t,boldc if b else normal,bw if b else w) for t,b,c in line]

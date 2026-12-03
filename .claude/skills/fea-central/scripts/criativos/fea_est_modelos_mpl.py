# Modelos MPL: copia dos modelos com preço R$ 1.997 / ZERO REAIS e tag vermelha
from fea_est_base_mpl import *
import numpy as np
def darken(img,box,dirn,amax=0.85):
  W,H=img.size; x0,y0,x1,y1=box; a=np.zeros((H,W))
  if dirn=='down':
    for y in range(y0,min(y1,H)): a[y,:]=amax*(y-y0)/(y1-y0)
    a[y1:,:]=amax
  if dirn=='left':
    for x in range(x0,x1): a[:,x]=np.maximum(a[:,x],amax*(x1-x)/(x1-x0))
    a[:,:x0]=np.maximum(a[:,:x0],amax)
  ov=Image.new('RGBA',img.size,BG+(0,)); ov.putalpha(Image.fromarray((a*255).astype(np.uint8))); img.alpha_composite(ov)
def tplA(fmt,photo,head,body,date,cta,ctasub=None,head_size=None,kicker=None,bar=None,gray=False,post=None,live=False):
  """head/body/date: listas de linhas, cada linha lista de segmentos (texto,cor,peso)"""
  if fmt=='feed':
    W,H=1080,1080; img=base(W,H,(0.78,0.3))
    person(img,photo,980,850,110,(0.80,0.99),gray)
    corner(img)
    x=62; mw=540; ylogo=logo(img,250,x,62)
    hs=head_size or 46; bs=25; ds=24
  else:
    W,H=1080,1920; img=base(W,H,(0.7,0.2))
    person(img,photo,1320,640,170,(0.50,0.68),gray)
    corner(img)
    x=80; mw=900; hs=(head_size*1.45 if head_size else 64); bs=38; ds=36
  # medir bloco
  def block_h():
    h=(ds*2.2 if kicker else 0)
    for ln in head: h+=rich_h(ln,hs,mw,1.12)
    h+=hs*0.45
    for ln in body: h+=rich_h(ln,bs,mw,1.3)+bs*0.35
    h+=bs*0.4
    for ln in date: h+=rich_h(ln,ds,mw,1.25)
    h+=ds*0.9+ds*2.4
    return h
  bh=block_h()
  lim=(1000-ylogo-60) if fmt=='feed' else 760
  while bh>lim and hs>20:
    hs*=0.94; bs*=0.95; ds*=0.95; bh=block_h()
  if fmt=='feed':
    y=max(ylogo+50,(ylogo+40+1000-bh)/2)
  else:
    logo(img,330,x,240)
    y=max(900,1660-bh)
    if y<1040: darken(img,(0,int(y)-160,0,int(y)+40),'down',0.82)
  if kicker:
    d=ImageDraw.Draw(img); f=F(ds*0.85,'Bold'); tw=f.getlength(kicker)
    d.rounded_rectangle((x,y,x+tw+ds*1.2,y+ds*1.55),radius=ds*0.3,fill=G); d.text((x+ds*0.6,y+ds*0.78),kicker,font=f,fill=(255,255,255),anchor='lm'); y+=ds*2.2
  for ln in head: y=draw_rich(img,ln,x,y,hs,mw,lh=1.12)
  y+=hs*0.45
  for ln in body: y=draw_rich(img,ln,x,y,bs,mw,lh=1.3)+bs*0.35
  y+=bs*0.4
  for ln in date: y=draw_rich(img,ln,x,y,ds,mw,lh=1.25)
  y+=ds*0.9
  y=button(img,cta,x,y,ds*0.95,sub=ctasub)
  if not live: aovivo(img,x,(H-78 if fmt=='feed' else 175),ds*0.85 if fmt=='feed' else 28)
  if bar: topbar(img,bar)
  if post: post(img,fmt)
  if gray: pass
  return img.convert('RGB')

def topbar(img,text):
  W,H=img.size; d=ImageDraw.Draw(img); h=int(W*0.065)
  d.rectangle((0,0,W,h),fill=G); d.text((W/2,h/2),text,font=F(h*0.48,'ExtraBold'),fill=(255,255,255),anchor='mm')
def alert(img,cx,y,s):
  d=ImageDraw.Draw(img); d.polygon([(cx,y),(cx+s*0.58,y+s),(cx-s*0.58,y+s)],fill=(230,40,40))
  d.text((cx,y+s*0.62),'!',font=F(s*0.62,'Black'),fill=WH,anchor='mm')
def tplB(fmt,blocks,cta,alert_icon=False,logo_top=True):
  """blocks: lista de (linhas, tamanho_relativo, lh, espaco_depois)"""
  W,H=(1080,1080) if fmt=='feed' else (1080,1920); img=base(W,H,(0.5,0.45)); corner(img)
  sc=1.0 if fmt=='feed' else 1.6; mw=880 if fmt=='feed' else 920
  def tot(sc):
    h=(140 if alert_icon else 0)*sc
    for bl in blocks:
      if bl[0]=='X': h+=bl[1]*min(sc,1.12); continue
      lines,sz,lh,sp=bl
      for ln in lines: h+=rich_h(ln,sz*sc,mw,lh)
      h+=sp*sc
    return h+60*sc
  top=(260 if logo_top else 80) if fmt=='feed' else 500; bot=1010 if fmt=='feed' else 1640
  while tot(sc)>bot-top and sc>0.5: sc*=0.95
  lim=sc*1.45
  while tot(sc*1.04)<=0.78*(bot-top) and sc*1.04<=lim: sc*=1.04
  if logo_top: logo(img,300 if fmt=='feed' else 380,W/2,60 if fmt=='feed' else 250,'c')
  y=top+((bot-top)-tot(sc))/2
  if alert_icon: alert(img,W/2,y,110*sc); y+=140*sc
  for bl in blocks:
    if bl[0]=='X': bl[2](img,W/2,y,min(sc,1.12)); y+=bl[1]*min(sc,1.12); continue
    lines,sz,lh,sp=bl
    for ln in lines: y=draw_rich(img,ln,W/2,y,sz*sc,mw,'c',lh)
    y+=sp*sc
  if cta:
    bs_=24*sc
    while F(bs_,'Bold').getlength(cta)+bs_*2.4>W-140: bs_*=0.95
    button(img,cta,W/2,y+10*sc,bs_,'c',fill=True)
  return img.convert('RGB')
def price(img,cx,y,s):
  d=ImageDraw.Draw(img); f0=F(s*0.62,'ExtraBold'); w=max(f0.getlength('DE R$ 1.997'),f0.getlength('POR ZERO REAIS'))+s*0.6; h=s*1.9; x=cx-w/2
  d.rounded_rectangle((x,y,x+w,y+h),radius=s*0.15,fill=(250,250,250))
  f=F(s*0.62,'ExtraBold')
  d.text((x+s*0.25,y+s*0.18),'DE ',font=f,fill=(10,10,10)); xx=x+s*0.25+f.getlength('DE ')
  d.text((xx,y+s*0.18),'R$ 1.997',font=f,fill=(10,10,10)); lw=f.getlength('R$ 1.997')
  d.line((xx-4,y+s*0.55,xx+lw+4,y+s*0.48),fill=(220,30,30),width=int(s*0.09))
  d.text((x+s*0.25,y+s*0.95),'POR ZERO REAIS',font=f,fill=(10,10,10))
  tag=Image.new('RGBA',(int(s*1.5),int(s*0.55)),(0,0,0,0)); td=ImageDraw.Draw(tag)
  td.rounded_rectangle((0,0,tag.width-1,tag.height-1),radius=6,fill=(220,30,30)); td.text((tag.width/2,tag.height/2),'Só hoje!',font=F(s*0.32,'ExtraBold'),fill=WH,anchor='mm')
  tag=tag.rotate(12,expand=True,resample=Image.BICUBIC); img.alpha_composite(tag,(int(x+w-s*1.0),int(y+h-s*0.45)))
  return y+h+s*0.4
def tag_yellow(img,text,cx,y,s):
  d=ImageDraw.Draw(img); f=F(s,'ExtraBold'); tw=f.getlength(text)
  d.rounded_rectangle((cx-tw/2-s*0.5,y,cx+tw/2+s*0.5,y+s*1.6),radius=s*0.25,fill=G)
  d.text((cx,y+s*0.8),text,font=f,fill=(255,255,255),anchor='mm'); return y+s*1.6
def tplC(fmt,tag,blocks,extra=None,pre=False):
  W,H=(1080,1080) if fmt=='feed' else (1080,1920); img=Image.new('RGBA',(W,H),(24,24,24,255))
  sc=1.0 if fmt=='feed' else 1.55; mw=820 if fmt=='feed' else 900
  def tot(sc):
    h=48*1.6*sc+45*sc
    for lines,sz,lh,sp in blocks:
      for ln in lines: h+=rich_h(ln,sz*sc,mw,lh)
      h+=sp*sc
    if extra: h+=extra[1]*sc
    return h+40*sc+150*sc+40*sc+110*1.9*sc
  top,bot=(60,1030) if fmt=='feed' else (280,1640)
  while tot(sc)>bot-top and sc>0.5: sc*=0.95
  y=top+((bot-top)-tot(sc))/2
  y=tag_yellow(img,tag,W/2,y,34*sc)+45*sc
  if extra and pre: y=extra[0](img,W/2,y,sc)+20*sc
  for lines,sz,lh,sp in blocks:
    for ln in lines: y=draw_rich(img,ln,W/2,y,sz*sc,mw,'c',lh)
    y+=sp*sc
  if extra and not pre: y=extra[0](img,W/2,y,sc)
  y+=40*sc; y=logo(img,300*sc,W/2,y,'c')+40*sc
  price(img,W/2,y,110*sc*0.75)
  return img.convert('RGB')
def tplD(fmt,blocks):
  W,H=(1080,1080) if fmt=='feed' else (1080,1920); img=Image.new('RGBA',(W,H),(8,8,8,255))
  sc=1.0 if fmt=='feed' else 1.4; mw=900
  def tot(sc):
    h=0
    for lines,sz,lh,sp in blocks:
      for ln in lines: h+=rich_h(ln,sz*sc,mw,lh)
      h+=sp*sc
    return h
  top,bot=(80,1000) if fmt=='feed' else (300,1620)
  while tot(sc)>bot-top and sc>0.5: sc*=0.95
  y=top+((bot-top)-tot(sc))/2
  for lines,sz,lh,sp in blocks:
    for ln in lines: y=draw_rich(img,ln,90,y,sz*sc,mw,'l',lh)
    y+=sp*sc
  return img.convert('RGB')
def tplE(fmt,pergunta,resposta,cta):
  W,H=(1080,1080) if fmt=='feed' else (1080,1920); img=Image.new('RGBA',(W,H),(8,8,8,255))
  sc=1.0 if fmt=='feed' else 1.35; bw=700*sc; cx=W/2
  qlines=layout(pergunta,30*sc,bw-60*sc); qh=len(qlines)*30*sc*1.3
  hh=56*sc; box_h=hh+qh+50*sc
  def tot(): 
    h=box_h+60*sc
    for ln in resposta: h+=rich_h(ln,27*sc,820*sc if fmt=='feed' else 860,1.35)+18*sc
    return h+90*sc
  top,bot=(110,1000) if fmt=='feed' else (330,1620)
  y=top+((bot-top)-tot())/2
  d=ImageDraw.Draw(img); x0=cx-bw/2
  d.rounded_rectangle((x0,y,x0+bw,y+box_h),radius=26*sc,fill=WH)
  d.rounded_rectangle((x0,y,x0+bw,y+hh),radius=26*sc,fill=G); d.rectangle((x0,y+hh-26*sc,x0+bw,y+hh),fill=G)
  d.text((cx,y+hh/2),'Consultoria grátis',font=F(26*sc,'Bold'),fill=(255,255,255),anchor='mm')
  yy=y+hh+25*sc
  for ln in qlines:
    tw=sum(p[3] for p in ln); xx=cx-tw/2
    for p,c,w,wl in ln: d.text((xx,yy),p,font=F(30*sc,w),fill=(20,20,20)); xx+=wl
    yy+=30*sc*1.3
  y+=box_h+60*sc
  for ln in resposta: y=draw_rich(img,ln,cx,y,27*sc,820*sc if fmt=='feed' else 860,'c',1.35)+18*sc
  logo(img,240*sc,cx,y+30*sc,'c')
  return img.convert('RGB')

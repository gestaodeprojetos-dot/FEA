import numpy as np
from PIL import Image,ImageFilter,ImageDraw,ImageFont
D='/tmp/claude-0/-home-user-FEA/f6894fde-2d52-509f-b7f2-a41d4e7cfe5c/scratchpad/mtb/'
F='/tmp/claude-0/-home-user-FEA/f6894fde-2d52-509f-b7f2-a41d4e7cfe5c/scratchpad/trab/fonts/Sora.ttf'
def font(sz,w='Regular'):
  f=ImageFont.truetype(F,sz); f.set_variation_by_name(w); return f
def cut(name):
  from scipy import ndimage
  im=Image.open(D+f'fotos/hr_{name}_2_cut.png').convert('RGBA'); a=np.array(im).astype(int)
  r,g,b,al=a[...,0],a[...,1],a[...,2],a[...,3]
  # 1) so o maior objeto (a pessoa)
  mm=al>100; lab,n=ndimage.label(mm)
  if n>1:
    sizes=ndimage.sum(mm,lab,range(1,n+1)); body=lab==(np.argmax(sizes)+1)
  else: body=mm
  body=ndimage.binary_fill_holes(body)
  # 2) restos do painel so perto da borda externa (faixa de 30 px), nunca no meio do terno
  edge=body & ~ndimage.binary_erosion(body,iterations=110)
  purple=((b>r+12)&(b>g+20)&(b>55))|((b>r+25)&(b>40))
  gray=(r>75)&(g>75)&(b>75)&((np.maximum(np.maximum(r,g),b)-np.minimum(np.minimum(r,g),b))<35)
  navy=(b>r+8)&(b>g+8)&(r<60)
  rem=ndimage.binary_dilation(edge&(purple|gray|navy),iterations=4)&edge
  
  body2=body&~rem
  lab,n=ndimage.label(body2)
  if n>1:
    sizes=ndimage.sum(body2,lab,range(1,n+1)); body2=lab==(np.argmax(sizes)+1)
  body2=ndimage.binary_fill_holes(body2)
  alpha=np.where(body2,np.maximum(al,0),0).astype(np.uint8)
  alpha=np.where(ndimage.binary_erosion(body2,iterations=3),255,alpha).astype(np.uint8)
  m=Image.fromarray(alpha).filter(ImageFilter.GaussianBlur(1.0))
  out=Image.fromarray(a.astype(np.uint8)); out.putalpha(m)
  bb=out.getbbox(); return out.crop(bb)
def grad_bottom(img,y0,y1,color=(0,0,0)):
  w,h=img.size; ov=Image.new('RGBA',(w,h),color+(0,)); px=np.zeros((h,w),np.uint8)
  for y in range(y0,h): px[y,:]=int(255*min(1,(y-y0)/max(1,(y1-y0))))
  ov.putalpha(Image.fromarray(px)); return Image.alpha_composite(img.convert('RGBA'),ov)
def softcut(name,grow=10,blur=8):
  from scipy import ndimage
  im=Image.open(D+f'fotos/hr_{name}_2.jpg').convert('RGB'); a=np.array(im).astype(float)
  al=np.array(Image.open(D+f'fotos/hr_{name}_2_cut.png').getchannel('A')).astype(float)/255
  core=ndimage.binary_fill_holes(al>0.5)
  # fora da pessoa: tira a cor (sem halo avermelhado) e escurece
  gray=a.mean(2,keepdims=True)*0.55
  w=np.clip(al,0,1)[...,None]
  rgb=a*w+gray*(1-w)
  band=core&~ndimage.binary_erosion(core,iterations=40)
  r_,g_,b_=rgb[...,0],rgb[...,1],rgb[...,2]
  red=band&(r_>g_*1.45)&(r_>70)
  lum=(r_*0.3+g_*0.59+b_*0.11)
  for c,k in ((0,1.12),(1,0.98),(2,0.9)):
    rgb[...,c]=np.where(red,lum*k,rgb[...,c])
  m=ndimage.binary_dilation(core,iterations=grow)
  mi=np.array(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(blur))).astype(float)/255
  mi=np.maximum(mi,al)
  out=Image.fromarray(rgb.clip(0,255).astype(np.uint8)).convert('RGBA'); out.putalpha(Image.fromarray((mi*255).astype(np.uint8)))
  return out

def cleancut(name,feather=1.5):
  from scipy import ndimage
  im=Image.open(D+f'fotos/hr_{name}_2.jpg').convert('RGB'); a=np.array(im).astype(float)
  al=np.array(Image.open(D+f'fotos/hr_{name}_2_cut.png').getchannel('A')).astype(float)/255
  core=ndimage.binary_fill_holes(al>0.5)
  lab,n=ndimage.label(core); 
  if n>1:
    sz=ndimage.sum(core,lab,range(1,n+1)); core=lab==(np.argmax(sz)+1)
  al=np.where(core,np.maximum(al,ndimage.binary_erosion(core,iterations=3)),al*ndimage.binary_dilation(core,iterations=4))
  # tira franja avermelhada/escura do fundo de estudio so na borda externa
  edge=(al>0.02)&(al<0.85)
  r_,g_,b_=a[...,0],a[...,1],a[...,2]
  lum=r_*0.3+g_*0.59+b_*0.11
  red=edge&(r_>g_*1.35)
  for c in range(3): a[...,c]=np.where(red,lum,a[...,c])
  al=np.where(edge,al**1.6,al)
  m=Image.fromarray((al*255).clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(feather))
  out=Image.fromarray(a.clip(0,255).astype(np.uint8)).convert('RGBA'); out.putalpha(m)
  return out

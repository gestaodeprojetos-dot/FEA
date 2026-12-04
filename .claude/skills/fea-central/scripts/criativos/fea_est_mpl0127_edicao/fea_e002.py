from fea_edlib import *
B='../bases/'; O='../out/'
W=(243,238,231)
for fmt,pbox,cap,b1,b2,x,cbox,ccap,cb in [
  ('feed',(88,614,690,704),27,649,695,99,(84,939,448,977),21,968),
  ('story',(88,1180,790,1286),32,1220,1274,100,(84,1561,508,1604),25,1594)]:
    im=Image.open(B+f'ads17_{fmt}.png').convert('RGB')
    inpaint(im,pbox,thr=60,dil=5,rad=9); inpaint(im,cbox,thr=60,dil=5,rad=9)
    line(im,x,b1,[('Vou fazer uma','mr',W)],cap,'l')
    line(im,x,b2,[('Masterclass gratuita em','mr',W)],cap,'l')
    line(im,x-6,cb,[('Toque em Saiba Mais','mr',W)],ccap,'l')
    im.save(O+f'est_jan27_mpl_002_{fmt}.png')

from fea_edlib import *
B='../bases/'; O='../out/'
K=(0,0,0); R=(255,19,54)
for fmt,abox,acap,ab,bbox,bcap,b1,b2,cx in [
  ('feed',(240,826,845,866),20,856,(355,902,735,976),25,936,966,543),
  ('story',(190,1298,895,1342),23,1332,(325,1388,765,1474),28,1425,1463,544)]:
    im=Image.open(B+f'ads14_{fmt}.png').convert('RGB')
    inpaint(im,abox,thr=60,dil=5,rad=9); inpaint(im,bbox,thr=60,dil=5,rad=9)
    line(im,cx,ab,[('Casos clínicos AO VIVO.','ir',K)],acap,'c')
    line(im,cx,b1,[('Toque em ','ir',K),('Saiba Mais','ir',R)],bcap,'c')
    line(im,cx,b2,[('e libere o seu acesso!','ir',K)],bcap,'c')
    im.save(O+f'est_jan27_mpl_010_{fmt}.png')

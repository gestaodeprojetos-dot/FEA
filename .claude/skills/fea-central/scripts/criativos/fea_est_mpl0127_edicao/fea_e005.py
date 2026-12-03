from fea_edlib import *
B='../bases/'; O='../out/'
LG=(240,240,240); W=(255,255,255)
for fmt,cbox,vend,ccap,cb,qbox,qr,qcap,qb in [
  ('feed',(563,745,925,790),558,25,778,(160,832,700,886),169,36,875),
  ('story',(566,1182,955,1226),562,26,1217,(142,1274,712,1328),150,38,1320)]:
    im=Image.open(B+f'ads20_{fmt}.png').convert('RGB')
    inpaint(im,cbox,thr=45,dil=5,rad=9)
    line(im,vend+2,cb,[('.','ml',LG)],ccap,'l')
    inpaint(im,qbox,thr=45,dil=5,rad=9)
    line(im,qr,qb,[('Toque em ','mb',W),('Saiba Mais','mb',(255,19,54))],qcap,'l')
    im.save(O+f'est_jan27_mpl_005_{fmt}.png')

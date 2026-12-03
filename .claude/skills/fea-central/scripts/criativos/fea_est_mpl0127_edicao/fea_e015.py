from fea_edlib import *
B='../bases/'; O='../out/'
RED=(255,19,54); W=(255,255,255)
# feed
for fmt,dbox,dcap,dbase,obox,ox,ocap,obase in [
  ('feed',(312,776,783,806),19,801,(704,684,796,714),709,18,709),
  ('story',(255,1388,846,1425),24,1418,(778,1276,902,1314),782,25,1309)]:
    im=Image.open(B+f'ads09_{fmt}.png').convert('RGB')
    fill(im,dbox,RED)
    cx=(dbox[0]+dbox[2])/2 if fmt=='feed' else 548
    wt='mr' if fmt=='feed' else 'ml'
    line(im,cx,dbase,[('26 DE JANEIRO, ÀS 20H',wt,W)],dcap,'c')
    bg=px(im,obox[2]+4,obox[1]+10)
    fill(im,obox,bg) if False else inpaint(im,obox,thr=60)
    line(im,ox,obase,[('e 25G',wt,W)],ocap,'l')
    im.save(O+f'est_jan27_mpl_015_{fmt}.png')

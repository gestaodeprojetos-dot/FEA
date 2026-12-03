import sys
from PIL import Image,ImageDraw,ImageFont
d=sys.argv[1]; ks=sys.argv[2].split(','); dst=sys.argv[3]; W=int(sys.argv[4]) if len(sys.argv)>4 else 380
f=ImageFont.truetype('/tmp/claude-0/-home-user-FEA/f6894fde-2d52-509f-b7f2-a41d4e7cfe5c/scratchpad/trab/fonts/Roboto-700.ttf',22)
h=int(W*1920/1080); sw=W*1080//1920*1; sw=int(h*1080/1920)
cw=W+sw+40
sh=Image.new('RGB',(cw*len(ks),h+40),'white'); x=0
for k in ks:
    fd=Image.open(d+f'est_jan27_mpl_{k}_feed.png').convert('RGB').resize((W,W)); st=Image.open(d+f'est_jan27_mpl_{k}_story.png').convert('RGB').resize((sw,h))
    sh.paste(fd,(x,40)); sh.paste(st,(x+W+6,40)); ImageDraw.Draw(sh).text((x+4,8),k,fill='black',font=f); x+=cw
sh.save(dst,quality=88)

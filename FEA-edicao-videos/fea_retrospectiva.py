import subprocess, numpy as np, os, sys
from PIL import Image, ImageOps, ImageFilter, ImageDraw, ImageFont
import pillow_heif; pillow_heif.register_heif_opener()
S='/tmp/claude-0/s/706972685454/scratchpad'; R=S+'/retro'; F=open(S+'/env.sh').read().split('F=')[1].split()[0].strip('"\'')
W,H,FPS=1080,1920,30
FB=S+'/fonts/Montserrat-ExtraBold.ttf'; FS=S+'/fonts/Montserrat-SemiBold.ttf'
src=lambda n: R+'/src/'+n
MES=['JANEIRO','FEVEREIRO','MARÇO','ABRIL','MAIO','JUNHO','JULHO','AGOSTO','SETEMBRO','OUTUBRO','NOVEMBRO','DEZEMBRO']
# (mes, tipo, arquivo, dur, extra)
P=lambda m,f,d=1.0: (m,'foto',f,d,None)
V=lambda m,f,ss,d: (m,'video',f,d,ss)
SEQ=[P(1,'01_B07A4312-FE8C-4338-97CA-E78E92D786BB.JPG',1.5),P(1,'01_E64544BE-8AC8-433C-BF27-44361020C06D.JPG'),P(1,'01_403B5C44-1726-42BC-B607-ED2B3373CE05.JPG'),
 P(2,'02_IMG_3537.HEIC',1.5),P(2,'02_IMG_3907.heic'),P(2,'02_IMG_3587.HEIC'),
 P(3,'03_IMG_5418.HEIC',1.5),P(3,'03_IMG_5538.HEIC'),
 P(4,'04_IMG_6074.HEIC',1.5),P(4,'04_IMG_6528.HEIC'),
 P(5,'05_IMG_0442.HEIC',1.5),P(5,'05_B58D9F66-1B95-43B1-B399-63648A966998.JPG'),P(5,'05_IMG_1889.HEIC'),P(5,'05_IMG_7300.HEIC'),
 V(6,'06_0b33e0de185b4787b8d8fbfee20eef9f.MOV',24.0,4.0),P(6,'06_IMG_3095.HEIC'),V(6,'06_IMG_3094.MOV',10.0,3.0),V(6,'06_IMG_8142.MOV',5.0,3.0),
 P(7,'07_06919082-A2CD-4AD2-B1CE-60D96360678C.JPG',1.5),P(7,'07_FullSizeRender.JPG'),
 V(8,'08_IMG_0448.MOV',4.0,3.0),P(8,'08_IMG_0362.HEIC'),P(8,'08_IMG_0390.HEIC'),P(8,'08_IMG_0455.HEIC'),P(8,'08_IMG_0485.HEIC'),
 P(10,'10_10-1D7A0723.JPEG',1.5),P(10,'10_1D7A0105.JPEG'),P(10,'10_IMG_7575.HEIC'),V(10,'10_0a866114dc85acc7a4f304868cd5ad7f20261006153929.MP4',12.0,3.0),
 V(11,'11_adbb3729d1e5ebc58a7c395dd73a7bf720261015112755.MP4',11.0,4.0),
 P(12,'12_@off.contest-0983.JPEG',1.5),P(12,'12_@off.contest-1309.JPEG'),P(12,'12_@off.contest-1928.JPEG')]
def font(p,s): return ImageFont.truetype(p,s)
def spaced(d,xy,t,f,sp,fill,anchor_center=True):
    ws=[f.getlength(c) for c in t]; tot=sum(ws)+sp*(len(t)-1); x=xy[0]-tot/2 if anchor_center else xy[0]
    for c,w in zip(t,ws): d.text((x,xy[1]),c,font=f,fill=fill,anchor='ls'); x+=w+sp
def blurbg(im):
    b=ImageOps.fit(im,(W//4,H//4)).filter(ImageFilter.GaussianBlur(12)).resize((W,H),Image.BILINEAR)
    return Image.eval(b,lambda v:int(v*0.55))
def load(n):
    im=ImageOps.exif_transpose(Image.open(src(n))).convert('RGB')
    if im.width>im.height:  # paisagem: foto inteira sobre fundo desfocado
        bg=blurbg(im); fg=im.resize((W,round(im.height*W/im.width)),Image.LANCZOS)
        bg.paste(fg,(0,(H-fg.height)//2)); return bg
    return im
SHADE=Image.new('L',(W,H),0)
for y in range(1250,H): SHADE.putpixel((0,y),0)
sh=np.zeros((H,W),np.uint8); sh[1250:]=np.linspace(0,200,H-1250)[:,None].astype(np.uint8); SHADE=Image.fromarray(sh)
def month_layer(m):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    spaced(d,(W/2,1640),MES[m-1],font(FB,104),6,(255,255,255,255))
    spaced(d,(W/2,1535),'2026',font(FS,44),18,(255,255,255,210))
    # linha do tempo do ano
    x0,x1,y=140,W-140,1730
    d.rounded_rectangle([x0,y-3,x1,y+3],3,fill=(255,255,255,80))
    for k in range(12):
        cx=x0+(x1-x0)*k/11; r=9 if k==m-1 else 5
        d.ellipse([cx-r,y-r,cx+r,y+r],fill=(255,255,255,255 if k<=m-1 else 110))
    d.rounded_rectangle([x0,y-3,x0+(x1-x0)*(m-1)/11,y+3],3,fill=(255,255,255,255))
    return L
ML={m:month_layer(m) for m in set(s[0] for s in SEQ)}
enc=subprocess.Popen([F,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
  '-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-shortest','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',
  '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','128k','-movflags','+faststart',R+'/FEA-retrospectiva-2026.mp4'],stdin=subprocess.PIPE)
def out(im): enc.stdin.write(np.asarray(im.convert('RGB'),dtype=np.uint8).tobytes())
def ease(x): return 1-(1-min(max(x,0),1))**3
# ---- abertura 3 s
bgi=blurbg(load('04_IMG_6074.HEIC'))
for i in range(int(3.0*FPS)):
    t=i/FPS; fr=bgi.copy().convert('RGBA'); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    a=ease(t/0.6); s=1.25-0.25*ease(t/0.8)
    big=Image.new('RGBA',(W,500),(0,0,0,0)); spaced(ImageDraw.Draw(big),(W/2,380),'2026',font(FB,330),4,(255,255,255,int(255*a)))
    big=big.resize((int(W*s),int(500*s)),Image.BICUBIC); L.alpha_composite(big,((W-big.width)//2,int(1000-300*s)))
    a2=ease((t-0.5)/0.5); spaced(d,(W/2,740+int(20*(1-a2))),'RETROSPECTIVA',font(FS,58),16,(255,255,255,int(255*a2)))
    a3=ease((t-1.0)/0.5); spaced(d,(W/2,1260),'DR. JOÃO PITHON',font(FS,40),10,(255,255,255,int(220*a3)))
    fo=1-ease((t-2.75)/0.25) if t>2.75 else 1
    fr.alpha_composite(L); fr=Image.blend(Image.new('RGB',(W,H)),fr.convert('RGB'),fo); out(fr)
# ---- montagem
prevm=None; k=0
for m,tipo,f,dur,ss in SEQ:
    n=int(round(dur*FPS)); first=(m!=prevm); prevm=m
    if tipo=='foto':
        im=load(f); z0,z1=(1.0,1.09) if k%2==0 else (1.09,1.0); k+=1
        base=ImageOps.fit(im,(int(W*1.1),int(H*1.1)),Image.LANCZOS)
        frames=[]
        for i in range(n):
            z=z0+(z1-z0)*i/max(n-1,1); w,h=base.width/(1.1/1)/z*1.0, base.height/1.1/z
            cx,cy=base.width/2,base.height/2
            frames.append(base.resize((W,H),Image.BILINEAR,box=(cx-w/2,cy-h/2,cx+w/2,cy+h/2)))
    else:
        info=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height:stream_side_data=rotation','-of','csv=p=0',src(f)],capture_output=True,text=True).stdout.split()
        wv,hv=map(int,info[0].split(',')[:2]); rot=info[0].split(',')[2:] or info[1:]
        portrait = hv>wv or any(r.strip(',') in ('-90','90','270','-270') for r in rot)
        if f.startswith('06_0b33'): vf=f'scale={int(W*1.45)}:{int(H*1.45)},crop={W}:{H}:(iw-{W})/2:40,fps={FPS}'  # tira o texto do story
        elif portrait: vf=f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}'
        else: vf=f'scale=1800:-2,crop={W}:ih,fps={FPS}'
        p=subprocess.run([F,'-v','error','-ss',str(ss),'-t',str(dur),'-i',src(f),'-vf',vf,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
        if portrait:
            arr=np.frombuffer(p,np.uint8).reshape(-1,H,W,3); frames=[Image.fromarray(a) for a in arr[:n]]
        else:
            hh=len(p)//(W*3*n) if False else None
            h2=round(1800*hv/wv/2)*2; arr=np.frombuffer(p,np.uint8).reshape(-1,h2,W,3)
            bg=blurbg(Image.fromarray(arr[len(arr)//2])); frames=[]
            for a in arr[:n]:
                fr=bg.copy(); fr.paste(Image.fromarray(a),(0,(H-h2)//2)); frames.append(fr)
        while len(frames)<n: frames.append(frames[-1])
    for i,fr in enumerate(frames):
        fr=fr.convert('RGBA'); fr.putalpha(255)
        dark=Image.new('RGBA',(W,H),(0,0,0,0)); dark.putalpha(SHADE); fr.alpha_composite(dark)
        lay=ML[m]
        if first and i<9:
            a=ease(i/8); lay=lay.copy(); lay.putalpha(Image.eval(lay.getchannel('A'),lambda v,a=a:int(v*a)))
            fr.alpha_composite(lay,(0,int(30*(1-a))))
        else: fr.alpha_composite(lay)
        if first and i<4 and m!=1:  # flash na troca de mês
            fr=Image.blend(fr.convert('RGB'),Image.new('RGB',(W,H),'white'),0.55*(1-i/4))
        out(fr)
# ---- encerramento 4 s
bgo=blurbg(load('12_@off.contest-1928.JPEG'))
for i in range(int(4.0*FPS)):
    t=i/FPS; fr=bgo.copy().convert('RGBA'); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    a=ease(t/0.6); spaced(d,(W/2,880+int(25*(1-a))),'Obrigado, 2026.',font(FB,96),2,(255,255,255,int(255*a)))
    a2=ease((t-1.0)/0.6); spaced(d,(W/2,1010+int(25*(1-a2))),'Que venha 2027.',font(FS,70),2,(255,255,255,int(235*a2)))
    a3=ease((t-1.8)/0.6); spaced(d,(W/2,1240),'DR. JOÃO PITHON',font(FS,40),10,(255,255,255,int(220*a3)))
    fo=1-ease((t-3.5)/0.5) if t>3.5 else 1
    fr.alpha_composite(L); out(Image.blend(Image.new('RGB',(W,H)),fr.convert('RGB'),fo))
enc.stdin.close(); enc.wait(); print('ok')

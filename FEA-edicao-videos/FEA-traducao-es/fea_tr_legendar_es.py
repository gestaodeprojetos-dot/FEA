"""Aplica titulo, legendas karaoke, rotulos G' e pilula final em espanhol sobre o video limpo.
uso: render.py NN  (usa clean/NN.mp4, clean/NN.mp4.info.json, es/NN.mp4, tr/NN.json, code/cfg.json)"""
import os, sys, json, re, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FF="/usr/local/lib/python3.13/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
B="/tmp/claude-0/s/633295769654/scratchpad/plx/"
n=sys.argv[1]; prev="--preview" in sys.argv
CFG=json.load(open(B+"code/cfg.json"))[n]
INFO=json.load(open(B+f"clean/{n}.mp4.info.json"))
WORDS=json.load(open(B+f"tr/{n}.json"))
W,H=1080,1920; FPS=30; N=len(INFO)
FB=B+"fonts/Ubuntu-Bold.ttf"
RED=(239,56,60); WHITE=(255,255,255)
font=lambda s: ImageFont.truetype(FB,s)
# ---------- analise do PT ----------
def centered(c): return abs(c[0]+c[2]/2-540)<170
head_end=-1; head_ini=None; head_lines=[]
for k,inf in enumerate(INFO[:300]):
    hs=[c for c in inf["comps"] if c[1]<720 and centered(c) and 35<=c[3]<=110]
    if hs:
        if head_ini is None: head_ini=k
        if k<=max(head_end,head_ini)+6: head_end=k; head_lines.append(hs)
    elif head_ini is not None and k>head_end+6: break
if head_ini is None: head_ini=0
head_ini=CFG.get("head_ini",2)  # fade do titulo original comeca no quadro 2
# linhas do titulo: centros y (mediana das linhas no quadro com mais linhas)
best=max(head_lines,key=len) if head_lines else []
hy=sorted([c[1]+c[3]/2 for c in best])
capy=np.full(N,np.nan)
for k,inf in enumerate(INFO):
    cs=[c for c in inf["comps"] if centered(c) and 40<=c[3]<=120 and not (k<=head_end and c[1]<720)]
    if cs: capy[k]=max(cs,key=lambda c:c[2]*c[3])[1]+max(cs,key=lambda c:c[2]*c[3])[3]/2
# tela dividida: a legenda original fica sobre a linha vermelha (a deteccao falha quando as letras encostam na linha)
for a_,b_,y_ in json.load(open(B+"src/splits.json")).get(n,[]):
    for k in range(a_,min(b_+1,N)):
        if np.isnan(capy[k]) or abs(capy[k]-y_)>90: capy[k]=y_
idx=np.where(~np.isnan(capy))[0]
def cap_y(k):
    if len(idx)==0: return 1340
    j=idx[np.argmin(np.abs(idx-k))]; return capy[j]
# ---------- palavras ----------
PROP=set(CFG.get("proprios",[]))|{"PLX","G'","Restylane","Kysse","Belotero","Intense","Volbella","Juvéderm"}
def norm(w):
    w=w.strip()
    w=re.sub(r"[.,;:…\"“”]","",w)
    if not w: return w
    base=re.sub(r"[¿¡?!]","",w)
    if base not in PROP and not base.isupper(): w=w.lower()
    if base.upper()=="PLX": w=w.replace(base,"PLX")
    return w
ws=[]
REP=CFG.get("rep",{}); DROP=set(CFG.get("drop",[]))
endk=len(INFO)
while endk>0 and INFO[endk-1]["mean"]<55: endk-=1
WORDS=[dict(x,w=REP.get(str(i),x["w"])) for i,x in enumerate(WORDS) if i not in DROP and x["s"]<endk/FPS-0.1]
for x in WORDS:
    t=norm(x["w"])
    for a,b in CFG.get("corr",{}).items(): t=re.sub(a,b,t)
    if t: ws.append({"t":t,"s":x["s"],"e":x["e"],"fim":bool(re.search(r"[.?!]\s*$",x["w"]))})
for i in range(1,len(ws)):
    if ws[i]["t"]=="más" and ws[i-1]["t"]=="saber": ws[i-1]["t"]="Saber"
chunks=[];cur=[]
for i,w in enumerate(ws):
    if cur:
        txt=" ".join(c["t"] for c in cur+[w])
        if len(cur)>=3 or len(txt)>19 or w["s"]-cur[-1]["e"]>0.45 or cur[-1]["fim"]:
            chunks.append(cur);cur=[]
    cur.append(w)
if cur: chunks.append(cur)
CH=[]
for i,c in enumerate(chunks):
    s=c[0]["s"]; e=c[-1]["e"]
    nx=chunks[i+1][0]["s"] if i+1<len(chunks) else 1e9
    e=min(nx if nx-e<0.6 else e+0.25, endk/FPS)
    CH.append((s,e,c))
# ---------- desenho ----------
def draw_text(d,xy,parts,size,stroke,shadow,anchor_center=True):
    pass
CACHE={}
def caption_img(c,active):
    key=(tuple(w["t"] for w in c),active)
    if key in CACHE: return CACHE[key]
    f=font(70); words=[w["t"] for w in c]; sp=f.getlength(" ")
    widths=[f.getlength(w) for w in words]; tw=sum(widths)+sp*(len(words)-1)
    pad=20; im=Image.new("RGBA",(int(tw)+2*pad+8,110),(0,0,0,0))
    sh=Image.new("RGBA",im.size,(0,0,0,0)); ds=ImageDraw.Draw(sh); d=ImageDraw.Draw(im)
    x=pad
    for k,w in enumerate(words):
        ds.text((x+4,18+5),w,font=f,fill=(0,0,0,255),stroke_width=5,stroke_fill=(0,0,0,255))
        d.text((x,18),w,font=f,fill=RED if k==active else WHITE,stroke_width=5,stroke_fill=(0,0,0,255))
        x+=widths[k]+sp
    out=Image.alpha_composite(sh,im); CACHE[key]=out; return out
def head_img():
    lines=CFG["titulo"]; f=font(71)
    im=Image.new("RGBA",(W,H),(0,0,0,0)); sh=Image.new("RGBA",(W,H),(0,0,0,0))
    d=ImageDraw.Draw(im); ds=ImageDraw.Draw(sh)
    ys=hy if len(hy)==len(lines) else [CFG.get("y0",363)+113*k for k in range(len(lines))]
    for ln,yc in zip(lines,ys):
        segs=re.split(r"(\{[^}]*\})",ln); segs=[s for s in segs if s]
        tot=sum(f.getlength(s.strip("{}")) for s in segs); x=540-tot/2
        asc=f.getbbox("Hg")[1]; hgt=f.getbbox("Hg")[3]-asc
        y=yc-hgt/2-asc+4
        for s in segs:
            red=s.startswith("{"); t=s.strip("{}")
            ds.text((x+3,y+4),t,font=f,fill=(0,0,0,200))
            d.text((x,y),t,font=f,fill=RED if red else WHITE)
            x+=f.getlength(t)
    sh=sh.filter(ImageFilter.GaussianBlur(2))
    return Image.alpha_composite(sh,im)
HEAD=head_img() if CFG.get("titulo") else None
def label_img(text,h,minw):
    f=font(int(h*0.56)); tw=f.getlength(text); w=int(max(minw,tw+h*0.5))
    im=Image.new("RGBA",(w,h),RED+(255,)); d=ImageDraw.Draw(im)
    bb=f.getbbox(text); d.text(((w-tw)/2,(h-(bb[3]-bb[1]))/2-bb[1]),text,font=f,fill=WHITE); return im
LBL=CFG.get("rotulos",[[200,245,"G' alto"],[250,295,"G' bajo"],[300,420,"G' moderado"]])  # lista [wmin,wmax,texto]
def label_text(w):
    for a,b,t in LBL:
        if a<=w<=b: return t
    return None
# preencher buracos na deteccao de rotulos
for k in range(len(INFO)):
    if INFO[k]["labels"]: continue
    prv=next((INFO[j]["labels"] for j in range(k-1,max(-1,k-25),-1) if INFO[j]["labels"]),None)
    nxt=next((INFO[j]["labels"] for j in range(k+1,min(len(INFO),k+25)) if INFO[j]["labels"]),None)
    if prv and nxt and abs(prv[0][2]-nxt[0][2])<8 and abs(prv[0][1]-nxt[0][1])<8: INFO[k]["labels"]=prv
# rampa de fade nas bordas dos rotulos (quadros de transicao com rotulo semitransparente)
EXT={}
for k in range(len(INFO)):
    if INFO[k]["labels"]: continue
    for d in range(1,6):
        for j in (k+d,k-d):
            if 0<=j<len(INFO) and INFO[j]["labels"] and not EXT.get(k):
                EXT[k]=[L+[min(1,2*(1-d/6))] for L in INFO[j]["labels"]]
for k,v in EXT.items(): INFO[k]["labels"]=v
pills=[(k,i["pill"]) for k,i in enumerate(INFO) if i["pill"]]
maxred=max([p[4] for _,p in pills]) if pills else 1
maxw=max([p[2] for _,p in pills]) if pills else 1
PT=CFG.get("pilula","Toca en “Más información”")
def pill_img(p,frac,k):
    x,y,w,h,_=p; f=font(int(h*0.42)); full=f.getlength(PT); ww=int(w*max(1,(full+h*1.2)/maxw))
    im=Image.new("RGBA",(ww,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,ww-1,h-1),radius=h//2,fill=(255,255,255,255))
    nchar=int(round(len(PT)*min(1,frac))); t=PT[:nchar]
    bb=f.getbbox("Tg"); ty=(h-(bb[3]-bb[1]))/2-bb[1]
    d.text((h*0.6,ty),t,font=f,fill=RED)
    if frac<1 or (k//15)%2==0:
        cx=h*0.6+f.getlength(t)+3; d.line((cx,h*0.25,cx,h*0.75),fill=RED,width=3)
    return im,x+w/2-ww/2,y
# ---------- loop ----------
dec=subprocess.Popen([FF,"-nostdin","-v","error","-i",B+f"clean/{n}.mp4","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
# trecho inicial limpo com mascara fixa do titulo (fade de entrada)
HSTOP=int(open(B+f"clean/{n}_head.stop").read()) if os.path.exists(B+f"clean/{n}_head.stop") else -1
hdec=subprocess.Popen([FF,"-nostdin","-v","error","-i",B+f"clean/{n}_head.mp4","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE) if HSTOP>=0 else None
out=B+f"final/{n}.mp4"
frames=None
if prev: frames=set(int(x) for x in sys.argv[sys.argv.index("--preview")+1].split(","))
else:
    enc=subprocess.Popen([FF,"-nostdin","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-",
        "-i",B+f"es/{n}.mp4","-map","0:v","-map","1:a","-c:v","libx264","-crf","17","-preset","slow","-pix_fmt","yuv420p",
        "-c:a","aac","-b:a","192k","-movflags","+faststart","-shortest",out],stdin=subprocess.PIPE)
k=0
while True:
    buf=dec.stdout.read(W*H*3)
    if hdec is not None and k<=HSTOP:
        hb=hdec.stdout.read(W*H*3)
        if len(hb)==W*H*3: buf=hb
    if len(buf)<W*H*3: break
    if prev and k not in frames: k+=1; continue
    fr=Image.frombuffer("RGB",(W,H),buf).convert("RGBA")
    t=k/FPS; inf=INFO[k] if k<len(INFO) else {"labels":[],"pill":None}
    if HEAD is not None and head_ini<=k<=head_end:
        al=min(1,(k-head_ini+1)/6,(head_end-k+1)/6)
        fr=Image.alpha_composite(fr,HEAD if al>=1 else Image.fromarray((np.array(HEAD)*np.array([1,1,1,al])).astype(np.uint8)))
    for L in inf["labels"]:
        x,y,w,h=L[:4]; a=L[4] if len(L)>4 else 1
        tx=label_text(w)
        if tx:
            li=label_img(tx,h,w)
            if a<1: li=Image.fromarray((np.array(li)*np.array([1,1,1,a])).astype(np.uint8))
            fr.alpha_composite(li,(x,y))
    if inf["pill"]:
        im,px,py=pill_img(inf["pill"],inf["pill"][4]/max(1,maxred)*1.02,k); fr.alpha_composite(im,(int(px),int(py)))
    for s,e,c in CH:
        if s<=t<e and not inf["pill"]:
            act=0
            for j,w in enumerate(c):
                if t>=w["s"]-0.05: act=j
            im=caption_img(c,act); fr.alpha_composite(im,(int(540-im.size[0]/2),int(cap_y(k)-im.size[1]/2)))
            break
    if prev: fr.convert("RGB").save(B+f"final/prev_{n}_{k:05d}.jpg",quality=88)
    else: enc.stdin.write(fr.convert("RGB").tobytes())
    k+=1
if not prev: enc.stdin.close(); enc.wait()
print("ok",n,"endk",endk,"head",head_ini,head_end,"hy",hy,"chunks",len(CH))

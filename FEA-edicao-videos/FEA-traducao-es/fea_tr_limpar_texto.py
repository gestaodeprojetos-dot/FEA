"""Remove texto gravado (legenda/titulo) do video base usando o bruto alinhado; fallback inpaint.
uso: clean.py base.mp4 raw_mjpeg.avi align.json out.mp4 [--debug dir] [--ini N --fim M]"""
import subprocess, numpy as np, cv2, sys, json, os, argparse
cv2.setNumThreads(1)
FF="/usr/local/lib/python3.13/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
W,H=1080,1920
ap=argparse.ArgumentParser(); ap.add_argument("base"); ap.add_argument("raw"); ap.add_argument("al"); ap.add_argument("out")
ap.add_argument("--debug"); ap.add_argument("--ini",type=int,default=0); ap.add_argument("--fim",type=int,default=10**9); ap.add_argument("--logo",type=int,default=250); ap.add_argument("--force"); ap.add_argument("--stopat",type=int,default=-1); ap.add_argument("--ref",type=int,default=25)
a=ap.parse_args()
AL=json.load(open(a.al))
caps={}; cache={}
RAWID=os.path.basename(a.raw).replace(".avi","")
def rawf(j,src=None):
    src=src or RAWID; key=(src,j)
    if key in cache: return cache[key]
    if src not in caps: caps[src]=cv2.VideoCapture(os.path.join(os.path.dirname(a.raw),src+".avi"))
    c=caps[src]; c.set(cv2.CAP_PROP_POS_FRAMES,j); ok,f=c.read()
    if not ok: return None
    if len(cache)>8: cache.pop(next(iter(cache)))
    cache[key]=f; return f
K9=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))
def textmask(f):
    global comps
    comps=[]
    b,g,r=f[...,0].astype(np.int16),f[...,1].astype(np.int16),f[...,2].astype(np.int16)
    mn=np.minimum(np.minimum(b,g),r); mx=np.maximum(np.maximum(b,g),r)
    fill=((mn>205)|((r>180)&(g<110)&(b<120)&(r-g>100))).astype(np.uint8)
    dark=(mx<55).astype(np.uint8)
    near=cv2.dilate(dark,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
    cand=fill&near
    cand[:a.logo]=0
    # agrupar em linhas de texto: fechar horizontalmente
    grp=cv2.morphologyEx(cand,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_RECT,(41,15)))
    n,lab,st,_=cv2.connectedComponentsWithStats(grp,8)
    keep=np.zeros_like(cand)
    for k in range(1,n):
        x,y,w,h,ar=st[k]
        dens=cand[y:y+h,x:x+w].sum()/max(1,w*h)
        if 28<=h<=170 and w>=40 and ar>400 and dens>0.12:
            keep[y:y+h,x:x+w]|=cand[y:y+h,x:x+w]
            comps.append([int(x),int(y),int(w),int(h),float(((r[y:y+h,x:x+w]>180)&(g[y:y+h,x:x+w]<110)&cand[y:y+h,x:x+w].astype(bool)).sum()/max(1,cand[y:y+h,x:x+w].sum()))])
    m=cv2.dilate(keep,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)))
    return m
INFO=[]
def labels(f):
    b,g,r=[f[...,k].astype(np.int16) for k in range(3)]
    red=((r>180)&(g<90)&(b<100)).astype(np.uint8)
    red=cv2.morphologyEx(red,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_RECT,(9,9)))
    n,lab,st,_=cv2.connectedComponentsWithStats(red,8); out=[]
    for k in range(1,n):
        x,y,w,h,ar=st[k]
        if 40<=h<=110 and 120<=w<=500 and ar>0.8*w*h: out.append([int(x),int(y),int(w),int(h)])
    return out
def pill(f):
    if f[:1000].mean()>70: return None
    wh=(f[1100:].min(2)>225).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(wh,8)
    best=None
    for k in range(1,n):
        x,y,w,h,ar=st[k]
        if 30<=h<=120 and w>=100 and (best is None or ar>best[4]): best=[int(x),int(y)+1100,int(w),int(h),int(ar)]
    if best is None: return None
    x,y,w,h,_=best
    sub=f[y:y+h,x:x+w].astype(np.int16)
    rr=((sub[...,2]>150)&(sub[...,1]<120))
    xs=np.where(rr.any(0))[0]
    return [x,y,w,h,int(xs.max()-xs.min()) if len(xs) else 0]
def blur(x,s): return cv2.GaussianBlur(x,(0,0),s)
FORCE=json.load(open(a.force)) if a.force else []
GLY=[]
if FORCE:
    _c=cv2.VideoCapture(a.base); _c.set(1,a.ref); _ok,_r=_c.read(); _r=_r.astype(np.int16)
    for x,y,w,h in FORCE:
        sb=_r[y:y+h-36,x:x+w]
        GLY.append(((sb.min(2)>190)|((sb[...,2]>170)&(sb[...,1]<110)&(sb[...,0]<120))).astype(np.uint8))
def process(f,i):
    m=textmask(f)
    if FORCE:
        g=f.astype(np.float32); hp=(g-cv2.GaussianBlur(g,(0,0),6)).max(2)
        for (x,y,w,h),G in zip(FORCE,GLY):
            ys,xs=np.where(G>0)
            if len(ys)<50: continue
            best=(0,0)
            for dy in range(-6,64,2):
                yy=ys+y+dy; ok=(yy>=0)&(yy<H)
                sc=hp[yy[ok],xs[ok]+x].mean()
                if sc>best[0]: best=(sc,dy)
            if best[0]>2.5:
                dy=best[1]; t=np.zeros((H,W),np.uint8)
                gh=G.shape[0]; y0=max(0,y+dy); y1=min(H,y+dy+gh)
                t[y0:y1,x:x+w]=G[y0-(y+dy):y1-(y+dy)]
                m|=cv2.dilate(t,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(21,21)))
    INFO.append({"i":i,"comps":comps,"labels":labels(f),"pill":pill(f),"mean":float(f.mean())})
    if m.sum()==0: return f,m
    out=f.copy()
    ys,xs=np.where(m>0); y0,y1=max(0,ys.min()-80),min(H,ys.max()+81); x0,x1=max(0,xs.min()-80),min(W,xs.max()+81)
    F=f[y0:y1,x0:x1].astype(np.float32); M=m[y0:y1,x0:x1]
    rec=AL[i] if i<len(AL) and AL[i] else {"j":None}
    def layer(rec,trust):
        usar=np.zeros(M.shape,np.float32); P=None
        if rec.get("j") is None: return P,usar
        R=rawf(rec["j"],rec.get("src"))
        if R is None: return P,usar
        A=np.array(rec["A"],np.float32); A2=A.copy(); A2[:,2]-=[x0,y0]
        Rw=cv2.warpAffine(R,A2,(x1-x0,y1-y0),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        foot=cv2.warpAffine(np.ones(R.shape[:2],np.uint8),A2,(x1-x0,y1-y0),flags=cv2.INTER_NEAREST)
        sg=rec.get("sig",0)
        if sg>0: Rw=cv2.GaussianBlur(Rw,(0,0),sg)
        foot=cv2.erode(foot,K9)
        nt=((M==0)&(foot>0)).astype(np.float32)
        sz=(F.shape[1],F.shape[0]); q=(max(1,sz[0]//4),max(1,sz[1]//4))
        Fs=cv2.resize(F*nt[...,None],q,interpolation=cv2.INTER_AREA); Rs=cv2.resize(Rw*nt[...,None],q,interpolation=cv2.INTER_AREA)
        num=cv2.GaussianBlur(Fs,(0,0),6); den=cv2.GaussianBlur(Rs,(0,0),6)
        G=np.where(den>1,num/np.maximum(den,1e-3),1)
        G=np.clip(cv2.resize(G,sz,interpolation=cv2.INTER_LINEAR),0.2,3)
        P=Rw*G
        if trust: return P,(foot>0).astype(np.float32)
        d=np.abs(F-P).mean(2)
        agree=((d<14)&(nt>0)).astype(np.float32)
        ag=cv2.resize(agree,q,interpolation=cv2.INTER_AREA); ns=cv2.resize(nt,q,interpolation=cv2.INTER_AREA)
        wsum=cv2.GaussianBlur(ns,(0,0),5); u=np.where(wsum>0.02,cv2.GaussianBlur(ag,(0,0),5)/np.maximum(wsum,1e-3),0)
        u=cv2.resize(u.astype(np.float32),sz,interpolation=cv2.INTER_LINEAR)
        return P,(u>0.6).astype(np.float32)*(foot>0)
    P,usar=layer(rec,"sig" in rec)
    tp=rec.get("top")
    if tp:
        # tela dividida: metade de cima vem do B-roll, metade de baixo do bruto
        yd=tp["y"]-y0; rows=np.arange(M.shape[0])[:,None]
        if P is not None: usar=usar*(rows>=yd+6)
        P2,u2=layer(tp,True); u2=u2*(rows<yd-4)
        if P2 is not None:
            if P is None: P=P2.copy()
            sel2=u2>=0.5; P[sel2]=P2[sel2]; usar=np.maximum(usar,u2)
    # inpaint para o resto
    need=((M>0)&(usar<0.5)).astype(np.uint8)
    res=F.copy()
    if P is not None:
        sel=(M>0)&(usar>=0.5)
        res[sel]=P[sel]
    if need.sum()>0:
        small=cv2.resize(res.clip(0,255).astype(np.uint8),None,fx=0.5,fy=0.5,interpolation=cv2.INTER_AREA)
        nm=cv2.resize(need,(small.shape[1],small.shape[0]),interpolation=cv2.INTER_NEAREST)
        nm=cv2.dilate(nm,K9)
        ip=cv2.inpaint(small,nm,6,cv2.INPAINT_TELEA)
        ip=cv2.resize(ip,(res.shape[1],res.shape[0]),interpolation=cv2.INTER_CUBIC).astype(np.float32)
        res[need>0]=ip[need>0]
    # borda suave
    alpha=blur((M>0).astype(np.float32),2)[...,None]
    out[y0:y1,x0:x1]=(res*alpha+F*(1-alpha)).clip(0,255).astype(np.uint8)
    # divisoria vermelha
    red=(f[...,2]>170)&(f[...,1]<90)&(f[...,0]<100)
    rows=np.where(red.mean(1)>0.55)[0]
    for yy in rows:
        col=np.median(f[yy][red[yy]],axis=0)
        out[yy,:]=col.astype(np.uint8)
    return out,m
dec=subprocess.Popen([FF,"-nostdin","-v","error","-i",a.base,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
enc=None
if not a.debug:
    enc=subprocess.Popen([FF,"-nostdin","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-crf","14","-preset","medium","-threads","2","-pix_fmt","yuv420p",a.out],stdin=subprocess.PIPE)
i=0
while True:
    buf=dec.stdout.read(W*H*3)
    if len(buf)<W*H*3: break
    f=np.frombuffer(buf,np.uint8).reshape(H,W,3)
    if a.debug:
        if a.ini<=i<=a.fim:
            o,m=process(f,i); cv2.imwrite(f"{a.debug}/{i:05d}.jpg",np.hstack([f,o])[::2,::2])
        elif i>a.fim: break
    else:
        if a.stopat>=0 and i>a.stopat: break
        o,_=process(f,i); enc.stdin.write(o.tobytes())
    if i%200==0: print(i,flush=True)
    i+=1
if enc: enc.stdin.close(); enc.wait()
if not a.debug:
    p=[k for k,x in enumerate(INFO) if x["pill"]]
    if p:
        st=p[-1]
        for k in reversed(p):
            if st-k<=5: st=k
            else: break
        for k in range(st): INFO[k]["pill"]=None
    json.dump(INFO,open(a.out+'.info.json','w'))

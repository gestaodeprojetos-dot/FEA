"""Alinha a metade de cima das telas divididas (B-roll) ao clipe de origem.
Grava al/NN.json[k]["top"] = {src, j, A (escala 1080), sig (px 1080), err, y (divisoria)}."""
import numpy as np, cv2, json, sys, subprocess, ast, glob, os, pickle
cv2.setNumThreads(1)
B="/tmp/claude-0/s/633295769654/scratchpad/plx/"
FF="/usr/local/lib/python3.13/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
W,H=360,640
n=sys.argv[1]
def sid(name): return name.replace("IMG_","").replace(".MOV","").replace(".src","")
E=np.frombuffer(subprocess.run([FF,"-nostdin","-v","error","-i",B+f"e/{n}.mp4","-vf",f"scale={W}:{H},format=gray","-f","rawvideo","-"],capture_output=True,check=True).stdout,np.uint8).reshape(-1,H,W)
I=json.load(open(B+f"clean/{n}.mp4.info.json")); AL=json.load(open(B+f"al/{n}.json"))
SP=json.load(open(B+"src/splits.json"))[n]
LOGS={}
for f in glob.glob(B+"src/top_?.log"):
    for ln in open(f):
        p=ln.split(" ",2)
        if len(p)==3 and p[0]==n:
            try: LOGS[int(p[1])]=ast.literal_eval(p[2].strip())
            except Exception: pass
index=None
def locate(g,m):
    global index
    if index is None:
        index=[x for x in pickle.load(open(B+"src/index.pkl","rb"))]
    orb0=cv2.ORB_create(1000,fastThreshold=8); bf0=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True)
    kp,de=orb0.detectAndCompute(g,m)
    if de is None or len(kp)<15: return None
    pe=np.float32([p.pt for p in kp]); res=[]
    for name,j,pr,dr in index:
        mm=bf0.match(dr,de)
        if len(mm)<12: continue
        A,inl=cv2.estimateAffinePartial2D(pr[[x.queryIdx for x in mm]],pe[[x.trainIdx for x in mm]],method=cv2.RANSAC,ransacReprojThreshold=2.5,maxIters=500)
        if A is None: continue
        sc=np.hypot(A[0,0],A[0,1])
        if 0.5<sc<4: res.append((int(inl.sum()),name,j,round(float(sc),2)))
    res.sort(reverse=True); return res[:3]
caps={}
def sf(s,j):
    p=B+f"rawm/{s}.avi"
    if not os.path.exists(p): return None
    if s not in caps: caps[s]=cv2.VideoCapture(p)
    c=caps[s]
    if j<0 or j>=c.get(7): return None
    c.set(1,j); ok,f=c.read()
    if not ok: return None
    return cv2.cvtColor(cv2.resize(f,(W,H),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
def mask(k,y):
    m=np.full((H,W),255,np.uint8)
    for c in I[k]["comps"]+[[l[0],l[1],l[2],l[3],0] for l in I[k]["labels"]]:
        x,yy,w,h=[int(v/3) for v in c[:4]]; m[max(0,yy-8):yy+h+8,max(0,x-8):x+w+8]=0
    m[:85]=0; m[int((y-8)/3):]=0
    return m
orb=cv2.ORB_create(1500,fastThreshold=6); bf=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True)
def orbA(e,m,r):
    ke,de=orb.detectAndCompute(e,m); kr,dr=orb.detectAndCompute(r,None)
    if de is None or dr is None or len(ke)<15 or len(kr)<15: return None,0
    mm=bf.match(dr,de)
    if len(mm)<12: return None,0
    src=np.float32([kr[x.queryIdx].pt for x in mm]); dst=np.float32([ke[x.trainIdx].pt for x in mm])
    A,inl=cv2.estimateAffinePartial2D(src,dst,method=cv2.RANSAC,ransacReprojThreshold=2.0,maxIters=3000)
    if A is None: return None,0
    return A,int(inl.sum())
def fit(e,m,r,A,sig):
    w=cv2.warpAffine(r.astype(np.float32),A,(W,H),flags=cv2.INTER_LINEAR,borderValue=-1)
    if sig>0:
        v=(w>=0).astype(np.float32); wb=cv2.GaussianBlur(np.maximum(w,0),(0,0),sig); vb=cv2.GaussianBlur(v,(0,0),sig)
        w=np.where(vb>0.98,wb/np.maximum(vb,1e-3),-1)
    ok=(m>0)&(w>=0)
    if ok.sum()<1500: return 1e9
    ef=e.astype(np.float32)
    q=(W//8,H//8); num=cv2.resize(ef*ok,q,interpolation=cv2.INTER_AREA); den=cv2.resize(np.where(ok,w,0),q,interpolation=cv2.INTER_AREA)
    G=np.where(den>1,num/np.maximum(den,1e-3),1); G=cv2.GaussianBlur(G,(0,0),2)
    G=cv2.resize(G,(W,H)); return float(np.abs(ef-w*G)[ok].mean())
SIGS=[0,1,2,3,4,6,8,11]
def ecc(e,m,r,A,sig):
    try:
        rb=cv2.GaussianBlur(r,(0,0),sig) if sig>0 else r
        crit=(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,60,1e-5)
        Ai=cv2.invertAffineTransform(A).astype(np.float32)
        _,Ai=cv2.findTransformECC(e.astype(np.float32),rb.astype(np.float32),Ai,cv2.MOTION_AFFINE,crit,(m>0).astype(np.uint8),5)
        return cv2.invertAffineTransform(Ai)
    except cv2.error:
        return A
def search(e,m,s,js):
    c=[]
    for j in js:
        r=sf(s,j)
        if r is None: continue
        A,q=orbA(e,m,r)
        if A is not None and q>=20 and 0.5<np.hypot(A[0,0],A[0,1])<4: c.append((q,j,A,r))
    return max(c,key=lambda t:t[0]) if c else None
st=None; ok_n=0; bad=[]
for a,b,y in SP:
    for k in range(a,b+1):
        e=E[k]; m=mask(k,y); hit=None
        if st:
            s,j0=st; hit=search(e,m,s,range(j0-1,j0+4))
            if hit: hit=(s,)+hit
        if not hit:
            near=[kk for kk in LOGS if abs(kk-k)<=8 and a<=kk<=b and LOGS[kk]]
            cand=[]
            if near:
                kk=min(near,key=lambda t:abs(t-k))
                for q,name,j,sc in LOGS[kk][:2]: cand.append((sid(name),j+(k-kk)))
            for s,jj in cand:
                h=search(e,m,s,range(jj-7,jj+8))
                if h: hit=(s,)+h; break
            if not hit:
                r=locate(e,m); print(n,k,"locate",r,flush=True)
                if r:
                    LOGS[k]=r
                    for q,name,j,sc in r[:2]:
                        h=search(e,m,sid(name),range(j-7,j+8))
                        if h: hit=(sid(name),)+h; break
        if not hit: st=None; bad.append(k); print(n,k,"sem fonte",flush=True); continue
        s,q,j,A,r=hit; st=(s,j+1)
        res=[(fit(e,m,r,A,sg),sg) for sg in SIGS]; err,sg=min(res)
        A2=ecc(e,m,r,A,sg); err2=fit(e,m,r,A2,sg)
        if err2<err: A=A2
        err,sg=min((fit(e,m,r,A,sg2),sg2) for sg2 in SIGS)
        if err>12: bad.append(k); print(n,k,"descartado",s,j,round(err,1),flush=True); continue
        Af=np.array(A,np.float64).copy(); Af[:,2]*=3
        if AL[k] is None: AL[k]={"i":k}
        AL[k]["top"]={"src":s,"j":int(j),"A":Af.tolist(),"sig":float(sg*3),"err":round(err,2),"y":int(y)}
        ok_n+=1
        if k%10==0: print(n,k,s,j,"q",q,"sig",sg,"err",round(err,2),flush=True)
json.dump(AL,open(B+f"al/{n}.json","w")); print("fim",n,"ok",ok_n,"ruins",bad,flush=True)

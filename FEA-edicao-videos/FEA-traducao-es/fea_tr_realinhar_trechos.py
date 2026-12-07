"""Realinha trechos sem bruto (abertura com faixa escura, desfoque de transicao, B-roll de outros clipes).
Grava em al/NN.json: j, A (escala 1080), src (id do bruto em rawm/), sig (desfoque gaussiano em px 1080)."""
import numpy as np, cv2, json, sys, subprocess
cv2.setNumThreads(2)
B="/tmp/claude-0/s/633295769654/scratchpad/plx/"
FF="/usr/local/lib/python3.13/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
W,H=360,640
n=sys.argv[1]
def sid(name): return name.replace("IMG_","").replace(".MOV","").replace(".src","")
E=np.frombuffer(subprocess.run([FF,"-nostdin","-v","error","-i",B+f"e/{n}.mp4","-vf",f"scale={W}:{H},format=gray","-f","rawvideo","-"],capture_output=True,check=True).stdout,np.uint8).reshape(-1,H,W)
I=json.load(open(B+f"clean/{n}.mp4.info.json")); AL=json.load(open(B+f"al_v1/{n}.json"))
LOC=json.load(open(B+f"src/loc_{n}.json"))
caps={}
def sf(s,j):
    if s not in caps: caps[s]=cv2.VideoCapture(B+f"rawm/{s}.avi")
    c=caps[s]; c.set(1,j); ok,f=c.read()
    if not ok: return None
    return cv2.cvtColor(cv2.resize(f,(W,H),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
def mask(k):
    m=np.full((H,W),255,np.uint8)
    for c in I[k]["comps"]+[[l[0],l[1],l[2],l[3],0] for l in I[k]["labels"]]:
        x,y,w,h=[int(v/3) for v in c[:4]]; m[max(0,y-8):y+h+8,max(0,x-8):x+w+8]=0
    m[:85]=0
    if I[k]["pill"]: m[:]=0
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
    ok=(m>0)&(w>=0); 
    if ok.sum()<2000: return 1e9,w
    ef=e.astype(np.float32)
    # ganho local suave
    q=(W//8,H//8); num=cv2.resize(ef*ok,q,interpolation=cv2.INTER_AREA); den=cv2.resize(np.where(ok,w,0),q,interpolation=cv2.INTER_AREA)
    G=np.where(den>1,num/np.maximum(den,1e-3),1); G=cv2.GaussianBlur(G,(0,0),2)
    G=cv2.resize(G,(W,H)); err=np.abs(ef-w*G)[ok].mean()
    return err,w
SIGS=[0,1,2,3,4,6,8,11,15,20]
def ecc(e,m,r,A,sig):
    try:
        rb=cv2.GaussianBlur(r,(0,0),sig) if sig>0 else r
        eb=e
        crit=(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,60,1e-5)
        # ECC mapeia template(e) -> input(r): usamos warp inverso
        Ai=cv2.invertAffineTransform(A).astype(np.float32)
        _,Ai=cv2.findTransformECC(eb.astype(np.float32),rb.astype(np.float32),Ai,cv2.MOTION_AFFINE,crit,(m>0).astype(np.uint8),5)
        return cv2.invertAffineTransform(Ai)
    except cv2.error:
        return A
# ancoras do locate: so o bruto principal (offset j-k)
MAIN={'01':'6669','02':'6671','03':'6672','04':'6673','05':'6674','06':'6676','07':'6677','08':'6678','09':'6679','10':'6680','11':'6682'}[n]
ORIG=json.load(open(B+f"al_v1/{n}.json"))
anch=[]
for k,r in LOC:
    if not r: continue
    for q,name,j,sc in r[:1]:
        if sid(name)==MAIN and q>=8: anch.append((k,j-k,q))
print(n,"ancoras",anch,flush=True)
def guessA(k):
    best=None
    for d in range(1,400):
        for kk in (k-d,k+d):
            if 0<=kk<len(ORIG) and ORIG[kk].get("j") is not None and "A" in ORIG[kk]:
                A=np.array(ORIG[kk]["A"],np.float64); A[:,2]/=3; return A
    return None
gaps=json.load(open(B+"src/gaps.json"))[n]
changed=0
for a,b in gaps:
    prev=None
    for k in range(a,b+1):
        e=E[k]; m=mask(k)
        if not anch: break
        ka,off,_=min(anch,key=lambda t:abs(t[0]-k))
        if abs(ka-k)>40: continue
        s=MAIN; jp=k+off
        cands=[]
        for j in range(jp-4,jp+5):
            if j<0: continue
            r=sf(s,j)
            if r is None: continue
            A,q=orbA(e,m,r)
            if A is not None and q>=25 and 0.8<np.hypot(A[0,0],A[0,1])<3: cands.append((q,j,A,r))
        if cands:
            q,j,A,r=max(cands,key=lambda t:t[0])
        else:
            j=prev[0]+1 if prev else jp
            A=prev[1] if prev else guessA(k)
            r=sf(s,j)
            if r is None or A is None: continue
        res=[(fit(e,m,r,A,sg)[0],sg) for sg in SIGS]; err,sg=min(res)
        A2=ecc(e,m,r,A,sg); err2=fit(e,m,r,A2,sg)[0]
        if err2<err: A=A2; err=err2
        res=[(fit(e,m,r,A,sg2)[0],sg2) for sg2 in SIGS]; err,sg=min(res)
        prev=(j,A)
        if err>12: print(n,k,"descartado err",round(float(err),1)); continue
        Af=np.array(A,np.float64).copy(); Af[:,2]*=3
        AL[k]={"i":k,"j":int(j),"A":Af.tolist(),"s":-1,"src":s,"sig":float(sg*3),"err":round(float(err),2)}
        changed+=1
        print(n,k,s,j,"sig",sg,"err",round(float(err),2),flush=True)
json.dump(AL,open(B+f"al/{n}.json","w")); print("fim",n,changed)

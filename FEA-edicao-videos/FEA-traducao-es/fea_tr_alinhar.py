"""Para cada quadro do editado: (indice do bruto, afim 2x3 em escala 1080x1920) ou None."""
import subprocess, numpy as np, cv2, sys, json, os
FF="/usr/local/lib/python3.13/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
W,H=360,640; K=3.0  # fator ate 1080
def frames(path):
    raw=subprocess.run([FF,"-nostdin","-v","error","-i",path,"-vf",f"fps=30,scale={W}:{H},format=gray","-f","rawvideo","-"],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,H,W)
orb=cv2.ORB_create(700, fastThreshold=10)
bf=cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
def feat(im): return orb.detectAndCompute(im,None)
def est(fe,fr):
    ke,de=fe; kr,dr=fr
    if de is None or dr is None or len(ke)<20 or len(kr)<20: return None,0
    m=bf.match(dr,de)
    if len(m)<15: return None,0
    src=np.float32([kr[x.queryIdx].pt for x in m]); dst=np.float32([ke[x.trainIdx].pt for x in m])
    A,inl=cv2.estimateAffinePartial2D(src,dst,method=cv2.RANSAC,ransacReprojThreshold=2.0,maxIters=3000)
    if A is None: return None,0
    s=np.hypot(A[0,0],A[0,1])
    if s<0.8 or s>3.5: return None,0
    return A,int(inl.sum())
BS=40
def score(E,R,A):
    w=cv2.warpAffine(R.astype(np.float32),A,(W,H),flags=cv2.INTER_LINEAR,borderValue=-1)
    e=E.astype(np.float32); good=0
    for y in range(0,H-BS+1,BS):
        for x in range(0,W-BS+1,BS):
            bw=w[y:y+BS,x:x+BS]
            if (bw<0).any(): continue
            be=e[y:y+BS,x:x+BS]
            if be.std()<6: continue
            a=be-be.mean(); c=bw-bw.mean()
            if (a*c).sum()/(np.linalg.norm(a)*np.linalg.norm(c)+1e-6)>0.85: good+=1
    return good
def run(edit, raw, out):
    E=frames(edit); R=frames(raw)
    RF=[None]*len(R)
    def rf(j):
        if RF[j] is None: RF[j]=feat(R[j])
        return RF[j]
    res=[]; prev=None; lastoff=0; prevgood=0
    for i in range(len(E)):
        e=E[i]; got=None
        if prev is not None:
            j=prev[0]+1
            if j<len(R):
                s=score(e,R[j],prev[1])
                if s>=max(12,0.8*prevgood): got=(j,prev[1],s)
        if got is None and (prev is not None or i%5==0):
            fe=feat(e); best=(None,None,0)
            off=(prev[0]-i) if prev else lastoff
            cands=list(range(max(0,i+off-6),min(len(R),i+off+100),3))
            if prev is None and i%30==0: cands+=list(range(0,len(R),10))
            for j in sorted(set(cands)):
                A,n=est(fe,rf(j))
                if A is not None and n>best[2]: best=(j,A,n)
            if best[0] is not None and best[2]>=25:
                j0=best[0]
                for j in range(max(0,j0-3),min(len(R),j0+4)):
                    A,n=est(fe,rf(j))
                    if A is not None:
                        s=score(e,R[j],A)
                        if got is None or s>got[2]: got=(j,A,s)
                if got is not None and got[2]<12: got=None
        if got is not None:
            # refino ECC
            try:
                A=got[1].astype(np.float32).copy()
                _,A=cv2.findTransformECC(R[got[0]].astype(np.float32),e.astype(np.float32),A,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,30,1e-4),None,3)
                s=score(e,R[got[0]],A)
                if s>=got[2]: got=(got[0],A,s)
            except cv2.error: pass
            prev=(got[0],got[1]); lastoff=got[0]-i; prevgood=got[2]
            A=got[1].astype(float).copy(); A[:,2]*=K
            res.append({"i":i,"j":int(got[0]),"A":A.tolist(),"s":int(got[2])})
        else:
            prev=None; res.append({"i":i,"j":None})
        if i%100==0: print(os.path.basename(edit)[:20],i,len(E),res[-1].get("j"),res[-1].get("s"),flush=True)
    for i in range(len(res)-2,-1,-1):
        if res[i]["j"] is None and res[i+1]["j"] is not None and res[i+1]["j"]>0:
            j=res[i+1]["j"]-1; A=np.array(res[i+1]["A"]); A2=A.copy(); A2[:,2]/=K
            sc=score(E[i],R[j],A2)
            if sc>=max(12,0.8*res[i+1]['s']): res[i]={"i":i,"j":j,"A":A.tolist(),"s":int(sc)}
    json.dump(res,open(out,"w"))
if __name__=="__main__": run(*sys.argv[1:4])

import subprocess, numpy as np, cv2, json, glob, os, pickle, sys
B="/tmp/claude-0/s/633295769654/scratchpad/plx/"
FF="/usr/local/lib/python3.13/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
W,H=360,640; STEP=6
orb=cv2.ORB_create(1000, fastThreshold=8)
def gray(path,step=1):
    vf=f"fps=30,select=not(mod(n\\,{step})),scale={W}:{H},format=gray" if step>1 else f"fps=30,scale={W}:{H},format=gray"
    raw=subprocess.run([FF,"-nostdin","-v","error","-i",path,"-vf",vf,"-fps_mode","passthrough","-f","rawvideo","-"],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,H,W)
srcs=sorted(glob.glob(B+"brutos/*.MOV"))+sorted(glob.glob(B+"brutos/B*.src"))
IDX=B+"src/index.pkl"
if os.path.exists(IDX): index=pickle.load(open(IDX,"rb"))
else:
    index=[]
    for s in srcs:
        G=gray(s,STEP)
        for k,g in enumerate(G):
            kp,de=orb.detectAndCompute(g,None)
            if de is not None and len(kp)>=20: index.append((os.path.basename(s),k*STEP,np.float32([p.pt for p in kp]),de))
        print("idx",s,len(G),flush=True)
    pickle.dump(index,open(IDX,"wb"))
bf=cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
def best(g,mask,only=None):
    kp,de=orb.detectAndCompute(g,mask)
    if de is None or len(kp)<15: return None
    pe=np.float32([p.pt for p in kp]); res=[]
    for name,j,pr,dr in index:
        if only and name!=only: continue
        m=bf.match(dr,de)
        if len(m)<12: continue
        src=pr[[x.queryIdx for x in m]]; dst=pe[[x.trainIdx for x in m]]
        A,inl=cv2.estimateAffinePartial2D(src,dst,method=cv2.RANSAC,ransacReprojThreshold=2.5,maxIters=500)
        if A is None: continue
        sc=np.hypot(A[0,0],A[0,1])
        if 0.5<sc<4: res.append((int(inl.sum()),name,j,round(float(sc),2)))
    res.sort(reverse=True); return res[:3]
if __name__=="__main__":
    out={}
    for n in sys.argv[1:]:
        I=json.load(open(B+f"clean/{n}.mp4.info.json")); A=json.load(open(B+f"al/{n}.json"))
        E=gray(B+f"e/{n}.mp4")
        endk=next((k for k in range(len(I)-1,0,-1) if I[k]["mean"]>=55),len(I))  # aprox
        segs=json.load(open(B+"src/gaps.json"))[n]
        R=[]
        for a,b in segs:
            for k in range(a,b+1,6):
                m=np.full((H,W),255,np.uint8)
                for c in I[k]["comps"]+[[l[0],l[1],l[2],l[3],0] for l in I[k]["labels"]]:
                    x,y,w,h=[int(v/3) for v in c[:4]]; m[max(0,y-8):y+h+8,max(0,x-8):x+w+8]=0
                m[:85]=0
                main={'01':'6669','02':'6671','03':'6672','04':'6673','05':'6674','06':'6676','07':'6677','08':'6678','09':'6679','10':'6680','11':'6682'}[n]
                r=best(E[k],m,f'IMG_{main}.MOV')
                if not r or r[0][0]<35: r=best(E[k],m)
                R.append((k,r))
                print(n,k,R[-1][1],flush=True)
        out[n]=R
        json.dump(R,open(B+f"src/loc_{n}.json","w"))

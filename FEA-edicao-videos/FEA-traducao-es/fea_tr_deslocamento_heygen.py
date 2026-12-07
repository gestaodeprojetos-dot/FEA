import cv2,numpy as np,sys,json,subprocess
FF="/usr/local/lib/python3.13/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
W,H=90,160
def rd(p): return np.frombuffer(subprocess.run([FF,"-nostdin","-v","error","-i",p,"-vf",f"scale={W}:{H},format=gray","-f","rawvideo","-"],capture_output=True).stdout,np.uint8).reshape(-1,H,W).astype(np.float32)
for n in sys.argv[1:]:
    e=rd(f"e/{n}.mp4"); s=rd(f"es/{n}.mp4"); N=len(e); R=[]
    for k in range(N):
        best=(1e9,0)
        for d in range(-10,11):
            if 0<=k+d<N:
                v=np.abs(s[k]-e[k+d]).mean()
                if v<best[0]: best=(v,d)
        z=np.abs(s[k]-e[k]).mean()
        R.append((k,best[1],round(float(best[0]),2),round(float(z),2)))
    json.dump(R,open(f"src/hgoff_{n}.json","w"))
    offs=[r[1] for r in R]; z=[r[3] for r in R]
    print(n,"d=0:",sum(o==0 for o in offs),"/",N,"z<2:",sum(v<2 for v in z),"z>4:",sum(v>4 for v in z))

import subprocess, numpy as np, sys, os
FF="/usr/local/lib/python3.13/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
W,H=54,96
def thumbs(path, fps=30):
    c=path+f".th{W}.npy"
    if os.path.exists(c): return np.load(c)
    raw=subprocess.run([FF,"-nostdin","-v","error","-i",path,"-vf",f"fps={fps},scale={W}:{H},format=gray","-f","rawvideo","-"],capture_output=True,check=True).stdout
    m=np.frombuffer(raw,np.uint8).reshape(-1,H,W).astype(np.float32); np.save(c,m); return m
if __name__=="__main__":
    for p in sys.argv[1:]: print(p, thumbs(p).shape)

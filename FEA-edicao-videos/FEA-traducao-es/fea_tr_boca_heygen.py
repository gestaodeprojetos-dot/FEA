"""Leva a sincronia labial do HeyGen (es) para o video limpo feito dos quadros editados (e).
So cola a regiao da boca quando o quadro do HeyGen nao foi reamostrado (deslocamento 0, sem mistura).
uso: lip.py NN base.mp4 saida.mp4"""
import cv2,numpy as np,json,sys,subprocess
cv2.setNumThreads(2)
FF="/usr/local/lib/python3.13/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
W,H=1080,1920
n,base,outp=sys.argv[1:4]
I=json.load(open(f"clean/{n}.mp4.info.json")); OFF=json.load(open(f"src/hgoff_{n}.json"))
NOLIP=json.load(open("code/nolip.json")).get(n,[])
def rd(p): return subprocess.Popen([FF,"-nostdin","-v","error","-i",p,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
dc,de,ds=rd(base),rd(f"e/{n}.mp4"),rd(f"es/{n}.mp4")
enc=subprocess.Popen([FF,"-nostdin","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-crf","14","-preset","medium","-threads","2","-pix_fmt","yuv420p",outp],stdin=subprocess.PIPE)
def get(p):
    b=p.stdout.read(W*H*3)
    return None if len(b)<W*H*3 else np.frombuffer(b,np.uint8).reshape(H,W,3)
FD=cv2.CascadeClassifier("models/haar.xml")
log=[]; k=0
while True:
    C=get(dc); E=get(de); S=get(ds)
    if C is None: break
    out=C
    ok= E is not None and S is not None and k<len(OFF) and not any(a<=k<=b for a,b in NOLIP)
    if ok: ok=all(OFF[j][1]==0 for j in range(max(0,k-2),min(len(OFF),k+3)))
    if ok:
        e4=cv2.resize(E,(270,480),interpolation=cv2.INTER_AREA).astype(np.float32); s4=cv2.resize(S,(270,480),interpolation=cv2.INTER_AREA).astype(np.float32)
        tm=np.zeros((480,270),np.uint8)
        for c in I[k]["comps"]+[[l[0],l[1],l[2],l[3],0] for l in I[k]["labels"]]:
            x,y,w,h=[int(v/4) for v in c[:4]]; tm[max(0,y-6):y+h+6,max(0,x-6):x+w+6]=1
        tm[:65]=1
        bg=tm==0
        # correcao de cor global do HeyGen (por canal, linear)
        g=[]; 
        for ch in range(3):
            a,b=np.polyfit(s4[...,ch][bg][::7],e4[...,ch][bg][::7],1); g.append((a,b))
        sc=np.stack([s4[...,ch]*g[ch][0]+g[ch][1] for ch in range(3)],2)
        D=cv2.GaussianBlur(np.abs(sc-e4).max(2),(0,0),2); D[tm>0]=0
        m=(D>12).astype(np.uint8)
        m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
        nn,lab,st,_=cv2.connectedComponentsWithStats(m,8)
        comps=[i for i in range(1,nn) if st[i,4]>=25]
        if comps:
            big=max(comps,key=lambda i:st[i,4]); x,y,w,h,a=st[big]
            frac=m.sum()/m.size
            # boca: um bloco compacto, nada espalhado pelo quadro
            lum=e4[y:y+h,x:x+w].mean()
            g2=cv2.cvtColor(cv2.resize(E,(360,640),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
            faces=[f*3 for f in FD.detectMultiScale(g2,1.1,5,minSize=(50,50)) if f[2]*3>=150]
            bx,by=(x+w/2)*4,(y+h/2)*4
            inface=any(fx<=bx<=fx+fw and fy+0.45*fh<=by<=fy+1.2*fh for fx,fy,fw,fh in faces)
            if inface and lum>70 and a>=40 and w<=110 and h<=90 and frac<0.03 and a>=0.6*m.sum():
                mm=(lab==big).astype(np.float32)
                mm=cv2.dilate(mm,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))
                mm=cv2.GaussianBlur(mm,(0,0),3); mm[tm>0]=0
                M=cv2.resize(mm,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]
                Sf=S.astype(np.float32); Sc=np.stack([Sf[...,ch]*g[ch][0]+g[ch][1] for ch in range(3)],2)
                out=(Sc*M+C.astype(np.float32)*(1-M)).clip(0,255).astype(np.uint8)
                log.append([k,int(x*4),int(y*4),int(w*4),int(h*4)])
    enc.stdin.write(np.ascontiguousarray(out).tobytes()); k+=1
enc.stdin.close(); enc.wait()
json.dump(log,open(outp+".lip.json","w")); print(n,"quadros",k,"com boca HeyGen",len(log))

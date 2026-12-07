import numpy as np, glob, sys, os
sys.path.insert(0,os.path.dirname(__file__))
from thumbs import thumbs
B=sorted(glob.glob(sys.argv[1]+"/*.MOV"))
def nz(m,r0,r1):
    m=m[:,int(r0*96):int(r1*96),:].reshape(len(m),-1); m=m-m.mean(1,keepdims=True)
    return m/(np.linalg.norm(m,axis=1,keepdims=True)+1e-6)
bt={b:nz(thumbs(b),0.33,0.62) for b in B}
for e in sorted(glob.glob(sys.argv[2]+"/*.mp4")):
    en=nz(thumbs(e),0.33,0.62)
    best=np.full(len(en),-1.0); src=[None]*len(en); idx=np.zeros(len(en),int)
    for b,bn in bt.items():
        c=en@bn.T; j=c.argmax(1); s=c.max(1)
        for i in np.where(s>best)[0]: best[i]=s[i]; src[i]=os.path.basename(b)[4:8]; idx[i]=j[i]
    # segments
    out=[];st=0
    for i in range(1,len(en)+1):
        if i==len(en) or src[i]!=src[st] or abs((idx[i]-i)-(idx[st]-st))>2 or (best[i]>0.9)!=(best[st]>0.9):
            out.append((st/30,i/30,src[st],round((idx[st]-st)/30,2),round(float(best[st:i].mean()),3))); st=i
    print(os.path.basename(e)[:25]); 
    for o in out:
        if o[1]-o[0]>=0.2: print("  %.2f-%.2f %s off=%s s=%s"%o)

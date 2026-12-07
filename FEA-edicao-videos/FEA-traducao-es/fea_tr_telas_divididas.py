import cv2,numpy as np,json,sys
B="/tmp/claude-0/s/633295769654/scratchpad/plx/"
out={}
for n in sys.argv[1:]:
    c=cv2.VideoCapture(B+f"e/{n}.mp4"); k=0; S=[]
    while True:
        ok,f=c.read()
        if not ok: break
        band=f[900:1020].astype(np.int16)
        red=(band[...,2]>170)&(band[...,1]<90)&(band[...,0]<100)
        rows=np.where(red.mean(1)>0.55)[0]
        if len(rows): S.append((k,int(rows.min()+900)))
        k+=1
    segs=[]
    for k,y in S:
        if segs and k<=segs[-1][1]+2: segs[-1][1]=k
        else: segs.append([k,k,y])
    out[n]=segs; print(n,segs,flush=True)
json.dump(out,open(B+"src/splits.json","w"))

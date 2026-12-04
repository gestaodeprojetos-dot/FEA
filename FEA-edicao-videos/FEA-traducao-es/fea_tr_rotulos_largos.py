import cv2,numpy as np,json,sys
n=sys.argv[1]; P=f'clean/{n}.mp4.info.json'; I=json.load(open(P))
cap=cv2.VideoCapture(f'e/{n}.mp4'); k=0; add=0; ws=set()
while k<len(I):
    ok,f=cap.read()
    if not ok: break
    b,g,r=[f[...,c].astype(np.int16) for c in range(3)]
    red=((r>180)&(g<90)&(b<100)).astype(np.uint8)
    red=cv2.morphologyEx(red,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_RECT,(9,9)))
    nn,lab,st,_=cv2.connectedComponentsWithStats(red,8)
    for x,y,w,h,ar in st[1:]:
        if x<=70 and 40<=h<=110 and 300<=w<=420 and ar>0.6*w*h:
            if not any(abs(L[0]-x)<10 and abs(L[1]-y)<10 for L in I[k]['labels']):
                I[k]['labels'].append([int(x),int(y),int(w),int(h)]); add+=1; ws.add(int(w))
    k+=1
json.dump(I,open(P,'w')); print(n,'added',add,sorted(ws))

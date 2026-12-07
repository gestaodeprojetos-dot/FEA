import json,sys
for n in sys.argv[1:]:
    I=json.load(open(f'clean/{n}.mp4.info.json'))
    cen=lambda c: abs(c[0]+c[2]/2-540)<170
    hi=None; he=-1
    for k,inf in enumerate(I[:300]):
        hs=[c for c in inf['comps'] if c[1]<720 and cen(c) and 35<=c[3]<=110]
        if hs:
            if hi is None: hi=k
            if k<=max(he,hi)+6: he=k
        elif hi is not None and k>he+6: break
    cs=[c for k in range(hi,he+1) for c in I[k]['comps'] if c[1]<720 and cen(c) and 35<=c[3]<=110]
    L=[]
    for x,y,w,h,_ in sorted(cs,key=lambda c:c[1]):
        for b in L:
            if y < b[3] and y+h > b[1]:
                b[0]=min(b[0],x); b[1]=min(b[1],y); b[2]=max(b[2],x+w); b[3]=max(b[3],y+h); break
        else: L.append([x,y,x+w,y+h])
    B=[[b[0]-20,b[1]-14,b[2]-b[0]+40,b[3]-b[1]+28] for b in L]
    stop=60 if n=='01' else hi+20
    json.dump(B,open(f'clean/{n}_head.json','w')); print(n,hi,he,stop,B)
    open(f'clean/{n}_head.stop','w').write(str(stop))

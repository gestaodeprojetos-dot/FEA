import numpy as np,sys
from PIL import Image
B='/tmp/claude-0/-home-user-FEA/f6894fde-2d52-509f-b7f2-a41d4e7cfe5c/scratchpad/mpl/bases/'
def mask(a,kind):
    r,g,b=[a[...,i].astype(int) for i in range(3)]
    if kind=='white': return (r>200)&(g>200)&(b>200)
    if kind=='red': return (r>170)&(g<90)&(b<110)
    if kind=='dark': return (r<90)&(g<90)&(b<90)
    if kind=='green': return (g>150)&(r<120)
    if kind=='light': return (r>150)&(g>150)&(b>150)
    if kind=='notred': return ~((r>170)&(g<90)&(b<110))
def lines(f,box,kinds,gap=3,minpx=2):
    a=np.array(Image.open(B+f).convert('RGB'))
    x0,y0,x1,y1=box; s=a[y0:y1,x0:x1]
    m=np.zeros(s.shape[:2],bool)
    for k in kinds.split('+'): m|=mask(s,k)
    rows=m.sum(1)>=minpx; out=[];y=0
    while y<len(rows):
        if rows[y]:
            ys=y
            while y<len(rows) and (rows[y] or rows[y:y+gap].any()): y+=1
            cols=np.where(m[ys:y].any(0))[0]
            out.append((x0+cols[0],y0+ys,x0+cols[-1]+1,y0+y))
        y+=1
    return out
if __name__=='__main__':
    f=sys.argv[1]; box=tuple(map(int,sys.argv[2].split(','))); k=sys.argv[3]; gap=int(sys.argv[4]) if len(sys.argv)>4 else 3
    for l in lines(f,box,k,gap): print(l, 'h',l[3]-l[1],'w',l[2]-l[0])
def words(f,box,kinds,gap=7):
    a=np.array(Image.open(B+f).convert('RGB')); x0,y0,x1,y1=box; s=a[y0:y1,x0:x1]
    m=np.zeros(s.shape[:2],bool)
    for k in kinds.split('+'): m|=mask(s,k)
    c=m.any(0); out=[];x=0
    while x<len(c):
        if c[x]:
            xs=x
            while x<len(c) and c[x:x+gap].any(): x+=1
            out.append((x0+xs,x0+x))
        x+=1
    return out

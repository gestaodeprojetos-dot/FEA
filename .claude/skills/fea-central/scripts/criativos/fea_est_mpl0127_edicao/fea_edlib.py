import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
FD='/tmp/claude-0/-home-user-FEA/f6894fde-2d52-509f-b7f2-a41d4e7cfe5c/scratchpad/trab/fonts/'
FONTS={'ml':'Montserrat-300','mr':'Montserrat-400','mm':'Montserrat-Medium','msb':'Montserrat-600','mb':'Montserrat-700','mxb':'Montserrat-800',
 'rl':'Roboto-300','rr':'Roboto-400','rm':'Roboto-500','rb':'Roboto-700','rk':'Roboto-900','ir':'Inter-500','ib':'Inter-600','irr':'Inter-400',
 'g':'EBGaramond-Regular','gm':'EBGaramond-Medium','pj':'PJS-700','pjs':'PJS-600','pjr':'PJS-400','it':'InterTight-700','its':'InterTight-600','is':'InstrSans-700','iss':'InstrSans-600'}
_c={}
def F(k,cap):
    """font k with cap height = cap px"""
    key=(k,cap)
    if key in _c: return _c[key]
    s=int(cap*1.4)
    for _ in range(6):
        f=ImageFont.truetype(FD+FONTS[k]+'.ttf',s); b=f.getbbox('H',anchor='ls'); h=-b[1]
        s=max(4,round(s*cap/h))
    f=ImageFont.truetype(FD+FONTS[k]+'.ttf',s); _c[key]=f; return f
def px(im,x,y):
    return im.getpixel((x,y))[:3]
def fill(im,box,col):
    ImageDraw.Draw(im).rectangle(box,fill=col)
def inpaint(im,box,thr=40,dil=5,rad=9,ref=None):
    """remove text inside box: mask = pixels far from local background (median-blurred)"""
    a=np.array(im.convert('RGB'))
    x0,y0,x1,y1=box
    s=a[y0:y1,x0:x1].astype(int)
    if ref=='blur':
        bg=cv2.medianBlur(a[y0:y1,x0:x1],min(99,((min(x1-x0,y1-y0)//2)|1))).astype(int)
    elif ref is None:
        # background = row-wise interpolation between left and right border medians (handles gradients)
        L=np.median(s[:,:3],1); R=np.median(s[:,-3:],1)
        t=np.linspace(0,1,s.shape[1])[None,:,None]
        bg=(L[:,None,:]*(1-t)+R[:,None,:]*t)
    else:
        bg=np.full_like(s,ref)
    d=np.abs(s-bg).sum(2)
    m=(d>thr).astype(np.uint8)*255
    m=cv2.dilate(m,np.ones((dil,dil),np.uint8))
    full=np.zeros(a.shape[:2],np.uint8); full[y0:y1,x0:x1]=m
    r=cv2.inpaint(a,full,rad,cv2.INPAINT_TELEA)
    out=Image.fromarray(r); im.paste(out.crop(box),box[:2])
def inpaint_mask(im,box,cond,dil=7,rad=11):
    a=np.array(im.convert('RGB')); x0,y0,x1,y1=box
    s=a[y0:y1,x0:x1].astype(int)
    m=cond(s[...,0],s[...,1],s[...,2]).astype(np.uint8)*255
    m=cv2.dilate(m,np.ones((dil,dil),np.uint8))
    full=np.zeros(a.shape[:2],np.uint8); full[y0:y1,x0:x1]=m
    r=cv2.inpaint(a,full,rad,cv2.INPAINT_TELEA); im.paste(Image.fromarray(r).crop(box),box[:2])
def width(segs,cap,track=0):
    return sum(F(k,cap).getlength(t)+track*len(t) for t,k,c in segs)
def line(im,x,base,segs,cap,align='l',strike=None,track=0):
    """segs: [(text,fontkey,color)]; x = left / center / right; base = baseline y"""
    d=ImageDraw.Draw(im); w=width(segs,cap,track)
    if align=='c': x=x-w/2
    elif align=='r': x=x-w
    for t,k,c in segs:
        f=F(k,cap)
        if track:
            for ch in t:
                d.text((x,base),ch,font=f,fill=c,anchor='ls'); x+=f.getlength(ch)+track
        else:
            st=x; d.text((x,base),t,font=f,fill=c,anchor='ls'); x+=f.getlength(t)
            if strike and t in strike:
                d.line((st-4,base-cap*0.45,x+4,base-cap*0.5),fill=strike[t][0],width=strike[t][1])
    return x
def boxat(im,x,y,tol=6):
    a=np.array(im.convert('RGB')).astype(int); c=a[y,x]
    ok=lambda yy,xx: np.abs(a[yy,xx]-c).sum()<=tol
    x0=x
    while x0>0 and ok(y,x0-1): x0-=1
    x1=x
    while x1<a.shape[1]-1 and ok(y,x1+1): x1+=1
    y0=y
    while y0>0 and ok(y0-1,x0+2): y0-=1
    y1=y
    while y1<a.shape[0]-1 and ok(y1+1,x0+2): y1+=1
    return (x0,y0,x1,y1),tuple(c)
def wrap(segs,cap,maxw):
    """segs [(text,font,color)] -> list of lines (list of segs) wrapped by words"""
    toks=[]
    for t,k,c in segs:
        parts=t.split(' ')
        for i,p in enumerate(parts):
            toks.append([p,k,c, i<len(parts)-1])  # trailing space flag
    lines=[];cur=[];
    def lw(l): return width([(w+(' ' if s else ''),k,c) for w,k,c,s in l],cap)
    for tk in toks:
        if tk[0]=='' : 
            if cur: cur[-1][3]=True
            continue
        test=cur+[tk]
        if cur and width([(w+' ',k,c) for w,k,c,s in test[:-1]]+[(tk[0],tk[1],tk[2])],cap)>maxw:
            lines.append(cur); cur=[tk]
        else: cur=test
    if cur: lines.append(cur)
    out=[]
    for l in lines:
        segs2=[]
        for j,(w,k,c,s) in enumerate(l):
            txt=w+(' ' if j<len(l)-1 else '')
            if segs2 and segs2[-1][1]==k and segs2[-1][2]==c: segs2[-1]=(segs2[-1][0]+txt,k,c)
            else: segs2.append((txt,k,c))
        out.append(segs2)
    return out

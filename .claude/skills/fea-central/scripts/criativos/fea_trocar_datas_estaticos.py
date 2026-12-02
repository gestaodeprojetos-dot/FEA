import json,re,cv2,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
MF='/tmp/claude-0/-home-user-FEA/f6894fde-2d52-509f-b7f2-a41d4e7cfe5c/scratchpad/trab/fonts/Montserrat.ttf'
def font(sz,w='Regular'):
  f=ImageFont.truetype(MF,sz); f.set_variation_by_name(w); return f
o=json.load(open('ocr.json'))
SERIF='/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'
# regra: regex na linha OCR -> (alinhamento, {indice_bloco:(texto_original,texto_novo)})
RULES=[
 (r'^Segunda',            'L',{0:('Segunda,','Terça,'),1:('09/11','12/01')}),
 (r'^segunda,',           'L',{0:('segunda,','terça,')}),
 (r'^segunda$',           'L',{0:('segunda','terça')}),
 (r'^dia 09',             'L',{1:('09/11','12/01')}),
 (r'^Dia 09/11,',         'L',{1:('09/11,','12/01,')}),
 (r'^Dia 09/11$',         'L',{1:('09/11','12/01')}),
 (r'^Comeca dia 9',       'C',{2:('9','12')}),
 (r'^novembro',           'C',{0:('novembro,','janeiro,')}),
 (r'^09/11',              'C',{0:('09/11','12/01')}),
 (r'^9 ?DE ?NOVEMBRO',    'C',{0:('9','12'),2:('NOVEMBRO','JANEIRO')}),
 (r'^No dia ?[o0]9',      'C',{2:('09/11,','12/01,')}),
]
def bg_and_mask(reg):
  r=reg.astype(float)
  border=np.concatenate([r[0],r[-1],r[:,0],r[:,-1]])
  b=np.median(border,0)
  d=np.sqrt(((r-b)**2).sum(2))/1.2
  return d, b
def clean_mask(m):
  from scipy import ndimage
  lab,n=ndimage.label(m); H=m.shape[0]; keep=np.zeros_like(m)
  for i in range(1,n+1):
    ys,xs=np.where(lab==i)
    touch=ys.min()<=1 or ys.max()>=H-2
    cy=ys.mean()
    if touch and (ys.max()-ys.min())<0.4*H: continue
    keep|=lab==i
  return keep
def own_mask(m,by0,by1):
  from scipy import ndimage
  lab,n=ndimage.label(m); keep=np.zeros_like(m)
  for i in range(1,n+1):
    ys,xs=np.where(lab==i)
    inside=((ys>=by0)&(ys<=by1)).mean()
    if inside>=0.5: keep|=lab==i
  return keep
def stroke(maskb):
  from scipy import ndimage
  dt=ndimage.distance_transform_edt(maskb)
  v=dt[dt>0]; return np.percentile(v,90) if len(v) else 0
def blobs(mask,h,k=None):
  col=mask.any(0); xs=np.where(col)[0]
  if len(xs)==0: return []
  runs=[];s=xs[0];p=xs[0]
  for x in xs[1:]:
    if x-p>max(4,0.28*h): runs.append((s,p));s=x
    p=x
  runs.append((s,p)); return runs
def ntok(t):
  if re.match(r'^9 ?DE ?NOVEMBRO',t,re.I): return 5
  if re.match(r'^novembro',t,re.I): return 4
  if re.match(r'^Comeca dia',t,re.I): return 4
  u=re.sub(r'(dia)(?=\S)',r'\1 ',t)
  u=re.sub(r',(?=\S)',', ',u)
  u=re.sub(r'\s*[-–•]\s*',' - ',u)
  return len(u.split())
def blobs_k(mask,k):
  col=mask.any(0); xs=np.where(col)[0]
  if len(xs)==0: return []
  runs=[];s=xs[0];p=xs[0]
  for x in xs[1:]:
    if x-p>1: runs.append((s,p));s=x
    p=x
  runs.append((s,p))
  if len(runs)<=k: return runs
  gaps=sorted(range(len(runs)-1),key=lambda i:runs[i+1][0]-runs[i][1],reverse=True)[:k-1]
  cuts=sorted(gaps); out=[];st=0
  for c in cuts: out.append((runs[st][0],runs[c][1])); st=c+1
  out.append((runs[st][0],runs[-1][1])); return out
def fit(text,width,serif,weight):
  lo,hi=6,400
  while lo<hi:
    m=(lo+hi+1)//2
    f=ImageFont.truetype(SERIF,m) if serif else font(m,weight)
    if f.getbbox(text)[2]-f.getbbox(text)[0]<=width: lo=m
    else: hi=m-1
  return ImageFont.truetype(SERIF,lo) if serif else font(lo,weight)
def ink(text,f):
  bb=f.getbbox(text); im=Image.new('L',(bb[2]-bb[0]+4,bb[3]-bb[1]+4)); ImageDraw.Draw(im).text((2-bb[0],2-bb[1]),text,font=f,fill=255)
  a=np.array(im)>128; return a.sum()/max(1,(a.any(0).sum()*a.any(1).sum()))
def process(name,serif=False,log=[]):
  im=np.array(Image.open('est/'+name).convert('RGB'))
  out=im.copy(); changed=0
  for box,text,sc in o[name]:
    t=text.strip(); rule=None
    for rx,al,rep in RULES:
      if re.search(rx,t,re.I if rx.startswith('^9') or 'No dia' in rx or 'Comeca' in rx or 'novembro' in rx else 0): rule=(al,rep);break
    if not rule: continue
    al,rep=rule
    if 'Ads 32' in name and t.startswith('Dia'): rep={1:('09/11,','12/01,')}
    xs=[p[0] for p in box]; ys=[p[1] for p in box]
    bh=max(ys)-min(ys); P=int(bh*0.6)
    x0,x1=int(min(xs))-6,int(max(xs))+6; y0,y1=int(min(ys))-P,int(max(ys))+P
    x0=max(0,x0);y0=max(0,y0); y1=min(out.shape[0],y1)
    reg=out[y0:y1,x0:x1].copy(); d,b=bg_and_mask(reg)
    m=own_mask(d>45,int(min(ys))-y0,int(max(ys))-y0); h=y1-y0
    rows=np.where(m.any(1))[0]; ty0,ty1=rows[0],rows[-1]
    by0,by1=int(min(ys))-y0,int(max(ys))-y0
    bl=blobs_k(m[by0:by1+1],ntok(t))
    if re.match(r'^novembro',t,re.I) and len(bl)>1:
      from scipy import ndimage
      raw=d>45; lab,nn=ndimage.label(raw)
      for i in range(1,nn+1):
        comp=lab==i; yy,xx=np.where(comp)
        if yy.min()<by0 and yy.max()>by0 and xx.min()<bl[1][1] and xx.max()>bl[1][0] and comp[by0:].sum()<0.5*comp.sum() or (yy.min()<by0 and yy.max()>=by0-0.4*(by1-by0) and yy.max()<=by0+3 and xx.min()>=bl[1][0]-3 and xx.max()<=bl[1][1]+3):
          lo=max(yy.min(),int(by0-0.5*(by1-by0)))
          widths=[(comp[r].sum(),r) for r in range(lo,min(by0,yy.max())+1)]
          if not widths: continue
          neck=min(widths)[1]
          add=comp.copy(); add[:neck+1]=False
          add[:, :bl[1][0]-3]=False; add[:, bl[1][1]+4:]=False
          m|=add
    if max(rep)>=len(bl): log.append(f'{name}: "{t}" blocos={len(bl)} insuficiente'); continue
    # cores e alfa por bloco
    alpha=np.zeros_like(d)
    for (a_,c_) in bl:
      sd=d[:,a_:c_+1]; mm=m[:,a_:c_+1]
      if mm.any(): alpha[:,a_:c_+1]=np.clip(sd/max(40,np.percentile(sd[mm],97)),0,1)
    alpha*=cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))
    pieces=[]
    for i,(a,c) in enumerate(bl):
      sub=m[:,a:c+1]; rr=np.where(sub.any(1))[0]
      if i in rep:
        orig,new=rep[i]
        cols=reg[:,a:c+1][sub & (d[:,a:c+1]>=np.percentile(d[:,a:c+1][sub],60))]
        color=tuple(int(v) for v in np.median(cols,0))
        best=None
        for w in (['Regular'] if serif else (['SemiBold'] if re.match(r'^9 ?DE',t,re.I) else ['Regular','Medium','SemiBold','Bold','ExtraBold'])):
          f=fit(orig,c-a+1,serif,w)
          bb=f.getbbox(orig); ti=Image.new('L',(bb[2]-bb[0]+8,bb[3]-bb[1]+8)); ImageDraw.Draw(ti).text((4-bb[0],4-bb[1]),orig,font=f,fill=255)
          sdd=d[:,a:c+1]*sub; half=sdd>0.5*np.percentile(sdd[sub],95)
          sc2=abs((np.array(ti)>128).sum()-half.sum())/max(1,half.sum())
          if best is None or sc2<best[0]: best=(sc2,f)
        f=best[1]; ob=f.getbbox(orig); nb=f.getbbox(new)
        # baseline: alinhar topo do bloco ao topo do texto original renderizado
        pieces.append(('new',new,f,color,a,c,rr[0]-ob[1], nb[2]-nb[0], nb[0]))
      else:
        pieces.append(('old',a,c))
    first=min(rep)
    # apaga do primeiro bloco alterado em diante
    ea=bl[first][0]; 
    em=np.zeros(m.shape,np.uint8); em[:,ea:]=cv2.dilate(m[:,ea:].astype(np.uint8),np.ones((5,5),np.uint8))
    if al=='C': em=cv2.dilate(m.astype(np.uint8),np.ones((5,5),np.uint8))
    patchsrc=reg.copy(); alsrc=alpha.copy()
    clean=cv2.inpaint(reg,em*255,5,cv2.INPAINT_TELEA)
    widths=[]
    for p in pieces:
      widths.append(p[7] if p[0]=='new' else p[2]-p[1]+1)
    gaps=[bl[i+1][0]-bl[i][1]-1 for i in range(len(bl)-1)]
    total=sum(widths)+sum(gaps)
    if al=='C': x=(bl[0][0]+bl[-1][1])/2-total/2; start=0
    else: x=bl[first][0]; start=first
    canvas=Image.fromarray(clean).convert('RGBA')
    for i in range(start,len(pieces)):
      p=pieces[i]
      if p[0]=='old':
        a,c=p[1],p[2]
        rgba=np.dstack([patchsrc[:,a:c+1],(alsrc[:,a:c+1]*255).astype(np.uint8)])
        canvas.alpha_composite(Image.fromarray(rgba,'RGBA'),(int(round(x)),0))
      else:
        _,new,f,color,a,c,dy,wn,nx0=p
        ImageDraw.Draw(canvas).text((x-nx0,dy),new,font=f,fill=color+(255,))
      x+=widths[i]+(gaps[i] if i<len(gaps) else 0)
    out[y0:y1,x0:x1]=np.array(canvas.convert('RGB')); changed+=1
    log.append(f'{name}: "{t}" ok')
  return out,changed
if __name__=='__main__':
  log=[]
  names=sys.argv[1:] or sorted(o)
  for n in names:
    res,ch=process(n,serif=('Ads 44' in n),log=log)
    Image.fromarray(res).save('est_out/'+n)
  print('\n'.join(log))

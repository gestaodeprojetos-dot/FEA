from fea_edlib import *
B='../bases/'; O='../out/'
R=(255,19,54); W=(255,255,255); K=(13,14,18); BX=(243,238,231)
H=[[('Não é tarde para atualizar sua','rb',W)],[('técnica de preenchimento labial','rb',W)]]
for fmt,obox,cap,b1,b2,pad,pl,pcap,pb,pp in [
   ('feed',(237,524,848,651),34,578,626,28,
      [[('evitando artificialidade, nodulações e bico de pato.','rr',K)]],18,805,31),
   ('story',(172,1057,912,1211),41,1123,1182,32,
      [[('próxima consulta, evitando artificialidade,','rr',K)],[('nodulações e bico de pato.','rr',K)]],21,1433.5,37.5)]:
    im=Image.open(B+f'ads08_{fmt}.png').convert('RGB')
    cx=(obox[0]+obox[2])/2
    mw=max(width(l,cap) for l in H)
    c=cap
    while mw+2*pad>min(860, 1080-2*60): c-=1; mw=max(width(l,c) for l in H)
    half=max((obox[2]-obox[0])/2, mw/2+pad)
    fill(im,(round(cx-half),obox[1],round(cx+half),obox[3]),R)
    line(im,cx,b1,H[0],c,'c'); line(im,cx,b2,H[1],c,'c')
    # paragraph lines
    for i,l in enumerate(pl):
        y=pb+i*pp
        fill(im,(obox[0]-60 if fmt=='feed' else 215,round(y-pcap-8),(obox[2]+60) if fmt=='feed' else 868,round(y+9)),BX)
        line(im,541 if fmt=='story' else 543,y,l,pcap,'c')
    print(fmt,'cap',c,'box',cx-half,cx+half)
    im.save(O+f'est_jan27_mpl_014_{fmt}.png')

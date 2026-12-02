import sys
from fea_est_mtb0127_captacao import *
def dark(t): return (t,(15,15,15),'Bold')
def live_badge(img,fmt):
  W=img.size[0]; d=ImageDraw.Draw(img); s=30 if fmt=='feed' else 40; x,y=(62,62) if fmt=='feed' else (80,170)
  if fmt=='feed': return
def envelope(img,cx,y,sc):
  d=ImageDraw.Draw(img); w,h=520*sc,320*sc; x=cx-w/2
  d.rounded_rectangle((x,y,x+w,y+h),radius=14*sc,fill=(236,236,232))
  d.polygon([(x,y+8*sc),(cx,y+h*0.58),(x+w,y+8*sc)],fill=(214,214,208))
  d.line([(x,y+h),(cx,y+h*0.5),(x+w,y+h)],fill=(205,205,198),width=int(3*sc))
  d.ellipse((cx-42*sc,y+h*0.58-42*sc,cx+42*sc,y+h*0.58+42*sc),fill=G)
  d.text((cx,y+h*0.58),'MTB',font=F(26*sc,'ExtraBold'),fill=(5,20,12),anchor='mm')
def brands(img,cx,y,sc):
  names=['Botox','Botulim','Botulift','Prosigne','Xeomin','Nabota','Dysport','Letybo']
  d=ImageDraw.Draw(img); f=F(24*sc,'SemiBold'); rows=[names[:4],names[4:]]
  for r,row in enumerate(rows):
    ws=[f.getlength(n)+36*sc for n in row]; tot=sum(ws)+12*sc*(len(row)-1); x=cx-tot/2
    for n,w in zip(row,ws):
      yy=y+r*58*sc; d.rounded_rectangle((x,yy,x+w,yy+44*sc),radius=22*sc,outline=G,width=max(2,int(2*sc))); d.text((x+w/2,yy+22*sc),n,font=f,fill=WH,anchor='mm'); x+=w+12*sc
def probsol(img,cx,y,sc):
  d=ImageDraw.Draw(img); W=img.size[0]; cw=440*sc; gap=24*sc; x1=cx-cw-gap/2; x2=cx+gap/2; h=470*sc
  d.rounded_rectangle((x1,y,x1+cw,y+h),radius=18*sc,fill=(40,16,16)); d.rounded_rectangle((x2,y,x2+cw,y+h),radius=18*sc,fill=(8,44,28))
  d.text((x1+cw/2,y+40*sc),'Seus problemas',font=F(32*sc,'ExtraBold'),fill=(255,110,110),anchor='mm')
  d.text((x2+cw/2,y+40*sc),'Nossa solução',font=F(32*sc,'ExtraBold'),fill=G,anchor='mm')
  probs=['Dúvida sobre qual marca usar','Resultado que dura pouco','Retoque no retorno','Insegurança com técnicas funcionais','Agenda vazia']
  yy=y+95*sc; f=F(23*sc,'Medium')
  for pr in probs:
    d.text((x1+28*sc,yy),'✘',font=ImageFont.truetype(SYM,int(22*sc)),fill=(255,110,110))
    for ln in layout([(pr,WH,'Medium')],23*sc,cw-80*sc):
      xx=x1+62*sc
      for p_,c,w,wl in ln: d.text((xx,yy),p_,font=f,fill=WH); xx+=wl
      yy+=30*sc
    yy+=40*sc-30*sc+10*sc
  logo(img,cw*0.78,x2+cw/2,y+150*sc,'c')
  ff=F(26*sc,'ExtraBold')
  for i,t in enumerate(['12/01 • 20H','ONLINE E GRATUITO']): d.text((x2+cw/2,y+300*sc+i*40*sc),t,font=ff,fill=G,anchor='mm')
def chat(img,cx,y,sc):
  d=ImageDraw.Draw(img); w=760*sc; x=cx-w/2
  d.text((x+10*sc,y),'Você perguntou:',font=F(26*sc,'Medium'),fill=(170,170,170))
  y+=45*sc; f=F(34*sc,'Bold'); lines=layout([('Dr. João, qual marca de toxina dura mais?',(15,15,15),'Bold')],34*sc,w-80*sc)
  bh=len(lines)*34*sc*1.3+50*sc
  d.rounded_rectangle((x,y,x+w,y+bh),radius=30*sc,fill=WH); d.polygon([(x+30*sc,y+bh-4),(x+10*sc,y+bh+28*sc),(x+80*sc,y+bh-4)],fill=WH)
  yy=y+25*sc
  for ln in lines:
    xx=x+40*sc
    for p_,c,ww,wl in ln: d.text((xx,yy),p_,font=f,fill=c); xx+=wl
    yy+=34*sc*1.3
def ticket(img,fmt):
  W,H=img.size; s=1.0 if fmt=='feed' else 1.25
  t=Image.new('RGBA',(int(330*s),int(150*s)),(0,0,0,0)); d=ImageDraw.Draw(t)
  d.rounded_rectangle((0,0,t.width-1,t.height-1),radius=16*s,fill=G)
  for cy in (t.height/2,): d.ellipse((-22*s,cy-22*s,22*s,cy+22*s),fill=(0,0,0,0)); d.ellipse((t.width-22*s,cy-22*s,t.width+22*s,cy+22*s),fill=(0,0,0,0))
  d.line((t.width*0.7,14*s,t.width*0.7,t.height-14*s),fill=(5,60,35),width=int(3*s))
  d.text((t.width*0.35,t.height*0.36),'INGRESSO',font=F(22*s,'Bold'),fill=(5,20,12),anchor='mm')
  d.text((t.width*0.35,t.height*0.66),'12/01 • 20H',font=F(34*s,'ExtraBold'),fill=(5,20,12),anchor='mm')
  d.text((t.width*0.85,t.height/2),'MTB',font=F(26*s,'ExtraBold'),fill=(5,20,12),anchor='mm')
  t=t.rotate(-10,expand=True,resample=Image.BICUBIC)
  img.alpha_composite(t,(int(W*0.56 if fmt=='feed' else W*0.52),int((H*0.64) if fmt=='feed' else H*0.40)))
def livebadge_head(): return [('ESTAMOS ',WH,'ExtraBold'),('● ',RED,'ExtraBold'),('AO VIVO',RED,'ExtraBold')]
DT_Z=[[g('12/01 • 20H • AO VIVO NO ZOOM')]]
S2={
'037':('B',dict(blocks=[([[('FALTAM 3 DIAS',G,'Black')]],96,1.1,18),([[n('para você dominar as '),g('9 técnicas avançadas de toxina botulínica'),n('.')]],40,1.3,40),([[b('12/01 • 20H • AO VIVO NO ZOOM')]],32,1.2,30)],cta='Toque em Saiba Mais e garanta sua participação')),
'038':('B',dict(blocks=[([[('FALTAM 2 DIAS',G,'Black')]],96,1.1,18),([[n('para você entender as diferenças entre as '),g('8 marcas de toxina botulínica'),n('.')]],40,1.3,40),([[b('12/01 • 20H • AO VIVO NO ZOOM')]],32,1.2,30)],cta='Toque em Saiba Mais e garanta sua participação')),
'039':('B',dict(blocks=[([[('AMANHÃ',G,'Black')]],110,1.1,18),([[n('você vai descobrir por que o resultado em toxina botulínica não depende apenas da aplicação.')]],40,1.3,40),([[b('12/01 • 20H • AO VIVO NO ZOOM')]],32,1.2,8),([[g('AO VIVO E SEM REPLAY')]],30,1.2,30)],cta='Toque em Saiba Mais e garanta sua participação')),
'040':('A',dict(photo='M5539',head=[[g('NÃO ESQUEÇA:')],[b('Amanhã, às 20h, acontece a Masterclass em Toxina Botulínica.')]],body=[],date=[[g('AO VIVO E SEM REPLAY')]],cta='Toque em Saiba Mais',ctasub='e ative o lembrete')),
'041':('A',dict(photo='M5522',live=True,head=[livebadge_head()],body=[[n('Ainda dá tempo de participar da Masterclass em Toxina Botulínica e entender por que alguns profissionais apenas aplicam, enquanto outros se tornam referência.')]],date=[],cta='Assista pelo Zoom')),
'042':('A',dict(photo='M5509',head=[[b('Aula online e gratuita para você dominar as '),g('9 técnicas avançadas de toxina botulínica')]],body=[],date=[[g('12/01 • 20H • AO VIVO E SEM REPLAY')]],cta='Toque em Saiba Mais')),
'043':('A',dict(photo='M5515',head=[[b('Procuro '),g('profissionais'),b(' que queiram dominar as 9 técnicas avançadas de toxina botulínica')]],body=[],date=[[g('12/01 • 20H | MASTERCLASS ONLINE E GRATUITA')]],cta='Toque em Saiba Mais')),
'044':('A',dict(photo='M5539',head=[[b('Aula online e gratuita para você entender as diferenças entre as '),g('8 marcas de toxina')]],body=[],date=[[g('12/01 • 20H | SEM REPLAY')]],cta='Toque em Saiba Mais')),
'045':('B',dict(blocks=[('X',360,envelope),([[b('Seu convite para a '),g('Masterclass em Toxina Botulínica')]],48,1.2,18),([[n('Só para quem quer dominar a toxina estética e funcional')]],32,1.3,30),([[g('12/01 • 20H')]],44,1.2,30)],cta='Toque em Saiba Mais e garanta o seu')),
'046':('A',dict(photo='M5509',post=ticket,head=[[b('Você já garantiu o seu lugar na '),g('Masterclass em Toxina Botulínica?')]],body=[[n('Aula online, gratuita e sem replay.')]],date=[],cta='Toque em Saiba Mais',ctasub='e garanta seu ingresso →')),
'047':('B',dict(blocks=[([[g('MASTERCLASS GRATUITA')]],34,1.2,16),([[b('Pare de ter dúvida na hora de escolher a marca de toxina!')]],52,1.2,20),([[n('Vou comparar ao vivo as 8 marcas e ensinar as 9 técnicas avançadas, estéticas e funcionais.')]],32,1.3,22),([[('✔ ',G,'Bold'),n('Técnicas estéticas   '),('✔ ',G,'Bold'),n('Técnicas funcionais   '),('✔ ',G,'Bold'),n('Marcas')]],28,1.3,26),('X',130,brands),([[b('12/01 • 20H • AO VIVO E SEM REPLAY')]],30,1.2,26)],cta='Clique em Saiba Mais')),
'048':('A',dict(photo='M5522',head=[[b('Uma aula ao vivo para você dominar a '),g('toxina estética e funcional')]],body=[ck('⅓ superior'),ck('Sorriso gengival'),ck('Mesobotox'),ck('Bruxismo'),ck('Enxaqueca'),ck('Hiperidrose')],date=[[n('12/01, às 20h | '),g('Online e gratuito')]],cta='Clique em Saiba Mais')),
'049':('A',dict(photo='M5515',head=[[b('Sua paciente volta reclamando que a toxina '),g('durou pouco?')]],body=[[n('Na Masterclass em Toxina Botulínica, vou mostrar como ter '),gs('mais durabilidade e satisfação'),n(' nos seus resultados.')]],date=[[g('12/01, às 20h ↓')]],cta='Toque em Saiba Mais')),
'050':('B',dict(blocks=[('X',500,probsol)],cta='Toque em Saiba Mais')),
'051':('A',dict(photo='M5539',head=[[b('Você não precisa escolher entre')],[g('TÉCNICAS ESTÉTICAS E FUNCIONAIS')]],body=[[n('Na Masterclass em Toxina Botulínica, você aprende as duas.')]],date=[[g('12/01 • 20H • AO VIVO E SEM REPLAY')]],cta='Toque em Saiba Mais')),
'052':('B',dict(blocks=[([[('FALTAM POUCAS HORAS',G,'Black')]],70,1.1,16),([[b('MASTERCLASS GRATUITA SÓ PARA QUEM ESTIVER AO VIVO')]],34,1.2,26),([[g('HOJE, ÀS 20H')]],64,1.1,22),([[n('As 9 técnicas avançadas de toxina estética e funcional e as diferenças entre as 8 marcas, em uma única aula.')]],32,1.3,30)],cta='Clique em Saiba Mais')),
'053':('A',dict(photo='M5509',head_size=40,head=[[b('SUA TOXINA PODE RENDER '),g('MUITO MAIS'),b(' DO QUE UMA APLICAÇÃO DE ROTINA.')]],body=[[n('Aprenda as 9 técnicas avançadas e atraia mais pacientes todos os dias.')],[n('Masterclass online e gratuita')]],date=[[g('12/01, às 20h | AO VIVO E SEM REPLAY')]],cta='INSCREVA-SE AQUI')),
'054':('A',dict(photo='M5515',gray=True,kicker='INSCRIÇÕES ABERTAS',head=[[b('MASTERCLASS GRATUITA EM '),g('TOXINA BOTULÍNICA')]],body=[[('✔ ',G,'Bold'),n('9 técnicas avançadas, estéticas e funcionais')],[('✔ ',G,'Bold'),n('Diferenças entre as 8 marcas')],[('✔ ',G,'Bold'),n('Mais durabilidade e satisfação para seus pacientes')]],date=[[g('12/01 • 20H')],[b('AO VIVO NO ZOOM')]],cta='Toque em Saiba Mais')),
'055':('B',dict(blocks=[([[g('É HOJE:')]],46,1.1,6),([[b('A MASTERCLASS EM TOXINA BOTULÍNICA')]],44,1.15,30),([[g('Técnicas estéticas: '),n('⅓ superior, sorriso gengival, ⅓ inferior, platisma/Nefertiti e Mesobotox')]],28,1.3,16),([[g('Técnicas funcionais: '),n('bruxismo, enxaqueca, paralisias faciais e hiperidrose')]],28,1.3,16),([[g('8 marcas: '),n('Botox, Botulim, Botulift, Prosigne, Xeomin, Nabota, Dysport e Letybo')]],28,1.3,26),([[b('Começa às 20h, ao vivo e sem replay.')]],30,1.2,26)],cta='QUERO PARTICIPAR →')),
'056':('B',dict(blocks=[('X',230,chat),([[n('Se você já fez essa pergunta, '),g('esta aula é para você.')]],40,1.3,30),([[b('Masterclass em Toxina Botulínica')]],32,1.2,8),([[n('12/01, às 20h | online e gratuito')]],28,1.2,30)],cta='Toque em Saiba Mais →')),
}
if __name__=='__main__':
  ks=sys.argv[1:] or sorted(S2)
  S.update(S2)
  for k in ks:
    for fmt in ('feed','story'):
      render(k,fmt).save(f'novos/est_jan27_mtb_{k}_{fmt}.png')
  print('ok',len(ks))

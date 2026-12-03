# FEA · MPL 01/27: criativos estáticos de antecipação (046 a 053) e lembrete (054 a 063), feed e story.
# Texto exato dos docs de copy (Adriane, 01/12). Antecipação vai para 2. ANTECIPAÇÃO/ESTÁTICOS, lembrete para 3. LEMBRETE/ESTÁTICOS.
import sys,os
from fea_est_mpl0127_captacao import *
def black(t,s=None): return (t,G,'Black')
def live_head(w): return [(w+' ',WH,'ExtraBold'),('● ',G,'ExtraBold'),('AO VIVO',G,'ExtraBold')]
def sino(d,cx,cy,r,cor):
  """sino desenhado em vetor (a fonte do gerador não tem emoji)"""
  d.pieslice((cx-r,cy-r,cx+r,cy+r*1.1),180,360,fill=cor)
  d.polygon([(cx-r,cy+r*0.05),(cx+r,cy+r*0.05),(cx+r*1.25,cy+r*0.75),(cx-r*1.25,cy+r*0.75)],fill=cor)
  d.ellipse((cx-r*0.28,cy+r*0.7,cx+r*0.28,cy+r*1.2),fill=cor)
  d.ellipse((cx-r*0.15,cy-r*1.25,cx+r*0.15,cy-r*0.95),fill=cor)
def alarme(fmt):
  """055: criativo nativo imitando o alarme do celular, logo MPL no rodapé"""
  W,H=(1080,1080) if fmt=='feed' else (1080,1920); img=Image.new('RGBA',(W,H),(12,10,11,255))
  d=ImageDraw.Draw(img); sc=1.0 if fmt=='feed' else 1.3; cx=W/2
  y0=50 if fmt=='feed' else 330
  d.text((cx,y0),'terça-feira, 26 de janeiro',font=F(30*sc,'Medium'),fill=(200,200,200),anchor='mt')
  d.text((cx,y0+48*sc),'19:55',font=F(150*sc,'SemiBold'),fill=WH,anchor='mt')
  # cartão do alarme
  cw=820 if fmt=='feed' else 900; ch=310*sc; x=cx-cw/2; y=y0+235*sc
  d.rounded_rectangle((x,y,x+cw,y+ch),radius=36*sc,fill=(38,34,36))
  sino(d,x+58*sc,y+48*sc,15*sc,G)
  d.text((x+95*sc,y+34*sc),'ALARME',font=F(26*sc,'Bold'),fill=(200,200,200))
  d.text((x+cw-40*sc,y+34*sc),'agora',font=F(24*sc,'Regular'),fill=(170,170,170),anchor='ra')
  d.text((x+40*sc,y+90*sc),'26/01 • 20h',font=F(54*sc,'ExtraBold'),fill=WH)
  yy=draw_rich(img,[('Me lembre da ',WH,'Regular'),('Masterclass em Preenchimento Labial',G,'Bold'),(' do Dr. João Pithon!',WH,'Regular')],x+40*sc,y+170*sc,30*sc,cw-80*sc,lh=1.3)
  # botões do alarme
  by=y+ch+40*sc; bw=(cw-30*sc)/2; bh=86*sc
  d.rounded_rectangle((x,by,x+bw,by+bh),radius=bh/2,fill=(60,56,58)); d.text((x+bw/2,by+bh/2),'Adiar',font=F(30*sc,'SemiBold'),fill=WH,anchor='mm')
  d.rounded_rectangle((x+bw+30*sc,by,x+cw,by+bh),radius=bh/2,fill=G); d.text((x+bw+30*sc+bw/2,by+bh/2),'Parar',font=F(30*sc,'SemiBold'),fill=WH,anchor='mm')
  ty=by+bh+55*sc; tw=F(36*sc,'ExtraBold').getlength('TOQUE EM SAIBA MAIS')
  sino(d,cx-tw/2-34*sc,ty-4*sc,16*sc,G)
  d.text((cx+12*sc,ty),'TOQUE EM SAIBA MAIS',font=F(36*sc,'ExtraBold'),fill=WH,anchor='mm')
  logo(img,240*sc,cx,H-(170 if fmt=='feed' else 360),'c')
  return img.convert('RGB')
ZOOM=[[b('26/01 • 20H • AO VIVO NO ZOOM')]]
SR=[[b('26/01 • 20H • AO VIVO E SEM REPLAY')]]
S2={
# antecipação
'046':('B',dict(blocks=[([[black('FALTAM 7 DIAS')]],96,1.1,18),([[n('para você conhecer as '),g('15 técnicas de preenchimento labial'),n(', com agulha e cânula.')]],40,1.3,40),(ZOOM,32,1.2,30)],cta='Toque em Saiba Mais e ative o lembrete da aula.')),
'047':('B',dict(blocks=[([[black('FALTAM 5 DIAS')]],96,1.1,18),([[n('para você se atualizar em '),g('anatomia da região labial baseada em cadáveres frescos'),n(': artérias labiais, localização e plano de aplicação.')]],38,1.3,40),(SR,32,1.2,30)],cta='Toque em Saiba Mais e ative o lembrete da aula.')),
'048':('B',dict(blocks=[([[black('FALTAM 3 DIAS')]],96,1.1,18),([[n('para você aprender a '),g('controlar projeção e definição'),n(', evitando artificialidade, nodulações e bico de pato.')]],40,1.3,40),(ZOOM,32,1.2,30)],cta='Toque em Saiba Mais e ative o lembrete da aula.')),
'049':('B',dict(blocks=[([[black('FALTAM 2 DIAS')]],96,1.1,18),([[n('para você ver a '),g('técnica tridimensional'),n(', os palitos russos e as cânulas 22G e 25G em casos clínicos.')]],40,1.3,40),(SR,32,1.2,30)],cta='Toque em Saiba Mais e ative o lembrete da aula.')),
'050':('B',dict(blocks=[([[black('AMANHÃ, ÀS 20H')]],84,1.1,18),([[n('você vai entender por que alguns lábios ficam '),g('naturais'),n(' e outros, '),g('artificiais'),n('.')]],40,1.3,36),([[g('AO VIVO E SEM REPLAY')]],32,1.2,8),([[b('MASTERCLASS EM PREENCHIMENTO LABIAL')]],30,1.2,30)],cta='Toque em Saiba Mais e ative o lembrete da aula.')),
'051':('A',dict(photo='M5539',head=[[g('NÃO ESQUEÇA:')],[g('amanhã, às 20h,'),b(' acontece a '),g('Masterclass em Preenchimento Labial.')]],body=[],date=[[g('AO VIVO E SEM REPLAY')]],cta='Toque em Saiba Mais',ctasub='e ative o lembrete da aula.')),
'052':('B',dict(blocks=[([[black('É HOJE, ÀS 20H')]],88,1.1,22),([[n('A '),g('Masterclass em Preenchimento Labial'),n(' começa hoje à noite, ao vivo no Zoom.')]],40,1.3,26),([[n('Confira o link de acesso no grupo do WhatsApp e no seu e-mail.')]],30,1.3,30),([[g('AO VIVO E SEM REPLAY')]],34,1.2,10)],cta=None)),
'053':('A',dict(photo='M5522',live=True,head=[live_head('ESTAMOS')],body=[[n('Ainda dá tempo de participar da '),gs('Masterclass em Preenchimento Labial'),n(' e ver, na prática, como técnica, plano e estrutura mudam a resposta do lábio ao preenchimento.')]],date=[],cta='Assista pelo Zoom')),
# lembrete
'054':('A',dict(photo='M5509',head=[[black('FALTAM 7 DIAS')],[b('Masterclass em Preenchimento Labial')]],body=[[n('Evento gratuito')]],date=[[g('26/01 • 20H • AO VIVO E SEM REPLAY')]],cta='Toque em Saiba Mais')),
'055':('X',dict(fn=alarme)),
'056':('B',dict(blocks=[([[black('SAVE THE DATE: 26/01')]],64,1.1,22),([[n('Na '),g('Masterclass em Preenchimento Labial'),n(', você vai aprender:')]],38,1.3,22),([[('✓ ',G,'Bold'),n('15 técnicas de preenchimento labial')]],32,1.35,0),([[('✓ ',G,'Bold'),n('Planejamento tridimensional')]],32,1.35,0),([[('✓ ',G,'Bold'),n('Anatomia labial baseada em cadáveres frescos')]],32,1.35,26),([[b('20H • AO VIVO NO ZOOM • GRATUITO')]],30,1.2,26)],cta='Toque em Saiba Mais')),
'057':('B',dict(blocks=[([[black('FALTAM 3 DIAS')]],96,1.1,18),([[n('para a aula que vai mudar a forma como você planeja o '),g('preenchimento labial'),n('.')]],40,1.3,40),(SR,32,1.2,30)],cta='Toque em Saiba Mais')),
'058':('B',dict(blocks=[([[black('FALTAM 2 DIAS')]],96,1.1,18),([[n('para você aprender a entregar '),g('lábios naturais'),n(', sem artificialidade, nodulações ou bico de pato.')]],40,1.3,40),(SR,32,1.2,30)],cta='Toque em Saiba Mais')),
'059':('A',dict(photo='M5515',head=[[black('É AMANHÃ!')],[b('Masterclass em Preenchimento Labial')]],body=[[n('15 técnicas para aplicar já na sua próxima consulta.')]],date=[[g('26/01 • 20H • AO VIVO NO ZOOM')]],cta='Toque em Saiba Mais')),
'060':('A',dict(photo='M5539',head=[[black('É HOJE!')],[b('Às 20h, acontece a '),g('Masterclass em Preenchimento Labial.')]],body=[],date=[[g('AO VIVO NO ZOOM • SEM REPLAY')]],cta='Toque em Saiba Mais')),
'061':('A',dict(photo='M5522',gray=True,head=[[black('DAQUI A POUCO')],[b('Às 20h, começa a '),g('Masterclass em Preenchimento Labial.')]],body=[[n('Entre alguns minutos antes: a sala tem limite de participantes.')]],date=[[g('AO VIVO NO ZOOM • SEM REPLAY')]],cta='Toque em Saiba Mais')),
'062':('A',dict(photo='M5509',live=True,head=[live_head('ESTOU')],body=[[n('A '),gs('Masterclass em Preenchimento Labial'),n(' já começou.')]],date=[[g('SEM REPLAY')]],cta='Toque em Saiba Mais',ctasub='e assista pelo Zoom')),
'063':('A',dict(photo='M5515',live=True,head=[[black('COMEÇAMOS!')]],body=[[n('Ainda dá tempo de entrar na '),gs('Masterclass em Preenchimento Labial'),n(' e ver as 15 técnicas na prática.')]],date=[[g('AO VIVO NO ZOOM • SEM REPLAY')]],cta='Toque em Saiba Mais')),
}
if __name__=='__main__':
  S.update(S2); os.makedirs(OUT,exist_ok=True)
  ks=sys.argv[1:] or sorted(S2)
  for k in ks:
    for fmt in ('feed','story'):
      render(k,fmt).save(OUT+f'est_jan27_mpl_{k}_{fmt}.png')
  print('ok',len(ks))

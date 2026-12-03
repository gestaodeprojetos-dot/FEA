# FEA · MPL 01/27 (Masterclass em Preenchimento Labial, terça 26/01/2027, 20h)
# Criativos estáticos de captação novos (008, 016 a 045), feed 1080x1080 e story 1080x1920.
# Texto exato do doc "[MPL 01/27] 1. Criativos de captação" (Adriane, 26/11). Fotos reais de estúdio (maio/2026), sem IA generativa.
import sys,os
from fea_est_modelos_mpl import *
OUT=os.environ.get('FEA_OUT','/tmp/claude-0/-home-user-FEA/f6894fde-2d52-509f-b7f2-a41d4e7cfe5c/scratchpad/mpl/novos/')
def n(t): return (t,WH,'Regular')
def b(t): return (t,WH,'Bold')
def g(t): return (t,G,'Bold')
def gs(t): return (t,G,'SemiBold')
DT=[[g('Dia 26/01 às 20h no Zoom')],[n('Ao vivo e sem replay')]]
DT2=[[g('Dia 26/01 | AO VIVO')],[n('Sem replay')]]
KI='Evento online e gratuito'
TIT=[[g('Masterclass em Preenchimento Labial')]]
def cmp_extra(img,cx,y,sc):
  d=ImageDraw.Draw(img); f=F(34*sc,'ExtraBold')
  for i,(l1,l2,col,sym) in enumerate([('INJETOR','MAL PAGO',(150,150,150),'✘'),('INJETOR','BEM PAGO',G,'✔')]):
    x=cx+(-200 if i==0 else 200)*sc
    d.text((x,y),l1,font=f,fill=WH,anchor='mt'); d.text((x,y+42*sc),l2,font=f,fill=col,anchor='mt')
    d.text((x,y+92*sc),sym,font=ImageFont.truetype(SYM,int(50*sc)),fill=col,anchor='mt')
  return y+170*sc
S={
'008':('A',dict(photo='M5515',head_size=38,head=[[b('Resolvi mostrar gratuitamente a '),g('anatomia da região labial em cadáveres frescos.')]],body=[[n('Esta é a sua oportunidade de ver a vascularização das artérias labiais, sua localização e o plano correto de aplicação, para aplicar com mais segurança já na sua próxima consulta.')]],date=[],cta='Toque em “Saiba Mais”',ctasub='e garanta sua vaga!')),
'016':('C',dict(tag='INJETOR(A)',blocks=[([[b('Você ganhou uma '),g('aula prática'),b(' sobre preenchimento labial')]],46,1.2,25),([[n('para aprender 15 técnicas, evitar artificialidade, nodulações e bico de pato e entregar resultados mais naturais.')]],30,1.35,0)])),
'017':('C',dict(tag='CLÍNICA ALTAMENTE LUCRATIVA',blocks=[([[n('Aprenda 15 técnicas de preenchimento labial, evite nodulações e se torne um '),g('injetor mais seguro e valorizado.')]],30,1.35,18),([[g('AULA PRÁTICA')]],30,1.2,0)],extra=(cmp_extra,170),pre=True)),
'018':('D',dict(blocks=[([[b('Quer aprender '),g('15 técnicas de preenchimento labial'),b(' para evitar artificialidade, nodulações e bico de pato e entregar resultados mais naturais?')]],50,1.25,55),([[b('Eu vou dar uma '),g('aula online, ao vivo e gratuita'),b(' só sobre esse assunto!')]],50,1.25,55),([[b('Toque em Saiba Mais')]],50,1.25,0)])),
'019':('B',dict(blocks=[([[b('Você está a')]],44,1.2,0),([[('ZERO REAIS',G,'Black')]],120,1.1,10),([[b('de aprender '),g('15 técnicas de preenchimento labial'),b(' e aplicar com mais segurança já na sua próxima consulta.')]],38,1.3,40)],cta='Toque em Saiba Mais e participe')),
'020':('A',dict(photo='M5539',head=[[b('Mais de 52.754 alunos já aprenderam comigo… '),g('Agora é a sua vez!')]],body=[[n('Aprenda '),gs('15 técnicas de preenchimento labial'),n(' para aplicar com mais segurança e entregar resultados naturais já na sua próxima consulta.')]],date=DT,cta='Toque em Saiba Mais',ctasub='e inscreva-se!')),
'021':('A',dict(photo='M5509',bar='MASTERCLASS GRATUITA',head=[[b('Aprenda '),g('15 técnicas de preenchimento labial'),b(' para entregar resultados naturais,')]],body=[[n('com controle de projeção e definição labial, e aplicar com mais segurança.')]],date=DT,cta='Toque em Saiba Mais',ctasub='e garanta seu lugar!')),
'022':('E',dict(pergunta=[('Dr. João, poderia ensinar como evitar o bico de pato no preenchimento labial?',(20,20,20),'SemiBold')],resposta=[[b('Sim, e não só isso…')],[n('Vou te mostrar '),g('15 técnicas de preenchimento labial'),n(', com agulha e cânula, para controlar projeção e definição e entregar resultados naturais com mais segurança.')],[n('É uma '),g('aula gratuita, online e sem replay.')],[g('Toque no botão'),n(' e garanta a sua vaga!')]])),
'023':('A',dict(photo='M5539',head=[[b('Acesso gratuito à '),g('Masterclass em Preenchimento Labial!')]],body=[[n('Vem aí a oportunidade de aprender '),gs('15 técnicas de preenchimento labial'),n(' e aplicar com mais segurança já na sua próxima consulta.')]],date=DT,cta='Toque em Saiba Mais',ctasub='e inscreva-se!')),
'024':('A',dict(photo='M5515',head=[[b('Concorda em ter '),g('acesso gratuito'),b(' a uma aula minha?')]],body=[[n('Uma oportunidade para você aprender '),gs('15 técnicas de preenchimento labial'),n(' e ganhar mais segurança para entregar resultados naturais.')]],date=[],cta='Toque em Saiba Mais')),
'025':('A',dict(photo='M5522',head_size=36,head=[[b('Se você vive insegura com medo de deixar os lábios artificiais, com nodulações ou bico de pato…')]],body=[[g('Você precisa participar da Masterclass em Preenchimento Labial!')],[n('Aprenda '),gs('15 técnicas para aplicar já na sua próxima consulta'),n(', com controle de projeção, definição labial e resultados naturais.')]],date=[],cta='Toque em Saiba Mais')),
'026':('A',dict(photo='M5522',head=[[b('TOPA UM '),g('DESAFIO?')],[b('Participar de uma aula gratuita minha?')]],body=[[n('Você vai aprender 15 técnicas de preenchimento labial para entregar resultados naturais e aplicar com mais segurança já na sua próxima consulta.')]],date=[],cta='TOQUE EM SAIBA MAIS')),
'027':('C',dict(tag='INJETOR(A)',blocks=[([[b('Sofre com '),g('resultados artificiais'),b(' no preenchimento labial?')]],46,1.2,25),([[n('Oportunidade única de aprender 15 técnicas para controlar projeção e definição labial e entregar resultados naturais já na sua próxima consulta.')]],29,1.35,0)])),
'028':('C',dict(tag='INJETOR(A)',blocks=[([[b('Tem medo de causar '),g('nodulações'),b(' ou '),g('bico de pato'),b(' no preenchimento labial?')]],44,1.2,25),([[n('Oportunidade única de aprender 15 técnicas, com agulha e cânula, para aplicar com mais segurança e previsibilidade.')]],29,1.35,0)])),
'029':('B',dict(blocks=[(TIT,52,1.15,26),([[b('Dia 26 de janeiro, às 20h')]],48,1.2,14),([[n('Online, AO VIVO e sem replay')]],32,1.2,45)],cta='Toque em Saiba Mais e garanta sua participação')),
'030':('B',dict(blocks=[(TIT,48,1.15,22),([[n('Aprenda 15 técnicas para evitar artificialidade, nodulações e bico de pato e entregar resultados mais naturais e seguros.')]],34,1.3,30),([[g('Nesta terça-feira, dia 26/01')]],46,1.2,10),([[n('Online, AO VIVO e sem replay')]],30,1.2,40)],cta='Toque em Saiba Mais e garanta sua vaga')),
'031':('B',dict(blocks=[(TIT,48,1.15,22),([[n('Como aplicar 15 técnicas de preenchimento labial com mais segurança, controle de projeção e definição labial.')]],34,1.3,30),([[g('Nesta terça-feira, dia 26/01')]],46,1.2,10),([[n('Online, AO VIVO e sem replay')]],30,1.2,40)],cta='Toque em Saiba Mais e inscreva-se')),
'032':('B',dict(blocks=[(TIT,44,1.15,22),([[b('Última chance para se inscrever')]],54,1.2,12),([[n('Garanta sua vaga antes que seja tarde')]],32,1.3,30),([[b('Dia 26 de janeiro, às 20h')]],34,1.2,8),([[n('Online, AO VIVO e sem replay')]],30,1.2,40)],cta='Toque em Saiba Mais e garanta sua vaga')),
'033':('B',dict(blocks=[(TIT,44,1.15,16),([[n('Evento online e gratuito')]],32,1.2,20),([[b('Dia 26/01')]],100,1.1,10),([[n('Sem replay')]],32,1.2,10),([[g('AO VIVO às 20h')]],46,1.2,40)],cta='Toque em Saiba Mais e garanta sua participação')),
'034':('A',dict(photo='M5509',head_size=38,head=[[b('Aprenda 15 técnicas para evitar artificialidade, nodulações e bico de pato e aplicar com mais segurança já na sua próxima consulta.')]],body=[],date=[[g('Dia 26/01 às 20h')],[n('Somente para quem estiver ao vivo')],[g('Masterclass em Preenchimento Labial')]],cta='Toque em Saiba Mais',ctasub='e garanta sua participação.')),
'035':('A',dict(photo='M5522',head=[[b('Estarei '),g('ao vivo')],[g('Dia 26/01 às 20h')]],body=[[n('Mostrando 15 técnicas de preenchimento labial para você '),gs('entregar resultados naturais e aplicar com mais segurança'),n(' já na sua próxima consulta.')]],date=[],cta='Toque em Saiba Mais',ctasub='e garanta sua vaga!')),
'036':('A',dict(photo='M5539',kicker=KI,head_size=40,head=[[b('Aprenda 15 técnicas de preenchimento labial para '),g('controlar projeção e definição labial e entregar resultados naturais.')]],body=[],date=DT2,cta='Toque em Saiba Mais',ctasub='e garanta sua participação')),
'037':('A',dict(photo='M5515',kicker=KI,head_size=40,head=[[b('Anatomia da região labial baseada em '),g('cadáveres frescos'),b(' e 15 técnicas para aplicar com mais '),g('segurança'),b(' e '),g('naturalidade.')]],body=[],date=DT2,cta='Toque em Saiba Mais',ctasub='e garanta sua participação.')),
'038':('A',dict(photo='M5509',kicker=KI,head_size=40,head=[[b('Como dominar 15 técnicas de preenchimento labial para '),g('aplicar com mais segurança e entregar resultados naturais já na sua próxima consulta.')]],body=[],date=DT2,cta='Toque em Saiba Mais',ctasub='e garanta sua participação')),
'039':('B',dict(blocks=[(TIT,52,1.15,24),([[b('Dia 26 de janeiro, às 20h')]],48,1.2,14),([[n('Evento online e gratuito')]],32,1.2,10),([[g('AO VIVO')]],40,1.2,40)],cta='Toque em Saiba Mais e inscreva-se')),
'040':('B',dict(blocks=[(TIT,46,1.15,16),([[b('Dia 26/01')]],110,1.1,10),([[n('Sem replay')]],34,1.2,10),([[g('Ao vivo às 20h')]],46,1.2,40)],cta='Toque em Saiba Mais e garanta sua participação')),
'041':('A',dict(photo='M5539',head=[[b('Estarei '),g('ao vivo')]],body=[[n('Mostrando técnicas com agulha e cânula, palitos russos e cânula 22G e 25G para você '),gs('evitar nodulações e bico de pato e entregar resultados naturais.')]],date=[[g('26/01 às 20h')],[n('Sem replay')]],cta='Toque em Saiba Mais',ctasub='e garanta sua participação')),
'042':('A',dict(photo='M5522',kicker=KI,head_size=40,head=[[b('Aprenda 15 técnicas de preenchimento labial para '),g('aplicar com mais segurança e evitar artificialidade, nodulações e bico de pato.')]],body=[],date=[[g('Dia 26/01 | AO VIVO')]],cta='Toque em Saiba Mais',ctasub='e garanta sua participação')),
'043':('A',dict(photo='M5509',kicker=KI,head_size=40,head=[[b('Anatomia, planos de aplicação e 15 técnicas para entregar '),g('resultados naturais em qualquer tipo de lábio'),b(' e aplicar com mais segurança.')]],body=[],date=DT2,cta='Toque em Saiba Mais',ctasub='e garanta sua participação')),
'044':('A',dict(photo='M5515',kicker=KI,head_size=40,head=[[b('Como dominar 15 técnicas de preenchimento labial para '),g('aplicar com mais segurança e entregar resultados naturais já na sua próxima consulta.')]],body=[],date=DT2,cta='Toque em Saiba Mais',ctasub='e ative o lembrete da aula')),
'045':('A',dict(photo='M5539',head=[[b('Aula gratuita de '),g('Preenchimento Labial')]],body=[[n('Aprenda '),gs('15 técnicas de preenchimento labial'),n(' para entregar resultados naturais, com controle de projeção e definição labial, e aplicar com mais segurança já na sua próxima consulta.')]],date=[],cta='Toque em Saiba Mais',ctasub='e inscreva-se')),
}
def render(k,fmt):
  t,kw=S[k]; kw=dict(kw)
  if t=='A': return tplA(fmt,**kw)
  if t=='B': return tplB(fmt,kw['blocks'],kw.get('cta'),kw.get('alert_icon',False))
  if t=='C': return tplC(fmt,kw['tag'],kw['blocks'],kw.get('extra'),kw.get('pre',False))
  if t=='D': return tplD(fmt,kw['blocks'])
  if t=='E': return tplE(fmt,kw['pergunta'],kw['resposta'],None)
  if t=='X': return kw['fn'](fmt)
if __name__=='__main__':
  os.makedirs(OUT,exist_ok=True)
  ks=sys.argv[1:] or sorted(S)
  for k in ks:
    for fmt in ('feed','story'):
      render(k,fmt).save(OUT+f'est_jan27_mpl_{k}_{fmt}.png')
  print('ok',len(ks))

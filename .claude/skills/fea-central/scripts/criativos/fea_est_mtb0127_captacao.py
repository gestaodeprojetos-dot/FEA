import sys
from fea_est_modelos import *
def n(t): return (t,WH,'Regular')
def b(t): return (t,WH,'Bold')
def g(t): return (t,G,'Bold')
def gs(t): return (t,G,'SemiBold')
def ck(t): return [('✔ ',G,'Bold'),(t,WH,'Medium')]
DT=[[g('Dia 12/01 às 20h no Zoom')],[n('Ao vivo e sem replay')]]
DT2=[[g('Dia 12/01 | AO VIVO')],[n('Sem replay')]]
DT3=[[g('Começa nesta terça-feira, dia 12/01')],[n('Online, AO VIVO e sem replay')]]
KI='Evento inédito e gratuito'
def cmp_extra(img,cx,y,sc):
  d=ImageDraw.Draw(img); f=F(34*sc,'ExtraBold')
  for i,(l1,l2,col,sym,sc_) in enumerate([('INJETOR','MAL PAGO',RED,'✘',RED),('INJETOR','BEM PAGO',G,'✔',G)]):
    x=cx+(-200 if i==0 else 200)*sc
    d.text((x,y),l1,font=f,fill=WH,anchor='mt'); d.text((x,y+42*sc),l2,font=f,fill=col,anchor='mt')
    d.text((x,y+92*sc),sym,font=ImageFont.truetype(SYM,int(50*sc)),fill=sc_,anchor='mt')
  return y+170*sc
S={
'001':('B',dict(alert_icon=True,blocks=[([[b('SE VOCÊ PARTICIPAR DESTA MASTERCLASS GRATUITA,')]],42,1.15,14),([[n('você vai descobrir como '),g('as 9 técnicas avançadas de toxina botulínica'),n(' podem aumentar sua '),g('lucratividade'),n(' e atrair '),g('mais pacientes todos os dias.')]],36,1.3,40),([[g('12/01 • 20H • AO VIVO NO ZOOM')]],32,1.2,30)],cta='Toque em Saiba Mais e inscreva-se')),
'002':('A',dict(photo='M5515',head_size=36,head=[[g('INJETOR, '),b('você pode estar ignorando uma das maiores oportunidades para aumentar sua segurança e lucratividade com toxina botulínica.')]],body=[[gs('⅓ Superior, Sorriso Gengival, Mesobotox...')],[gs('Bruxismo, Enxaqueca, Hiperidrose...')],[n('São técnicas que muitos profissionais ainda não dominam. Na Masterclass, eu vou te mostrar quando e como utilizar cada uma delas.')]],date=[[g('12 DE JANEIRO • 20H')],[n('Gratuita | Ao vivo | Sem replay')]],cta='Toque em Saiba Mais',ctasub='e inscreva-se')),
'003':('A',dict(photo='M5539',head=[[b('EU VOU TE ENSINAR '),g('DE GRAÇA')]],body=[[n('o que muitos profissionais levam anos para aprender na prática.')],ck('9 técnicas avançadas'),ck('8 marcas comparadas'),ck('Mais previsibilidade nos resultados')],date=[[g('12 DE JANEIRO • 20H')]],cta='Toque em Saiba Mais',ctasub='e inscreva-se')),
'004':('A',dict(photo='M5509',head_size=40,head=[[b('MASTERCLASS GRATUITA '),g('EM TOXINA BOTULÍNICA')]],body=[[n('Estou liberando vagas para uma aula ao vivo sobre:')],ck('Técnicas estéticas e funcionais'),ck('Diferenças entre as principais marcas'),ck('Como aumentar a durabilidade dos resultados'),ck('Como atrair mais pacientes todos os dias')],date=[[g('12 DE JANEIRO • 20H')],[n('AO VIVO E SEM REPLAY')]],cta='Toque em Saiba Mais',ctasub='e participe')),
'005':('B',dict(blocks=[([[n('Assista a esta '),g('Masterclass em Toxina Botulínica'),n(' e nunca mais fique na dúvida sobre '),g('qual marca escolher'),n('.')]],46,1.3,45),([[g('12 DE JANEIRO • 20H')]],38,1.2,30)],cta='Toque em Saiba Mais e inscreva-se gratuitamente')),
'006':('A',dict(photo='M5522',head_size=42,head=[[g('INJETOR,')],[b('PARE'),b(' de se confundir com tantas informações sobre toxina botulínica.')]],body=[[n('No dia 12/01, eu vou te mostrar o que realmente importa para tomar decisões mais seguras, aumentar a previsibilidade dos resultados e dominar as principais técnicas da toxina estética e funcional.')]],date=[[g('Ao vivo | Gratuito | Sem replay')]],cta='Toque em Saiba Mais',ctasub='e participe')),
'007':('C',dict(tag='INJETOR(A)',blocks=[([[b('Você ganhou uma '),g('aula prática'),b(' sobre toxina botulínica')]],46,1.2,25),([[n('para dominar as 9 técnicas avançadas, estéticas e funcionais, e entregar resultados com mais durabilidade e previsibilidade.')]],29,1.35,0)])),
'008':('C',dict(tag='CLÍNICA ALTAMENTE LUCRATIVA',blocks=[],extra=(cmp_extra,170),blocks2=None)),
'009':('D',dict(blocks=[([[b('Quer dominar as '),g('9 técnicas avançadas de toxina botulínica'),b(', entender as diferenças entre as 8 marcas e entregar resultados com mais durabilidade?')]],50,1.25,55),([[b('Eu vou dar uma '),g('aula online, ao vivo e gratuita'),b(' só sobre esse assunto!')]],50,1.25,55),([[b('Toque em '),g('‘Saiba Mais’')]],50,1.25,0)])),
'010':('B',dict(blocks=[([[b('Você está a')]],44,1.2,0),([[('ZERO REAIS',G,'Black')]],120,1.1,10),([[b('de dominar as '),g('9 técnicas avançadas de toxina botulínica'),b(' e atrair mais pacientes todos os dias.')]],38,1.3,40)],cta='Toque em Saiba Mais e participe')),
'011':('A',dict(photo='M5539',head=[[b('Mais de 52.754 alunos já aprenderam comigo… '),g('Agora é sua vez!')]],body=[[n('Domine as '),gs('9 técnicas avançadas de toxina botulínica'),n(' e entregue resultados com mais durabilidade e satisfação para seus pacientes.')]],date=DT,cta='Toque em Saiba Mais',ctasub='e inscreva-se!')),
'012':('A',dict(photo='M5509',bar='AULA GRATUITA',head=[[b('Domine as '),g('9 técnicas avançadas de toxina botulínica'),b(', estéticas e funcionais,')]],body=[[n('e entregue resultados com mais segurança, previsibilidade e durabilidade.')]],date=DT,cta='Toque em Saiba Mais',ctasub='e garanta seu lugar!')),
'013':('E',dict(pergunta=[('Dr. João, poderia ensinar como escolher a melhor marca de toxina para cada paciente?',(20,20,20),'SemiBold')],resposta=[[b('Sim, e não só isso…')],[n('Vou te mostrar as diferenças entre as 8 marcas, '),g('as 9 técnicas avançadas, estéticas e funcionais, e como aplicar cada uma'),n(' com mais segurança.')],[n('É uma '),g('aula gratuita, online e sem replay.')],[g('Toque no botão'),n(' e garanta a sua participação!')]],cta=None)),
'014':('A',dict(photo='M5539',head=[[b('Acesso gratuito à '),g('Masterclass em Toxina Botulínica!')]],body=[[n('Vem aí a oportunidade para você dominar as '),gs('9 técnicas avançadas de toxina botulínica'),n(' e entregar resultados com mais durabilidade e satisfação.')]],date=DT,cta='Toque em Saiba Mais',ctasub='e se inscreva!')),
'015':('A',dict(photo='M5515',head=[[b('Concorda em ter '),g('acesso gratuito'),b(' a uma aula minha?')]],body=[[n('Uma oportunidade para você dominar as '),gs('9 técnicas avançadas de toxina botulínica'),n(' e ganhar mais segurança nas aplicações estéticas e funcionais.')]],date=[],cta='Toque em Saiba Mais')),
'016':('A',dict(photo='M5522',head_size=36,head=[[b('Se você vive insegura por não saber qual marca de toxina escolher para cada paciente…')]],body=[[g('Você precisa participar da Masterclass em Toxina Botulínica!')],[n('Domine as '),gs('9 técnicas avançadas, estéticas e funcionais,'),n(' e entregue resultados com mais durabilidade e satisfação para seus pacientes.')]],date=[],cta='Toque em Saiba Mais')),
'017':('A',dict(photo='M5522',head=[[b('TOPA UM '),g('DESAFIO?')],[b('Participar de uma aula gratuita minha?')]],body=[[n('Você vai dominar as 9 técnicas avançadas de toxina botulínica e entender as diferenças entre as 8 marcas para entregar resultados com mais segurança e durabilidade.')]],date=[],cta='TOQUE EM SAIBA MAIS')),
'018':('C',dict(tag='INJETOR(A)',blocks=[([[b('Sofre com a '),g('agenda vazia'),b(' e falta de '),g('lucratividade'),b('?')]],46,1.2,25),([[n('Oportunidade única de dominar as 9 técnicas avançadas de toxina botulínica, entregar resultados mais duradouros e atrair mais pacientes todos os dias.')]],29,1.35,0)])),
'019':('C',dict(tag='INJETOR(A)',blocks=[([[b('Sofre com pacientes que voltam reclamando que a toxina '),g('durou pouco'),b('?')]],44,1.2,25),([[n('Oportunidade única de entender as diferenças entre as 8 marcas e dominar as 9 técnicas avançadas para entregar mais durabilidade e satisfação.')]],29,1.35,0)])),
'020':('B',dict(blocks=[([[b('Começa dia '),g('12 de janeiro'),b(', às 20h')]],56,1.2,22),([[n('Online, AO VIVO e sem replay')]],32,1.2,45)],cta='Toque em Saiba Mais e garanta sua participação')),
'021':('A',dict(photo='M5515',head=[[b('Domine as '),g('9 técnicas avançadas'),b(' de toxina botulínica, estéticas e funcionais,')]],body=[[n('e entregue resultados com mais durabilidade e satisfação.')]],date=DT3,cta='Toque em Saiba Mais',ctasub='e garanta sua participação')),
'022':('A',dict(photo='M5509',head=[[b('Como dominar as '),g('9 técnicas avançadas'),b(' de toxina botulínica e atrair mais pacientes todos os dias')]],body=[],date=DT3,cta='Toque em Saiba Mais',ctasub='e se inscreva')),
'023':('B',dict(blocks=[([[g('Última chance'),b(' para se inscrever')]],56,1.2,16),([[n('Garanta sua participação antes que seja tarde')]],32,1.3,40),([[b('Começa dia 12 de janeiro, às 20h')]],34,1.2,8),([[n('Online, AO VIVO e sem replay')]],30,1.2,40)],cta='Toque em Saiba Mais e garanta sua participação')),
'024':('B',dict(blocks=[([[g('Evento inédito e gratuito')]],36,1.2,24),([[b('Dia 12/01')]],100,1.1,14),([[g('AO VIVO às 20h')]],44,1.2,10),([[n('Sem replay')]],32,1.2,40)],cta='Toque em Saiba Mais e garanta sua participação')),
'025':('A',dict(photo='M5539',head=[[b('As diferenças entre as '),g('8 marcas'),b(' e as '),g('9 técnicas'),b(' de toxina estética e funcional')]],body=[[n('para você ter mais durabilidade e satisfação nos seus resultados.')]],date=[[g('Dia 12/01 às 20h')],[n('Somente para quem estiver ao vivo')]],cta='Toque em Saiba Mais',ctasub='e garanta sua participação.')),
'026':('A',dict(photo='M5522',head=[[b('Estarei '),g('ao vivo')],[g('Dia 12/01 às 20h')]],body=[[n('Explicando tudo sobre toxina botulínica para você dominar as 9 técnicas avançadas, '),gs('atuar com mais segurança e aumentar a sua lucratividade.')]],date=[],cta='Toque em Saiba Mais',ctasub='e garanta sua participação!')),
'027':('A',dict(photo='M5539',kicker=KI,head_size=40,head=[[b('Domine as 9 técnicas avançadas de toxina botulínica para '),g('atuar com mais segurança e aumentar a sua lucratividade.')]],body=[],date=DT2,cta='Toque em Saiba Mais',ctasub='e garanta sua participação')),
'028':('A',dict(photo='M5515',kicker=KI,head_size=40,head=[[b('Tudo sobre '),g('toxina botulínica'),b(' para você dominar as técnicas estéticas e funcionais, atuar com mais '),g('segurança'),b(' e aumentar a sua '),g('lucratividade.')]],body=[],date=DT2,cta='Toque em Saiba Mais',ctasub='e garanta sua participação.')),
'029':('A',dict(photo='M5509',kicker=KI,head_size=40,head=[[b('Como dominar as 9 técnicas avançadas de toxina botulínica, '),g('atuar com mais segurança e atrair mais pacientes todos os dias.')]],body=[],date=DT2,cta='Toque em Saiba Mais',ctasub='e garanta sua participação')),
'030':('B',dict(blocks=[([[g('Evento inédito e gratuito')]],36,1.2,22),([[b('Começa dia 12 de janeiro, às 20h')]],56,1.2,16),([[n('AO VIVO')]],34,1.2,40)],cta='Toque em Saiba Mais e se inscreva')),
'031':('B',dict(blocks=[([[b('Dia 12/01')]],110,1.1,14),([[g('Ao vivo às 20h')]],46,1.2,10),([[n('Sem replay')]],34,1.2,40)],cta='Toque em Saiba Mais e garanta sua participação')),
'032':('A',dict(photo='M5539',head=[[b('Estarei '),g('ao vivo')]],body=[[n('Explicando tudo sobre toxina botulínica para você dominar as 9 técnicas avançadas, '),gs('atuar com mais segurança e atrair mais pacientes todos os dias.')]],date=[[g('12/01 às 20h')],[n('Sem replay')]],cta='Toque em Saiba Mais',ctasub='e garanta sua participação')),
'033':('A',dict(photo='M5522',kicker=KI,head_size=38,head=[[b('Entenda as diferenças entre as 8 marcas de toxina botulínica para '),g('escolher o produto certo para cada paciente e atrair mais pacientes todos os dias.')]],body=[],date=[[g('Dia 12/01 | AO VIVO')]],cta='Toque em Saiba Mais',ctasub='e garanta sua participação')),
'034':('A',dict(photo='M5509',kicker=KI,head_size=38,head=[[b('Tudo sobre toxina botulínica estética e funcional, do terço superior ao bruxismo, para '),g('atuar com mais segurança'),b(' na harmonização facial.')]],body=[],date=DT2,cta='Toque em Saiba Mais',ctasub='e garanta sua participação')),
'035':('A',dict(photo='M5515',kicker=KI,head_size=40,head=[[b('Como dominar as 9 técnicas avançadas de toxina botulínica, '),g('atuar com mais segurança e atrair mais pacientes todos os dias.')]],body=[],date=DT2,cta='Toque em Saiba Mais',ctasub='e ative o lembrete da aula')),
'036':('A',dict(photo='M5509',head=[[b('Aula gratuita de '),g('Toxina Botulínica')]],body=[[n('Domine as '),gs('9 técnicas avançadas de toxina botulínica'),n(' para atuar com mais segurança na harmonização facial e atrair mais pacientes todos os dias.')]],date=[],cta='Toque em Saiba Mais',ctasub='e se inscreva')),
}
S['008']=('C',dict(tag='CLÍNICA ALTAMENTE LUCRATIVA',blocks=[([[n('Domine as 9 técnicas avançadas de toxina botulínica, entenda as diferenças entre as 8 marcas e se torne um '),g('injetor mais seguro e valorizado.')]],30,1.35,18),([[g('AULA PRÁTICA')]],30,1.2,0)],extra=(cmp_extra,170),pre=True))
def render(k,fmt):
  t,kw=S[k]; kw=dict(kw)
  if t=='A': return tplA(fmt,**kw)
  if t=='B': return tplB(fmt,kw['blocks'],kw.get('cta'),kw.get('alert_icon',False))
  if t=='C': return tplC(fmt,kw['tag'],kw['blocks'],kw.get('extra'),kw.get('pre',False))
  if t=='D': return tplD(fmt,kw['blocks'])
  if t=='E': return tplE(fmt,kw['pergunta'],kw['resposta'],None)
if __name__=='__main__':
  ks=sys.argv[1:] or sorted(S)
  for k in ks:
    for fmt in ('feed','story'):
      render(k,fmt).save(f'novos/est_jan27_mtb_{k}_{fmt}.png')
  print('ok',len(ks))

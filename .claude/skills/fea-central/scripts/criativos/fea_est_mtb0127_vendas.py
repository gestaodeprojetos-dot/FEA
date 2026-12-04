"""Criativos de vendas e remarketing FEB (MTB 01/27): identidade da Masterclass em Toxina com logo FEB.
Copy: Criativos vendas (Adriane) 1kLyC04Ig9CkGPw-HWvwChggIX0o2SYDRq8I43slDdFU (AD 1 a 6 = 057 a 062).
Remarketing 063 a 067: adaptados dos RMKT da MTB 11/26, sem Black Friday e sem vitalício.
Uso: python3 fea_est_mtb0127_vendas.py [codigos] (saída em ./novos)"""
import sys,os
import fea_est_base as EB
from PIL import Image
EB.LOGO=Image.open(os.path.join(EB.D,'..','fd','ref','logo_feb.png')).convert('RGBA')
from fea_est_mtb0127_captacao import *
import fea_est_modelos as EM
_btn=EM.button
def _button(img,text,x,y,size,anchor='l',fill=False,sub=None):
  # botão nunca passa de 86% da largura (CTA longo da copy no story)
  W=img.size[0]
  while F(size,'Bold').getlength(text)+size*2.4>W*0.86 and size>14: size*=0.95
  return _btn(img,text,x,y,size,anchor,fill,sub)
EM.button=_button
TEC=['⅓ superior','Sorriso gengival','⅓ inferior','Platisma/Nefertiti','Mesobotox','Bruxismo','Enxaqueca','Paralisias faciais','Hiperidrose']
def chips(img,cx,y,sc):
  sc=sc*(1.2 if img.size[1]>1500 else 1)
  d=ImageDraw.Draw(img); f=F(24*sc,'SemiBold'); rows=[TEC[:3],TEC[3:6],TEC[6:]]
  for r,row in enumerate(rows):
    ws=[f.getlength(t)+36*sc for t in row]; tot=sum(ws)+12*sc*(len(row)-1); x=cx-tot/2
    for t,w in zip(row,ws):
      yy=y+r*58*sc; d.rounded_rectangle((x,yy,x+w,yy+44*sc),radius=22*sc,outline=G,width=max(2,int(2*sc))); d.text((x+w/2,yy+22*sc),t,font=f,fill=WH,anchor='mm'); x+=w+12*sc
FEB=[[g('FEB: Formação Especialista em Botox')]]
OFERTA=[[g('12x de R$ 99,50 ou R$ 997 à vista')]]
S3={
'057':('B',dict(blocks=[([[b('TRAVADO NOS RESULTADOS COM '),g('TOXINA BOTULÍNICA?')]],52,1.15,20),([[g('Pode ser falta de método.')],[b('Não de potencial.')]],38,1.25,20),([[n('A FEB foi criada para ajudar profissionais a dominar as técnicas, as marcas e o raciocínio clínico por trás de resultados mais previsíveis.')]],29,1.35,24),('X',215,chips)],cta='TOQUE EM SAIBA MAIS E GARANTA SUA VAGA')),
'058':('A',dict(photo='M5539',live=True,head_size=40,head=[[b('A DIFERENÇA ENTRE UM INJETOR COMUM E UM '),g('INJETOR DE ELITE'),b(' ESTÁ NAS DECISÕES QUE ELE TOMA.')]],body=[[n('Aprenda a tomar as decisões que geram mais segurança, resultado e lucratividade com toxina botulínica.')]],date=FEB,cta='GARANTA SUA VAGA')),
'059':('B',dict(blocks=[([[b('O QUE SEPARA UM APLICADOR DE UM '),g('ESPECIALISTA')]],60,1.15,22),([[n('não é a quantidade de toxina.')]],36,1.3,8),([[g('É a capacidade de tomar as decisões certas.')]],38,1.3,30)],cta='TOQUE EM SAIBA MAIS')),
'060':('B',dict(blocks=[([[b('EXISTEM MAIS DE')]],40,1.2,4),([[('150 MILHÕES',G,'Black')]],96,1.1,6),([[b('DE POSSÍVEIS PACIENTES NO BRASIL.')]],40,1.2,26),([[n('A pergunta não é se existe demanda.')],[n('A pergunta é: '),g('você está preparado para atendê-la?')]],32,1.3,24),([[b('FEB: Formação Especialista em Botox')]],28,1.2,20)],cta='TOQUE EM SAIBA MAIS')),
'061':('B',dict(blocks=[([[('HOJE',G,'Black')]],80,1.05,0),([[('23:59',WH,'Black')]],80,1.05,20),([[b('ÚLTIMA CHANCE DE GARANTIR')]],34,1.2,10),([[g('GRAVAÇÃO DA MENTORIA COMO LOTAR SUA AGENDA COM O INSTAGRAM')]],40,1.2,20),([[n('Um conteúdo com estratégias de alta performance que utilizo para manter minha agenda lotada.')]],29,1.35,26)],cta='Toque em Saiba Mais antes que esse bônus saia do ar')),
'062':('A',dict(photo='M5522',live=True,head=[[b('ÚLTIMO DIA PARA ENTRAR NA FEB')]],body=[[n('e garantir acesso ao bônus:')],[g('ANATOMIA EM CADÁVERES')],[n('18 aulas para aprofundar seu conhecimento anatômico e atuar com mais segurança na harmonização facial.')]],date=[],cta='Toque em Saiba Mais',ctasub='e garanta sua vaga antes do encerramento')),
'063':('A',dict(photo='M5509',live=True,head=[[b('VOCÊ VIU A AULA.')]],body=[[n('Agora garanta sua vaga na '),gs('Formação Especialista em Botox'),n(', com 12 meses de acesso.')]],date=OFERTA,cta='Toque em Saiba Mais',ctasub='e garanta sua vaga')),
'064':('A',dict(photo='M5515',live=True,head=[[b('AINDA COM '),g('DÚVIDA?')]],body=[[n('Fale com o meu time pelo WhatsApp e entenda a '),gs('condição especial da FEB'),n('.')]],date=[],cta='Toque em Saiba Mais',ctasub='e fale com o meu time')),
'065':('A',dict(photo='M5539',live=True,head=[[b('ATÉ '),g('14 DE JANEIRO')]],body=[[n('Depois disso, a '),gs('condição especial'),n(' da Formação Especialista em Botox sai do ar.')]],date=OFERTA,cta='Toque em Saiba Mais',ctasub='e garanta sua vaga')),
'066':('A',dict(photo='M5522',live=True,head=[[b('GARANTIA DE '),g('7 DIAS')]],body=[[n('Entre, conheça a formação por dentro e decida '),gs('com segurança'),n('.')]],date=FEB,cta='Toque em Saiba Mais',ctasub='e garanta sua vaga')),
'067':('B',dict(blocks=[([[('ÚLTIMAS HORAS',G,'Black')]],76,1.1,18),([[b('As inscrições na Formação Especialista em Botox com a condição especial encerram hoje.')]],40,1.25,22),([[g('12x de R$ 99,50 ou R$ 997 à vista')]],34,1.2,26)],cta='Toque em Saiba Mais e garanta sua vaga')),
}
# Imagens de API do WhatsApp (vendas FEB), 1080x1080, nome no padrão da pasta IMAGENS API
UM_ANO=([[n('Na sua inscrição na '),gs('Formação Especialista em Botox'),n(', com 1 ano de acesso.')]],30,1.35,26)
API={
'05. Inscrições abertas':('A',dict(photo='M5539',live=True,head_size=60,head=[[g('INSCRIÇÕES ABERTAS!')]],body=[[b('Formação Especialista em Botox')],[n('As 9 técnicas avançadas de toxina botulínica em uma única formação.')]],date=[],cta='Toque no link e garanta a sua vaga')),
'06. Bônus até 23h59':('B',dict(blocks=[([[g('BÔNUS VÁLIDO ATÉ 23H59 DE HOJE')]],40,1.2,24),([[b('Imersão Avançada em Preenchimento Labial')]],60,1.15,24),UM_ANO])),
'07. Bônus 24 horas':('B',dict(blocks=[([[g('BÔNUS PARA QUEM SE INSCREVER NAS PRIMEIRAS 24 HORAS')]],38,1.2,24),([[b('Gravação da Mentoria “Como lotar a sua agenda com o Instagram”')]],54,1.15,24),UM_ANO])),
'08. Bônus 48 horas':('B',dict(blocks=[([[g('BÔNUS PARA QUEM SE INSCREVER NAS PRIMEIRAS 48 HORAS')]],38,1.2,24),([[b('Anatomia em Cadáveres')]],66,1.15,24),UM_ANO])),
}
if __name__=='__main__' and sys.argv[1:2]==['api']:
  S.update(API); os.makedirs('api',exist_ok=True)
  for k in API: render(k,'feed').save(f'api/{k} - MTB 0127.png')
  sys.exit()
if __name__=='__main__':
  S.update(S3); ks=sys.argv[1:] or sorted(S3); os.makedirs('novos',exist_ok=True)
  for k in ks:
    for fmt in ('feed','story'):
      render(k,fmt).save(f'novos/est_jan27_mtb_{k}_{fmt}.png')
  print('ok',len(ks))

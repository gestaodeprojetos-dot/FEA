import copy,re
from lxml import etree
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
R='{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
RELNS='http://schemas.openxmlformats.org/package/2006/relationships'
doc=etree.parse('z/word/document.xml'); rels=etree.parse('z/word/_rels/document.xml.rels')
P=list(doc.iter(W+'p'))
def setrel(rid,url):
  for r in rels.getroot():
    if r.get('Id')==rid: r.set('Target',url); return
def newrel(url):
  ids=[int(r.get('Id')[3:]) for r in rels.getroot()]; rid=f'rId{max(ids)+1}'
  e=etree.SubElement(rels.getroot(),'{%s}Relationship'%RELNS); e.set('Id',rid); e.set('Type','http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink'); e.set('Target',url); e.set('TargetMode','External'); return rid
def settext(p,txt):
  ts=list(p.iter(W+'t'))
  if not ts: return False
  ts[0].text=txt; ts[0].set('{http://www.w3.org/XML/1998/namespace}space','preserve')
  for t in ts[1:]: t.text=''
  return True
def unlink(p):
  for h in list(p.iter(W+'hyperlink')):
    par=h.getparent(); i=par.index(h)
    for r in list(h):
      # tirar cor/sublinhado de link
      rpr=r.find(W+'rPr')
      if rpr is not None:
        for tag in ('u',):
          e=rpr.find(W+tag)
          if e is not None: rpr.remove(e)
      par.insert(i,r); i+=1
    par.remove(h)
def replace_with_link(dst,src,txt,url):
  new=copy.deepcopy(src); dst.getparent().replace(dst,new)
  h=next(new.iter(W+'hyperlink')); h.set(R+'id',newrel(url)); settext(new,txt); return new
T={2:'Masterclass em Preenchimento Labial',3:'Terça-feira, 26 de janeiro · 20h · Ao vivo no Zoom',7:'19/01',9:'23/01',11:'26/01 · 20h',
16:'Masterclass em Preenchimento Labial',18:'',20:'Briefing Masterclass Preenchimento Labial 01/27',22:'Grupo convencional',24:'Ao final da aula de 26/01.',
29:'Masterclass em Preenchimento Labial',31:'',33:'[MPL 01/27] Copy descrição do Grupo de WhatsApp',35:'[MPL 01/27] Copy mensagem de Grupo Cheio',
43:'[MPL 01/27] Emails - Onboarding',45:'[MPL 01/27] Mensagens de API - Onboarding',49:'[MPL 01/27] Página de obrigado + check-in',
51:'Listboss',52:'',57:'',58:'',60:'',61:'',66:'0127 - MPL - INSCRITOS',68:'0127-MPL-INSCRITO',
86:'Os passos abaixo só valem se a oferta da MPL for um produto novo, ainda não configurado no Active, na Hotmart, na API e na Clint.',
108:'MASTERCLASS EM PREENCHIMENTO LABIAL · 01/27 · FORMAÇÃO ESPECIALISTA ACADEMY'}
for i,txt in T.items(): settext(P[i],txt)
for i in (31,57,58,60,61): unlink(P[i])
setrel('rId6','https://docs.google.com/document/d/1lUrSVQscGj7QUprJ-iSkXNzbr4upB1iWKuYj5Av0Cr0/edit')
setrel('rId8','https://docs.google.com/document/d/1wiZ7aX86xTB6HlEeK5pB77v5QKBGuzMWV9_4CNORSGA/edit')
setrel('rId9','https://docs.google.com/document/d/1Ejy5kUBwJ0hvG0HgF5SNPgslOsw6YxDd6ImU8g1iT2k/edit')
setrel('rId10','https://docs.google.com/document/d/1N7l7ZsirPv-5cP-85PWSItXyR-bUxYTKoajsD-L3GbE/edit')
setrel('rId11','https://docs.google.com/document/d/1ixX9_ZIaY4JLUKDU6X28EZfDOoc2kUms1UXbUz-wAIw/edit')
setrel('rId12','https://docs.google.com/document/d/1t8j6nqlwLlLgAFLKMEKSqiGyuWAS_KVGT-o2ZbpWRZ4/edit')
setrel('rId17','https://drive.google.com/drive/folders/1XJ649fdYWeQ6dwUnX3CMdZytUi_qMQoe')
src=P[49]
replace_with_link(P[47],src,'Página de obrigado','https://pl.joaopithon.com.br/pesquisa')
vals={72:('',None),74:('Grupo de WhatsApp','https://joaopithon.com.br/masterclass-grupo-2'),78:('Respostas da pesquisa','https://docs.google.com/spreadsheets/d/1QOUVVhBj8QeKrUcTJbtstqTD_b_zDbRLcGSGO5OkYt8/edit'),82:('Webhook da pesquisa','https://integrator.juliocouto.com.br/webhook/mpl-0127-pesquisa')}
for i,(txt,url) in vals.items():
  if url: replace_with_link(P[i],src,txt,url)
for p in (P[66],P[68]):
  for c in p.iter(W+'color'): c.set(W+'val','3a1418')
doc.write('z/word/document.xml',xml_declaration=True,encoding='UTF-8',standalone=True)
rels.write('z/word/_rels/document.xml.rels',xml_declaration=True,encoding='UTF-8',standalone=True)

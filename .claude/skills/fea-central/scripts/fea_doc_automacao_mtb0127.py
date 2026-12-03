import copy,re
from lxml import etree
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
R='{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
RELNS='http://schemas.openxmlformats.org/package/2006/relationships'
doc=etree.parse('y/word/document.xml'); rels=etree.parse('y/word/_rels/document.xml.rels')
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
T={1:None,2:'Masterclass em Toxina Botulínica',3:'Terça-feira, 12 de janeiro · 20h · Ao vivo no Zoom',7:'05/01',9:'08/01',11:'12/01 · 20h',
16:'Masterclass em Toxina Botulínica',18:'',20:'Briefing Masterclass Toxina 01/27',22:'Grupo convencional',24:'Ao final da aula de 12/01.',
29:'Masterclass em Toxina Botulínica',31:'Capa-MTB.png',33:'[MTB JAN/27] Descrição do grupo de WhatsApp',35:'[MTB JAN/27] Mensagem grupo cheio',
43:'[MTB JAN/27] E-mails de onboarding',45:'[MTB JAN/27] API Onboarding',49:'[MTB JAN/27] Página de obrigado + check-in',
51:'Listboss',52:'',57:'',58:'',60:'',61:'',66:'0127 - MTB - INSCRITOS',68:'0127-MTB-INSCRITO',
86:'Os passos abaixo só valem se a oferta da MTB for um produto novo, ainda não configurado no Active, na Hotmart, na API e na Clint.',
108:'MASTERCLASS EM TOXINA BOTULÍNICA · 01/27 · FORMAÇÃO ESPECIALISTA ACADEMY'}
for i,txt in T.items():
  if txt is None: continue
  settext(P[i],txt)
for i in (57,58,60,61): unlink(P[i])
setrel('rId6','https://docs.google.com/document/d/1aCaqyd7Mkow6gCuthUZZ6LhcrBAi4dEBZx5Qi98FddQ/edit')
setrel('rId7','https://drive.google.com/file/d/1cavvRvnF0xkT7iFwTKu96rzz5ygsL8lv/view')
setrel('rId8','https://docs.google.com/document/d/1I9eMDg4BFSeVQP7vLIK-Eumxi2QM4fKUc19U9UkUb1g/edit')
setrel('rId9','https://docs.google.com/document/d/1YdsvaMpaugIQ2krk7dZxj-4ivJcwcBTonpzeZONFLWs/edit')
setrel('rId10','https://docs.google.com/document/d/1wz_fHmloGkpY5sJzJfGZD1dtltKbXvcwXm6voDJbqjE/edit')
setrel('rId11','https://docs.google.com/document/d/1OX_26zNfB2GC1f5FJ63V0ip1gIl5UMlpOh0PMkF_gyQ/edit')
setrel('rId12','https://docs.google.com/document/d/160b6AYmoVfoOle8QVSC6NBa4DX6WnA1UuY9guCg4-B8/edit')
setrel('rId17','https://drive.google.com/drive/folders/13uN_2yyK6TIOCGZOkDV3I8TBHjyOe8JJ')
src=P[49]
replace_with_link(P[47],src,'Página de obrigado','https://feb.joaopithon.com.br/pesquisa')
# valores vazios da seção 05: paragrafos 70,72,74,76,78,80,82 (célula ao lado)
vals={72:('0127 - MTB - LISTA DE ESPERA',None),74:('Grupo de WhatsApp','https://joaopithon.com.br/masterclass-grupo'),78:('Respostas da pesquisa','https://docs.google.com/spreadsheets/d/1L3m9j949RN0JvZgOJkWMWOgPp_ovHUw_jDMBqlC_iAE/edit'),82:('Webhook da pesquisa','https://integrator.juliocouto.com.br/webhook/mtb-0127-pesquisa')}
for i,(txt,url) in vals.items():
  if url: replace_with_link(P[i],src,txt,url)
  else:
    new=copy.deepcopy(P[66]); P[i].getparent().replace(P[i],new); settext(new,txt)
doc.write('y/word/document.xml',xml_declaration=True,encoding='UTF-8',standalone=True)
rels.write('y/word/_rels/document.xml.rels',xml_declaration=True,encoding='UTF-8',standalone=True)
# paleta MTB
M={'4a0e14':'0b1f17','a51e2b':'0a8f4c','3a1418':'1b2420','6b3a40':'3e4b45','a08a8c':'8a9690','e8b4a6':'9fd9b8','f4e6e1':'e3f1e9','fbf5f2':'f4f8f6','fbe9e3':'e6f4ec'}
for f in ['y/word/document.xml','y/word/styles.xml']:
  s=open(f,encoding='utf-8').read()
  for a,b in M.items(): s=re.sub(a,b,s,flags=re.I)
  open(f,'w',encoding='utf-8').write(s)

"""Cria a planilha de disparos do ano (Google Planilhas nativa) no padrão da 'Disparos - João Pithon'.
Uso: python3 fea_criar_planilha_disparos.py 2027"""
import sys,datetime as dt,calendar,requests
sys.path.insert(0,'/home/user/FEA/FEA-edicao-videos'); import fea_drive
ANO=int(sys.argv[1]) if len(sys.argv)>1 else 2027
t=fea_drive.token()[0]; H={'Authorization':'Bearer '+t}
PASTA='1uJSLzLpOOPVT1VH3LHbNZbN33N1vxRiv'  # 1. Gestão FEA
MESES=['Janeiro','Fevereiro','Março','Abril','Maio','Junho','Julho','Agosto','Setembro','Outubro','Novembro','Dezembro']
HEAD=['Status','Campanha','Canal','Horário','Lista/Base','Título','Link Copy','Aberturas','Open %','Cliques Únicos','CTR %','CTOR %','Observações']
STATUS=['Criar copy 📝','Revisar 👀','Corrigir 🚫','Pendente 🟨','Agendar 📅','Agendado 👍','Publicado ✅','Aprovado 🆗','Cancelado ❌']
CANAL=['Wpp Grupos','Wpp Individual','API','E-mail','SMS','URA','Grupo VIP','Telegram']
LISTA=['Lista do Lançamento Atual','Lista de Leads Antigos','Leads Antigo + Atual','Lista de Alunos','Lista de Alunos + Antigo + Atual','Grupo VIP','Compradores','Não compradores']
CAMP=['MTB - Jan/27','MPL - Jan/27','Desafio Full Face Na Prática - Fev/27','MBIO - Fev/27','MIT - Mar/27','MBIO - Abr/27','MIN - Mai/27','MBIO - Jun/27','MIB - Jul/27','MTB - Ago/27','MRN - Set/27','MAH - Set/27','Black Friday - 2027','MTB - Nov/27','MBIO - Dez/27','Elite Injectors Congress 2027','FEPX','Perpétuo','Aula / Instagram','Latam']
CORES={'Criar copy':(0.85,0.92,1),'Revisar':(1,0.95,0.75),'Corrigir':(0.98,0.8,0.8),'Pendente':(1,0.98,0.7),'Agendar':(0.9,0.85,1),'Agendado':(0.8,0.94,0.85),'Publicado':(0.72,0.88,0.75),'Aprovado':(0.75,0.9,0.95),'Cancelado':(0.88,0.88,0.88)}
ROXO={'red':0.357,'green':0.271,'blue':0.6}
sheets=[{'properties':{'title':f'{m}{str(ANO)[2:]}','gridProperties':{'rowCount':400,'columnCount':13,'frozenRowCount':1}}} for m in MESES]
sheets+= [{'properties':{'title':'Template','gridProperties':{'rowCount':200,'columnCount':13,'frozenRowCount':1}}},
          {'properties':{'title':'URA e SMS','gridProperties':{'rowCount':100,'columnCount':10}}},
          {'properties':{'title':'Links encurtados com UTMs','gridProperties':{'rowCount':50,'columnCount':2,'frozenRowCount':1}}}]
ss=requests.post('https://sheets.googleapis.com/v4/spreadsheets',headers=H,json={'properties':{'title':f'Disparos {ANO} · João Pithon','locale':'pt_BR','timeZone':'America/Sao_Paulo'},'sheets':sheets}).json()
SID=ss['spreadsheetId']; ids={s['properties']['title']:s['properties']['sheetId'] for s in ss['sheets']}
requests.patch(f'https://www.googleapis.com/drive/v3/files/{SID}',params={'addParents':PASTA,'supportsAllDrives':'true'},headers=H)
data=[];reqs=[]
def dv(sid,r0,r1,c,vals):
  return {'setDataValidation':{'range':{'sheetId':sid,'startRowIndex':r0,'endRowIndex':r1,'startColumnIndex':c,'endColumnIndex':c+1},'rule':{'condition':{'type':'ONE_OF_LIST','values':[{'userEnteredValue':v} for v in vals]},'showCustomUi':True,'strict':False}}}
for mi,m in enumerate(MESES+['Template']):
  title=f'{m}{str(ANO)[2:]}' if m!='Template' else 'Template'; sid=ids[title]
  rows=[HEAD]; daterows=[]
  ndays=calendar.monthrange(ANO,mi+1)[1] if m!='Template' else 7
  for d in range(1,ndays+1):
    if m=='Template': rows.append([f'=A2+{d-1}' if d>1 else '01/01/'+str(ANO)])
    else: rows.append([dt.date(ANO,mi+1,d).strftime('%d/%m/%Y')])
    daterows.append(len(rows)-1)
    rows+= [[]]*6
  data.append({'range':f"'{title}'!A1",'values':rows})
  n=len(rows)
  reqs.append({'repeatCell':{'range':{'sheetId':sid,'startRowIndex':0,'endRowIndex':1},'cell':{'userEnteredFormat':{'backgroundColor':ROXO,'textFormat':{'bold':True,'foregroundColor':{'red':1,'green':1,'blue':1},'fontFamily':'Montserrat'},'horizontalAlignment':'CENTER','verticalAlignment':'MIDDLE'}},'fields':'userEnteredFormat'}})
  for r in daterows:
    reqs.append({'repeatCell':{'range':{'sheetId':sid,'startRowIndex':r,'endRowIndex':r+1,'startColumnIndex':0,'endColumnIndex':13},'cell':{'userEnteredFormat':{'backgroundColor':{'red':0.82,'green':0.82,'blue':0.91},'textFormat':{'bold':True},'numberFormat':{'type':'DATE','pattern':'dddd, dd/mm'}}},'fields':'userEnteredFormat'}})
  reqs.append({'repeatCell':{'range':{'sheetId':sid,'startRowIndex':1,'endRowIndex':n,'startColumnIndex':3,'endColumnIndex':4},'cell':{'userEnteredFormat':{'numberFormat':{'type':'TIME','pattern':'hh:mm'}}},'fields':'userEnteredFormat.numberFormat'}})
  reqs+= [dv(sid,1,n,0,STATUS),dv(sid,1,n,1,CAMP),dv(sid,1,n,2,CANAL),dv(sid,1,n,4,LISTA)]
  for k,(r,g,b) in CORES.items():
    reqs.append({'addConditionalFormatRule':{'rule':{'ranges':[{'sheetId':sid,'startRowIndex':1,'endRowIndex':n,'startColumnIndex':0,'endColumnIndex':1}],'booleanRule':{'condition':{'type':'TEXT_CONTAINS','values':[{'userEnteredValue':k}]},'format':{'backgroundColor':{'red':r,'green':g,'blue':b}}}},'index':0}})
  for c,w in enumerate([130,190,120,80,210,260,260,90,70,110,70,70,220]):
    reqs.append({'updateDimensionProperties':{'range':{'sheetId':sid,'dimension':'COLUMNS','startIndex':c,'endIndex':c+1},'properties':{'pixelSize':w},'fields':'pixelSize'}})
# URA e SMS
data.append({'range':"'URA e SMS'!A1",'values':[['URA','Lançamento','Disparo','Data','Contatos','Valor unitário','Total'],['','','','','','0,08','=E2*F2'],[],['SMS','Lançamento','Disparo','Data','Contatos','Valor unitário','Total'],['','','','','','0,07','=E5*F5'],[],['','','','','','Gasto total','=G2+G5']]})
# Links encurtados (copiados da planilha atual)
links=[["UTM","Link encurtado"],["Bio","https://joaopithon.com.br/bio"],["Stories","https://joaopithon.com.br/stories"],["Manychat","https://joaopithon.com.br/manychat"],["Wpp","https://joaopithon.com.br/wpp"],["Live IG","https://joaopithon.com.br/live-ig"],["Youtube","https://joaopithon.com.br/yt"],["Tiktok","https://joaopithon.com.br/tiktok"]]
data.append({'range':"'Links encurtados com UTMs'!A1",'values':links})
for tt in ('URA e SMS','Links encurtados com UTMs'):
  reqs.append({'repeatCell':{'range':{'sheetId':ids[tt],'startRowIndex':0,'endRowIndex':1},'cell':{'userEnteredFormat':{'backgroundColor':ROXO,'textFormat':{'bold':True,'foregroundColor':{'red':1,'green':1,'blue':1}}}},'fields':'userEnteredFormat'}})
r=requests.post(f'https://sheets.googleapis.com/v4/spreadsheets/{SID}/values:batchUpdate',headers=H,json={'valueInputOption':'USER_ENTERED','data':data}); print('valores',r.status_code)
r=requests.post(f'https://sheets.googleapis.com/v4/spreadsheets/{SID}:batchUpdate',headers=H,json={'requests':reqs}); print('formato',r.status_code,r.text[:300] if r.status_code!=200 else '')
print('https://docs.google.com/spreadsheets/d/'+SID+'/edit')

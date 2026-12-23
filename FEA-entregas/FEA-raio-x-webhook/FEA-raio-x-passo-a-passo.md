# FEA · Raio-X Elite Experience · Implantação do webhook

Tempo total: cerca de 15 minutos. Precisa de uma pessoa logada na conta Google dona da planilha (a implantação pede autorização no navegador).

## 1. Planilha (2 min)

1. Abrir a planilha **FEA · Raio-X Elite Experience · Respostas**, já criada no Drive da conta gestaodeprojetos@joaopithon.com.br: https://docs.google.com/spreadsheets/d/1cMTZlpQnxzPwRIk7BvlTYE7xePpACRTUxCO4tvJWLm4/edit
2. Ela tem uma aba "Untitled" com o cabeçalho A a Y na linha 1. A função `configurar` (passo 2.3) renomeia essa aba para **Respostas**; se preferir, renomear à mão. Planilha nova: o script cria a aba e o cabeçalho sozinho.
3. Arquivo > Configurações > Fuso horário: **(GMT-03:00) São Paulo**.
4. Não compartilhar com ninguém além do comercial: a planilha tem nome, WhatsApp e e-mail.

## 2. Script (3 min)

1. Na planilha: Extensões > Apps Script.
2. Apagar o conteúdo de `Código.gs` e colar todo o `FEA-raio-x-apps-script.gs`. Salvar.
3. Na barra de cima, escolher a função **configurar** e clicar em **Executar**. Autorizar com a conta dona da planilha (Avançado > Acessar projeto, se aparecer o aviso de app não verificado). Isso cria as abas Respostas e Controle e acerta o fuso.

## 3. Implantar (3 min)

1. Implantar > **Nova implantação** > engrenagem > **App da Web**.
2. Descrição: `Raio-X v1`. Executar como: **Eu**. Quem pode acessar: **Qualquer pessoa**.
3. Implantar, autorizar de novo se pedir e copiar a **URL do app da Web** (termina em `/exec`).
4. Ao alterar o script depois: Implantar > Gerenciar implantações > lápis > Versão: **Nova versão**. Assim a URL `/exec` continua a mesma.

## 4. Ligar na página (André, no repositório lp-joaopithon)

Em `src/pages/elite-experience/raio-x/index.astro`:

```ts
const WEBHOOK: string | null = 'https://script.google.com/macros/s/XXXX/exec';
const WEBHOOK_TIPO = 'text/plain;charset=UTF-8';
```

O `WEBHOOK_TIPO` precisa mudar: com `application/json` o navegador faz um preflight (OPTIONS) que o Apps Script não responde, todas as tentativas de fetch falham e o envio só chega pelo sendBeacon de reserva.

## 5. Teste com curl (2 min)

Trocar `URL` pela URL `/exec`. Usar sempre a sessão `teste`.

```bash
URL='https://script.google.com/macros/s/XXXX/exec'

# doPost: grava uma linha de teste (o -L segue o redirecionamento do Google)
curl -sL -H 'Content-Type: text/plain;charset=UTF-8' "$URL" --data-raw '{
  "evento":"elite_experience_raio_x","lead_id":"teste-001","enviado_em":"2026-12-23T12:00:00Z",
  "pagina":"raio-x-elite-experience","sessao":"teste","nome":"Teste Gestão",
  "whatsapp":"+5511999999999","email":"teste@exemplo.com",
  "respostas":[2,2,1,0,0,0,2,2,1,1,2,1],"pilares":[4,1,0,4,2,3],"total":58,"pilarMaisFraco":"Vitrine",
  "utm_source":"qr","utm_medium":"","utm_campaign":"elite-experience","utm_term":"","utm_content":"","xcod":"",
  "page_url":"https://lp.joaopithon.com.br/elite-experience/raio-x/?s=teste","referrer":"","user_agent":"curl","tempo_total_seg":95
}'
# esperado: {"ok":true}  ·  repetir o mesmo lead_id devolve {"ok":true,"duplicado":true} sem gravar de novo

# doGet: média da sessão para o telão
curl -sL "$URL?s=teste"
# esperado: {"ok":true,"sessao":"teste","n":1,"pilares":[...],"medias":[4,1,0,4,2,3],"total":58,
#            "pilarMaisBaixo":"Vitrine","pilarMaisBaixoIndice":2,"atualizadoEm":"..."}
```

Conferir na aba Respostas: WhatsApp gravado como `+5511999999999` (texto), F a Q com as 12 respostas, R a W com os pilares, X = 58, Y = Vitrine. Depois do teste, as linhas da sessão `teste` podem ficar (o telão filtra por sessão) ou ser removidas por quem é dona da planilha.

## 6. Teste pela página (2 min)

Com a URL ligada e publicada: abrir `https://lp.joaopithon.com.br/elite-experience/raio-x/?s=teste` no celular, responder, conferir a linha na planilha e o `curl "$URL?s=teste"` com `n` somado.

## Limites a conhecer

- Apps Script em conta Google comum aceita cerca de 30 execuções simultâneas. Com 300 pessoas em 3 minutos, o LockService enfileira e a página tenta de novo (3 tentativas e sendBeacon). O `lead_id` impede linha duplicada nas novas tentativas.
- O telão lê com cache de 3 s: vários telões abertos não estouram a cota.
- O teste de carga com 50 celulares (briefing, até 06/02) continua necessário.

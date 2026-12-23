# FEA · Revisão dos lançamentos de janeiro/2027 (16/12/2026)

Diagnóstico só de leitura: nenhum status, data, descrição ou comentário foi alterado no ClickUp e nenhuma mensagem foi enviada. Fontes conferidas hoje: ClickUp pela API (todas as tarefas e subtarefas das pastas 1400270000003732 e 1400270000003733, inclusive o histórico das tarefas arquivadas na virada de sprint de 04/12 e 11/12), briefings, Planejamento Anual FEA 2027 (atualizado em 10/12), Links úteis de cada evento, planilha Criativos para Tráfego 2027 (aba Janeiro27), Planilha de Disparos 2027 (aba Janeiro27), páginas no ar (curl, status HTTP e conteúdo) e PRs do lp-joaopithon (API do GitHub).

Critério de sucesso: cada lançamento com (a) datas cruzadas, (b) pronto com evidência, (c) falta por responsável com prazo atual e sugerido, (d) vencidas já entregues, (e) decisões da gestão e do Luca, (f) rascunhos por responsável.

Regras de prazo aplicadas: captação termina na masterclass; tudo o que o lead toca no primeiro dia de captação precisa estar pronto antes dela; recesso 24 e 25/12 e 31/12 e 01/01; nada em domingo; copy vence no fim do dia.

Calendário de referência: 22/12 (ter), 23/12 (qua), 29/12 (ter), 30/12 (qua), 04/01 (seg), 05/01 (ter), 07/01 (qui), 08/01 (sex), 13/01 (qua), 14/01 (qui), 15/01 (sex), 18/01 (seg), 19/01 (ter), 21/01 (qui), 22/01 (sex), 26/01 (ter).

Ponto geral que pesa nos dois: na virada de sprint de 11/12 quase todas as tarefas abertas foram recriadas com prazo 04/01 a 08/01. Para a MTB isso joga para depois do início da captação (05/01) entregas que o lead usa no primeiro dia (campanhas, links traqueados, caminho do lead, fluxo do ingresso). É exatamente o erro da regra "Data útil da fase".

---

## 1. Masterclass em Toxina Botulínica 01/27 (MTB)

Pasta ClickUp: Masterclass Toxina 01/27 · 70 subtarefas: 40 feito, 30 abertas (21 a fazer, 7 em revisão, 1 fazendo, 1 atrasado).

### (a) Datas reais

| Item | Planejamento 2027 | Briefing MTB 01/27 | ClickUp | Situação |
|---|---|---|---|---|
| Captação | 05 a 12/01 | início 05/01 (ter) | aba Janeiro27 de criativos: 05/01 | confere |
| Masterclass | 12/01 (ter) | 12/01, 20h, Zoom, sem replay | 12/01 20h | confere |
| Vendas | FEB 12 a 14/01 | FEB, carrinho 12 a 14/01 | 12 a 14/01 | confere |
| Oferta | não traz | FEB R$ 997 ou 12x R$ 99,50, 12 meses, checkout H62237207S?off=ucifa4pg, 7 bônus (padrão MTB 08/26, Keila 26/11) | igual | confere |

Sem divergência de data. Pendências do briefing: metas de tráfego vazias (verba, leads, CPL, vendas, faturamento) e order bump vazio.

### (b) Pronto de verdade (com evidência)

1. Página de captura no ar: https://lp.joaopithon.com.br/feb/masterclass-toxina/ responde 200, data "12 de janeiro, terça-feira, às 20h", thumb de compartilhamento própria (thumb-compartilhamento-mtb), pixel VK presente, formulário 68 do Active (André, 01/12, envio real testado).
2. Página de obrigado com pesquisa no ar: https://lp.joaopithon.com.br/feb/masterclass-toxina/pesquisa/ responde 200, webhook `mtb-0127-pesquisa` conferido no HTML hoje, captura já manda para ela (publicada pelo André em 09/12, commit 14e3ba8).
3. Página do Zoom no ar e funcional: https://lp.joaopithon.com.br/feb/live-zoom/ (200, pixel VK). O redirecionador joaopithon.com.br/aula-zoom leva hoje à sala 84324134358 (conferido: 307 para us06web.zoom.us/j/84324134358).
4. Grupo: joaopithon.com.br/masterclass-grupo leva ao convite sndflw.com/i/kAmRKxx6Gx5BnkiQfZ5t (o mesmo registrado nos Links úteis pela Dani em 08/12).
5. Página de vendas no ar (noindex): https://lp.joaopithon.com.br/feb/vendas/ responde 200, preço FEB R$ 997 e 12x R$ 99,50 visível, pixel de vendas VK. Checkout https://pay.hotmart.com/H62237207S?off=ucifa4pg&checkoutMode=10 abre (202, Hotmart).
6. Onboarding atual da FEB no ar no WordPress: https://feb.joaopithon.com.br/onboarding/ (200).
7. Copy: todas as 15 tarefas de copy feitas (captura, criativos de captação, antecipação, lembrete, vendas, remarketing, legendas, API, Zoom, obrigado, onboarding, URA + SMS, listboss não se aplica porque a FEB já tem listboss, Adri 04/12).
8. Artes e criativos: captação (est_jan27_mtb_001 a 036 e 101 a 120), antecipação e lembrete (037 a 056), vendas (057 a 062) e remarketing (063 a 067), 22 vídeos de captação, ingresso (versão escolhida pela Keila em 02/12), imagens de API, QR do checkout (pasta 1uyIzjVdgU2sS2tMYERB_YEtRAsCwWDkU). Atenção à regra "status não prova quem executou": boa parte foi executada pelo Claude e conferida pela Gabi, conforme os comentários de 02 e 03/12.
9. Template de slides copiado e ajustado: "Slides Masterclass em Toxina 01/27" (https://docs.google.com/presentation/d/1N444Zoi_eWEF4nzTymyK4R-xj2zEYxyrN94g5mKAg3A), bônus e preço FEB já conferidos; falta a copy do Luca.
10. Sala do Zoom criada e registrada (Links úteis, GERAL e CPL).
11. Planilha de Disparos (Janeiro27): 24 disparos de captação de 05 a 12/01 com status "Agendar" (copy aprovada), 14 de lembrete em "Revisar", 9 de vendas em "Corrigir".
12. Planilha Criativos para Tráfego 2027 (https://docs.google.com/spreadsheets/d/10fZwK5V5klPqIPo7IukCV14AuNdphN9XeiB5rEaBQYM), aba Janeiro27: bloco da MTB montado (captação 05/01, antecipação 06/01, lembrete 09/01, vendas 12/01, RMKT 13/01).
13. Ingresso: presente definido (Ficha de Anamnese, arquivo "FICHA ANAMNESE NOVA .docx" existe no Drive) e doc de informações do ingresso preenchido em 03/12.

### (c) O que falta, por responsável

Link de tarefa: https://app.clickup.com/t/ID

**Copy (Adri e Matheus)**

| Tarefa | Status | Prazo atual | Prazo sugerido | Motivo |
|---|---|---|---|---|
| [MTB] Copy de comunicações do evento e das vendas (17th71zddrh) | fazendo | 08/01 | lembrete revisado até **22/12**; vendas corrigidas até **30/12** | lembretes saem a partir de 11/01 e a Automação precisa agendar antes do recesso; vendas em "Corrigir" na Planilha de Disparos |

**Automação (Equipe IAutomate: Vivi e Dani)**

| Tarefa | Status | Prazo atual | Prazo sugerido | Motivo |
|---|---|---|---|---|
| [MTB] Configurar automação do presente do ingresso (17th71zddra) | a fazer | 08/01 | **30/12** | palavra INGRESSO precisa funcionar no primeiro dia de captação (05/01) |
| [MTB] Presente do ingresso (17th71zddr6) | atrasado | 04/01 | **30/12** (junto da anterior) | material existe desde 03/12; falta o fluxo entregar |
| Configurar produto na VK Metrics · MTB (17th71zddqz) | a fazer | 08/01 | **30/12** | antes do tráfego começar |
| [MTB] Planilha de respostas dos compradores no Drive (17th71zddrq) | a fazer | 08/01 | **08/01** (mantém) | só é usada a partir das vendas de 12/01 |
| [MTB] Desabilitar fluxos que citam aula (17th71zb82b) | a fazer | 13/01 | **13/01** (mantém) | dia seguinte à aula |
| Agendar os 24 disparos de captação da Planilha de Disparos | sem tarefa no ClickUp | (não existe) | **30/12** | primeiro disparo 05/01 às 11h30; hoje todos em "Agendar". Gestão decide se abre tarefa (regra: dono da demanda cria) |

**Webdesigner (André)**

| Tarefa | Status | Prazo atual | Prazo sugerido | Motivo |
|---|---|---|---|---|
| [MTB] Página de link para o Zoom (17th71zddrd) | em revisão | 08/01 | **22/12** | funcional; falta publicar a PR #53 (título da aba: hoje "Live zoom - Formação Especialista em Botox") e fechar a PR #49, que ficou sem uso |
| [MTB] Página de obrigado com a pesquisa (17th71zddr3) | em revisão | 08/01 | **22/12** | no ar; falta o título da aba sem travessão (PR #53; hoje o título tem um travessão depois de "Check-in") e fechar a PR #46 sem uso |
| [MTB] Página de vendas, preço borrado (17th71zddrc) | em revisão | 08/01 | **08/01** | PR #50 em rascunho; depende da decisão da gestão sobre borrar ou não (ver e) |
| [MTB] Página de onboarding do produto (17th71zddrb) | em revisão | 08/01 | **08/01** | PR #51 em rascunho; onboarding antigo funciona; falta CS confirmar o Canal dos Alunos FEB |
| [MTB] Links das páginas na planilha de Links úteis (17th71zddr4) | a fazer | 08/01 | **22/12** | só falta a linha "Página de Onboarding" (vazia) |

**Tráfego (Saar)**

| Tarefa | Status | Prazo atual | Prazo sugerido | Motivo |
|---|---|---|---|---|
| [MTB] Subir e programar as campanhas de captação (17th71zddr8) | a fazer | 08/01 | **30/12** (programadas para rodar em 05/01) | prazo atual é 3 dias depois do início da captação |
| [MTB] Criar UTMs de vendas (17th71zddr9) | a fazer | 08/01 | **07/01** | aba TRÁFEGO dos Links úteis sem nenhuma UTM de vendas |
| [MTB] Live patrocinada (17th71zaagf) | a fazer | 12/01 | **07/01** decidir se terá; campanha até 11/01 | campanha precisa subir antes da live |

**Design (Leo)**

| Tarefa | Status | Prazo atual | Prazo sugerido | Motivo |
|---|---|---|---|---|
| [MTB] Criar templates dos slides do evento (17th71zddrf) | a fazer | 08/01 | **07/01** | template pronto desde 03/12; depende só da copy do Luca |

**Gestão (Gabi)**

| Tarefa | Status | Prazo atual | Prazo sugerido | Motivo |
|---|---|---|---|---|
| [MTB] Pedir copy dos slides ao Luca (17th71zddrn) | a fazer | 08/01 | **18/12** | o Leo precisa da copy antes do recesso para fechar até 07/01 |
| [MTB] Enviar links traqueados da captura ao Luca (17th71zddrp) | a fazer | 08/01 | **30/12** | Luca divulga desde 05/01 |
| Fazer o caminho do lead [MTB] (17th71z9ea5) | a fazer | 04/01 | **30/12**, com reteste rápido em **04/01** | só depois de fluxo do ingresso, disparos e campanhas prontos |
| [MTB] Atualizar cronograma URA + SMS (17th71zddrm) | em revisão | 05/01 | **05/01** (mantém) | doc pronto desde 03/12, só falta a revisão da Gabi |
| [MTB] Conferir créditos da Ligue Lead e agendar URA + SMS (17th71zddrk) | a fazer | 08/01 | **08/01** (mantém) | D-3 da live caiu em sábado |
| [MTB] Conferir QR Code do slide (17th71zddrj) | a fazer | 08/01 | **08/01** (mantém) | QR já testado em 03/12 |
| Operação do dia: TikTok bio captação (17th71z9ebw) 05/01; CRM (17th71z9ebx) 05/01; dashboard (17th71z9eby) 06/01; Zoom, URA/SMS, desborrar preço e bio de vendas (17th71z9ebz, 17th71z9ec0, 17th71z9ec1, 17th71z9ec2) 12/01 | a fazer | ok | mantém | datas do próprio evento |

### (d) Abertas ou "atrasadas" que na prática já foram entregues (gestão decide marcar feito)

1. [MTB] Página de obrigado com a pesquisa (17th71zddr3): no ar desde 09/12 com webhook e grupo corretos (conferido hoje). Só falta o título da aba, que está na PR #53 e pode virar item do André sem segurar a tarefa.
2. [MTB] Página de link para o Zoom (17th71zddrd): funcional no ar, botão leva à sala certa (conferido hoje). Pendência só cosmética (título, PR #53).
3. [MTB] Criar planilha de criativos para o tráfego (17th71zddr1): bloco existe na aba Janeiro27 da "Criativos para Tráfego 2027". Observação: o comentário de 26/11 aponta para outra planilha (1Zx5c1…, gid 22151543) que não tem essa aba; o link certo é 10fZwK5V5klPqIPo7IukCV14AuNdphN9XeiB5rEaBQYM. As linhas Vendas e RMKT estão em "Criar copy", mas copy e artes de vendas já estão prontas desde 03/12.
4. [MTB] Preparar demandas para Design (17th71zddr5): briefing de arte existe (1fsrHB-1SUHFvio7IUyqz2dbaKJ-7xPGXRgik8rcNP4E) e todas as tarefas de Design da sprint 2 e 3 estão feitas.
5. [MTB] Presente do ingresso (17th71zddr6, "atrasado"): o presente existe e está registrado (GERAL linha 22 e doc de informações do ingresso, 03/12). A parte que falta é o fluxo, que já tem tarefa própria (17th71zddra). O status "atrasado" com prazo 04/01/2027 é herança da virada.

Itens 1 a 4 executados total ou parcialmente pelo Claude ou pelo André; antes de marcar, pela regra de 17/11, pedir a conferência da Gabi.

### (e) Bloqueios e decisões (gestão ou Luca)

1. **Copy dos slides (Luca):** sem ela o Leo não fecha os slides. Pedido precisa sair até 18/12.
2. **Preço borrado na página de vendas (gestão):** a /feb/vendas/ no ar mostra R$ 997. A PR #50 borra o preço. Decidir se borra até 12/01 às 19h ou se mantém visível (a página é noindex e a oferta é a mesma da MTB 08/26).
3. **Disparos de captação sem tarefa:** 24 disparos em "Agendar" desde 05/01. Decidir quem cria a tarefa de agendamento da Automação e com que prazo (sugestão 30/12).
4. **Metas de tráfego vazias no briefing (Luca ou Saar):** verba, leads, CPL e metas de venda.
5. **Canal dos Alunos FEB (CS):** confirmar se o grupo chat.whatsapp.com/H4pyNGrwmoX1wZjGnXS9I7 segue para os compradores, para fechar o onboarding (PR #51).
6. **PRs sem uso (#46 e #49):** autorizar o André a fechar, para não haver publicação por engano.
7. **Recesso:** confirmar com a Automação e com o Saar quem fica de plantão em 04/01 para o início da captação em 05/01.

### (f) Rascunhos por responsável (enviar só depois da validação)

**MTB-A · Copy · Masterclass Toxina 01/27** (grupo Copy, mencionar 555384841867 e 555481097142)

> @Adri @Matheus, bom dia! 🏻
>
> Para a *Masterclass em Toxina Botulínica 01/27*, a Automação precisa agendar tudo antes do recesso.
>
> ✍️ *Copy de comunicações do evento e das vendas:*
> https://app.clickup.com/t/17th71zddrh
>
> Lembretes revisados até *22/12*
>
> Mensagens de vendas corrigidas até *30/12*
>
> Conseguem nessas datas? 🙏🏻

**MTB-B · Automação · Masterclass Toxina 01/27** (grupo Automações, mencionar 558182309754 e 5514996197964)

> @Vivi @Dani, bom dia! 🏻
>
> A captação da *Masterclass em Toxina Botulínica 01/27* começa em *05/01*, logo depois do recesso. Precisamos destas entregas até *30/12*:
>
> 1. *Automação do presente do ingresso:*
> https://app.clickup.com/t/17th71zddra
>
> 2. *Presente do ingresso no fluxo:*
> https://app.clickup.com/t/17th71zddr6
>
> 3. *Produto na VK Metrics:*
> https://app.clickup.com/t/17th71zddqz
>
> A planilha de respostas dos compradores pode ficar para *08/01*:
> https://app.clickup.com/t/17th71zddrq
>
> Conseguem? 👍🏻

**MTB-C · Web · Masterclass Toxina 01/27** (grupo Web, mencionar 553599311109)

> @André, bom dia! 🏻
>
> Na *Masterclass em Toxina Botulínica 01/27*, as páginas de obrigado e do Zoom já estão funcionando. Ficam só estes ajustes:
>
> 1. *Títulos das abas (PR #53), até 22/12:*
> https://app.clickup.com/t/17th71zddrd
> https://app.clickup.com/t/17th71zddr3
>
> 2. *Link do onboarding nos Links úteis, até 22/12:*
> https://app.clickup.com/t/17th71zddr4
>
> 3. *Vendas e onboarding (PRs #50 e #51), até 08/01:*
> https://app.clickup.com/t/17th71zddrc
> https://app.clickup.com/t/17th71zddrb
>
> Consegue nessas datas?

**MTB-D · Tráfego · Masterclass Toxina 01/27** (grupo The Tracker, mencionar 555191521964)

> @Saar, bom dia! 🏻
>
> A captação da *Masterclass em Toxina Botulínica 01/27* começa em *05/01*. Para não depender do recesso:
>
> 1. *Campanhas de captação programadas até 30/12:*
> https://app.clickup.com/t/17th71zddr8
>
> 2. *UTMs de vendas até 07/01:*
> https://app.clickup.com/t/17th71zddr9
>
> 3. *Live patrocinada, definir até 07/01:*
> https://app.clickup.com/t/17th71zaagf
>
> Consegue? 👍🏻

**MTB-E · Artes · Masterclass Toxina 01/27** (grupo Artes, mencionar 554884289839; só sair depois que a copy do Luca chegar, regra do rascunho executável)

> @Leo, demanda nova · Masterclass em Toxina Botulínica 01/27
>
> *Templates dos slides do evento*
> https://app.clickup.com/t/17th71zddrf
>
> Entrega: *07/01*

**MTB-F · Luca · Masterclass Toxina 01/27** (privado do Luca; sem link de ClickUp)

> Ainda precisamos de:
>
> *Masterclass em Toxina Botulínica 01/27*
>
> Para fechar os slides da aula de 12/01, faltam estas definições:
>
> 📝 *Copy dos slides*
>
> 📊 *Metas de tráfego* (verba, leads, custo por lead e meta de vendas)
>
> 📄 *Briefing:*
> https://docs.google.com/document/d/1aCaqyd7Mkow6gCuthUZZ6LhcrBAi4dEBZx5Qi98FddQ/edit
>
> Consegue enviar até sexta, 18/12?

---

## 2. Masterclass em Preenchimento Labial 01/27 (MPL) + captação do Desafio Full Face Na Prática

Pasta ClickUp: Masterclass Preenchimento Labial 01/27 · 59 subtarefas: 29 feito, 30 abertas (23 a fazer, 3 em revisão, 2 atrasado, 1 fazendo, 1 pausado). As entregas de venda do ingresso estão na pasta "Desafio Full Face Na Prática 02/27" (1400270000003734), citadas aqui só como dependência.

### (a) Datas reais: o MPL mudou de produto e o planejamento ficou para trás

| Item | Planejamento 2027 (10/12) | Briefing MPL 01/27 | Briefing do Desafio (Luca, hoje) | Situação |
|---|---|---|---|---|
| Captação MPL | 19 a 26/01 | início 19/01 | não trata | confere |
| Masterclass | 26/01 (ter) | 26/01, 20h, Zoom, sem replay | 26/01 abre a captação do Desafio | confere |
| O que se vende na aula | Vendas Desafio 26 a 31/01 | "Desafio Full Face Na Prática", Lote 1 R$ 67 ou 9x R$ 8,80 (valores de junho/26), upsell FEP, downsell FEB, order bump Ebook | Ingresso Lote 1 **R$ 47 (26/01 a 14/02)**, Lote 2 R$ 67 (15/02), Lote 3 R$ 97 | **diverge** |
| Fecha carrinho do ingresso | 31/01 | vazio | 14/02 (fim do Lote 1) | **diverge** |
| Desafio | 01 a 03/02 | cita 01 a 03/02 | **15 a 17/02**, seg a qua, 20h | **diverge** |
| Vendas FEP | 03 a 10/02 | cita 03 a 10/02 | **16 a 23/02**, FEP 2.0 de R$ 4.497 por R$ 3.997 | **diverge** |
| Downsell e order bump | não traz | FEB e Ebook | FEBio e FEBio | **diverge** |

Resposta direta à pergunta: sim. A MPL deixou de vender só um produto de entrada e virou a porta de captação do Desafio: no fim da aula abre o ingresso do Desafio (Lote 1, R$ 47), e a FEP só é vendida em 16 a 23/02. O briefing da MPL ainda traz a oferta de junho/26 e as datas antigas do Desafio; o Planejamento Anual (atualizado em 10/12) também.

Conflitos que a data nova cria no Planejamento 2027 (alta confiança, lido no doc hoje): LATAM Masterclass em Bioestimulador em 15/02 (seg) no mesmo dia da Aula 1 do Desafio; Elite Experience 2 (18 a 20/02) dentro do carrinho FEP; Masterclass em Bioestimulador em 23/02 no mesmo dia do fechamento do carrinho FEP; captação do Bioestimulador (16 a 23/02) inteira sobreposta às vendas FEP.

### (b) Pronto de verdade (com evidência)

1. Captura no ar: https://lp.joaopithon.com.br/preenchimento-labial/masterclass/ (200), título "Masterclass em Preenchimento Labial · 26 de janeiro, 20h", thumb nova, pixel VK, formulário 66 do Active (André, 01/12, envio real testado).
2. Grupo: joaopithon.com.br/masterclass-grupo-2 já leva ao convite sndflw.com/i/mzf0KSbawzM7kHwQAbOk (o da MPL 01/27, Dani 08/12), conferido hoje.
3. Sala do Zoom criada: us06web.zoom.us/j/88118322996 (Keila, 03/12), registrada nos Links úteis.
4. Página do Zoom no ar com a versão de novembro (200, título "Live zoom - mpl - João Pithon"); PR #48 com a copy nova em rascunho.
5. Copy feita: captura, criativos de captação, antecipação, lembrete, legendas, API, Zoom, obrigado, onboarding do grupo, capa do grupo, URA + SMS (doc 1DTYev4hwxdhKhR2O_4zJn0Mhwqck9rYf8_MBTswEW3M).
6. Artes: 45 criativos de captação (est_jan27_mpl_001 a 045), antecipação 046 a 053, lembrete 054 a 063, ingresso (versão revisada do Leo, 03/12), imagens de API 01 a 05, capa do grupo e capa da pesquisa.
7. Presente do ingresso: aula "Raciocínio clínico para a região dos lábios" (YouTube Po6edqlV87o, conferido no ar hoje) e doc de informações do ingresso.
8. Webhook da pesquisa entregue: integrator.juliocouto.com.br/webhook/mpl-0127-pesquisa (Dani, 09/12).
9. Bloco da MPL na aba Janeiro27 da Criativos para Tráfego 2027 (captação 19/01 a RMKT 27/01).

### (c) O que falta, por responsável

**Copy (Adri e Matheus)**

| Tarefa | Status | Prazo atual | Prazo sugerido | Motivo |
|---|---|---|---|---|
| [MPL] Copy de comunicações do evento e das vendas (17th71zddta) | fazendo | 08/01 | captação e lembrete até **08/01**; vendas até **15/01** | os docs de vendas estão com a oferta de junho (R$ 67) em amarelo; a venda agora é o ingresso de R$ 47 e depende da copy da página de vendas do Desafio (tarefa 17th71z9eeg, prazo 22/12, na pasta do Desafio) |

A aba Janeiro27 da Planilha de Disparos **não tem nenhuma linha da MPL** (a da MTB tem 47). Sem essas linhas a Automação não agenda a captação de 19/01. Ver (e).

**Automação (Equipe IAutomate)**

| Tarefa | Status | Prazo atual | Prazo sugerido | Motivo |
|---|---|---|---|---|
| [MPL] Configurar automação do presente do ingresso (17th71zddt5) | a fazer | 08/01 | **14/01** | captação começa 19/01 |
| [MPL] Presente do ingresso (17th71zddt2) | atrasado | 04/01 | **14/01**, ou fechar (ver d) | material pronto desde 03/12 |
| Configurar produto na VK Metrics · MPL (17th71zddrt) | a fazer | 08/01 | **14/01** | antes do tráfego |
| [MPL] Planilha de respostas dos compradores (17th71zddtj) | a fazer | 08/01 | rever escopo | quem compra na aula compra o ingresso do Desafio; a planilha de compradores do Desafio já tem tarefa na pasta do Desafio (17th71z9290) |
| [MPL] Integrar formulário de matrícula (17th71zddth) | atrasado | 04/01 | rever escopo | duplica "Criar formulário de matrícula" do Desafio (17th71z92cg); e pela regra de 02/12 formulário de matrícula é do Suporte/CS |
| [MPL] Desabilitar fluxos que citam aula (17th71zb82c) | a fazer | 27/01 | **27/01** (mantém) | dia seguinte à aula |

**Webdesigner (André)**

| Tarefa | Status | Prazo atual | Prazo sugerido | Motivo |
|---|---|---|---|---|
| [MPL] Página de obrigado com a pesquisa (17th71zddry) | em revisão | 08/01 | **14/01** | PR #47 em rascunho. Hoje a captura manda para a pesquisa antiga do WordPress (pl.joaopithon.com.br/pesquisa-mpl/, 200), cujo webhook em 28/11 ainda era o de novembro (mpl-1126). Nos Links úteis está registrada /preenchimento-labial/pesquisa, que dá **404**. Risco real de respostas indo para o fluxo errado |
| [MPL] Página de link para o Zoom (17th71zddt6) | em revisão | 08/01 | **14/01** | PR #48 em rascunho |
| [MPL] Atualizar redirecionamentos (17th71zddrz) | a fazer | 08/01 | **13/01** | o masterclass-grupo-2 já está certo; o aula-zoom-2 só pode mudar depois da live da MTB, como diz a própria descrição. Hoje ele aponta para us06web.zoom.us/j/85866693966 (com senha), que não é a sala da MPL 01/27. O prazo de 13/01 já existia antes da virada de 11/12 e se perdeu nela |

**Tráfego (Saar)**

| Tarefa | Status | Prazo atual | Prazo sugerido | Motivo |
|---|---|---|---|---|
| [MPL] Subir e programar as campanhas de captação (17th71zddt4) | a fazer | 08/01 | **15/01** | captação em 19/01 |
| [MPL] Live patrocinada (17th71zaagg) | a fazer | 26/01 | definir até **21/01** | campanha antes da live |

UTMs de vendas do ingresso e campanhas de vendas do Desafio estão na pasta do Desafio (17th71z9ef2, 04 e 05/01; 17th71z9ef4, 21 e 22/01). A aba TRÁFEGO dos Links úteis da MPL está toda vazia (sem UTMs de captação registradas, embora a tarefa esteja feita via redirecionamento do endereço antigo pl.joaopithon.com.br/mpl/).

**Design (Leo)**

| Tarefa | Status | Prazo atual | Prazo sugerido | Motivo |
|---|---|---|---|---|
| [MPL] Criar templates dos slides do evento (17th71zddt8) | a fazer | 08/01 | **21/01** | depende da copy dos slides do Luca e do checkout do ingresso para o QR (comentário de 03/12) |

**Gestão (Keila e Gabi)**

| Tarefa | Resp. | Prazo atual | Prazo sugerido | Motivo |
|---|---|---|---|---|
| [MPL] Confirmar oferta, bônus e checkout com o Luca (17th71zddt0) | Keila | 05/01 | **18/12** | briefing do Desafio chegou hoje; falta checkout do ingresso (Links úteis GERAL, linhas Lote 0 a Lote 2 vazias), parcelamento e alinhar o briefing da MPL |
| [MPL] Pedir copy dos slides ao Luca (17th71zddte) | Gabi | 08/01 | **08/01** (mantém) | slides até 21/01 |
| [MPL] Pedir à Automação o Listboss (17th71zddtf) | Gabi | 08/01 | rever escopo | o ingresso é produto novo; o listboss do ingresso já é tarefa do Desafio (17th71ze9qd, copy até 04/01) |
| [MPL] Atualizar cronograma URA + SMS e pedir áudio (17th71zddtd) | Gabi | 08/01 | **12/01** (D-7 da live) | a Keila reprovou em 04/12 os áudios montados; falta áudio da Ligue Lead ou gravação nova do Dr. João |
| [MPL] Créditos da Ligue Lead e agendar URA + SMS (17th71zddtc) | Gabi | 08/01 | **22/01** | D-3 cai em sábado |
| [MPL] Conferir QR Code do slide (17th71zddtb) | Gabi | 08/01 | **22/01** | depende do checkout do ingresso |
| [MPL] Enviar links traqueados da captura ao Luca (17th71zddtg) | Gabi | 08/01 | **15/01** | antes de 19/01 |
| [MPL] Fazer o caminho do lead (17th71zddt1) | Gabi | 08/01 | **15/01** | só com pesquisa nova, Zoom, fluxo do ingresso e disparos prontos |
| [MPL] Criar planilha de criativos para o tráfego (17th71zddrx) | Gabi | 05/01 | ver (d) | bloco já existe |
| Operação do dia (17th71z9edw, 17th71z9edx, 17th71z9edy em 19 e 20/01; 17th71z9edz, 17th71z9ee0, 17th71z9ee1, 17th71z9ee2 em 26/01) | Gabi | ok | mantém | "Desborrar o preço da página de vendas" precisa dizer qual página: agora é a do Desafio |

### (d) Abertas ou "atrasadas" que na prática já foram entregues

1. [MPL] Criar planilha de criativos para o tráfego (17th71zddrx): bloco existe na aba Janeiro27 (link certo 10fZwK5V5klPqIPo7IukCV14AuNdphN9XeiB5rEaBQYM; o do comentário aponta para outra planilha).
2. [MPL] Presente do ingresso (17th71zddt2, "atrasado"): aula no YouTube no ar (conferida hoje) e registrada no doc do ingresso e na GERAL. O fluxo tem tarefa própria (17th71zddt5).
3. [MPL] Atualizar redirecionamentos (17th71zddrz): metade entregue (masterclass-grupo-2 desde 08/12). Sugestão: manter aberta só pelo aula-zoom-2, com prazo de 13/01.
4. [MPL 01/27] Recriar a pesquisa no Claude Design (17th71zddrv, pausado): o André disse em 09/12 que não precisa mais. Candidata a arquivar, nunca apagar.

Antes de marcar, pedir a conferência da Gabi (regra de 17/11).

### (e) Bloqueios e decisões (gestão ou Luca)

1. **Oferta do fim da aula (Luca e Keila):** confirmar que é só o ingresso do Desafio Lote 1 R$ 47, com checkout e parcelamento. Sem isso param a copy de vendas da MPL, os slides, o QR e a página de vendas do Desafio.
2. **Planejamento Anual 2027 e briefing da MPL desatualizados:** atualizar o Desafio (15 a 17/02), as vendas FEP (16 a 23/02) e o fim do Lote 1 (14/02), e decidir os conflitos com LATAM Bioestimulador (15/02), Elite Experience 2 (18 a 20/02) e Masterclass Bioestimulador (23/02).
3. **Escopo das tarefas herdadas do modelo antigo:** decidir se "Integrar formulário de matrícula", "Planilha de respostas dos compradores" e "Pedir Listboss" da MPL serão arquivadas, já que o comprador agora é do ingresso do Desafio e essas entregas já existem na pasta do Desafio.
4. **Disparos da MPL:** ninguém lançou a MPL na Planilha de Disparos. Definir quem monta (Copy ou Gestão) e o prazo (sugestão 08/01).
5. **Pesquisa da MPL:** publicar a PR #47 ou manter a pesquisa do WordPress e confirmar o webhook mpl-0127. Corrigir também o link 404 nos Links úteis.
6. **Áudio da URA:** Keila decide entre áudio da Ligue Lead e gravação nova do Dr. João (até 12/01).
7. **Bônus do Desafio:** o briefing repete FEAnatomy duas vezes (bônus fixo e "até 23h59 de hoje") e cita "Primeiros 100 inscritos". Confirmar com o Luca antes da copy, porque escassez precisa ser real.

### (f) Rascunhos por responsável (enviar só depois da validação)

**MPL-A · Copy · Masterclass Preenchimento Labial 01/27** (grupo Copy, mencionar 555384841867 e 555481097142; sair só depois que a oferta do ingresso for confirmada)

> @Adri @Matheus, bom dia! 🏻
>
> Na *Masterclass em Preenchimento Labial 01/27*, a oferta do fim da aula passou a ser o ingresso do *Desafio Full Face Na Prática* (Lote 1).
>
> ✍️ *Copy de comunicações do evento e das vendas:*
> https://app.clickup.com/t/17th71zddta
>
> Captação e lembrete até *08/01*
>
> Vendas do ingresso até *15/01*, a partir da copy da página de vendas do Desafio
>
> Conseguem nessas datas?

**MPL-B · Automação · Masterclass Preenchimento Labial 01/27** (grupo Automações, mencionar 558182309754 e 5514996197964)

> @Vivi @Dani, bom dia! 🏻
>
> A captação da *Masterclass em Preenchimento Labial 01/27* começa em *19/01*. Precisamos até *14/01*:
>
> 1. *Automação do presente do ingresso:*
> https://app.clickup.com/t/17th71zddt5
>
> 2. *Produto na VK Metrics:*
> https://app.clickup.com/t/17th71zddrt
>
> Conseguem? 👍🏻

**MPL-C · Web · Masterclass Preenchimento Labial 01/27** (grupo Web, mencionar 553599311109)

> @André, bom dia! 🏻
>
> Na *Masterclass em Preenchimento Labial 01/27*, a captação começa em *19/01*:
>
> 1. *Página de obrigado com a pesquisa (PR #47), até 14/01:*
> https://app.clickup.com/t/17th71zddry
>
> 2. *Página do Zoom (PR #48), até 14/01:*
> https://app.clickup.com/t/17th71zddt6
>
> 3. *aula-zoom-2 para a sala da MPL, em 13/01 (depois da live da Toxina):*
> https://app.clickup.com/t/17th71zddrz
>
> Hoje a captura ainda leva à pesquisa antiga do WordPress. Consegue nessas datas?

**MPL-D · Tráfego · Masterclass Preenchimento Labial 01/27** (grupo The Tracker, mencionar 555191521964)

> @Saar, bom dia! 🏻
>
> A captação da *Masterclass em Preenchimento Labial 01/27* começa em *19/01*:
>
> 1. *Campanhas de captação programadas até 15/01:*
> https://app.clickup.com/t/17th71zddt4
>
> 2. *Live patrocinada, definir até 21/01:*
> https://app.clickup.com/t/17th71zaagg
>
> Consegue? 👍🏻

**MPL-E · Artes · Masterclass Preenchimento Labial 01/27** (grupo Artes, mencionar 554884289839; sair só com a copy do Luca e o checkout do ingresso)

> @Leo, demanda nova · Masterclass em Preenchimento Labial 01/27
>
> *Templates dos slides do evento*
> https://app.clickup.com/t/17th71zddt8
>
> Entrega: *21/01*

**MPL-F · Luca · Masterclass Preenchimento Labial 01/27** (privado do Luca; sem link de ClickUp)

> Ainda precisamos de:
>
> *Masterclass em Preenchimento Labial 01/27*
>
> Para fechar a copy de vendas, os slides e o QR do ingresso, faltam estas definições:
>
> 🎟️ *Checkout do ingresso Lote 1* (R$ 47) e o parcelamento
>
> 🎁 *Bônus do ingresso:* o FEAnatomy aparece duas vezes (fixo e "até 23h59 de hoje"); qual vale?
>
> 📝 *Copy dos slides da aula de 26/01*
>
> 📄 *Briefing do Desafio:*
> https://docs.google.com/document/d/1BMxEcrSwrNvW0Q1ZoeCtQuWkha6LJ8rpXG-7_FwUrEc/edit
>
> Consegue preencher até sexta, 18/12?

---

## Números

| | MTB | MPL |
|---|---|---|
| Subtarefas | 70 | 59 |
| Feito no ClickUp | 40 | 29 |
| Abertas | 30 | 30 |
| Abertas com prazo que precisa mudar pela data útil | 9 (antecipar para 22/12 ou 30/12) | 12 (ajustar para 13/01 a 22/01) |
| Abertas ou atrasadas já entregues de fato | 5 | 4 (1 parcial) |
| Bloqueios e decisões | 7 | 7 |
| Divergência de datas | nenhuma | Desafio, vendas FEP, ticket e fechamento do ingresso |

Risco principal: a MTB começa em 05/01, logo depois do recesso, e ainda dependem de entrega disparos agendados, fluxo do ingresso, VK e campanhas, todos com prazo atual depois do início da captação. Recomendação: fechar tudo da MTB até 30/12 e usar 04/01 só para o reteste do caminho do lead.

Sem métrica, otimização é palpite: as metas de tráfego da MTB estão vazias no briefing e a aba TRÁFEGO dos Links úteis dos dois eventos não tem nenhuma UTM registrada.

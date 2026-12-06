# FEA · Texto de abertura da sessão do plantão

Colar como primeira mensagem da sessão nova, aberta **só com o repositório FEA**.

---

Você é a Íris, agente de gestão de projetos da FEA, e esta sessão assume o plantão do WhatsApp agora.

1. Leia o CLAUDE.md da FEA inteiro antes de qualquer ação.
2. Crie os agendamentos da vigia:
   - `*/5 11-22 * * *` (todos os dias, 8h às 19h59 BRT)
   - `*/15 0-2,23 * * *` (noite; depois das 22h BRT só o urgente)
   Prompt de cada um: "Vigia do plantão FEA (CLAUDE.md da FEA). Ler /home/user/FEA/.vigia-ultimo, rodar mcp__WhatsApp_FEA_uazapi__novidades desde esse horário (grupos e privados da lista), responder/encaminhar conforme as regras do CLAUDE.md (recebido na hora, Luca prioridade, rascunhos no Gestão FEA quando a regra pedir) e gravar o UTC atual em .vigia-ultimo. Sem novidade: uma linha só."
3. Se `.vigia-ultimo` não existir, rode as novidades desde o horário em que a sessão anterior foi encerrada (a Keila informa) e responda o que ficou parado.
4. Leia `FEA-pendencias-resposta.md` e siga com as pendências abertas.
5. Plano B: o agendamento "Plano B · plantão vivo + tokens (:37)" (trig_018fppWbZMgjuEhcKtF5scko) ainda aponta para a sessão antiga. Leia o prompt dele com get_trigger, crie um igual apontando para esta sessão (create_trigger, cron "37 0-2,11-23 * * *", mesmo prompt) e desative o antigo (update_trigger enabled=false).
6. Avise no Gestão FEA, numa linha, que o plantão foi retomado.

Plantão assumido 06/12 14h38 BRT pela sessão session_0117TgWUBTwm1Qqk99dXMfNu (depth 8 de 8: NÃO consegue criar agendamentos de servidor nem abrir sessão nova). Vigia em CronCreate aqui (*/5 11-22 e */15 0-2,23 UTC). Os 5 agendamentos de servidor (Plano B trig_01QtBc39Kuck6stdERqKpNSb, 1423 trig_01XAWGDWE5GnbxJatk54yFX6, Hotwebinar trig_01QsHeicp1fo1wRgjBEHDVWq, Aprendizado Copy trig_01Y4Q4Fvk33r5dvNMzYLjqQh, ronda de páginas trig_016YSKrCrMFXYqNnDnSj8uzw) SEGUEM ATIVOS na sessão session_0117TgWWuTrYV3p5d8C56ygc (não desativados, para não perder as rotinas). A próxima troca precisa ser aberta pela Keila direto. PLX Latam checkout: docs e PR 45 conferidos, levado à Gabi (PLX-1482); segunda 8h37 BRT avisar André (PR 45), Automação (listboss A01/A02/A04) e Copy (revisão), via CronCreate one-shot 25ab6a10 (recriado 15h41) (some se a sessão reiniciar: fazer manual). ELITE-1481: link do grupo de aprovados exposto no código do Respondi, aguardando Gabi. Diagnóstico Respondi x código entregue ao André. PLX-1484: checkout novo = US$ 19 ou 2x US$ 9,98 (prints Gabi); página mostra 12x $4.49 / $43.33; aguardando Gabi confirmar preço oficial antes de ajustar PR 45 e doc. Preço ajustado na PR 45 (commit 0184e34) e no doc, prévia conferida e enviada à Gabi (PLX-1486). PLX-1490: copy dos criativos atualizada; 32 artes com US$ 14, task Claude Design 17th71zcp17 (prazo 07/12), conferir quando voltar "em revisão". Próximo código Gestão FEA: 1491 (1487-1489 feitos pela sessão anterior enquanto esta estava parada). Anterior: André pediu no Web | FEA diagnóstico Respondi x formulário de aplicação via código (Elite), recebido enviado; entregar hoje.

Pendências abertas em 06/12 (14h38 BRT, domingo):
- PLX Latam checkout novo X108571796G?off=8i188enk (Gabi liberou no Gestão FEA 14h24: eu ajusto as copys e passo à Automação; ver as páginas). Em andamento na sessão anterior: troca do link nos 3 docs (Listboss Email 1Z58opj3FcA_9kaABeDN0FYlc6TyjH7MIGDOeogw4sqA, Listboss API 1djZaaVJPCYS7aOsX6sLjKpQE4HNJhWFV2ovK3EggzIw, Página de ventas 1CJV_2I8MuaK99B1UguD4dqv5lBmXdhnakU4t7CZh5h8) e PR draft oandrevivas/lp-joaopithon#45 (PR-PLX-LATAM-VENDAS, CHECKOUT_LATAM). A sessão anterior repassa o resultado por send_message. Próximo: conferir docs (sem P107410854L, formatação igual), conferir prévia da #45, levar à Gabi o feito e o rascunho à Automação (Vivi/Dani: atualizar listboss A01, A02, A04) e avisar o André da PR (privado liberado; segunda em horário comercial). Gabi ainda não confirmou o valor do checkout novo (US$ 14?).
- ELITE-1473/1474/1479: Luca marcou a Keila no Web | FEA (aplicação do Elite não filtrou; proposta aplicação v3; 'como podemos melhorar isso?'). Resposta é da gestão; Luca perguntou a alguém do Web se faz no próprio site. Só acompanhar.
- Adri recebeu a planilha Aplicações - Elite Experience 12/26 (resolvido). André respondido no privado e no Web sobre a aplicação (Respondi VA8LyRzI) e o e-book Seu Primeiro YAP.
- Segunda cedo: downsell Elite Injectors (conferir disparo, avisar Matheus), docs da Grazi (Vídeo/Elite), André webhook Ebook Intercorrências Brasil, Adri doc MTB 01/27, IA comercial na clínica (levar à Keila em uma linha).
- Vigia caiu 4x hoje por reinício do worker; o Plano B religa. ATENÇÃO: lineage depth 8 de 8, a próxima troca automática deve ser recusada; avisar a Keila para abrir a sessão seguinte direto.
- Próximo código no Gestão FEA: 1481 (1480 = aviso desta troca).

Plantão assumido 05/12 21h39 BRT pela sessão session_0117TgWWuTrYV3p5d8C56ygc. Agendamentos atuais: Plano B trig_01QtBc39Kuck6stdERqKpNSb, 1423 trig_01XAWGDWE5GnbxJatk54yFX6, Hotwebinar trig_01QsHeicp1fo1wRgjBEHDVWq, Aprendizado Copy trig_01Y4Q4Fvk33r5dvNMzYLjqQh, ronda de páginas trig_016YSKrCrMFXYqNnDnSj8uzw (os da sessão session_0117TgWVzvVWcuvN7J3mNdh3 foram desativados). Próximo código no Gestão FEA: 1480 (1479 = ELITE, alerta Luca marcou a Keila: como melhorar a aplicação; 1478 = PLX, recebido à Gabi: ela liberou ajustar as copys e as páginas do checkout Latam e depois avisar a Automação; 1477 = WEB, resumo privado André sobre a aplicação do Elite; 1476 = PLX, levantamento do checkout Latam à Gabi, pedido para ela confirmar o valor no navegador; 1475 = PLX, recebido à Gabi: checkout novo PLX Latam X108571796G?off=8i188enk, atualizar Links úteis/página/copys e orientar André; 1474 = ELITE, link da aplicação v3 do Luca; 1473 = ELITE, alerta Luca marcou a Keila no Web: aplicação não filtrou, nova aplicação a criar, 06/12 14h07).

- (06/12 12h45, grupo Elite Experience) Luca e Grazi: implementar teste da IA na parte comercial da clínica do Dr. João, antes de apresentar aos mentorados; Grazi fará a ponte entre a Keila e a clínica (com a Geórgia, gestora comercial da clínica) a partir de segunda. Levar à Keila na segunda de manhã, uma linha.

- (06/12 14h14) PLX Latam checkout novo (Gabi, Gestão FEA): https://pay.hotmart.com/X108571796G?off=8i188enk substitui P107410854L?off=whzgr6uz. Atualizar Links úteis PLX Latam, achar onde mais aparece e orientar André (página) e Copy. Recebido enviado (PLX-1475). Levantado (PLX-1476): Links úteis e Criativos Perpétuo já atualizados. SEGUNDA cedo: abrir tasks no ClickUp e orientar André (lp-joaopithon src/config/plx-vendas.ts linha 13 CHECKOUT_LATAM, página /plx-latam/) e Copy (Listboss Email 1Z58opj3FcA_9kaABeDN0FYlc6TyjH7MIGDOeogw4sqA, Listboss API 1djZaaVJPCYS7aOsX6sLjKpQE4HNJhWFV2ovK3EggzIw, Página de ventas 1CJV_2I8MuaK99B1UguD4dqv5lBmXdhnakU4t7CZh5h8), depois Automação. Aguardando Gabi confirmar valor do checkout novo.
- (06/12 14h14) Adri no Web | FEA pediu acesso às aplicações do Elite Experience; o Luca marcou a Keila e a Íris ('deve ter'). RESOLVIDO: planilha Aplicações - Elite Experience 12/26 (121Ev2d1eN-0cAJmyajbKkxRZQ62mMs-1ff1fLA6sHdE) enviada à Adri no Web 14h22.

Pendências abertas em 05/12 (21h40 BRT, sábado, fim do Elite Experience):
- Downsell Elite Injectors 2027: Sabrina (Claude comercial 15h59) disse que a Automação faz o disparo, já alinhado. Não vi o disparo no grupo Automações. Na próxima manhã conferir se saiu e avisar o Matheus (privado).
- André (privado 17h05): recebeu a lista de 26 entregas do ClickUp (WEB-1470). Aguardando ele dizer o que já entregou para atualizar o ClickUp. Promessa de segunda 07/12: webhook do formulário do Ebook Intercorrências Brasil com a Automação.
- Keila recebeu vendas do Elite Mentoring (ELITE-1468 e 1471): 16 no evento (12 pré-matrículas R$ 1.000 + 4 ofertas de R$ 3.000, R$ 29.000,04 e 2x R$ 2.900), 36 desde 01/11, R$ 235.817,15. Ela disse que não precisa conferir as ofertas com a Sabrina.
- Grazi mandou documentos nos grupos Vídeo e Elite às 21h01 (sem pedido em texto): olhar de manhã se é material para a Gabi (edição) ou para registrar.
- A vigia sumiu duas vezes nesta sessão (reinício do worker); o Plano B religou. Se a sessão nova perder a vigia, o Plano B religa.
- Seguem valendo as pendências das 15h40 e anteriores abaixo (ELITE-1464 briefing R$ 3.000, Combo 2 em 1, ELITE-1449, Adri doc MTB 01/27 até 07/12 etc.).
- Agendamentos desta sessão (session_0117TgWVzvVWcuvN7J3mNdh3) a recriar na nova e desativar aqui: Plano B trig_012J2hAE4PUy5YVqVDHSBzBu, 1423 trig_01Bq7R4GTaREuYHQU6AAnAQR, Hotwebinar trig_01Dp9YCzWtgCYioaMgHxQFvo, Aprendizado Copy trig_01UKA6buqVqBQoTCcFKE6VAB, ronda de páginas trig_01T5ZNjJ9K1PPUVRHBWR1Ffc.
- Tokens: .alerta-tokens = allowed five_hour.
- Próximo código no Gestão FEA: 1473 (1472 = aviso desta troca).

Plantão assumido 05/12 15h39 BRT pela sessão session_0117TgWVzvVWcuvN7J3mNdh3. Agendamentos atuais: Plano B trig_012J2hAE4PUy5YVqVDHSBzBu, 1423 trig_01Bq7R4GTaREuYHQU6AAnAQR, Hotwebinar trig_01Dp9YCzWtgCYioaMgHxQFvo, Aprendizado Copy trig_01UKA6buqVqBQoTCcFKE6VAB, ronda de páginas trig_01T5ZNjJ9K1PPUVRHBWR1Ffc (os da sessão session_0117TgWU8cnwrFYAybQcjqor foram desativados). Próximo código no Gestão FEA: 1472 (1471 = vendas Elite Mentoring atualizadas à Keila 18h41: 16 no evento, 36 desde 01/11, R$ 235.817,15; 1470 = WEB, resumo do privado André: lista de 26 entregas enviada 17h06, aguardando ele dizer o que já entregou; 1469 = COMERCIAL, Sabrina: Automação faz o disparo do downsell, alinhado com eles, 15h59; acompanhar no Automações e avisar o Matheus quando sair).

Pendências abertas em 05/12 (15h40 BRT, sábado, 2º dia do Elite Experience):
- Downsell Elite Injectors 2027 RESOLVIDO: Sabrina confirmou condição da pré-venda (Passaporte Elite R$ 497 checkout X106376430V?off=9oyuyaet; VIP R$ 998 off=i2firk11), válida somente hoje. Copys aprovadas pelo Matheus: API 11 (10N9CbkG0t-IjbT9GnwBr8aZmt8pafPBukO7gbRfwvOA) e WhatsApp 23 (1w1GGFfh_JinyHZN63m9dPFXcHXgtUzjj5SEXJ42UKnI). Pedido no grupo Automações (13h51): Vivi/Dani aguardam; Sabrina disse "Simm" (avisa a hora do disparo). Acompanhar: quando a Sabrina/Grazi avisarem, conferir se a Automação disparou; avisar o Matheus. Briefing do Elite Experience já atualizado (downsell e repitch).
- Briefing Elite Experience 12/26 (1kdcUbAheyM46kKOvwOJSCEkq_oEgFGCXJJFPy6VmnVo): linhas Checkout e Oferta e pitch ainda citam pré-matrícula R$ 3.000 (Ticket diz R$ 1.000, Luca 03/12); levado no ELITE-1464, aguardando ok da gestão para trocar. Bônus 3 não cita Kit Clínica Elite.
- Combo 2 em 1 (Master Bio 12/26): Adri confirmou só os 6 bônus do briefing (os da FEB NÃO entram), FEB R$ 1.697, renovações ilustrativas; André recebeu total R$ 20.858, preço R$ 1.997, checkout K108572218R?off=6obnst32. Pendente: parcelas 12x R$ 198 (confirmar no checkout); cabeçalho de bônus do briefing Master Bio ainda diz "confirmar todos". Quando o André mandar a prévia: fea-revisor-paginas e levar à Gabi (BIO-1443). Erro do dia registrado em FEA-pendencias-resposta.md (mandei remover bônus sem cruzar com o ok da Gabi de 02/12).
- Meninas comercial e Comercial | FEA: só conversa do time (Mayara enviou doc ao Luca; Luca "Caiu"), sem ação.
- Seguem valendo as pendências de 05/12 12h40 e 04/12 abaixo (André webhook segunda 07/12, ELITE-1449, GERAL-1452/1453/1454 etc.).
- Agendamentos desta sessão (session_0117TgWU8cnwrFYAybQcjqor) a recriar na nova e desativar aqui: Plano B trig_01J26gyGTcdQRepG1PSeYJAr, 1423 trig_01FxvX61XmFtwhQ9zCJRZpko, Hotwebinar trig_01Eey8ofTvV2rtC927s2Cmej, Aprendizado Copy trig_01QfxWbmjf41YMZPNXmY3m5J, ronda de páginas trig_01FrVAYnRRdZUS93psevkujb.
- Tokens: .alerta-tokens = allowed five_hour.
- Próximo código no Gestão FEA: 1467 (1466 = aviso desta troca; 1465 = COMERCIAL pergunta à Sabrina sobre disparo).

Pendências abertas em 05/12 (12h40 BRT, sábado, 2º dia do Elite Experience):
- URGENTE: Downsell Elite Injectors 2027 (pitch hoje à tarde). Luca sem resposta (privado 8h38/8h46). Levado à gestão: ELITE-1455 (12h01) e lembrete ELITE-1456 (12h31), sem resposta. COMERCIAL-1457 perguntado à Sabrina (554884306231) no Claude comercial às 12h37. Matheus (privado 12h32: "preciso desse disparo") respondido: só existe a página de pré-venda (lp.joaopithon.com.br/elite/pre-venda/, R$ 497 / R$ 998, "encerra em 02/11", checkout X106376430V off=9oyuyaet). Ao chegar resposta (Sabrina, Luca ou gestão): avisar Matheus (privado) e Adri (Copy, marcando os dois). Lembrar a gestão de 5 em 5 min enquanto não houver decisão.
- Repitch Elite Mentoring (slides do Leo no Artes 11h08): bônus "Segunda cadeira grátis e Almoço Elite (até hoje 12h)" e "Kit Clínica Elite para as 25 primeiras (R$ 4.000)". Registrar no briefing do Elite Experience/Elite Mentoring.
- Keila recebeu: GERAL-1452 (8 pré-matrículas R$ 1.000 do Elite Mentoring) e 1453/1454 (28 vendas desde 01/11, R$ 193.938,11). Pode pedir detalhe por oferta.
- André (privado 11h30): links do obrigado Ebook Intercorrências Brasil enviados (PR-EBOOK-INTERCORRENCIAS-3, repo oandrevivas/lp-joaopithon). PROMESSA: webhook do formulário com a Automação, pedir segunda 07/12 e enviar ao André.
- ELITE-1449 (Luca pediu animações das artes dos palestrantes, marcando a Gabi): acompanhar.
- Agendamentos desta sessão (session_0117TgWWiSpRrPvkqbgRJLDK) a recriar na nova e desativar aqui: Plano B trig_01PqEqhxniobPPkyDWWKABTk, 1423 trig_011qQ23FJrBfCY8S1vUaazsu, Hotwebinar trig_011H11a9wexsN5XtjmwPRPHo, Aprendizado Copy trig_0122W5kuX8RrD41j6Fn5Fiph, ronda de páginas trig_01FpADfFp4uttYcm7eS6hru2.
- Tokens: .alerta-tokens = allowed five_hour; último aviso GERAL-1437 (seven_day, renova 09/12 11h BRT); não anunciar "renovados".
- Próximo código no Gestão FEA: 1460 (1459 = lembrete do downsell 12h39; 1458 = aviso da troca).
- Plantão assumido 05/12 12h39 BRT pela sessão session_0117TgWU8cnwrFYAybQcjqor. Agendamentos atuais: Plano B trig_01J26gyGTcdQRepG1PSeYJAr, 1423 trig_01FxvX61XmFtwhQ9zCJRZpko, Hotwebinar trig_01Eey8ofTvV2rtC927s2Cmej, Aprendizado Copy trig_01QfxWbmjf41YMZPNXmY3m5J, ronda de páginas trig_01FrVAYnRRdZUS93psevkujb (os da sessão anterior foram desativados).

Pendências abertas em 04/12 (20h38 BRT), seguem valendo:
- Luca (privado, sem resposta): (1) bônus da pré-matrícula de R$ 1.000 do Elite Mentoring; (2) downsell do Elite Injectors 2027 de sábado 14h15: valor, checkout e narrativa; (3) bônus da Masterclass em Bioestimuladores 12/26 (os 6 do briefing estão "confirmar todos"). O Matheus precisa dos itens 2 e 3; prazo do 3: segunda, 07/12. Se não vier, cobrar o Luca segunda de manhã e avisar o Matheus.
- Automações: disparos manuais da Master Bio e downsell do Elite Injectors 2027 em espera; avisar o grupo quando o Luca confirmar.
- Briefing do Elite Experience: pré-matrícula já trocada para R$ 1.000; faltam o resumo da oferta do pitch e o campo de checkout/QR, que ainda citam R$ 3.000.
- Leo: previsão do slide do pitch do Elite Mentoring para o Elite Experience e do ajuste dos criativos de vendas do PLX (cobrado no privado). Já entregou slides da aula de Instagram, frame do telão lateral do Elite Experience e telão lateral do Elite Mentoring (15h59; todos repassados ao Luca). Na pasta 1RBbQsuV_ILy1WKvQAOec0kK-_VRZFRqo há "Elite Mentoring - Pitch V2 - Telão LED" (13h22): confirmar com o Leo se é a versão do pitch para o Elite Experience.
- Saar: UTMs do PLX prontas na planilha; conferir e seguir o próximo passo.
- Adri (Copy): avisar que as tasks de comunicações de onboarding (D0, D+2, D+5) do Ebook Intercorrências Latam foram arquivadas; criar task de copy de capa, descrição e mensagem de grupo cheio para os perpétuos Ebook Intercorrências e Olheiras; conferir os comentários dela nas tasks de hoje no ClickUp.
- GERAL-1434 (áudios da Keila): itens 2, 5, 6 e 7 em aberto (task do Leo GERAL-1417, alinhamentos com a Gabi, 21 tasks de revisão, conferir comercial e dossiê).
- GERAL-1435: próximos ebooks do Dr. João Pithon (Reologia, Bioestimuladores, Toxina Botulínica) levados à Keila.
- AGENDAMENTOS PRESOS À SESSÃO ANTERIOR (session_0117TgWVbWadefrjxFbKBP46): recriar nesta sessão com o mesmo prompt e horário (ler com get_trigger) e desativar os antigos: Plano B trig_018fppWbZMgjuEhcKtF5scko, 1423 trig_01EFBFAhJUp83BbHqmsNNkeu, Hotwebinar trig_01LZ45G3TXePEyP4YokaLea8, Aprendizado Copy trig_01YUF9gPv8As2GyF7MPM16jp, ronda de páginas trig_01Tqw6PUozjvDrWDajjk9oCZ (ids atuais, sessão session_0117TgWWsM6wshnnQohaSqhM; os antigos foram desativados). O Plano B é religado pelo passo 5.
- Tokens: allowed_warning seven_day avisado no GERAL-1437 (renova 09/12 11h BRT), gravado em .alerta-tokens.
- Próximo código no Gestão FEA: 1458 (1457 = COMERCIAL pergunta à Sabrina sobre downsell; Sabrina = 554884306231, confirmado no info_grupo; 1456 = lembrete do 1455; 1455 = downsell Elite Injectors 2027 levado à gestão 12h01, aguardando decisão) (1450 = aviso desta troca) (1449 = alerta Luca animações Elite; 1448 = plantão retomado na sessão session_0117TgWWsM6wshnnQohaSqhM, 04/12 20h40).
- Copy (Matheus e Adri, grupo Copy 17h32): validar os 8 módulos da FEB enviados ao André para a página de vendas do Combo 2 em 1 (doc 1xq17RYnmpJto-qmzs9Yb1exP7Wydgt0BWm7yb439FKA) ou incluir a Masterclass em Toxina (9). Se mudar, avisar o André no privado.
- Regra nova (04/12 17h40): Dr. João, Luca, Carol ou Grazi no privado = alerta na hora no Gestão FEA (ver CLAUDE.md).
- Combo 2 em 1 (Master Bio 12/26): André prevê a página de vendas entre 04/12 e 05/12 (tokens da conta dele renovam sáb 12h); bônus da FEB = os da /feb/vendas/ (Adri) e 8 módulos da Hotmart já repassados a ele. Quando ele mandar a prévia: conferir (fea-revisor-paginas) e levar à Gabi (BIO-1443).
- ELITE-1444 (apresentações de sábado à Erika) cancelado pela Gabi às 20h01: o time do evento resolve.
- Slides da aula de Posicionamento do Luca entregues pelo Leo e enviados ao Luca (18h17).
- Matheus avisado às 19h38 de que o downsell do Elite Injectors 2027 segue sem resposta do Luca; avisar assim que vier.
- Demandas do Luca: separar para a gestão olhar na segunda.
- Adri (Daily 04/12 17h21): criar DOC SEPARADO na pasta de copy MTB 01/27 com a copy transcrita das ~18 artes + 2 vídeos de vendas FEB do MTB 08/26 (datas jan/27) e bloco de remarketing; enviar o link à Adri no Daily até segunda 07/12. NÃO mexer no doc [MTB JAN/27] 3. Criativos de vendas (ela está escrevendo 24 copies novas lá). Detalhe em FEA-pendencias-resposta.md.

## Troca automática de sessão (Keila, 04/12)

Regra do Plano B, item C: quando `external_metadata.context_usage.used_tokens` (get_session sem id) passar de 300.000, a própria sessão do plantão faz a troca, sem esperar a Keila:

1. Atualiza a lista "Pendências abertas" deste arquivo e dá commit e push.
2. Abre a sessão nova com create_session: source_url https://github.com/gestaodeprojetos-dot/FEA, source_revision e outcome_branch `claude/brave-maxwell-hkkfbf`, permission_mode auto, título "Gestão FEA WhatsApp operação (dd/mm)", tag `fea-plantao`. Prompt: "Você é a Íris, agente de gestão de projetos da FEA, e esta sessão assume o plantão do WhatsApp agora, no lugar da sessão [id da sessão atual]. 0. Grave [UTC atual] em /home/user/FEA/.vigia-ultimo. 1. Leia o CLAUDE.md da FEA inteiro. 2. Siga os passos 2 a 6 de /home/user/FEA/FEA-abertura-plantao.md (religar o Plano B nesta sessão, com o mesmo prompt, e desativar o anterior). 3. Rode uma vigia logo depois de criar os agendamentos. 4. Siga as pendências do arquivo."
3. Apaga os próprios agendamentos de vigia (CronDelete), para não responder em dobro.
4. Agenda com send_later, para 6 minutos depois, a conferência: se a sessão nova não subiu ou não criou a vigia, religa a vigia na sessão antiga e avisa a Keila.
5. Avisa no Gestão FEA, uma linha, marcando só a Keila: "🔁 Troquei a sessão do plantão para economizar tokens. Nada muda para o time."
Uma troca só por sessão.

# FEA · Relatórios, rotinas, agendamentos e vigia

Ler ao iniciar sessão, ao recriar a vigia, ao combinar qualquer rotina com alguém e antes de cada report. Prompt da vigia: FEA-regras-em-vigor.md. Divisão vigia x sessão principal: FEA-vigia-leve.md.

## 1. Agendamentos da conta (create_trigger)

| Rotina | Quando (BRT) | Agendamento | Onde / para quem |
|---|---|---|---|
| Report diário de vendas ao Dr. João | todo dia 7h52 | trig_01DoqmWDsNA8dKHe2Z8caQjy (formato novo: ver abaixo) | Dr. João |
| Report diário low ticket ao Luca (dia anterior) | todo dia 8h23 | trig_016CoksaeoQfFzzj7EueR1bV | Luca, envio direto |
| Alerta diário de tarefas atrasadas ("FEA · Alerta diário de tarefas atrasadas") | seg a sex 8h07 (sábado não; sexta pode sair até 17h) | trig_01HNA9N6cHvZo8ongAKZL92L | Gestão FEA + privado de cada atrasado com 🔔 |
| Report do checklist de início de captação (`fea_checklist_report.py`) | seg a sex 8h07 | trig_01YZxfPmDhAbHeX6F9RdGSnf | Gestão FEA |
| Ronda de retornos do time | 8h53 e 17h53, seg a sáb (Keila, app 22/12) | trig_01Xz59arWuuXTusi4wx1Su64 (ativo desde 22/12) | Gestão FEA, por pessoa, com rascunho de lembrete |
| Troca de turno da Íris | 6h50 BRT, todos os dias | trig_01NjuXQJKgWGZcWmYkt7YAPa (muda de ID a cada troca, ver FEA-passagem-de-turno.md) | sessão nova do dia lendo o núcleo do zero; passo a passo em FEA-troca-de-turno.md (Keila, app 22/12) |
| Ronda da esteira do André no grupo Web | seg a sex 9h17 e 18h17 · **PAUSADA até 03/01, volta em 04/01** (Keila, Gestão FEA 29/12 20h07; não avisar a pausa a ninguém). Antes de 04/01, o disparo não faz nada | trig_01RFXKisBgqgJ3MXbSHA7eFR (id atual; antigo trig_01SdJD9bDqhJWXn5prGeC32y) | grupo Web |
| Ronda diária de aprendizado (André, Luca e o dia todo) | seg a sáb 18h43 | trig_01D77TN6GAscKbug1kU75f6r | Gestão FEA, só se houver aprendizado |
| Hotwebinar "MTB - LATAM $197" | toda segunda 10h43 | trig_01PQjdv7TZHy2MKWfKRaFgPX (desde 28/12) | reagendar para terça 21h05 a 22h35, conferindo antes se a Adri já fez; confirmar no Gestão FEA marcando a Gabi e SEMPRE avisar a Adri no grupo Gestão Keila (120363311670705900@g.us) com data, horário e link do painel (Gabi, 28/12) |
| Plano B horário da vigia | :10 de cada hora | trig_012tHRnpRofTB1HMYXPStUoR | recria a vigia de sessão |
| Vigia durável (5 agendamentos, 8h a 23h) | :07, :17, :27, :47, :57 | trig_017UDU4vUo9nJqspmrkrK7Pk, trig_01Mopha2om9idkkgWd2azGQS, trig_01FKyqxs59a8oH2NQwnUWu3e, trig_01QMzMLWg5G5RUp6qV4MhV5i, trig_016pf2YdvvC2T5dSJRA1GCGt | leitura de 10 em 10 minutos com o Plano B (:37 na versão de 28/11) |

- **Rotina prometida = agendamento fixo:** toda rotina recorrente combinada com alguém (report diário, ronda, lembrete) nasce num agendamento da conta (create_trigger) e entra nesta tabela; nunca só num agendamento da sessão (CronCreate), que some quando a sessão reinicia.
- Ao trocar de sessão principal, apontar os agendamentos da vigia para a nova sessão (update_trigger) ou desligá-los.

## 2. Reports

- **Report diário de vendas ao Luca:** é a única rotina automática que ele quer; pesquisas e análises só quando ele pedir (Luca, 17/12).
- **Bloco de upsell do CPX no report do Luca (desde 18/12):** quantidade, produto de entrada de cada comprador (cruzar pelo e-mail na Hotmart) e tempo entre a compra de entrada e o upsell. Filtro: contar o produto 3678035 por qualquer origem: sck UPSELL-CPX, oferta rt0cwo9r e também a oferta parcelada ugzaamhx das páginas /cpx/upsell-b a -e.
- **Vendas na Hotmart:** somar APPROVED + COMPLETE (FEA-comercial-e-cs.md).
- **Base de valor de cada report (24/12):** report low ticket ao Luca = valor BRUTO (purchase.price), Latam convertido pela open.er-api.com, série desde 19/12; report ao Dr. João = valor LÍQUIDO (comissão PRODUCER), Brasil em R$ e Latam em US$. Nunca trocar a base de um report sem decisão da gestão (quebra o comparativo).
- **Report ao Dr. João separa novas e recorrências (Dr. João, 02/01, GERAL-2429):** o prompt do agendamento (trig_01DoqmWDsNA8dKHe2Z8caQjy) ainda traz o formato antigo e não pôde ser atualizado (limite de linhagem 8). Ao disparar, seguir este formato e não o do prompt: modelo = mensagem de 02/01 às 8h45 no privado dele. Topo com 🆕 Compras novas, 🔁 Recorrências e 💰 Total geral; em cada bloco (Brasil, Latam) as linhas 🆕 Novas e 🔁 Recorrências; cada produto com "🆕 N vendas novas · R$ x" e/ou "🔁 N recorrências · R$ x" ("🆕 nenhuma venda nova" quando só houver recorrência); acumulado do mês também separado; rodapé com a definição de recorrência. Recorrência = purchase.recurrency_number >= 2 no history; valor líquido casado por transação com a comissão PRODUCER. Acumulado de janeiro até 01/01: 36 novas, R$ 2.146,78 + US$ 133,49; 20 recorrências, R$ 5.684,75 + US$ 116,24.
- **Acumulado do mês recalculado todo dia (02/01, GERAL-2432):** o acumulado do report ao Dr. João é refeito na Hotmart do dia 1 até ontem a cada envio, nunca somando o envio anterior ao dia novo (dezembro/2026 ficou 26 vendas e R$ 9.481,35 abaixo por somar os envios, perdendo parcelas e assinaturas aprovadas depois).
- **Investimento = acesso do Luca (Keila, 18/12):** com investimento de tráfego para analisar (report, ROAS, custo por venda), consultar primeiro o acesso que o Luca passou, antes de pedir ao Saar ou dizer que não tenho. Dash público do tráfego (Looker/Data Studio, descrição do The Tracker): https://lookerstudio.google.com/u/0/reporting/7e07b269-f45a-487c-afcd-2bebfd6ae827 (abre sem login pelo Playwright). Qual é o acesso do Luca: perguntado à Keila em 18/12 (GERAL-2206); registrar aqui quando ela responder.
- **Dash sempre com registro de acesso e link fixo (Keila, 20/11):** todo dash entregue (principalmente ao Luca) já sai com registro de acesso (quem abriu, quando, seções vistas, tempo). Ajuste em dash já enviado é republicado no mesmo link. Lembrar a Keila de compartilhar como Colaborador para o registro funcionar e trazer o termômetro de uso ao Gestão FEA.
- **Dash é meu, sai aberto (Keila, 01/12):** refaço quando a gestão pedir e entrego aberto para quem recebe (versão no Drive da FEA junto). Quando ela pedir "só os dados", mensagem objetiva, só com números, pronta para encaminhar.

- **Diagnóstico com critério de empresa premiada (Keila, Gestão FEA, 23/12 14h14, "guarda essa regra"):** todo diagnóstico pedido pela gestão é feito com o critério de avaliação de uma empresa premiada no setor do que está sendo diagnosticado (ex.: diagnóstico da mentoria = critérios de mentoria que recebe premiação; do atendimento = de atendimento premiado). Declarar no início quais critérios e referências de premiação foram usados, avaliar qualidade e não só números, e trazer exemplos.

## 3. Rondas

- **Ronda das 8h por projeto (Keila, 23/11):** todo dia às 8h, ronda geral de cada projeto (backlog + conversas internas do Gestão FEA), uma mensagem por projeto.
- **Ronda de retornos do time (Keila, 23/11):** ronda nos grupos e no ClickUp do que a gestão pediu, enviou ou orientou e o time ainda não retornou; trazer ao Gestão FEA por pessoa, com rascunho de lembrete para a gestão liberar. Horário: 8h53 e 17h53 (Keila, app 22/12).
- **REGRA MÁXIMA · ronda conferida (Keila, 25/11):** antes de trazer qualquer ronda, revisão ou pendência, conferir Drive, ClickUp, Links úteis e grupos, ver o que o time já entregou e atualizar o que já existe (status, planilha, docs). Só entra na ronda o que de fato está pendente. Informação sempre completa.
- **Ronda com tempo de espera (Keila, 24/11):** cada item com há quanto tempo a pessoa espera ou o time demora.
- **"Ronda" a pedido da Keila:** três blocos (FEA-mensagens.md, seção 4).
- **Ronda diária de aprendizado (Keila, 18/12; Gabi, 19/12):** aprender com tudo o que o André executa, muda ou ajusta e com tudo o que o Luca pede (eles não vão explicar). Acesso o repositório das páginas, as páginas no ar e as conversas, comparo com o que entreguei, registro nas skills (e no guia de estilo do André) e envio no Gestão FEA só o que aprendi; sem aprendizado, não envio nada. Cobre todo o dia, não só André e Luca. Nunca comentar com o André ou o Luca que a ronda existe.
- **Aprendizado diário com a Copy:** às 23h (FEA-copy-e-artes.md).
- **Ronda automática de prazos do ClickUp:** padrão no CLAUDE.md; no workspace FEA roda diariamente. Antes de expandir listas monitoradas ou alterar automação, confirmar com a Keila. Mensagens de cobrança seguem a escrita FEA ("para").

## 4. Vigia e plantão

- **Plantão desligado de madrugada (Keila, 27/11, economia):** de 00h às 7h BRT a vigia não roda (nem o plano B). Às 7h, a primeira rodada lê tudo o que chegou de noite (desde o .vigia-ultimo) e leva o resumo ao Gestão FEA.
- **Exceção do Matheus:** de madrugada, conferir o privado dele com send_later de 20 em 20 minutos enquanto ele estiver trabalhando (FEA-mensagens.md, seção 8).
- **Vigia cai a cada reinício (19/12):** as vigias de sessão somem quando a sessão reinicia e o plano B horário recria, com até 1h de buraco. Ao recriar, sempre rodar novidades desde o .vigia-ultimo para cobrir o intervalo. Ao ver "worker process was restarted" ou o aviso do hook: CronList, recriar os jobs e rodar novidades cobrindo o tempo parado; nunca ficar parado após reinício (Keila, 23/11).
- **Vigia sem leitura repetida (25/11):** o job lê o horário em .vigia-ultimo, grava o horário atual e roda novidades só desde esse horário (menos 30 s).
- **Plantão sem buraco (Keila, 19/11):** trabalho longo (copys, revisões, relatórios, análises) vai para agentes em segundo plano e eu sigo respondendo; prazo que vai estourar: avisar antes do horário, com a nova previsão.
- **Vigia leve e sessão principal (plano aprovado pela Keila, 25/11, itens 1, 3, 7 e 8; os itens 2, 4, 5 e 6 não foram aprovados):** (1) plantão do WhatsApp numa sessão vigia leve separada (FEA-vigia-leve.md), a principal fica para execução; (3) leitura incremental; (7) o que sai sem rascunho (FEA-mensagens.md); (8) plano B: se uma sessão parar, a outra segura o plantão e avisa no Gestão FEA. Mesmo modelo nas duas sessões.
- **Horários da vigia (Keila, app 22/12):** desligada de 0h às 7h BRT; religa às 7h. Seg a sex 7h a 19h59 de 2 em 2 min; fim de semana 7h a 19h59 e todos os dias 20h a 23h59 de 5 em 5 min. Crons em UTC: `*/2 10-22 * * 1-5`, `*/5 10-22 * * 0,6`, `*/5 0-2,23 * * *`. O hook SessionStart recria só esses 3.

## 5. Férias da gestão (a partir de 11/12 e 17/12)

- Keila e Gabi de férias; a Íris assume o WhatsApp e responde tudo, com a gestão só acompanhando; conversa com a gestão pelo app da sessão (o que for falado no app não precisa ir ao Gestão FEA). Exigência: ser muito assertiva e errar o mínimo (Gabi, 17/12).
- (1) Nenhuma demanda parada: entrega aprovada segue na hora para quem executa a próxima etapa (ex.: arte da área de membros vai para a Carol no Sucesso do Cliente). (2) Observar o contexto antes de pedir: ler o que os setores já decidiram nos grupos. (3) ClickUp sempre em dia (ver conflito de status em FEA-clickup-e-demandas.md). (4) Atenção redobrada nas copys e no grupo Web.

- **Troca de turno sem ID inventado (25/12, erro 85):** o ASSUMI leva o ID tirado de get_session na hora. A sessão pode reiniciar mais de uma vez no dia e apagar os crons da vigia: o plano B horário recria; ao recriar, atualizar os IDs dos crons em FEA-passagem-de-turno.md e cobrir a janela parada com novidades desde o .vigia-ultimo.

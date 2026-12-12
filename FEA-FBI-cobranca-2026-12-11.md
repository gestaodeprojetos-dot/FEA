# FEA · FBI da cobrança: curadoria do canal de cobrança na Clint (11/12/2026)

Pedido da Keila (áudio de 11/12, código GERAL-1992). Análise só de leitura: nada foi enviado, movido ou alterado na Clint nem na Hotmart. Sem nome, telefone, e-mail ou CPF de aluno (LGPD); só agregados e trechos anonimizados. A analista de cobrança é citada pela função.

Base anterior usada (não refeita): `FEA-dossie-cobranca-agente.md` (régua, biblioteca de mensagens, objeções e prompt do agente, v1 de 03/12), `FEA-comercial-notas.md` (planilha Cobrança 2026), `FEA-analise-comercial-previa.md` e `FEA-comercial-metas-sabrina.md`. Este documento é a auditoria de campo que faltava naquele dossiê: as conversas reais da cobrança, o CRM e a carteira da Hotmart.

Critério de sucesso: nota geral e por critério com evidência verificável; inadimplência da Hotmart quantificada com fonte; cobertura Clint x Hotmart medida; régua, scripts, desenho do agente e plano de ação prontos para executar. Conferido item a item no fim (seção 9).

---

## 1. Resumo executivo

**Nota geral da operação de cobrança: 29/100** (média ponderada dos 10 critérios da seção 2).

A nota é da operação, não da pessoa. Uma analista sozinha, com um único template de abertura e sem régua automática, não tem como cobrir uma carteira que gerou **4.775 parcelas vencidas em 90 dias, somando R$ 1.417.371,67** (mais 312 parcelas em dólar, US$ 19.141), segundo a Hotmart. O que a analista faz bem (atender com educação quando o aluno responde, resolver o problema técnico junto com o suporte da Hotmart e mandar o Pix na conversa) é exatamente o que um agente de IA precisa copiar. O que falha é tudo o que vem antes da conversa: quem é chamado, quando, com qual mensagem e quantas vezes.

Os cinco achados que mais pesam:

1. **Cobertura baixa.** Nas 6 maiores origens de cobrança da Clint, 1.618 de 1.920 negócios (84%) nunca saíram da etapa "Base", ou seja, nunca receberam primeira abordagem registrada. A analista é dona de 193 negócios (8% dos 2.435 das origens ativas de cobrança).
2. **Primeiro contato tardio.** Na amostra auditada, a mediana entre a entrada do negócio de cobrança na Clint e a primeira mensagem foi de **21 dias** (7 casos medidos, de 0 a 39 dias). A janela de ouro (D+1 a D+7) se perde.
3. **Um template só, repetido, e bloqueado pela Meta.** Toda abertura usa o mesmo modelo "mensagem_inicial", que não tem nome do aluno, valor nem link, fala em "inadimplência" e está cadastrado como **MARKETING**. Houve aluno que recebeu o mesmo texto 5 vezes em 4 meses sem nunca abrir, e há envio recusado pela Meta com o erro 131049 (limite de mensagens de marketing por usuário).
4. **Recuperação pequena diante da carteira.** A planilha de cobrança registra R$ 80.179,71 recuperados em outubro e R$ 71.205,07 em novembro (até 27/11). A carteira vencida cresce em média cerca de R$ 472 mil por mês (R$ 1,417 mi em 90 dias). Na ordem de grandeza, a cobrança recupera algo perto de 1 real a cada 6 que vencem.
5. **Registro que não sustenta gestão.** Nenhum negócio de cobrança foi marcado como perdido (0 perdas, logo nenhum motivo de perda); há "ganhos" marcados em lote (vários no mesmo intervalo de 2 horas em 23/11) e metade dos ganhos da amostra não tem nenhuma resposta do aluno na conversa de cobrança, o que indica pagamento espontâneo ou reprocessamento atribuído à cobrança.

Recomendação: não contratar mais gente para fazer a mesma coisa. Trocar o modelo: régua automática por faixa de atraso com templates de **UTILIDADE** personalizados (nome, produto, parcela, valor, link de pagamento), agente de IA conduzindo a conversa até o pagamento dentro de uma política de acordo escrita, e a analista promovida a "mesa de exceções" (casos de valor alto, disputa, cancelamento e acordo fora da política). As metas da seção 7 dizem quando o agente está melhor que a operação atual.

---

## 2. Scorecard por critério

Escala de 0 a 10. Benchmark = padrão de excelência que serve de régua (fontes na seção 10 e no `FEA-dossie-cobranca-agente.md`; quando é recomendação e não estatística, está dito).

| # | Critério | Peso | Nota | Evidência (FEA) | Padrão de excelência |
|---|---|---|---|---|---|
| 1 | Cobertura da carteira | 15 | 2 | 84% dos negócios das 6 maiores origens de cobrança parados em "Base"; analista dona de 193 de 2.435 negócios; carteira Latam (312 parcelas em USD em 90 dias) sem template em espanhol; origem "Cobrança anos anteriores" com 14.251 negócios e 18 ganhos | 100% dos vencidos com ao menos um toque da régua; prioridade por valor e faixa de atraso (recomendação) |
| 2 | Velocidade do primeiro contato | 10 | 2 | Mediana de 21 dias entre a entrada do negócio e a primeira mensagem (amostra de 7 casos medidos) | Lembrete antes do vencimento e contato em D+1; a chance de regularizar cai com o tempo (Serasa: 67,1% das pendências regularizadas em até 60 dias com alerta digital) |
| 3 | Cadência e régua de follow-up | 15 | 2 | Mesmo template reenviado em intervalos irregulares (5 dias, 30 dias, 4 meses); aluno que já respondeu e recebeu o Pix voltou a receber o template frio de abertura; nenhuma etapa D-3, D0 ou D+1 | Régua escrita por faixa (D-3 a D+90), poucos toques espaçados, mensagem diferente a cada toque, parada automática quando paga ou pede para parar |
| 4 | Tom e empatia | 8 | 5 | Na conversa, tom educado e prestativo ("Como posso te ajudar a regularizar essa pendência?"); na abertura, a palavra "inadimplência" e nenhuma personalização; erros de digitação ("envair", "altarando") | Tom de atendimento, supondo esquecimento ou problema técnico nos primeiros dias; nome do aluno (no ensaio do Behavioural Insights Team, a mensagem com o nome teve a maior taxa de pagamento) |
| 5 | Clareza da proposta | 8 | 4 | Quando o aluno responde, a analista informa produto, parcela e valor; mas o pagamento depende de o aluno "acessar pelo computador e localizar o código HP..." (houve "Não entendi"); sem link direto | Mensagem com o que está pendente, valor, data e um link de pagamento que abre em um toque |
| 6 | Opções de renegociação | 10 | 3 | Oferece Pix no lugar do cartão e aciona reprocessamento; dois templates de negociação ("cobran_a" e "cobran_a_2", com extensão de acesso de 6 meses) estão parados com status "variáveis pendentes"; nenhuma política escrita de entrada, desconto ou parcelas | Política de acordo com piso aprovado (entrada mínima, parcelas máximas, prazo máximo de promessa) e escalonamento do que sair dela (recomendação) |
| 7 | Taxa de recuperação | 15 | 3 | Pagos por contato estáveis entre 5,3% e 5,7% (ago a nov); recuperado de R$ 71 a 85 mil por mês contra cerca de R$ 472 mil por mês de parcelas novas vencidas; taxa de resposta caiu de 31% para 15,3% | Metas do agente: resposta de 30% ou mais e pagos por contato de 9% ou mais em 90 dias; recuperação de boleto de 20% (meta do plano do comercial) |
| 8 | Registro e CRM | 8 | 2 | 0 negócios perdidos; ganhos marcados em lote em 23/11; ganhos sem nenhuma conversa com resposta; negócios "Fechado" com status ainda aberto e valor 0; a planilha registra cerca de 700 pagos de agosto a novembro, a Clint tem 113 ganhos da analista | Cada caso com status, motivo, valor recuperado, forma de pagamento e data de promessa, no mesmo dia |
| 9 | Conformidade CDC e LGPD | 6 | 5 | Fala só com o titular, sem ameaça nem constrangimento; porém há envios às 20h45, 21h02, 21h07, 22h04 e 22h51 (horário de Brasília), insistência com o mesmo texto para quem nunca abriu e template sem opção de sair | Segunda a sexta das 8h às 20h, sábado das 8h às 14h, sem domingo e feriado (padrão interno adotado da lei paulista); opção de sair em toda mensagem ativa; nada vexatório (CDC art. 42 e 71) |
| 10 | Uso de canais | 5 | 3 | Só WhatsApp oficial com template; botão "Prefiro ligação" existe, mas não há evidência de ligação na amostra; sem e-mail ou SMS; em julho houve cobrança por número não oficial (mensagens não entregues) | Multicanal coordenado: WhatsApp de utilidade como principal, e-mail transacional de apoio, ligação para valor alto e atraso longo |
| | **Nota ponderada** | 100 | **29** | | |

Cálculo: soma de (nota x peso) dividida por 10. Média simples dos 10 critérios: 31.

---

## 3. A inadimplência na Hotmart (números)

Fonte: Hotmart, resumo de vendas por status (`hotmart_sales_summary_list`), período de 12/09/2026 a 11/12/2026 (90 dias), lido em 11/12/2026. "Vencida" é o status OVERDUE da Hotmart: parcela ou recorrência que venceu e não foi paga.

**Limitação importante:** a Hotmart conta transações, não alunos. Uma mesma pessoa pode ter várias parcelas vencidas, e uma parcela vencida que depois foi regularizada por outra transação pode continuar registrada como vencida. Por isso os valores abaixo são o **volume bruto de parcelas vencidas registradas**, não a dívida líquida por aluno. A dívida líquida exige o cruzamento caso a caso (plano de ação, item 2).

### 3.1 Visão geral (90 dias)

| Status na Hotmart | Transações (BRL) | Valor (BRL) | Transações (USD) | Valor (USD) |
|---|---|---|---|---|
| Vencida (OVERDUE) | 4.775 | R$ 1.417.371,67 | 312 | US$ 19.141,00 |
| Boleto ou Pix expirado (EXPIRED) | 1.077 | R$ 2.173.847,16 | 151 | US$ 23.373,64 |
| Boleto impresso aguardando (PRINTED_BILLET) | 321 | R$ 139.177,19 | | |
| Cancelada (CANCELLED, inclui cartão recusado na compra) | 1.282 | R$ 3.936.600,72 | 311 | US$ 60.836,53 |
| Reembolsada (REFUNDED) | 166 | R$ 424.816,99 | 6 | US$ 1.365,09 |
| Chargeback | 16 | R$ 20.561,43 | 2 | US$ 230,80 |
| Para comparação: aprovada (APPROVED) + completa (COMPLETE) | 7.397 | R$ 6.774.490,69 | 1.113 | US$ 98.760,19 |

### 3.2 Idade da dívida vencida (BRL)

| Faixa (data da transação) | Parcelas | Valor | Participação no valor dos 90 dias |
|---|---|---|---|
| 0 a 30 dias (11/11 a 11/12) | 1.538 | R$ 401.113,37 | 28,3% |
| 31 a 60 dias (12/10 a 11/11) | 1.524 | R$ 378.099,93 | 26,7% |
| 61 a 90 dias (12/09 a 12/10) | 1.713 | R$ 638.158,37 | 45,0% |
| 91 a 180 dias (14/06 a 12/09) | 4.122 | R$ 1.191.389,32 | fora da janela de 90 dias |

Leitura: a faixa mais velha dos 90 dias é a mais pesada, e há mais R$ 1,19 milhão vencido entre 91 e 180 dias. A dívida está envelhecendo sem tratamento, e quanto mais velha, menor a chance de recuperar.

### 3.3 Por produto (vencidas, 90 dias, BRL)

| Produto (ID Hotmart) | Parcelas | Valor | Ticket médio da parcela | Participação |
|---|---|---|---|---|
| FEP (3977383) | 835 | R$ 296.855,43 | R$ 355,52 | 20,9% |
| Combo Vitalício (4636748) | 472 | R$ 215.094,74 | R$ 455,71 | 15,2% |
| FEP (7357913) | 509 | R$ 193.667,38 | R$ 380,49 | 13,7% |
| Pós-Graduação em Técnicas Injetáveis (4981790) | 97 | R$ 169.788,80 | R$ 1.750,40 | 12,0% |
| Curso Avançado de Complicações, assinatura (4530566) | 217 | R$ 155.990,82 | R$ 718,85 | 11,0% |
| FEB (1769990) | 1.546 | R$ 137.790,32 | R$ 89,13 | 9,7% |
| Combo Vitalício Assinatura (6501956) | 204 | R$ 131.133,02 | R$ 642,81 | 9,3% |
| Formação Especialista em Bioestimuladores (7646849) | 340 | R$ 37.747,95 | R$ 111,02 | 2,7% |
| Formação Especialista em Anatomia (7646786) | 165 | R$ 30.935,05 | R$ 187,49 | 2,2% |
| Curso de Preenchimento Express (3678035) | 290 | R$ 7.065,92 | R$ 24,37 | 0,5% |
| Formação Especialista em Fios (3472372) | 60 | R$ 5.672,86 | R$ 94,55 | 0,4% |
| Demais produtos | 40 | R$ 35.629,38 | | 2,5% |
| **Total** | **4.775** | **R$ 1.417.371,67** | R$ 296,83 | 100% |

Leituras que mudam a estratégia:

- **Os 5 maiores produtos somam 72,8% do valor** (FEP nos dois IDs, Combo Vitalício, Pós e Complicações). É onde a mesa humana deve concentrar esforço.
- **FEB tem 32% das parcelas e só 9,7% do valor** (ticket médio de R$ 89). É carteira de volume, que só fecha a conta com automação total.
- **Latam:** 312 parcelas vencidas em dólar em 90 dias, e todos os templates de cobrança estão em português. Carteira sem cobertura.

### 3.4 Assinaturas em atraso (recorte complementar)

Fonte: `hotmart_subscriptions_list`, status DELAYED, adesões desde 2020, lido em 11/12/2026: **174 assinaturas em atraso**, valor de um ciclo somando cerca de R$ 127,2 mil. Destas, 90 são do Curso Avançado de Complicações (plano anual, cerca de R$ 78,2 mil por ciclo), 62 da FEP 7357913, 11 da Pós e 11 do Combo Vitalício Assinatura. Há ainda 195 assinaturas com status OVERDUE (vencidas além das tentativas). A renovação anual do Complicações é um caso à parte: é retenção de assinante, não cobrança de parcela, e pede abordagem de renovação.

### 3.5 O que a cobrança recupera diante disso

| Indicador | Valor | Fonte |
|---|---|---|
| Parcelas novas vencidas por mês (média dos 90 dias) | cerca de R$ 472 mil | Hotmart, seção 3.1 dividida por 3 |
| Recuperado pela cobrança em outubro | R$ 80.179,71 | planilha Cobrança 2026, aba Total diário |
| Recuperado em novembro (até 27/11) | R$ 71.205,07 | idem |
| Recuperado em setembro | R$ 84.523,28 | idem |

Na ordem de grandeza, a recuperação mensal equivale a 15% a 18% do que vence a cada mês. O número exato de recuperação em valor não pode ser calculado hoje, porque não existe base caso a caso que ligue cada pagamento recuperado à parcela vencida de origem.

---

## 4. Cobertura: Clint x Hotmart

### 4.1 Como a cobrança está montada na Clint

- Grupo de origens "COBRANÇAS" com 18 origens (uma por produto, mais "Cobrança anos anteriores"). Etapas iguais em todas: Base, Primeira Abordagem, Follow Up, Aguardando Pagamento, Fechado.
- Os negócios entram pela integração com a Hotmart (os campos trazem evento, transação, produto, forma de pagamento e código Pix). A cobrança atende pelo canal "Comercial 2" (WhatsApp oficial).
- Usuária da cobrança na Clint: 1 analista.

### 4.2 Tamanho de cada origem (lido em 11/12/2026)

| Origem de cobrança | Negócios | Parados em "Base" (nunca abordados) | Ganhos |
|---|---|---|---|
| Combo vitalício (4636748) | 437 | 344 (79%) | 69 |
| FEB (1769990) | 437 | 380 (87%) | não medido |
| Ebook de olheiras (5021699) | 431 | 431 (100%) | 0 |
| FEP (3977383) | 258 | 223 (86%) | não medido |
| Bioestimuladores (7646849) | 209 | 182 (87%) | não medido |
| FEP (7357913) | 148 | 58 (39%) | não medido |
| CPX (3678035) | 137 | não medido | não medido |
| Combo vitalício assinatura (6501956) | 111 | não medido | 66 |
| FEB espanhol (6663130) | 89 | não medido | não medido |
| Anatomia (7646786) | 79 | não medido | não medido |
| Pós-graduação (4981790) | 47 | não medido | não medido |
| FEF (3472372) | 37 | não medido | não medido |
| CPX espanhol (6702892) | 9 | não medido | não medido |
| FEC (4120181) | 4 | não medido | não medido |
| CAC, Atenda todo santo dia, Escultura labial | 1, 1, 0 | (só negócio de teste) | |
| **Subtotal das origens ativas** | **2.435** | **1.618 de 1.920 nas 6 maiores (84%)** | |
| Cobrança anos anteriores (vencidos 2022 a 2026) | 14.251 | | 18 |

Observações:

- A origem "Ebook de olheiras" tem 431 negócios e nenhum foi tocado. O ebook não aparece na lista de parcelas vencidas da Hotmart nos 90 dias (0 transações), o que indica que ali são outros eventos (boleto ou Pix não pago, carrinho). Carteira sem dono.
- A origem "Curso Avançado de Complicações" na Clint tem 1 negócio (de teste), enquanto a Hotmart tem 217 parcelas vencidas desse produto (R$ 155.990,82) e 90 assinaturas em atraso. **O produto com o quinto maior valor vencido não está entrando na Clint.** Verificar a integração.
- A Pós tem 47 negócios na Clint e 97 parcelas vencidas na Hotmart em 90 dias, com o maior ticket da carteira (R$ 1.750 por parcela).

### 4.3 Cobertura da analista

| Medida | Valor | Fonte |
|---|---|---|
| Negócios de cobrança atribuídos à analista | 193 | Clint, filtro por responsável |
| Ganhos | 113 | idem |
| Perdidos | 0 | idem |
| Em aberto | 80 | idem |
| Participação nos negócios das origens ativas | 8% (193 de 2.435) | cálculo |
| Contatos registrados na planilha (out e nov) | 3.474 e 3.666 | planilha Cobrança 2026 |

O volume da planilha ("chamados") é de mensagens enviadas, não de alunos únicos: na amostra, o mesmo aluno recebeu o mesmo template até 5 vezes. Logo, o número de alunos de fato alcançados é menor do que os chamados sugerem, e o resultado não pode ser comparado diretamente com as 4.775 parcelas vencidas sem a base caso a caso.

### 4.4 O que a analista abarca e o que não abarca

| Abarca | Não abarca |
|---|---|
| Parte das origens de Combo Vitalício, Combo Assinatura, FEP 7357913 e CPX | Ebook de olheiras, FEB (87% parado), Bioestimuladores (87% parado), FEP 3977383 (86% parado) |
| Conversas em que o aluno responde (fecha bem) | Quem não responde ao template (a maioria) |
| Casos técnicos com reprocessamento e Pix | Carteira Latam em dólar (sem template em espanhol) |
| Português | Complicações (não entra na Clint), boletos e Pix expirados (1.077 em 90 dias), lembrete antes do vencimento |

---

## 5. Auditoria das conversas: pontos positivos, negativos, falhas e pontos de conversão

**Amostra:** 20 alunos com negócio de cobrança atribuído à analista; metadados de 31 conversas (canal, datas, se o aluno respondeu) e leitura integral de 9 conversas de cobrança, de junho a dezembro de 2026. Horários convertidos para Brasília (UTC menos 3). É uma amostra qualitativa: os percentuais abaixo valem para a amostra, não para a carteira inteira.

### 5.1 O que a amostra mostrou em números

| Medida | Resultado na amostra |
|---|---|
| Alunos com conversa no canal oficial de cobrança | 17 |
| Desses, responderam à cobrança | 4 (24%), em linha com a taxa de resposta da planilha (15% a 23%) |
| Tempo entre a entrada do negócio e o primeiro contato | mediana de 21 dias (7 casos: 0, 6, 15, 21, 33, 37 e 39 dias) |
| Tempo de resposta da analista quando o aluno escreve | de 2 a 72 minutos (6 medições: 2, 12, 21, 58, 59 e 72 minutos) |
| Ganhos da amostra sem nenhuma resposta do aluno na conversa de cobrança | 4 de 8 |
| Envios fora do horário 8h às 20h | 5 mensagens (20h45, 21h02, 21h07, 22h04, 22h51) |
| Envio bloqueado pela Meta | 1 (erro 131049, limite de marketing) |
| Maior repetição do mesmo template para quem nunca abriu | 5 envios em 4 meses |

### 5.2 Pontos positivos

1. **Fecha bem quando há conversa.** Na planilha, pagos sobre respondidos subiram de cerca de 18% (agosto) para cerca de 35% (novembro). Na amostra, as conversas com resposta terminam em pagamento ou em encaminhamento concreto.
2. **Informa o que está pendente com precisão.** Trecho anonimizado: "Verifiquei que consta em aberto parcela do seu curso [PRODUTO], no valor de R$ [VALOR]".
3. **Oferece alternativa de pagamento.** Quando o cartão volta a recusar, sugere Pix e manda o código Pix na própria conversa.
4. **Resolve com o suporte da Hotmart em tempo real.** Em um caso de duas parcelas travadas, ficou com o suporte da plataforma aberto, testou dois códigos de transação e acompanhou até o pagamento, com confirmação ao aluno ("Pagamento realizado").
5. **Respeito e educação.** Nenhuma ameaça, nenhuma menção a negativação, juros ou consequência; fecha com "Por nada" e responde agradecimentos.
6. **Já existe o desenho de uma oferta de regularização.** Os templates "cobran_a" e "cobran_a_2" (com extensão de 6 meses de acesso para quem regulariza) são uma boa alavanca: ancoram o pagamento num ganho para o aluno e não num constrangimento. Falta aprovação e uso.

### 5.3 Pontos negativos

1. **Abertura fria e acusatória.** O template "mensagem_inicial" diz: "Olá Sou a [NOME DA ANALISTA] da equipe do Dr. João Pithon! Estou entrando em contato referente a sua inadimplência no nosso curso. Podemos conversar?". Não chama pelo nome, não diz qual curso, nem o valor, nem a data, nem como pagar, e usa "inadimplência", palavra que coloca o aluno na defensiva. Em julho, pelo número antigo, a abertura era melhor: "Estou entrando em contato para ajudá-la a manter seu acesso ao curso ativo e regularizado".
2. **Categoria errada do template.** "mensagem_inicial" está cadastrado como MARKETING. Lembrete de pagamento é caso de UTILIDADE na política do WhatsApp Business; como marketing, sofre limite por usuário (o erro 131049 da amostra), custa mais e concorre com os disparos de lançamento do mesmo número.
3. **Fricção no pagamento.** Em vez de link que abre o pagamento, o aluno recebe "acesse pelo computador e localize o código HP...". Resposta registrada: "Não entendi". A analista ainda pede "envie o comprovante", o que gera trabalho manual dos dois lados.
4. **Repetição sem leitura.** Quem nunca abriu recebe o mesmo texto de novo semanas ou meses depois. E quem já conversou e recebeu o Pix voltou a receber o template frio de abertura (dias 04/12 e 07/12 num dos casos), como se a conversa anterior não existisse.
5. **Lacunas de horas.** Em uma conversa, o aluno pediu a chave Pix às 12h51 e recebeu o código às 14h03; em outra, respostas de 58 e 59 minutos. Para quem já decidiu pagar, uma hora é tempo para desistir.
6. **Português com erros** ("envair", "altarando", "a parcel 8 ... constam"). Em cobrança, erro de escrita reduz confiança e aumenta suspeita de golpe.

### 5.4 Falhas de processo (causa raiz)

| # | Falha | Evidência | Consequência |
|---|---|---|---|
| F1 | Não existe régua; existe uma pessoa e um template | Um único template de abertura em uso na amostra; nenhum toque antes do vencimento | Cobertura de 8% dos negócios e 84% parados em "Base" |
| F2 | Integração Hotmart para Clint incompleta | Complicações com 217 parcelas vencidas na Hotmart e 1 negócio de teste na Clint; Pós com 97 vencidas e 47 negócios | Produtos de alto valor fora do radar |
| F3 | Latam sem tratamento | 312 parcelas em dólar vencidas em 90 dias; templates só em português | Receita em dólar perdida sem tentativa |
| F4 | Sem política de acordo | Templates de negociação parados; nenhuma regra escrita de entrada e parcelas | Cada caso improvisado; ticket recuperado caiu de R$ 510 para R$ 374 (agosto a novembro) |
| F5 | CRM sem perda e com ganho atribuído em lote | 0 perdas; ganhos em lote em 23/11; metade dos ganhos sem resposta do aluno | Impossível saber o que a cobrança gera de fato e o que pagaria sozinho |
| F6 | Mesmo número para cobrança e marketing | Canal "Comercial 2" tem templates de aula ao vivo, confirmação de agenda e outros de marketing, alguns com aparência de aviso de pedido ("Seu pedido ... foi atualizado", "Código de rastreio") | Risco de reputação do número, limites da Meta e confusão do aluno; vale revisar com quem administra esses templates |
| F7 | Cobrança e venda falando com o mesmo aluno sem coordenação | Alunos da amostra com conversa de cobrança e, em paralelo, conversa com vendedora em outro número | Mensagens conflitantes; risco de oferecer upgrade a quem está em atraso, ou de cobrar quem acabou de comprar outro produto |
| F8 | Horário de envio sem trava | Envios entre 20h45 e 22h51 | Risco de reclamação e de cobrança considerada abusiva |
| F9 | Estoque histórico sem saneamento | 14.251 negócios em "Cobrança anos anteriores" com 18 ganhos; transações de recuperação com 916 dias de atraso ainda abertas na Hotmart | Ruído na base e esforço desperdiçado |

### 5.5 Pontos de conversão (onde o dinheiro entra hoje)

1. **Resposta do aluno.** É o funil inteiro: com resposta, a conversão em pagamento chega a cerca de 35%; sem resposta, perto de zero. Toda melhoria deve atacar a taxa de resposta primeiro.
2. **Troca de meio de pagamento.** Cartão recusado por limite vira Pix na conversa. A Hotmart registra recusas como "INSUFFICIENT FUNDS" e "TRANSACTION DECLINED" nas transações vencidas: o caminho certo é oferecer Pix ou nova data já na primeira mensagem.
3. **Reprocessamento e autocura.** Metade dos ganhos da amostra não teve resposta do aluno: parte do que entra pagaria sozinho com um lembrete bem feito e o reprocessamento da Hotmart. É dinheiro barato, que a automação colhe sem gastar tempo humano.
4. **Datas de vencimento.** Os picos de pagamento da planilha (03/11 com 36 pagos e R$ 12,5 mil; 23/11 com 27 pagos) coincidem com ações pontuais. Régua contínua transforma pico em fluxo.
5. **Valor alto com atenção humana.** Pós (R$ 1.750 por parcela) e Complicações (R$ 719) justificam ligação e negociação individual.

---

## 6. Régua de cobrança ideal (D-3 a D+90) e scripts-modelo

Princípios: cobrança é atendimento; a primeira mensagem já resolve (o que, quanto, até quando e um link); uma mensagem diferente por toque; parar na hora em que paga, pede para parar ou abre disputa; horário segunda a sexta das 8h às 20h e sábado das 8h às 14h, nunca domingo e feriado; templates de UTILIDADE, com opção de sair; nunca expor a dívida a terceiros; nunca ameaçar.

Marcadores: [NOME], [PRODUTO], [Nº DA PARCELA], [VALOR], [DATA DE VENCIMENTO], [LINK DE PAGAMENTO], [CÓDIGO PIX], [NOME DO AGENTE].

### 6.1 Régua

| Momento | Canal | Objetivo | Quem executa | Para quando |
|---|---|---|---|---|
| D-3 | WhatsApp (utilidade) + e-mail | Lembrete preventivo com link | Automação | Boleto, Pix e cartão com histórico de recusa |
| D0 | WhatsApp (utilidade) | Vence hoje, link e Pix | Automação | Todos os não pagos até 10h |
| D+1 | WhatsApp (utilidade) | Supor esquecimento ou cartão recusado; oferecer Pix | Agente de IA | Todos |
| D+3 | WhatsApp (utilidade) | Segunda forma de pagar, nova data curta | Agente de IA | Sem resposta |
| D+7 | WhatsApp + e-mail | Lembrar o acesso ao curso e oferecer ajuda | Agente de IA | Sem resposta |
| D+10 | Ligação (valor alto) ou WhatsApp | Contato humano para parcela acima do corte (sugestão: R$ 500) | Analista (mesa de exceções) | Valor alto |
| D+15 | WhatsApp (utilidade) | Proposta de regularização dentro da política | Agente de IA | Sem pagamento |
| D+30 | WhatsApp + e-mail | Aviso claro e respeitoso sobre o acesso, com a proposta | Agente de IA | Sem pagamento |
| D+45 | Ligação ou WhatsApp | Negociação ativa (oferta de regularização com extensão de acesso, se aprovada) | Analista ou agente, conforme valor | Sem pagamento |
| D+60 | WhatsApp (utilidade) | Última proposta da política | Agente de IA | Sem pagamento |
| D+90 | E-mail + WhatsApp | Encerramento da régua com porta aberta; caso vai para decisão de gestão (renegociação especial, suspensão de acesso conforme contrato ou baixa) | Gestão comercial | Sem pagamento |

Paradas obrigatórias: pagamento confirmado pela Hotmart; pedido de parar; pedido de cancelamento ou reembolso (vai para humano); alegação de pagamento já feito (vai para conferência); aluno em conversa ativa com vendedora (coordenar antes de enviar).

### 6.2 Scripts-modelo (prontos para virar template de utilidade)

**D-3, lembrete**

> Oi, [NOME]! Tudo bem?
>
> Passando para lembrar que a parcela [Nº DA PARCELA] do seu [PRODUTO], no valor de R$ [VALOR], vence em [DATA DE VENCIMENTO].
>
> Para pagar agora, é só tocar aqui: [LINK DE PAGAMENTO]
>
> Se já pagou, pode desconsiderar.

**D0, vence hoje**

> Oi, [NOME]! A parcela [Nº DA PARCELA] do [PRODUTO] (R$ [VALOR]) vence hoje.
>
> Link para pagar: [LINK DE PAGAMENTO]
>
> Se preferir Pix, me responda "PIX" que eu envio o código.

**D+1, primeiro dia de atraso**

> Oi, [NOME], aqui é [NOME DO AGENTE], da equipe do Dr. João Pithon.
>
> A parcela [Nº DA PARCELA] do seu [PRODUTO], de R$ [VALOR], não foi confirmada ontem. Às vezes é só limite do cartão ou um detalhe do banco.
>
> Para regularizar em um toque: [LINK DE PAGAMENTO]
>
> Se o cartão não passar, eu envio um Pix por aqui. É só responder "PIX".

**D+3, segunda forma**

> [NOME], para facilitar: você pode pagar a parcela de R$ [VALOR] do [PRODUTO] por Pix, com o código abaixo, ou escolher outra data próxima.
>
> [CÓDIGO PIX]
>
> Responda "OUTRA DATA" se precisar de alguns dias.

**D+7, acesso e ajuda**

> Oi, [NOME]. Quero garantir que você continue com acesso ao [PRODUTO] sem interrupção.
>
> A parcela [Nº DA PARCELA] (R$ [VALOR]) segue em aberto. Aconteceu alguma coisa? Se o momento estiver apertado, me conte que eu vejo a melhor forma para você.
>
> Link: [LINK DE PAGAMENTO]

**D+15, proposta dentro da política**

> [NOME], preparei uma condição para você regularizar o [PRODUTO]: [CONDIÇÃO APROVADA NA POLÍTICA].
>
> Ao regularizar, [BENEFÍCIO APROVADO, por exemplo extensão de acesso].
>
> Responda "QUERO REGULARIZAR" que eu envio o link certinho.

**D+30, aviso claro e respeitoso**

> Oi, [NOME]. A parcela [Nº DA PARCELA] do seu [PRODUTO] está em aberto há 30 dias.
>
> Conforme as condições da sua compra, [CONSEQUÊNCIA PREVISTA NO CONTRATO, redigida pela gestão]. Para evitar isso, você pode regularizar por aqui: [LINK DE PAGAMENTO], ou falar comigo para encontrarmos uma saída.

**D+90, encerramento com porta aberta**

> [NOME], esta é a última mensagem automática sobre a parcela do [PRODUTO]. Quando quiser regularizar, é só responder "REGULARIZAR" que eu retomo com você. Para não receber mais estas mensagens, responda "SAIR".

**Confirmação de pagamento (sempre)**

> Pagamento confirmado, [NOME]! Sua parcela [Nº DA PARCELA] do [PRODUTO] está em dia. Obrigado pela confiança, e bons estudos.

Versão Latam: os mesmos textos traduzidos para o espanhol, com valores em dólar, templates próprios aprovados no idioma.

Respostas a objeções (sem dinheiro, esqueci, não achei o link, quero cancelar, estou insatisfeito, vou pagar depois, já paguei) e o prompt do agente: seções 7 e 9 do `FEA-dossie-cobranca-agente.md`, que seguem válidas.

---

## 7. Como o agente de IA atuaria no lugar da analista

### 7.1 Divisão de trabalho

| Função | Hoje | Com o agente |
|---|---|---|
| Lista diária de quem cobrar | Manual, por origem da Clint | Automática: leitura diária das transações vencidas da Hotmart, cruzada com a Clint, priorizada por valor e dias de atraso |
| Primeira mensagem | Template genérico, quando dá tempo | Template de utilidade personalizado no dia certo da régua (D-3, D0, D+1) |
| Conversa | Analista, com atrasos de até 1 hora | Agente, em segundos, das 8h às 20h, dentro da política |
| Pix e link | Enviados à mão, com código HP | Link e Pix gerados por caso e enviados na hora |
| Negociação | Improviso | Só dentro da política aprovada; fora dela, escala |
| Casos difíceis | Analista | Analista na mesa de exceções: valor alto, disputa, cancelamento, reclamação, acordo fora da política |
| Registro | Planilha diária e CRM em lote | Registro automático a cada interação: etapa, motivo, promessa, valor e forma de pagamento |
| Relatório | Planilha de totais | Painel diário com as métricas da seção 7.3 |

### 7.2 Controle de qualidade

1. **Trava de horário e frequência:** nenhum envio fora de segunda a sexta 8h às 20h e sábado 8h às 14h; no máximo um toque ativo a cada 48 horas por aluno; parada automática em "SAIR".
2. **Trava de conteúdo:** só textos da biblioteca aprovada; proibido "inadimplente", ameaça, menção a negativação ou a terceiros; valor e parcela sempre puxados da Hotmart no momento do envio (nunca digitados).
3. **Conferência antes de cobrar:** antes de cada toque, consultar na Hotmart se a parcela já foi paga ou reprocessada; se pagou, mandar a confirmação e não a cobrança.
4. **Coordenação com vendas:** se o aluno tem conversa ativa com vendedora nas últimas 72 horas, segurar a cobrança e avisar a responsável.
5. **Escalonamento obrigatório:** cancelamento, reembolso, reclamação, ameaça de processo, "já paguei" sem confirmação, valor acima do corte, acordo fora da política.
6. **Auditoria semanal por amostra:** 30 conversas por semana avaliadas pela gestão comercial com a grade abaixo; nota abaixo de 85 em qualquer conversa gera revisão do texto ou da regra.

| Item da grade de auditoria | Peso |
|---|---|
| Identificou corretamente aluno, produto, parcela e valor | 20 |
| Mensagem no horário e na frequência permitidos | 15 |
| Ofereceu caminho de pagamento em um toque (link ou Pix) | 15 |
| Tom de atendimento, sem palavras proibidas | 15 |
| Respeitou a política de acordo ou escalou corretamente | 15 |
| Registrou etapa, motivo e resultado no CRM | 10 |
| Português correto e escrita FEA (sempre "para") | 10 |

### 7.3 KPIs e metas

Linha de base da planilha (agosto a novembro) e metas do `FEA-dossie-cobranca-agente.md`, ajustadas com os achados desta auditoria.

| KPI | Linha de base | Meta em 30 dias | Meta em 90 dias |
|---|---|---|---|
| Cobertura (parcelas vencidas com ao menos um toque) | não medida; 84% dos negócios das maiores origens sem abordagem | 90% | 100% |
| Tempo até o primeiro contato | mediana de 21 dias (amostra) | até D+1 | D-3 (preventivo) |
| Taxa de resposta | 15,3% (novembro) | 25% | 30% |
| Pagos por contato | 5,3% a 5,7% | 7% | 9% |
| Recuperação em valor (recuperado sobre vencido do mês) | 15% a 18% (ordem de grandeza) | medir caso a caso e fixar linha de base | 35% ou mais da faixa de 0 a 30 dias |
| Tempo de resposta ao aluno | de 2 a 72 minutos | até 2 minutos | até 1 minuto |
| Promessas cumpridas | não medido | medir | 60% |
| Reclamações e pedidos de parar | não medido | menos de 1% | menos de 0,5% |
| Envios fora do horário | 5 na amostra | 0 | 0 |
| Negócios com motivo de perda registrado | 0% | 100% dos encerrados | 100% |

Regra de vitória: o agente só é melhor que a operação atual quando supera a linha de base em pagos por contato e em recuperação em valor ao mesmo tempo, sem aumento de reclamações. Subir resposta e derrubar ticket não conta.

---

## 8. Plano de ação priorizado

| # | Ação | Por que | Impacto | Esforço | Quem decide ou executa | Prazo sugerido |
|---|---|---|---|---|---|---|
| 1 | Aprovar templates de UTILIDADE para D-3, D0, D+1 e D+7 (português e espanhol), com nome, produto, parcela, valor e link | Ataca a resposta e o bloqueio da Meta | Alto | Baixo | Sabrina aprova texto; quem administra o canal submete à Meta | 1 semana |
| 2 | Montar a base caso a caso: export diário das parcelas vencidas da Hotmart cruzado com a Clint (aluno, produto, parcela, valor, dias de atraso, status) | Sem isso não há cobertura nem recuperação em valor | Alto | Médio | Automação, com leitura da Hotmart | 2 semanas |
| 3 | Corrigir a integração Hotmart para Clint de Complicações e Pós | R$ 325,8 mil vencidos em 90 dias nos dois produtos, quase fora da Clint | Alto | Baixo | Automação | 1 semana |
| 4 | Escrever a política de acordo (entrada mínima, parcelas máximas, prazo de promessa, benefício de regularização como a extensão de 6 meses) | Fim do improviso e proteção do ticket | Alto | Baixo | Sabrina e gestão | 1 semana |
| 5 | Ligar a régua automática D-3 a D+7 para FEB, Bioestimuladores, CPX, FEF e Anatomia (carteira de volume e ticket baixo) | 2.401 parcelas vencidas nesses produtos em 90 dias, inviáveis para uma pessoa | Alto | Médio | Automação | 3 semanas |
| 6 | Reposicionar a analista como mesa de exceções: Pós, Complicações, Combo e FEP acima do valor de corte, ligação a partir de D+10 | Os 5 maiores produtos somam 72,8% do valor | Alto | Baixo | Sabrina | imediato |
| 7 | Regras de CRM: perda com motivo obrigatório, ganho só com pagamento confirmado na Hotmart e data real, campo "origem do pagamento" (cobrança, reprocessamento, espontâneo) | Medir o que a cobrança gera de fato | Médio | Baixo | Sabrina | 1 semana |
| 8 | Trava de horário e de frequência em todo envio de cobrança | Conformidade e reputação do número | Médio | Baixo | Automação | 1 semana |
| 9 | Separar o número de cobrança do número de marketing, ou ao menos revisar os templates de marketing que imitam aviso de pedido | Evitar bloqueios e desconfiança | Médio | Médio | Gestão, com a Automação | 30 dias |
| 10 | Piloto do agente de IA em uma origem (sugestão: Combo Vitalício, 437 negócios, ticket de R$ 456) com auditoria semanal | Provar o modelo antes de escalar | Alto | Médio | Gestão, Sabrina e Íris | 30 dias |
| 11 | Tratar boletos e Pix expirados (1.077 em 90 dias, R$ 2,17 milhões) como frente própria de recuperação de venda | Quem tentou pagar e não concluiu converte mais | Alto | Médio | Comercial e Automação | 30 dias |
| 12 | Sanear "Cobrança anos anteriores" (14.251 negócios): separar recuperáveis por valor e idade e arquivar o resto com motivo | Base limpa e foco | Baixo | Médio | Sabrina | 60 dias |

Ordem recomendada: 1, 3, 4, 6, 7 e 8 nesta semana (baixo esforço); 2 e 5 em seguida; 10 quando 1, 2 e 4 estiverem prontos.

### 8.1 Rastreamento de funil (padrão FEA)

1. **Limitação atual:** não há rastreio fim a fim do toque de cobrança até o pagamento; a planilha só tem totais e a Clint mistura pagamento espontâneo com recuperação.
2. **Leitura do toque:** templates de utilidade com botão permitem medir entrega, leitura e clique por mensagem, o que hoje não é analisado.
3. **Link único por caso:** link de pagamento com identificador do toque da régua (equivalente a uma UTM por mensagem) mostra qual mensagem e qual dia convertem.
4. **Frente de rastreamento fim a fim:** incluir no plano a ligação Hotmart, Clint e painel diário, com o pagamento atribuído ao toque que o gerou.

Sem métrica, otimização é palpite.

---

## 9. Conferência do critério de sucesso

| Item | Status |
|---|---|
| Nota geral e por critério com evidência | Feito (seções 1 e 2) |
| Inadimplência Hotmart quantificada com fonte, idade e produto | Feito (seção 3), com a limitação de contar transações e não alunos |
| Cobertura Clint x Hotmart | Feito (seção 4) |
| Positivos, negativos, falhas e pontos de conversão | Feito (seção 5), com amostra declarada |
| Régua D-3 a D+90 e scripts | Feito (seção 6) |
| Atuação do agente, controle de qualidade e KPIs | Feito (seção 7) |
| Plano de ação priorizado | Feito (seção 8) |
| LGPD (sem dado pessoal de aluno) | Conferido: só agregados e trechos anonimizados |

## 10. O que não deu para medir (e como medir)

| Lacuna | Por quê | Como resolver |
|---|---|---|
| Dívida líquida por aluno | A Hotmart conta transações; parcelas regularizadas por outra transação podem seguir como vencidas | Base caso a caso (ação 2) |
| Recuperação em valor exata | Pagamentos recuperados não estão ligados à parcela de origem | Campo "origem do pagamento" e base caso a caso (ações 2 e 7) |
| Número de alunos únicos contatados | A planilha conta mensagens | Registro por aluno na Clint |
| Uso de ligação | Não há registro de chamadas na amostra | Registrar ligações como atividade na Clint |
| Ganhos e etapas das origens menores | Contagem feita só nas maiores origens | Relatório da Clint por origem e etapa |

## 11. Fontes

**Internas (só leitura, 11/12/2026):**

- Clint: usuários, canais, grupo de origens "COBRANÇAS" (18 origens e etapas), contagem de negócios por origem, etapa, responsável e status, templates do canal "Comercial 2", metadados de 31 conversas e leitura de 9 conversas de cobrança (amostra de 20 alunos).
- Hotmart: `hotmart_sales_summary_list` por status, período, faixa de idade e produto (12/09 a 11/12/2026 e 14/06 a 12/09/2026); `hotmart_subscriptions_list` (status DELAYED e OVERDUE); `hotmart_subscription_transactions_list` (amostra de transações de parcelamento e recuperação, com motivos de recusa).
- Planilha Cobrança 2026 (aba Total diário), via `FEA-comercial-notas.md` e `FEA-comercial-metas-sabrina.md`.
- `FEA-dossie-cobranca-agente.md` (v1, 03/12/2026) para régua base, objeções, prompt e referências externas.

**Externas (detalhe e links no `FEA-dossie-cobranca-agente.md`, seção 11):**

- J-PAL e Behavioural Insights Team (Haynes et al., 2013): mensagem de texto com o nome do devedor teve a maior taxa de pagamento entre as variantes testadas.
- Serasa Experian via ABES: 67,1% das pendências regularizadas em até 60 dias com alerta digital.
- Política do WhatsApp Business (Meta): fora da janela de 24 horas, só templates aprovados; lembrete de pagamento é categoria de utilidade; mensagens de marketing têm limite por usuário (erro 131049).
- CDC, artigos 42 e 71 (cobrança sem constrangimento nem interferência no descanso) e LGPD.

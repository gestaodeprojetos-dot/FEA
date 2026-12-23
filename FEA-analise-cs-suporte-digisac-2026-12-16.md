# FEA · Análise do CS e do Suporte pelos atendimentos da Digisac (16/12/2026)

Pedido da Keila (GERAL-2025 e GERAL-2026), entrega em 17/12. Acesso à Digisac liberado pela Grazi e uso autorizado pela Keila. Leitura feita só pela API, sem enviar, transferir, fechar ou editar nenhum atendimento. Sem dado pessoal de aluno: só contagens e exemplos anonimizados. Pessoas do time citadas pela função.

Critério de sucesso: fluxos por tipo, respostas-padrão com sugestão de melhoria, prazos por cluster com mediana e percentil 90, gargalos com número, perguntas objetivas para a Grazi e recomendações priorizadas.

---

## 1. Resumo executivo

1. A Digisac recebeu **8.337 atendimentos nos últimos 60 dias** (Sucesso do Cliente 3.774, Suporte 2.779, Cobrança 1.774, Comercial 10) e **31.940 em 2026**, com pico em outubro (5.560); o volume de 2026 cresceu cerca de 5 vezes entre janeiro e outubro.
2. Quando o aluno chama em horário comercial, a primeira resposta humana é rápida: **mediana de 9 minutos úteis e percentil 90 de 1,4 hora útil**; fora do horário (34% das entradas), a espera mediana sobe para **11 horas corridas**.
3. A resolução mediana é de **6 horas corridas (4,6 h úteis)**, mas a cauda é longa: percentil 90 de **4,3 dias**, puxado pela Cobrança (mediana 2,2 dias) e pelo departamento **Comercial, que não tem dono**: 5 dos 10 atendimentos de 60 dias seguem abertos, com resolução mediana de 14 dias.
4. Não há medição por produto nem por motivo: **58% dos atendimentos não permitem identificar o produto**, o campo "assunto" foi usado em 20% (quase sempre "Dúvidas") e **não existe pesquisa de satisfação** configurada.
5. As respostas-padrão existem (28 respostas rápidas e 303 modelos de WhatsApp oficial), mas estão desatualizadas (nomes de ex-colaboradoras, campos "XXX", mensagem de clínica de 2024) e o menu automático novo, em teste desde 30/11, perde metade dos alunos já na escolha de idioma.

---

## 2. Método e amostra

| Item | Como foi feito |
|---|---|
| Fonte | API REST da Digisac (instância fea.digisac.me), conta suporte@, só leitura |
| Período | 17/10 a 16/12/2026 (60 dias) |
| População | 8.337 atendimentos (contagem total da API, por departamento) |
| Amostra lida | **290 atendimentos e 3.431 mensagens**, estratificada por departamento: Suporte 100, Sucesso do Cliente 120, Cobrança 60, Comercial 10 (população inteira). Blocos de 20 atendimentos em posições espalhadas pelos 60 dias, para pegar semanas diferentes |
| Configuração lida | 4 departamentos, 7 canais, 12 usuários, 13 assuntos, 42 etiquetas, 28 respostas rápidas, 303 modelos de mensagem (lidos 100), 5 robôs |
| Histórico | contagem mensal de atendimentos por departamento, jan a dez/2026 (só totais) |
| Primeira resposta | da primeira mensagem do aluno até a primeira mensagem humana da equipe depois dela (robô não conta). Medida em horas corridas e em horas úteis (seg a sex, 8h às 18h, horário de Brasília, que é o horário divulgado pelo próprio robô) |
| Resolução | da abertura ao fechamento do atendimento na Digisac (só atendimentos fechados) |
| Produto e tipo | classificação por palavras-chave nas mensagens do aluno e da equipe (sem o texto do robô) e nas etiquetas do contato. É aproximada: um atendimento entra num único produto e num único tipo |
| Limites | amostra de 3,5% da população; percentis de grupos com menos de 10 casos são só indicativos; áudios e imagens não foram abertos; tempos da Digisac contam o atendimento inteiro, inclusive espera do aluno |

Nada foi salvo com dado pessoal: os arquivos brutos da extração ficaram em área temporária da sessão e foram apagados no fim. A senha e o token não foram gravados em arquivo.

---

## 3. Histórico de volume (2026)

| Mês | Suporte | Sucesso do Cliente | Cobrança | Comercial | Total |
|---|---|---|---|---|---|
| Jan | 599 | 203 | 199 | 1 | 1.002 |
| Fev | 852 | 328 | 94 | 0 | 1.274 |
| Mar | 779 | 296 | 159 | 1 | 1.235 |
| Abr | 1.287 | 361 | 549 | 0 | 2.197 |
| Mai | 800 | 336 | 1.127 | 1 | 2.264 |
| Jun | 641 | 394 | 211 | 1 | 1.247 |
| Jul | 1.342 | 934 | 248 | 1 | 2.525 |
| Ago | 1.019 | 3.356 | 411 | 0 | 4.786 |
| Set | 1.302 | 1.777 | 933 | 4 | 4.016 |
| Out | 1.455 | 3.057 | 1.047 | 1 | 5.560 |
| Nov | 1.297 | 1.533 | 1.079 | 7 | 3.916 |
| Dez (até 16) | 576 | 1.060 | 280 | 2 | 1.918 |
| **2026** | **11.949** | **13.635** | **6.337** | **19** | **31.940** |

Leitura: o Suporte (entrada do aluno) ficou entre 600 e 1.450 por mês. O salto vem do Sucesso do Cliente e da Cobrança, que são majoritariamente **ativos**: na amostra, 104 de 120 atendimentos do Sucesso do Cliente e 47 de 60 da Cobrança foram abertos pela equipe, quase sempre com modelo de mensagem oficial (HSM), e **115 desses disparos não tiveram nenhuma resposta do aluno**. Desde maio de 2024 a conta acumula 42.346 atendimentos.

---

## 4. Fluxos por tipo de atendimento

### 4.1 Entrada comum (aluno chama)

Canal principal: WhatsApp oficial do atendimento ao aluno. Desde 06/12 (na amostra), o robô "Menu de atendimento (novo, em teste)" responde: escolha de idioma (1 Português, 2 Español), depois menu de 9 opções (1 Acesso, 2 Certificado, 3 Dúvida clínica, 4 Pagamentos, 5 Eventos, 6 Pós, 7 Reology Map, 8 Quero comprar, 0 Falar com a equipe). Opções 1, 4.1 e 7 respondem sozinhas com passo a passo; as demais transferem. Fora do horário, aviso de "respondemos no próximo dia útil" com o menu.

Na amostra, dos 24 atendimentos que passaram pelo menu, **12 receberam "ainda não recebemos sua escolha"** (o aluno escreveu a dúvida em vez de digitar 1 ou 2) e as respostas automáticas resolveram poucos casos (2 de acesso, 1 de Reology, 1 de troca de cartão). O mais comum foi o aluno digitar "0" e escrever tudo de novo para a pessoa.

Depois da transferência, a analista abre com saudação de apresentação, pede **nome completo e e-mail** (22 vezes na amostra, a pergunta mais repetida) e só então trata o pedido. 124 de 139 atendimentos abertos pelo aluno tiveram pelo menos uma transferência e 23 tiveram duas.

### 4.2 Fluxo por tipo

| Tipo (amostra) | Casos | Como acontece hoje | Quem atende |
|---|---|---|---|
| Pagamento e cobrança | 64 | Cobrança: sequência de modelos HSM de "parcela em aberto" (até 9 disparos em 5 dias no mesmo atendimento); quando o aluno responde, a analista informa as parcelas e orienta pagar pela Hotmart ou por PIX (resposta rápida com dados bancários). Suporte: boleto do mês, boleto não chegou, cartão | Analista de cobrança; Suporte |
| Dúvida clínica e intercorrência | 41 | Robô ou analista pede relato por escrito (dor, febre, idade, procedimento, produto, fotos de antes e depois). A analista reescreve o caso, confirma com o aluno e encaminha à equipe médica; volta com "Segue retorno médico". Sinais de urgência recebem orientação de avaliação presencial na hora. Mensagem padrão diz que o Dr. João responde às segundas, quartas e sextas | Suporte Médico e Suporte |
| Acesso às aulas e plataforma | 39 | Pede nome e e-mail, confere na Hotmart, explica prazo de boleto (até 3 dias úteis) ou liberação; envia passo a passo | Suporte |
| Eventos, presencial e agenda | 12 | Confirmação de presença, local e horário (Sheraton WTC, Elite Experience), links de grupo e de agendamento da mentoria | Sucesso do Cliente (CS de mentoria e eventos) |
| Compra e informação comercial | 9 | Opção 8 do menu cai no departamento Comercial, que não tem usuário de vendas na Digisac. Quando alguém pega, passa "o contato oficial do nosso comercial" | Sem dono definido |
| Reembolso e cancelamento | 7 | Chega pelo Suporte ou pela Cobrança (ex.: cobrança no cartão de curso que o aluno diz não ter comprado); não há resposta-padrão vigente de reembolso | Cobrança e Suporte |
| Certificado | 4 | Resposta rápida pede o desafio final (formulário por produto: FEP, FEB, FEF, FEC); na Pós, documentos (RG, CPF, comprovante, diploma), taxa de emissão e prazo de até 180 dias | CS de certificados e CS da Pós |
| Documentação e matrícula da Pós | 3 | Transferência para a CS da Pós; orientação de prazo caso a caso | CS da Pós |
| Saudação sem pedido ou disparo sem resposta | 111 | Em sua maioria disparos ativos (boas-vindas, convite para comunidade, depoimento, cobrança) que o aluno não respondeu; fechados sem interação | Sucesso do Cliente e Cobrança |

### 4.3 Fluxos ativos (equipe chama)

- **Elite Mentoring:** onboarding com formulários de diagnóstico (inicial, vendas, financeiro), pedido de resposta em até 3 dias, link de agendamento, lembrete no dia, plano de ação, pesquisa de satisfação com certificado do Elite Experience. É o fluxo mais estruturado da amostra.
- **Pós-Graduação:** convite para a comunidade de avisos, acompanhamento de engajamento baixo, pedido de depoimento.
- **Cobrança:** régua de modelos HSM de parcela em aberto, sem regra visível de intervalo ou de parada.
- **Latam:** disparos em espanhol de conteúdo da comunidade pelo mesmo canal.

---

## 5. Respostas-padrão (o que existe e como melhorar)

Inventário: 28 respostas rápidas (4 de 2024, 24 de 2026) e 303 modelos de mensagem oficial (na primeira página de 100: 48 aprovados, 29 rejeitados, 15 em envio). As frases mais repetidas pela equipe na amostra são saudação de apresentação (38 vezes só a versão mais comum), pedido de nome e e-mail (22), "te ajudo em algo mais?" (12) e finalização (5 a 6 variações).

| Resposta-padrão hoje | Problema | Sugestão |
|---|---|---|
| Saudação "me chamo [nome] e faço parte da equipe do Dr. João Pithon. Seja muito bem-vinda" (cerca de 10 variações, uma por analista) | Cada analista tem a sua; algumas assumem "bem-vinda" para todos | Uma saudação única por fila, neutra, já com a pergunta do dado: "Olá, aqui é [nome], do atendimento ao aluno do Dr. João Pithon. Para localizar sua matrícula, me envie o e-mail usado na compra." |
| "Você pode me confirmar seu nome completo e e-mail?" | Pedido repetido depois de o aluno já ter passado pelo robô; atrasa o primeiro retorno útil | O robô pede o e-mail antes de transferir (como já faz na opção Pagamentos); a analista só confirma |
| Respostas rápidas com nomes de quem não está no time (Fernanda, Isa, Roberta, Carol em modelos antigos) e campos "XXX", "[aluno]", "(FULANA)" | Risco de enviar nome errado ou campo vazio ao aluno | Arquivar as de ex-colaboradoras; usar campo variável da Digisac no lugar de "XXX" |
| Resposta rápida de 2024 com endereço e agendamento de clínica | Fora de contexto do atendimento ao aluno | Arquivar |
| "Sua dúvida foi encaminhada para o Dr. João. Ele dedica as segundas, quartas e sextas..." | Prazo depende de dia da semana e não diz quem responde de fato (no CLAUDE.md, quem responde é a equipe médica) | "Sua dúvida foi encaminhada à equipe médica. O retorno sai em até [prazo definido]. Em caso de dor intensa, pele esbranquiçada ou arroxeada, procure avaliação presencial imediatamente." |
| Finalização ("estou finalizando este chamado...", 4 variações) e "finalizar-atendimento" com campanha de depoimentos | Sem pergunta de satisfação; algumas finalizações saem com pedido do aluno ainda aberto | Uma finalização única com a pergunta "Conseguimos resolver? 1 Sim · 2 Não" (vira CSAT) e só depois da confirmação |
| "dados-bancarios" com PIX direto na conta da empresa | Pagamento fora da Hotmart pelo suporte, sem registro de conciliação (ver investigação PIX da Pós) | Manter só se a gestão confirmar que é fluxo oficial, com registro obrigatório do comprovante |
| Certificado: "desafio final" por produto, "prazo de 180 dias", "taxa de R$ 250" | Regra existe só na resposta rápida; a Pós tem regras diferentes ditas na conversa (30 dias, 12 meses, exceção) | Uma resposta oficial por produto, validada pela Head, com prazo e taxa escritos |
| Menu do robô com passo de idioma | 12 de 24 alunos travaram nessa etapa | Começar direto pelo menu em português com a linha "Para español, escriba 2"; aceitar texto livre e cair na pessoa |

Princípio para a base: uma resposta por motivo, com dono, data de revisão e campo variável (padrão KCS, Knowledge-Centered Service, que é a prática de manter respostas curtas e revisadas a partir dos próprios atendimentos).

---

## 6. Prazos por cluster e produto

Mediana (P50) e percentil 90 (P90, o tempo que 9 em cada 10 casos não ultrapassam). "Úteis" = seg a sex, 8h às 18h. Primeira resposta só existe quando o aluno escreveu e alguém respondeu; resolução só para atendimentos fechados.

### 6.1 Por departamento

| Departamento | Amostra | Com 1ª resposta | 1ª resposta P50 (corrida · útil) | 1ª resposta P90 (corrida · útil) | Resolução P50 (corrida · útil) | Resolução P90 (corrida · útil) | Abertos |
|---|---|---|---|---|---|---|---|
| Suporte | 100 | 91 | 14 min · 11 min | 11,5 h · 35 min | 6,2 h · 6,0 h | 20 h · 9,1 h | 15 |
| Sucesso do Cliente | 120 | 24 | 35 min · 5 min | 13,2 h · 2,2 h | 2,5 h · 51 min | 47 h · 9,7 h | 18 |
| Cobrança | 60 | 17 | 31 min · 15 min | 5,2 h · 2,5 h | 2,2 d · 20 h | 4,3 d · 46 h | 8 |
| Comercial | 10 | 7 | 5 min · 5 min | 28 h · 7,9 h | 14,1 d · 4,3 d | 17,3 d · 5,0 d | 5 |
| **Geral** | **290** | **139** | **15 min · 9 min** | **12,3 h · 1,4 h** | **6,0 h · 4,6 h** | **4,3 d · 46 h** | **46** |

### 6.2 Por produto (atendimentos abertos pelo aluno, 139)

| Produto | Casos | 1ª resposta P50 (corrida · útil) | 1ª resposta P90 (corrida · útil) | Resolução P50 (corrida · útil) | Resolução P90 (corrida · útil) |
|---|---|---|---|---|---|
| Eventos presenciais e imersões | 27 | 18 min · 14 min | 12,7 h · 1,3 h | 6,0 h · 5,6 h | 19 h · 8,6 h |
| Vitalício e Combos | 16 | 26 min · 25 min | 10,5 h · 3,2 h | 5,9 h · 5,9 h | 6,4 d · 45 h |
| Pós-Graduação | 13 | 13 min · 9 min | 10,1 h · 45 min | 5,6 h · 5,4 h | 3,1 d · 18,5 h |
| FEP (Preenchimento) | 12 | 1,3 h · 17 min | 12,8 h · 2,3 h | 6,1 h · 6,1 h | 7,9 d · 2,4 d |
| FEB (Toxina) | 10 | 5 min · 4 min | 1,4 h · 35 min | 6,9 h · 6,6 h | 11 h · 8,2 h |
| Elite (Mentoring, Experience, Congress) | 8 | 17 min · 8 min | 1,8 h · 48 min | 6,1 h · 5,8 h | 14,4 d · 4,4 d |
| Low tickets (ebooks, PLX, CTX, CPX), Reology, Bio, FEA | 5 | 10 min a 1,4 h | (poucos casos) | 54 min a 16,7 h | (poucos casos) |
| Produto não identificável | 49 | 16 min · 8 min | 12,9 h · 47 min | 6,8 h · 5,4 h | 2,0 d · 9,4 h |

Com todos os 290 (inclusive ativos), a Elite tem resolução P50 de 45,6 h corridas e P90 de 14,3 dias, porque os atendimentos de mentoria ficam abertos durante a jornada; não é atraso, é o desenho do fluxo.

### 6.3 Por tipo

| Tipo | Casos | 1ª resposta P50 útil | 1ª resposta P90 útil | Resolução P50 útil | Resolução P90 útil |
|---|---|---|---|---|---|
| Dúvida clínica e intercorrência | 41 | 8 min | 1,1 h | 5,8 h | 8,6 h |
| Acesso às aulas | 39 | 9 min | 29 min | 5,9 h | 9,1 h |
| Pagamento e cobrança | 64 | 14 min | 2,8 h | 14,4 h | 46 h |
| Eventos e agenda | 12 | 13 min | 1,4 h | 8,5 h | 4,5 d |
| Compra e informação comercial | 9 | 5 min | 32 min | 3,1 d | 4,5 d |
| Reembolso e cancelamento | 7 | 29 min | 1,7 h | 5,4 h | 23 h |
| Certificado | 4 | 10 min | 37 min | 6,3 h | 8,3 h |
| Documentação da Pós | 3 | 7 min | 1,1 h | 1,3 h | 2,2 h |

Observação: uma análise anterior citou média de 3h19 de primeira resposta. A diferença é de método (média puxada pelas esperas da madrugada e do fim de semana, contra mediana); os dois números são coerentes com a cauda de 12 horas mostrada acima.

---

## 7. Gargalos

1. **Departamento Comercial sem dono.** A opção 8 do menu ("Quero comprar") leva para uma fila onde não há vendedora com usuário na Digisac. Nos 60 dias, 10 atendimentos: 5 seguem abertos, um deles de aluna pedindo link do Vitalício desde 06/12 e outro de aluna sem acesso a um ebook comprado há 4 dias (escolheu a opção errada e ficou parada ali). Venda e acesso perdidos na mesma fila.
2. **Fora do horário vira 11 horas de espera.** 47 de 139 entradas (34%) chegam fora do horário; a mediana de primeira resposta delas é 11,1 h corridas, contra 8 minutos dentro do horário. O aviso automático diz "próximo dia útil" inclusive para dúvida clínica marcada como URGENTE.
3. **Cobrança lenta e com disparo em excesso.** Resolução P50 de 20 h úteis e P90 de 46 h úteis; 43 de 60 atendimentos foram só disparos sem resposta, com casos de 8 a 9 modelos em 5 dias para a mesma pessoa. Disparo repetido sem resposta derruba a qualidade do número oficial no WhatsApp.
4. **Sem medição.** Assunto preenchido em 59 de 290 atendimentos (58 como "Dúvidas"), etiqueta de produto em poucos contatos, produto não identificável em 58% e nenhuma pesquisa de satisfação. Hoje não é possível dizer qual produto gera mais suporte nem se o aluno saiu satisfeito.
5. **Menu novo com atrito.** Metade dos alunos travou na escolha de idioma; as respostas automáticas resolveram poucos casos e o aluno repete a dúvida para a pessoa.
6. **Primeira linha concentrada.** Uma única analista (função cadastrada: Suporte Médico) foi a responsável final por 87 dos 290 atendimentos e por 68 dos 100 do Suporte, cobrindo acesso, pagamento e clínico. Dependência de uma pessoa na porta de entrada.
7. **Transferências em cadeia.** 23 atendimentos com duas transferências; no caso já relatado da Pós (10/12), a aluna passou por três pessoas e recebeu três orientações diferentes de prazo.
8. **Regras da Pós e do certificado na cabeça de quem atende.** Prazo de certificação aparece como "30 dias após concluir", "12 meses após a inscrição na pós" e "podemos abrir exceção", além de relato de promessa de prorrogação feita na venda.
9. **Atendimentos fechados com pedido aberto.** De 244 fechados, 42 terminaram com mensagem do aluno; 27 eram agradecimento (normal) e cerca de 7 eram pedidos reais sem resposta ("o link não abre", "entrei e não liberou", "alguém vai me chamar?").
10. **Indício de resposta colada de ferramenta no clínico.** Em resposta de dúvida técnica aparece "O trecho disponível não apresenta...", linguagem típica de resposta gerada por ferramenta de busca e colada sem edição. Vale revisão da Head e da equipe médica (é indício, não confirmação).

O que funciona bem: primeira resposta em horário comercial (mediana de 9 minutos úteis), coleta estruturada do caso clínico com fotos e sinais de alarme, orientação de segurança correta em casos com dor persistente (encaminhar para avaliação presencial sem esperar o retorno) e o fluxo da Elite Mentoring, que tem etapas, prazos e pesquisa de satisfação.

---

## 8. Perguntas para a Grazi

Escalonamento (não está escrito em nenhuma fonte lida):

1. Quem é o dono da fila **Comercial** na Digisac? A opção 8 do menu deve continuar indo para lá ou para o WhatsApp do comercial?
2. Qual é a matriz de escalonamento: o que a analista resolve sozinha, o que sobe para a Supervisão, para a Head, para o financeiro e para a equipe médica, e em quanto tempo cada nível responde?
3. Reclamação, ameaça de Procon, exposição pública e pedido de reembolso: quem assume e em quanto tempo?
4. Dúvida clínica **urgente** fora do horário ou no fim de semana: existe plantão? Hoje o robô responde "próximo dia útil".
5. A equipe médica tem prazo de retorno? A mensagem "o Dr. João responde às segundas, quartas e sextas" ainda vale?

O que não achei:

6. Metas de prazo (primeira resposta e resolução) por fila. Existem, mesmo informais?
7. Pós e certificado: qual é a regra oficial de prazo (30 dias após concluir, 12 meses após a inscrição) e quem pode abrir exceção? Prazo de 180 dias e taxa de R$ 250 da resposta rápida valem para todos os produtos?
8. Régua de cobrança: quantos disparos, com que intervalo, quando para e quando o acesso é suspenso? O PIX direto na conta da empresa (resposta rápida "dados-bancarios") é fluxo oficial?
9. Respostas-padrão oficiais: existe base fora da Digisac? Podemos arquivar as respostas rápidas de quem não está mais no time?
10. Menu novo (em teste desde 30/11): quem mantém e quando sai do teste?
11. Por que assunto e etiqueta de produto não são preenchidos? Podem virar obrigatórios ao fechar o atendimento?
12. É possível ativar a pesquisa de satisfação ao fechar o atendimento?
13. A primeira linha do Suporte ficar com a analista de Suporte Médico é o desenho pretendido?
14. Quem atende os alunos Latam em espanhol?
15. Existe na Digisac o usuário "Iris IA", responsável por 5 atendimentos do Comercial. Quem criou e qual é o uso previsto?

---

## 9. Recomendações priorizadas

| Prioridade | Ação | Impacto | Esforço | Depende de |
|---|---|---|---|---|
| 1 (esta semana) | Dar dono à fila Comercial e triar os 5 abertos; redirecionar a opção 8 para o comercial | Venda e acesso parados hoje | Baixo | Grazi e Sabrina |
| 1 | Regra "não fechar com pergunta do aluno sem resposta" e conferência diária dos fechados com última mensagem do aluno | Elimina abandono silencioso | Baixo | Supervisão |
| 1 | Caminho de urgência clínica fora do horário no robô (orientação de avaliação presencial imediata e plantão, se houver) | Segurança do paciente | Baixo | Head e equipe médica |
| 2 (até 2 semanas) | Definir metas de prazo por fila. Sugestão para validar: 1ª resposta em até 15 min úteis (Suporte e clínico) e 1 h útil (CS e Cobrança); resolução em 1 dia útil para acesso e certificado, 24 h para clínico, 2 dias úteis para cobrança | Gestão por número | Baixo | Gestão |
| 2 | Assunto obrigatório ao fechar, com lista de 9 motivos (os tipos da seção 4.2) e etiqueta de produto | Mede motivo e produto | Baixo | Supervisão |
| 2 | Ativar pesquisa de satisfação no fechamento ("Conseguimos resolver?") | Primeiro dado de CSAT | Baixo | Head |
| 2 | Ajustar o menu: sem passo de idioma, pedir o e-mail antes de transferir, aceitar texto livre | Menos atrito e menos repetição | Médio | Quem mantém o robô |
| 3 (até 30 dias) | Revisar as 28 respostas rápidas e montar um kit único de cerca de 20 respostas, com dono e data de revisão; arquivar as de ex-colaboradoras | Padrão e menos erro | Médio | Head |
| 3 | Régua de cobrança escrita, com limite de disparos e parada automática após X sem resposta | Protege o número oficial | Médio | Financeiro e Cobrança |
| 3 | Regulamento escrito da Pós e do certificado por produto | Fim das orientações divergentes | Médio | Head |
| 4 | Agente copiloto: sugere a resposta da base para a analista enviar e classifica o motivo | Velocidade e padrão | Alto | Base e metas prontas |

Rastreamento: hoje não há medição fim a fim do atendimento (motivo, produto, satisfação e desfecho). A frente de "registro único de atendimento" entra no plano junto com o assunto obrigatório e a pesquisa de satisfação. Sem métrica, otimização é palpite.

---

Fontes: API da Digisac (atendimentos, mensagens, departamentos, usuários, assuntos, etiquetas, respostas rápidas, modelos e robôs, leitura em 16/12/2026); doc "Equipe CS e Suporte - Funções e Responsabilidades" (Grazi, 10/12); `FEA-cadastro-time-cs-suporte.md`; `FEA-FBI-cs-pos-graduacao-2026-12-11.md`; `FEA-cs-diagnostico-problemas-solucoes-2511.md`; `FEA-cs-suporte-analise-pedido-grazi-2511.md`; histórico do grupo Gestão FEA (caso da Pós de 10/12).

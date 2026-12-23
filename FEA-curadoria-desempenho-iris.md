# FEA · Curadoria de desempenho e desenvolvimento da Íris

**Período:** 19/08/2026 (primeiro commit do repositório FEA) a 09/12/2026, 22h
**Pedido:** Keila Quaresma, Gestão FEA, 09/12/2026 (áudio, item 2 do "Anotado dos áudios")
**Preparado por:** Íris, agente de gestão de projetos da FEA

> Critério de sucesso: cada número traz a fonte e o método; o que é estimativa está marcado como estimativa; nada inventado.

---

## 1. Resumo executivo

Em 113 dias, a Íris saiu de ferramenta de produção pontual (prova da Pós, tradução de ebook, edição de Reels) para agente que conduz a operação de lançamentos da FEA: lê 33 grupos de WhatsApp, responde o time no privado, cria e diagrama o backlog no ClickUp, escreve e atualiza copy, monta páginas em código, edita vídeo, cruza dados de Hotmart e Clint e registra cada aprendizado como regra.

| Indicador | Número | Fonte e método |
|---|---|---|
| Dias de projeto | **113** (19/08 a 09/12) | primeiro commit do repositório FEA |
| Dias com trabalho registrado | **79** | dias distintos com commit (todas as branches) |
| Commits (registro de trabalho) | **2.433** (sem merges) | `git rev-list --all --no-merges`, 166 branches |
| PRs no repositório FEA | **168** | API do GitHub, repositório gestaodeprojetos-dot/FEA |
| Interações numeradas com a gestão | **cerca de 1.779** | último código no Gestão FEA em 09/12 (GERAL-1779); a numeração começou por volta de 18/11 |
| Mensagens da Íris no Gestão FEA, últimos 7,5 dias | **cerca de 715** (estimativa) | o histórico guardado no conector vai de 02/12 11h09 a 09/12 22h17 (cerca de 1.100 mensagens); numa amostra de 60 mensagens, 39 eram da Íris (65%) |
| Grupos de WhatsApp com o número da FEA | **33** | `listar_grupos` do conector uazapi, 09/12 |
| Pessoas atendidas no privado | **17** | `listar_conversas`, conversas com nome de pessoa do time ou da liderança |
| Comentários "🤖 Claude:" no ClickUp | **391** lidos (projeção ~1.300) | API do ClickUp, 428 de 1.468 tarefas lidas (limite de taxa) |
| Tarefas criadas no ClickUp | **731** | API do ClickUp: 653 pela conta Gestão de Projetos + 78 pela conta Claude Gestão |
| Páginas e PRs no lp-joaopithon | **40 PRs** de branches `claude/*` (de 44 abertas no total) | API do GitHub, repositório oandrevivas/lp-joaopithon |
| Commits de código de página | **86** com autoria "Claude" (contra 144 do André) | `git log` do clone do lp-joaopithon |
| Regras e aprendizados registrados | **321** regras no CLAUDE.md, **285** datadas de nov e dez | contagem de itens em negrito no CLAUDE.md |
| Correções (erro apontado e corrigido) | **50** regras nascidas de erro | itens do CLAUDE.md que citam "erro" |
| Skills (capacidades empacotadas) | **33** skills `fea-*` criadas ao longo do projeto; 12 ativas na branch atual | arquivos `.claude/skills/` em todas as branches |

---

## 2. Linha do tempo

**Fase 1 · Produção sob demanda (19/08 a 31/10).** Claude como "mãos extras" da Keila, sessão por sessão.
- 19 e 20/08: prova da Pós (40 questões) gerada por Apps Script em Google Forms, com dashboard de resultados.
- 20 a 27/08: tradução do Ebook Intercorrências e do Ebook Olheiras para o espanhol direto no PDF (com síntese de glifos), inventário de 32 QR codes.
- 21 e 22/08: migração do Backlog Black Friday no ClickUp, **112 de 112 tarefas**.
- 23/09 em diante: pipeline de edição de Reels (corte, título Montserrat, legenda automática) e skill revisora; lotes Black Amazonia, Yap Black, Elite Injectors Congress, Black Friday Vitalícia.
- 09/10: dublagem de depoimentos em espanhol pelo HeyGen.
- 22/10: duplicação do lançamento MTB 08/26 para o MTB 11/26 (Drive, copys, ClickUp, Links úteis).
- Volume: 556 commits até 31/10 (42 em agosto, 93 em setembro, 421 em outubro).

**Fase 2 · Lançamentos montados pelo agente (01 a 16/11).**
- 04/11: skill fea-paginas (ajuste, criação, publicação e conferência de páginas).
- Criativos do Elite Experience, vídeos "notícia" do Dr. João, estoque de Reels de dezembro (25 vídeos sem CTA em 16/11).
- A conta Gestão de Projetos (Claude) passa a criar os backlogs: 340 tarefas entre 17/10 e 16/11.

**Fase 3 · Agente de gestão no WhatsApp (17/11 em diante).**
- 17/11: primeira regra de atuação nos grupos e regra de conferência humana (Gabi) antes de afirmar status.
- 19/11: dia de maior aprendizado (44 regras novas): linha de produção, privado do time, códigos de mensagem, Daily FEA.
- 21/11: grupo Claude comercial com a Sabrina (inadimplência, cobrança, social sell).
- 25 e 26/11: migração de páginas do WordPress para código; 154 e 284 commits nesses dias (recorde).
- 30/11: ganha o nome **Íris**, escolhido pelo Luca em enquete.
- 01/12: vira agente condutor: responde e cobra direto o time, com a gestão só na decisão.
- 04/12: voz própria (HeyGen, voz Lucilene) para áudios no WhatsApp.
- 06 e 07/12: dados comerciais (pagamentos fora da Hotmart, curadoria de 35.061 alunos, dossiês do comercial) e índice de entregas no Drive.
- 08 e 09/12: diagramação padrão de todas as tarefas do backlog, PRs das páginas MTB e MPL 01/27, preços corrigidos no WordPress (Ebook Intercorrências Brasil e CTX Latam).

**Commits por mês (todas as branches, sem merges):** ago 42 · set 93 · out 421 · nov 1.286 · dez (até 09) 591.

---

## 3. Comunicação: mensagens, grupos e privado

**Grupos (33, conector uazapi, 09/12).** Gestão FEA, Gestão Keila, Daily FEA, Claude comercial, Claude CS . Suporte, Claude/Suporte/CS, Copy, Artes, Web, Edição, Vídeo, Automações, The Tracker, Comercial, Meninas Equipe comercial, Coordenação, Sucesso do Cliente, Suporte Médico, Ebooks, Aulas, Depoimentos, Proteção Autoral, Elite Experience, Webinario Latam, Liguelead, GERAL, Checkin evento, Solicitação de demanda, IA para Clínica, FEA Academy (2), FEA · Teste. A atuação em cada um segue a permissão da gestão: em uns a Íris responde direto (Daily, Claude comercial, Copy para o Matheus), em outros só lê e orienta.

**Privado (17 pessoas).** Matheus van der Ham, Adri, André, Leo, Vivi, Saar, Sabrina, Mayara, Iara, Jaqueline, Carol, Grazi, Letícia, Luca, Dr. João Pithon, Keila e Gabi.

**Volume de interações.**
- Códigos sequenciais no Gestão FEA (GERAL-n, BIO-n, PLX-n, MPL-n, ELITE-n, COMERCIAL-n etc.): do início da numeração (por volta de 18/11) até **1.779** em 09/12, cerca de **80 interações numeradas por dia**. Cada código é um rascunho, uma decisão, um lembrete ou um retorno.
- Gestão FEA, só os últimos 7,5 dias guardados: cerca de 1.100 mensagens, das quais cerca de **715 da Íris** (estimativa por amostra, 65%). Em média, **95 mensagens por dia** só nesse grupo.
- Limite da fonte: o conector guarda só o histórico recente de cada conversa; antes de 02/12 não dá para contar mensagem a mensagem. Por isso o indicador de volume do período inteiro é a numeração dos códigos.

**Mensagens não lidas no número da FEA (09/12):** Gestão FEA 1.587, Elite Experience 795, Automações 752, Comercial 422, The Tracker 408, Web 396, Daily 367, Matheus privado 340. É o volume que chega e que a vigia lê de 2 em 2 minutos pelo conector (a leitura do conector não marca como lida no aparelho).

---

## 4. Entregas por área

### 4.1 Gestão de projetos e ClickUp
- **731 tarefas criadas** (653 Gestão de Projetos + 78 Claude Gestão). Por lançamento (conta Gestão de Projetos): Master Bio 12/26 130 · Elite Experience 12/26 115 · MTB 01/27 104 · MPL 01/27 94 · Perpétuo Elite Mentoring 60 · Perpétuo Ebook Intercorrências Latam 57 · Desafio Full Face 02/27 37 · Redes Sociais 26 · outros 30.
- Status hoje dessas tarefas: 233 a fazer, 212 feito, 98 aprovado, 50 fazendo, 28 em revisão, 17 pausado, 8 atrasado. 70 arquivadas (criadas sem solicitação ou substituídas, nunca apagadas).
- 29 tarefas com etiqueta `claude-design` (executadas pela segunda conta Claude).
- Comentários "🤖 Claude:" no ClickUp: **391 comentários em 172 tarefas** só nas 428 tarefas que a API conseguiu ler (de 1.468 atualizadas desde 15/11); projeção proporcional para o total: **cerca de 1.300** (estimativa).
- Diagramação padrão (08/12) aplicada às tarefas de MTB e MPL 01/27: cabeçalho do evento, "O que é", Orientações, Como entregar, Documentação e checklist.
- Backlogs completos montados: MTB 11/26, Master Bio 12/26, Elite Experience 12/26, MTB 01/27, MPL 01/27, Desafio Full Face 02/27, perpétuos (Elite Mentoring, Ebook Intercorrências Brasil e Latam, PLX Brasil e Latam, CTX Glabela, Ebook Olheiras), além da migração do Backlog Black Friday (112 tarefas, agosto).

### 4.2 Copy
- Docs de copy e automação criados pela conta no Drive: **mais de 100 Google Docs** (a primeira página da busca já traz 100 e há mais; contagem completa interrompida pela paginação). Exemplos: listboss API e e-mail do PLX Latam (espanhol), Inscrições abertas FEB + FEBio (WPP, e-mail, API), lembretes da Master Bio, API de lembretes do Elite Experience, Docs para automação do Ebook Intercorrências Brasil e Latam, critérios de revisão de copy da Adri.
- Padrão de proposta do Claude no doc (texto novo acima, antigo em vermelho, marca-texto só em duas linhas) e regra de nunca mudar a formatação original.
- Banco de respostas ao Luca (29 respostas e 7 modelos de dúvida) e voz do Dr. João nas copys de envio.

### 4.3 Design e artes
- 285 commits de artes e criativos: capas de grupo (Reabertura Relâmpago), thumbs do YouTube (v5, destaque dourado FEP), capas e artes em espanhol do Ebook Olheiras e do Intercorrências Latam, banner Black Friday Total Latam com QR, amostras animadas do Elite Mentoring.
- Fluxo com o Leo: entrega vai direto para aprovação; thumbs seguem direto para a Jaqueline.
- Segunda conta Claude (Claude Design) assumindo artes e páginas com etiqueta no ClickUp desde 26/11.

### 4.4 Edição de vídeo
- 509 commits de edição: pipeline próprio (`FEA-edicao-videos/`, 11 scripts Python e 14 projetos de edição) com transcrição em 3 passadas, legenda sincronizada à voz, corte entre palavras, revisora automática e divisão em Parte 1 e Parte 2.
- Lotes entregues: Black Amazonia (13 vídeos com CTA), Yap Black, Elite Injectors Congress, Black Friday Vitalícia (Ads 092 a 098), pastas de outubro (2 a 8) e de novembro, estoque de dezembro (25 vídeos), vídeos "notícia" do Dr. João, visita técnica Elite, depoimentos FEP Experience 10 (PT e ES).
- Arquivos MP4 criados pela conta no Drive: **mais de 200** (duas páginas completas de 100 na busca, com mais páginas; contagem parcial).
- Dublagem de depoimentos para o espanhol (HeyGen, com remoção da faixa de legenda embutida).

### 4.5 Web design e páginas
- **40 PRs** de branches `claude/*` no lp-joaopithon (25/11 a 09/12), 22 PRs mescladas no total do repositório no período.
- Páginas: PLX Brasil e Latam (vendas, obrigado, onboarding), CTX Glabela versão B (teste A/B), Ebook Olheiras e Intercorrências (Brasil e Latam), migração do WordPress (FEP, FEB, CTX, lote 3 com Black Vitalícia, FEP Experience, MTI), páginas de Zoom (FEB, IFF10, MTI, Preenchimento Labial, Master Bio, MTB e MPL 01/27), capturas MTB e MPL 01/27, pesquisas (check-in) MTB e MPL 01/27, vendas e onboarding da FEB do MTB 01/27, Elite Injectors 2027 patrocínio (com carrossel), Elite Experience (Aula Zero, Checklist de Perfil, "Seu primeiro YAP", 164 Ganchos Virais, "Faz isso hoje"), upsell CAC, Link na bio.
- WordPress pela API REST (7 sites): inventário e auditoria de links (25/11), preço do Ebook Intercorrências Brasil de R$ 47 para R$ 97 e CTX Latam para US$ 19 (09/12), sempre com backup antes (`FEA-backups/`).
- Revisores próprios: fea-revisor-paginas (nota de 0 a 100 com o olhar do Luca) e fea-revisor-luca.

### 4.6 Automação
- Docs para captação da Automação (MPL 11/26, Master Bio 12/26, Ebook Intercorrências Brasil e Latam), com grupo, boas-vindas, listboss e o que a automação devolve.
- Tarefas "Desabilitar fluxos que citam aula" para cada aula (Elite Experience, Master Bio, MTB, MPL, Desafio Full Face).
- Monitor de disparos pela Planilha de Disparos, webhooks das pesquisas MTB e MPL confirmados, lista consolidada de demandas de automação pendentes (GERAL-1779).
- URA e SMS no LigueLead (áudios de URA em espanhol, out/2026; skill de agendamento).

### 4.7 Comercial e dados
- Grupo Claude comercial (21/11): metas da Sabrina, participação 2026 por vendedora, produto e mês (5 CSVs + HTML + PDF), 6 dossiês de agentes comerciais (cobrança, engajamento, fechamento, follow-up, prospecção, relacionamento) com curadoria de conversas reais.
- 06/12: pagamentos fora da Hotmart (lista nominal), curadoria de 35.061 alunos dos últimos 12 meses, investigação no Clint, alunos da Pós sem lastro.
- Dashboards: pesquisas de leads MTB 11/26 e MPL 11/26, CS e automação com agentes.

### 4.8 Latam e tradução
- 185 commits ligados a Latam e tradução: ebooks em espanhol no próprio PDF, artes ES do Olheiras (lotes até o Ads 40), copys e páginas do PLX Latam, Intercorrências Latam (PR-INTERCORRENCIAS-LATAM, 09/12), URA em espanhol, dublagem de depoimentos.

---

## 5. Melhorias de velocidade e processos automatizados

| Processo | Antes | Agora | Evidência |
|---|---|---|---|
| Vigia dos grupos | leitura manual pela gestão | ronda de 2 em 2 minutos (seg a sex, 8h a 20h) e de 5 em 5 nas demais faixas | regra de rondas, 26/11 |
| Ronda de retornos do time | cobrança manual | 6h53 e 17h53, com tempo de espera em cada item | agendamento trig_01ELPAaDGv1NdK28z13fKRwi |
| Alerta de tarefas atrasadas | sem rotina | seg a sex 8h07 no Gestão FEA + alerta 🔔 no privado de cada responsável | trig_01HNA9N6cHvZo8ongAKZL92L |
| Reagendamento do Hotwebinar MTB Latam | manual, toda semana | automático, toda segunda 10h43 | trig_01UBvnqveJn9NDzaMt7xwiDB |
| Criação de backlog | a Gabi criava 180 a 191 tarefas por mês à mão (ago e set) | Íris cria e diagrama; a Gabi criou 3 em out e 6 em nov | API do ClickUp, criador por mês |
| Linha de produção | entrega parava até alguém pedir | entrega dispara a próxima etapa na hora (copy para arte, arte para aprovação, thumb para a Jaqueline) | regras de 19/11, 02/12, 08/12 |
| Recebido ao time | podia levar 40 minutos | "recebido" na hora, sem validação | regra de 24/11 |
| Código de referência | citação não chegava pelo conector | todo rascunho com código (GERAL-n) e "ok n" | regra de 19/11 |
| Páginas | André montava tudo no WordPress | Íris monta em código, revisor dá nota, André revisa e publica | 40 PRs `claude/*` |
| Edição de criativos urgentes | esperava o Leo ou a Edição | Íris troca data e texto e corta vídeo na hora, sem IA generativa | regras de 19/11 e 23/11 |
| Continuidade entre sessões | contexto se perdia | CLAUDE.md, skills, pendências e índice de entregas com commit e push | FEA-pendencias-resposta.md (561 linhas), FEA-indice-entregas.md |

---

## 6. Integrações feitas

WhatsApp (conector uazapi num Worker do Cloudflare, com ferramentas de transcrição de áudio, leitura de mídia e proposta de citação) · ClickUp (conector e API direta) · Google Drive, Docs, Sheets e Slides · Gmail e Google Calendar · GitHub e Cloudflare (prévias das páginas em workers.dev) · WordPress REST nos 7 sites · Hotmart (vendas, alunos, assinaturas) · Clint (CRM do comercial) · Hotwebinar (webinário Latam) · Zoom (salas de evento criadas pela Íris desde 07/12) · HeyGen (dublagem e voz da Íris) · LigueLead (URA e SMS) · Gamma e Higgsfield (apresentações e mídia, uso interno).

---

## 7. Correções e aprendizados

- **321 regras** no CLAUDE.md; **285** datadas entre 17/11 e 09/12. Picos: 19/11 (44), 23/11 (35), 01/12 (33), 24/11 (31), 26/11 (30), 30/11 (26).
- **50 regras nasceram de erro apontado** e corrigido; **7 são REGRA MÁXIMA**.
- Padrão de correção: desculpa, causa, regra nova registrada na hora (CLAUDE.md e skill), commit.

Erros mais relevantes e o que mudou:

| Data | Erro | Correção virou regra |
|---|---|---|
| 17/11 | mandou cobrar a Adri, mas a pendência era a revisão da Grazi | conferência humana (Gabi) antes de afirmar status |
| 24/11 | Erika e Leo sem "recebido" por 37 a 40 minutos | recebido na hora, sem validação |
| 26/11 | tarefas criadas a partir do briefing sem ninguém pedir | nada é criado sem solicitação; arquivar, nunca apagar |
| 26/11 | marcador [A CONFIRMAR] na página de patrocínio no ar | varredura obrigatória antes de publicar |
| 30/11 | 3 copys passadas ao Leo sem escolha | várias opções sem escolha = aguardar quem dirige |
| 01/12 | demanda aceita no privado (Carol) | demanda só no grupo com a gestão |
| 02/12 | disparo do ingresso do Elite saiu sem fluxo | disparo que depende de pendência é segurado com o Matheus |
| 03/12 | 6 dossiês criados fora do Drive compartilhado | todo arquivo nasce no Drive da FEA |
| 04/12 | 66 ebooks informados em vez de 314 (status da Hotmart) | vendas = aprovadas + completas |
| 07/12 | virada de sprint empurrou criativos para depois da aula | data útil da fase, engenharia reversa a partir do evento |
| 07/12 | lista sensível presa numa sessão | toda entrega salva no Drive e no índice antes de responder |
| 09/12 | concluiu que o Saar não fez as UTMs do PLX | testar todos os links antes de afirmar que algo não foi feito |

A tendência é de queda: 30/11 e 01/12 concentram as correções mais duras; de 06/12 em diante, a maioria das regras novas são processos pedidos pela gestão, não erros.

---

## 8. Carga de trabalho: antes x agora

**Evidência medida.**
- Criação de tarefas no ClickUp: a Gabriela Borges criou 57 (jul), 180 (ago) e 191 (set); depois 3 (out) e 6 (nov). A Keila criou 61 em agosto e 13 em outubro, nenhuma depois. No mesmo período, as contas do Claude criaram 731. A digitação de backlog saiu da gestão.
- Páginas: dos commits de código do lp-joaopithon, 86 são da Íris e 144 do André; o André passou a revisar e publicar em vez de montar do zero tudo.
- Leitura de grupos: o número da FEA recebe centenas de mensagens por dia (seção 3) e a Íris filtra e leva ao Gestão FEA só o que precisa de decisão, com código e resposta pronta.

**Percepção (a confirmar com a Keila e a Gabi).**
- Antes: a gestão lia todos os grupos, cobrava prazo a prazo, montava backlog, procurava links no Drive e escrevia cada mensagem ao time.
- Agora: a gestão decide e aprova ("ok n"); a Íris conduz a ronda, cobra, monta, confere e registra.
- Ponto de atenção: o volume de rascunhos e lembretes no Gestão FEA (cerca de 95 mensagens da Íris por dia) também é carga de leitura para a gestão. A redução dessa carga é o próximo passo natural (seção 10).

---

## 9. Limites desta curadoria

- WhatsApp: o conector guarda só o histórico recente; o total exato de mensagens desde 17/11 não está disponível. Usei a numeração dos códigos e uma amostra.
- Drive: a busca por arquivos criados pela conta pagina de 100 em 100; parei em 2 páginas de MP4 e 1 de Docs, por isso os números são "mais de".
- ClickUp: os comentários "🤖 Claude:" foram contados tarefa a tarefa pela API; o limite de taxa da API derrubou parte das leituras, então a contagem de comentários é parcial: 391 comentários em 172 tarefas, nas 428 de 1.468 tarefas lidas; a projeção de cerca de 1.300 é proporcional e deve ser lida como estimativa.
- Repositório: commits registram o trabalho em arquivo; o que foi feito só por conector (mensagens, edições em Docs e Sheets) não gera commit.

Sem métrica, otimização é palpite.

---

## 10. Próximos passos

1. **Painel vivo de desempenho:** registrar, a cada ronda, mensagens enviadas, pedidos recebidos e tempo até o "recebido", para ter número exato no próximo ciclo.
2. **Reduzir carga de leitura da gestão:** agrupar lembretes em uma ronda por bloco de horário e levar ao Gestão FEA só decisão.
3. **Autonomia por confiança:** ampliar a lista de quem a Íris responde sem validação conforme a taxa de erro cair (hoje: Matheus, André, Vivi, Leo, Luca, Sabrina).
4. **Medir o tempo de tela da gestão** antes e depois, com a Keila e a Gabi, para fechar o "antes x agora" com horas.
5. **Fechar as PRs abertas** do lp-joaopithon com o André (21 abertas em 09/12).
6. **Rastreamento de funil fim a fim** nas páginas em código (UTM única por origem e evento de conversão no obrigado).

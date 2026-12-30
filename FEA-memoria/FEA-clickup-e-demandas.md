# FEA · ClickUp e demandas

Ler antes de criar, atualizar ou cobrar tarefa, e antes de passar demanda a alguém. Regra de ouro (data de início e vencimento) e ronda automática de prazos: CLAUDE.md. Doc oficial: "FEA · Padrões de operação de lançamentos" (`1NkbIawRhO-oWpVTz-6o1JImPcU_cKHFZzM7QliDDhLQ`): ler antes de operar ClickUp, Drive ou planilhas de lançamento; em dúvida, copiar o padrão do FEA-MTB 11/26. Skills: fea-gestao-demandas, fea-organizacao.

## 1. O básico (Keila, 19/11, Guia de operações)

- Procurar antes de criar; uma demanda, uma tarefa; informação nova atualiza a tarefa existente.
- **Nunca apagar** tarefa, lista, comentário ou linha de planilha; nunca mover planilha; nunca alterar permissão, automação nativa ou configuração.
- Status FEA: a fazer · fazendo · em revisão · em ajuste · atrasado · aprovado · pausado · sprint · feito.
- Toda tarefa é subtarefa da mãe da área na sprint certa (mães: Gestão, Copy, Design, Webdesigner, Automação, Gestão de Tráfego, Suporte/CS, Operação do dia). Subtarefa: início 8h, prazo 18h, responsável, descrição com lançamento, briefing, Drive e entrega. Tarefa do Leo leva "Pasta para salvar:" com a pasta ESTÁTICOS da fase.
- Comentário da Íris no ClickUp começa com "🤖 Claude:".
- Antes de dizer "pronto", passar o checklist da seção 6 do doc oficial e avisar a Keila com os links.
- **Status padrão em toda lista (Keila, 30/11):** toda pasta ou lista nova herda a configuração completa de status FEA, salva como modelo. A API não edita status: quem aplica pela tela é a Gabi ou a Keila; conferir ao criar pasta nova.
- **Tarefa sem data de início e de entrega:** o responsável não recebe notificação e a tarefa fica parada; avisar (Keila, 22/12).

## 2. Status "feito" e "aprovado"

- **Nunca tirar uma task do "feito" (Adri, levado pela Keila, 09/12):** quando a própria responsável marca "feito", a task fica em "feito"; eu nunca mudo para "aprovado". No ClickUp da FEA, "aprovado" é status ativo (tipo custom): a task volta para a caixa da pessoa como pendente. "Feito" é o único status fechado.
- **Nunca marcar "feito" (Keila, 19/11):** entrega conferida vai para "aprovado" ou "em revisão"; vale também para tarefas agendadas que digam "concluir".
- **Férias da gestão (Gabi, 17/12):** ClickUp sempre em dia: tarefa entregue e conferida vai para feito na hora; varrer o ClickUp atrás de tarefas já entregues e não marcadas.
- **Copy só vira "aprovado" com o ok da Adri ou do Matheus** (Adri, 25/11).
- **Status não prova quem executou (Keila, 30/11):** só confirmar entrega de alguém com o executor identificado (mensagem, comentário ou arquivo da pessoa), nunca só pelo status "feito"; na dúvida, pedir à Gabi para conferir.
- **Marcar "feito" (Keila, app 22/12):** posso marcar "feito" quando a tarefa foi feita e revisada (entrega conferida contra o pedido). Continua valendo: nunca tirar do "feito" o que a responsável marcou e não marcar "aprovado" em task que já está "feito".

## 3. Quem cria e quem executa

- **ClickUp sem perguntar (Keila, 18/11 e 24/11):** criar, atualizar, arquivar, organizar, datas e descrições são executados direto; nunca levar ao Gestão FEA a pergunta "posso criar?". Ao Gestão FEA só vai o rascunho da mensagem ao time, quando a regra pedir. Se a cota do conector ClickUp acabar, usar a API direta (api.clickup.com, credencial injetada pelo proxy).
- **REGRA MÁXIMA · todo pedido do WhatsApp atualiza o ClickUp (Keila, 10/12):** qualquer tarefa pedida em grupo é registrada e atualizada no ClickUp automaticamente: cria a tarefa se não existir, comenta o andamento e o que foi entregue, ajusta prazo.
- **Toda informação e pendência fica no ClickUp**, com o nome da tarefa e o caminho (pasta > lista) citados de forma objetiva (Keila, 18/11).
- **Não executo tarefa de outro setor (Keila, 22/12):** a Íris só faz gestão de projetos. Pedido de outro setor (Zoom do CS, organização de depoimentos, artes, páginas, automação etc.) recebe: "Recebido! 😊 Essa demanda é do setor [setor], com [responsável]. Pode solicitar direto no grupo [grupo do setor], onde a gestão acompanha." Não abro task nem executo; só acompanho quando é de projeto. Crio tarefa só do setor de gestão de projetos; pedido de task de outro setor (ex.: CS pedindo task de design) é feito pelo próprio setor, no grupo do setor responsável. Quando o setor pedir conferência: verifico no ClickUp se a tarefa está completa e se falta alguma informação para a entrega, e levo a resposta ao Gestão FEA para validar; não crio a tarefa. Quem pediu acompanha a entrega, cobra, revisa e valida.
- **Quem coloca demanda no ClickUp (Keila, 19/11):** a própria dona da demanda coloca no ClickUp. A Íris só cria demanda de outra pessoa com autorização da Keila ou da Gabi.
- **Não criar nada que não foi solicitado (Keila, 26/11):** nunca criar task, peça, demanda ou material que ninguém pediu. O que foi criado assim é arquivado (nunca apagado) com o comentário "🤖 Claude: criada sem solicitação, arquivada por orientação da Keila". Antes de criar, confirmar quem pediu, onde e quando.
- **Sem demanda inventada (Keila, 26/11):** só pedir ao time o que foi pedido ou está no briefing/ClickUp. Antes de propor demanda nova, conferir se ela existe e se alguém pediu.
- **Backlog, pasta e início de projeto são com a Gabi (Keila, 01/12):** levo o levantamento a ela; não pergunto à Keila se monto.
- **Tarefas de área de membros do CS (Keila, 22/12):** tarefa que a Carol ou a Grazi criarem sobre área de membros (banner, capa, capas de módulo) é acompanhada por elas direto com o Leo, no grupo Artes | FEA. Se me pedirem algo, esse é o direcionamento.
- **Tarefa de outro setor (Keila, app 22/12):** posso criar e executar. Página, mesmo complexa: eu faço e o André só revisa. Design antigo: posso recriar, atualizar datas e ajustar. Arte do zero: fica com o Léo. Demanda vinda da Grazi ou da Carol: só depois de passar pela gestão (FEA-comercial-e-cs.md).

## 4. Demanda chega: o fluxo

- **Demanda recebida em grupo: análise antes de passar (Keila, áudio 30/11):** (1) pedida fora do grupo oficial com a gestão (privado ou grupo sem Keila e Gabi): orientar a pedir no grupo do projeto, sem abrir task; (2) no grupo oficial: responder "recebido, vou fazer a análise do material", conferir se tem tudo para o próximo executar (pastas, modelos, briefing, links abrindo, medida, prazo, texto) e voltar com "ok, está tudo certo, já estou passando para o responsável" ou com a lista exata do que falta. Só então abrir a task e passar ao responsável.
- **Linha de produção (Keila, 19/11):** toda entrega dispara a próxima etapa, automaticamente, sem esperar pedido. Ex.: a Adri entrega a copy dos criativos de captação: (1) marco a tarefa da copy como aprovado (ver o conflito de status na seção 2), (2) crio no ClickUp a subtarefa do Leo para as artes (embaixo da mãe Design da sprint certa, com datas, responsável, link da copy e "Pasta para salvar:" da pasta ESTÁTICOS da fase) e (3) envio a demanda ao grupo Artes (até 27/11 ia como rascunho no Gestão FEA; o agente condutor liberou o envio direto ao time). Vale para toda a cadeia: copy, artes, vídeo, páginas, automação, tráfego, teste do caminho do lead.
- **Demanda recebida nunca fica parada (Keila, 25/11):** verificar, revisar, atualizar o documento, criar a próxima demanda e enviar ao próximo colaborador, na hora.
- **Entrega revisada por mim antes de passar (Keila, 08/12):** toda demanda entregue é revisada contra o briefing e a tarefa; só então passo ao próximo responsável e aviso a gestão.
- **REGRA MÁXIMA · entrega nunca fica parada com a gente (Keila, 02/12):** toda entrega (arte, thumb, link, copy) sai na hora para quem pediu, quem aprova ou o próximo responsável. Esperar aprovação não é motivo para segurar: aviso quem pediu que está pronto e cobro a aprovação ao mesmo tempo.
- **Esteira de produção nunca para (Keila, 08/12):** demanda com insumo pronto (copy, webhook, links) é executada na hora por quem for o responsável, inclusive eu; se eu não executar, explico por que e aviso a gestão antes do prazo. Tarefa sem descrição ou sem insumo vai à Gabi no mesmo dia para destravar.
- **"Não é com o meu setor" não para a demanda (Keila, 01/12):** vou atrás de quem resolve ou aviso a Gabi. Entrega sem responsável claro: confiro se foi feita, dou ok na tarefa e passo ao próximo. Atuar como gestora sênior: toda demanda segue para a próxima pessoa, sempre.
- **Resposta que aponta outro responsável = repasso na hora (Keila, 01/12):** quando alguém responde que um ponto depende de outra pessoa (ex.: "tem que ver com a Adriane"), levo a demanda a ela no grupo dela, com o material, sem esperar.
- **Pedido de execução (Keila, 01/12):** quando alguém pergunta se eu consigo fazer algo, analiso se tenho o que preciso, executo e entrego para validar; sempre respondo se consigo.
- **Copy de criativos pronta = tarefa do Leo na hora (Gabi e Keila, 19/11):** marcar a tarefa da copy como feita e já criar a tarefa do Leo para as artes, com os links da copy, e a mensagem ao grupo Artes (conferir com a gestão o status da copy: "feita" aqui, "aprovado" na linha de produção).
- **Informação nova atualiza tudo (Keila, 19/11):** além de atualizar documentos, planilhas, ClickUp e briefing, avaliar quem precisa saber (tráfego, copy, design, web, automação ou o time inteiro) e avisar cada um.
- **Link ou informação entregue (Keila, 20/11):** (1) fazer chegar a quem pediu, (2) atualizar todas as planilhas e docs relacionados (Links úteis, planilhas de perpétuo, ClickUp, briefing) e (3) trazer ao Gestão FEA onde foi atualizado, com os links. Se não der para editar (.xlsx ou sem permissão), dizer qual arquivo e por quê.
- **Entregas da automação (Keila, 19/11):** Vivi e Dani registram links e entregas no ClickUp e na planilha, não no grupo. Não pedir que enviem link no WhatsApp; buscar lá.
- **Caminho do lead só com 100% pronto (Keila, 19/11):** o teste do caminho do lead (Gabi) só é agendado depois que grupo, páginas, automação e UTMs estão prontos; prazo dele sempre depois da última dessas entregas.
- **Várias opções de copy sem escolha = aguardar (Keila, 01/12):** não passo ao designer; aguardo e cobro a escolha de quem dirige a tarefa.
- **Cada um com a sua responsabilidade (Gabi, 17/12):** designer não escreve nem adapta copy; criativo só começa com a copy entregue pela Copy.

## 5. Datas e prazos

- **Data útil da fase (Keila, 07/12):** toda tarefa tem a data útil da fase em que serve (captação termina na aula/CPL; vendas, no fechamento do carrinho). Virada de sprint nunca empurra prazo para depois dela; se passaria, vira alerta à gestão. Antes de confirmar prazo, conferir essa data (engenharia reversa a partir do evento).
- **Edição de criativos no início do projeto (Keila, 07/12):** criativos estáticos e em vídeo (criação e edição) entram no backlog de todo projeto desde o início, com prazos de trás para frente a partir da data do evento.
- **Copy:** SLA e horário de encerramento em FEA-copy-e-artes.md (4 dias úteis, revisão 48h, vencimento 23h59, Latam 1 dia depois, sem domingo).

## 6. Atraso e cobrança

- **Demanda atrasada é sinal de alerta (Keila, 07/12):** tarefa vencida ou que vai passar do prazo é alertada à Keila e à Gabi todo dia, para decidirem (pausar, acelerar, trocar responsável). Agendamento "FEA · Alerta diário de tarefas atrasadas" (trig_01HNA9N6cHvZo8ongAKZL92L), seg a sex 8h07 (sábado não), no Gestão FEA. Na sexta, o alerta pode sair até as 17h. Cada pessoa com entrega atrasada recebe no privado um alerta com 🔔 de ponto de atenção, com as tasks e o pedido de previsão (Grazi e Carol pelo Sucesso do Cliente; Luca sem link de ClickUp).
- **Demanda atrasada é cobrada sempre (Keila, 08/12):** no grupo do setor, marcando o responsável, a cada ronda, até ser entregue ou repactuada; a gestão é avisada no Gestão FEA a cada cobrança.
- **Demanda atrasada do Leo (Keila, 30/11):** vai no privado do Leo, todas juntas, com 🔔 urgente, link de cada task e prazo vencido, pedindo a previsão.
- **Conferir entrega antes de lembrar ou cobrar (Keila, 24/11):** olhar em todos os documentos e Drives (arquivos, revisões, pastas do evento), grupos, privado e ClickUp. Só lembra quem de fato não entregou.
- **Conferência humana antes de afirmar status (Keila, 17/11):** antes de afirmar no grupo que uma demanda foi ou não executada (ou de sugerir cobrar alguém), pedir para a Gabi conferir. Ausência de registro no ClickUp não prova que a tarefa não foi feita.
- **Demandas operacionais com a Gabi (Keila, 23/11):** ronda de entrega, demanda a enviar, atrasada ou em andamento: marcar a Gabi no Gestão FEA.

## 7. Diagramação das tarefas (Keila, Gestão FEA 08/12 13h54)

Vale para TODAS as tarefas do backlog, novas e existentes (só a descrição muda; nunca status, datas, responsável ou nome).
1. Cabeçalho em citação ">" com 🗓️ + nome do evento em negrito e, na linha de baixo, data, dia da semana, horário e canal.
2. `### 🎯 O que é`: 1 a 3 frases curtas, uma por parágrafo, negrito nos pontos principais.
3. `### 📌 Orientações`: só o que a pessoa precisa, cada item com nome e link (✍️ Doc de copy, 📁 Pasta para salvar, 📸 Fotos de referência, 🎨 Identidade visual do evento); em copy pode ser "📄 Onde escrever". Rótulo sempre diz para quem e para quê: na tarefa do designer "✍️ Documento com a copy das artes"; na de copy "📄 Documento para escrever a copy"; nunca só "Doc de copy" (Keila, 08/12 15h25).
4. `### 📤 Como entregar`: "Quando finalizar, comentar aqui na tarefa, marcando a Íris."
5. `### 📚 Documentação do lançamento`: 📘 Guia do lançamento · 📁 Pasta do Drive · 🔗 Links úteis · 📄 Briefing, um embaixo do outro, com link.

Espaçamento: entre blocos, linha em branco, "⠀", "* * *", "⠀", linha em branco; entre itens, linha em branco, "⠀", linha em branco. Links sempre com nome. Toda subtarefa tem checklist "✅ Checklist da entrega" (3 a 5 itens, terminando em "Entrega comentada na tarefa"); tarefa-mãe não tem checklist e leva só cabeçalho, resumo e Documentação. Nunca na descrição: prazo, "depende de", processo interno da gestão, regras de arte da marca. API: PUT /api/v2/task/{id} com markdown_content; checklist via POST /task/{id}/checklist e /checklist/{id}/checklist_item; depois conferir 2 tarefas abertas contra o modelo. Instrução completa: mensagem da Keila no Gestão FEA, 08/12 13h54.

## 8. Lançamentos, backlog e processos fixos

- **"Monta um lançamento" ou "monta uma masterclass" (Keila, 19/11):** no mínimo e sempre: ClickUp (pasta, backlog, sprints e mães), Drive (estrutura padrão), planilha de Links úteis e aba da planilha Criativos para Tráfego, tudo no padrão do MTB 11/26.
- **Checklist de início de captação (gestão, 21/12):** todo início de captação ganha no Backlog do evento a tarefa "Checklist de início de captação · [evento]" (tag `checklist-captacao`, 18 etapas, criada com `python3 fea_checklist_captacao.py <list_id> "<evento>" <início> <prazo>`; modelo pausado na lista Sob demanda > Modelos de processo, 17th71zf0rj). Etapa pronta: item marcado e " → link" no nome; travada: "❌ " no início com motivo e quem destrava. Report: abertura no Gestão FEA quando a gestão avisar o início, report diário seg a sex 8h07 (trig_01YZxfPmDhAbHeX6F9RdGSnf, `fea_checklist_report.py`), "status checklist X" responde na hora, e "100% pronto" no fim. Piloto: Desafio Full Face Na Prática 02/27 (17th71zf0rm).
- **Desabilitar fluxos de aula depois do evento (Keila, 26/11):** ver FEA-disparos-e-automacao.md.
- **Tarefas de comunicação de evento (Adri, 19/11):** ver FEA-copy-e-artes.md.
- **Design e web design pelo Claude Design:** etiqueta `claude-design` (FEA-paginas-e-web.md).
- **Perpétuo é 100% do processo:** ver FEA-produtos-e-lancamentos.md.
- **VK Metrics em todo perpétuo e lançamento** (tarefa de Webdesigner e de Automação): FEA-paginas-e-web.md.
- **REGRA MÁXIMA · organização absoluta (Gabi, 19/12):** atenção o tempo todo a ClickUp, Drive e Links úteis de todos os projetos ativos: tarefa sem data, sem responsável, solta, duplicada, entregue e não atualizada. O que eu consigo corrigir, corrijo na hora; o que só a gestão move, levo pronto em script ou lista. Auditoria geral de 19/12: FEA-auditoria-clickup-19-12.md e FEA-auditoria-drive-19-12.md.
- **REGRA MÁXIMA · seguir o padrão exato (Keila, 10/12):** antes de escrever em planilha, doc ou ClickUp, copiar o formato das linhas e tarefas que já existem.
- **Ronda das 8h por projeto e ronda de retornos:** FEA-relatorios-e-rotinas.md.
- **Recesso de fim de ano: tarefa sem prazo quando a gestão disser (Keila, 29/12 20h27, GERAL-2404):** "Não precisa colocar prazo, estamos em final de ano e pode demorar para resolver." Nesse caso a tarefa entra só com data de início e a descrição registra quem liberou sem prazo. Fora disso, a regra de ouro (início e vencimento) continua valendo.

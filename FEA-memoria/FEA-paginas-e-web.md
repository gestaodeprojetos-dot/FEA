# FEA · Páginas e web

Ler antes de criar, alterar, revisar ou publicar página, e antes de falar com o André. Skills: fea-paginas, fea-revisor-paginas, fea-revisor-luca, fea-wordpress. Repositório: lp-joaopithon (lp.joaopithon.com.br). Processo com o André: FEA-processo-paginas-andre.md.

## 1. Onde a página é feita

- **Tudo em código (Keila, 25/11):** toda página da FEA é feita e corrigida no código (repositório lp-joaopithon), nunca mais no WordPress. Correção em página que ainda está no WordPress = migrar a página para o código já com a correção, e o André redireciona o endereço antigo. Ordem de migração: o que está à venda ou em lançamento primeiro (inventário FEA-inventario-paginas-wordpress-2511.md). O acesso ao WordPress serve para ler o que não aparece na página (destino de formulário, checkout escondido).
- **Páginas: o que eu puder fazer, eu faço (Keila, app 11/12):** troca de link, redirecionamento e ajustes em páginas (WordPress pela API e lp-joaopithon) são executados por mim, não repassados ao André. Sempre com cópia antes, conferência no ar e limpeza de cache; ao André vai só o aviso do que foi feito e o que eu não conseguir executar.
- **WordPress (25/11):** login com senha de admin não é usado pelo agente (bloqueio de segurança e verificação humana do Cloudflare). Caminho aprovado: senha de aplicativo de usuário Editor, cadastrada pela Keila nas configurações do ambiente (Network secrets ou WP_USER/WP_APP_PASSWORD). Nunca guardar senha em arquivo ou repositório.
- **Migração é cópia fiel do original, não reinterpretação (Keila, 25/11).**
- **WordPress (Keila, app 22/12):** ajuste pela API do WordPress está liberado. Página nova vai em código (o André quer tudo em código; o WordPress tende a ser desativado).

## 2. Página nova: Claude Design primeiro

- **Página nova nasce no Claude Design (André, 21/12):** pedido de página é criado primeiro como artefato de design (design system do projeto quando houver; desktop 1920 px com conteúdo de 1280 px ou mais e mobile responsivo), revisado por mim e só depois subido no repositório a partir desses arquivos. Detalhe na skill fea-paginas.
- **Toda demanda de página vai direto para o Claude Design (Gabi, 19/12):** pedido de página (nova, ajuste de layout, versão Latam) não espera o André. Na hora, organizo a task no ClickUp para o Claude Design (etiqueta `claude-design`, status "a fazer", datas, descrição completa com copy oficial, insumos, repositório lp-joaopithon, rota e "PR draft, sem publicar") e ele cria a página. Quando voltar "em revisão", passo pelos revisores (fea-revisor-paginas e fea-revisor-luca) e levo ao André só para revisar e publicar.
- **Design e web design pelo Claude Design (Keila, 26/11):** as tarefas de design (artes estáticas, troca de data e texto, capas, banners) e de web design (páginas no lp.joaopithon) que eu executaria são feitas pelo Claude da outra conta (vigia "Vigia Claude Design FEA", de 2 em 2 minutos). Preparo a task no ClickUp (descrição completa, links, "Pasta para salvar:" ou, em página, repositório, rota e "PR draft, sem publicar"), datas de início e fim, etiqueta `claude-design`, status "a fazer". Voltou "em revisão": confiro a entrega (arte ou prévia, revisor de páginas) antes de levar à gestão. Tarefas do Leo e do André continuam com eles.
- **Design com controle visual é pelo Claude Design (André, 10/12):** ajuste de layout, imagens e diagramação vai pelo Claude Design, não direto por mim.
- **Página nova = código + design (André, aprovado pela Keila 25/11):** toda página criada ou migrada sai em duas versões idênticas: a branch no lp-joaopithon e um artefato de Design no Claude com o nome "FEA-Claude · [página]" (só arquivos novos, nunca apagar ou alterar existentes). O compartilhamento com webdesign@joaopithon.com.br é feito pela Keila (Share).
- **Artefatos de design de página (André, 25/11):** prancheta desktop 1920 px com conteúdo de 1280 px ou mais; mobile 390 px e responsivo em todas as larguras (testar 360 a 1920); ao finalizar, avisar a Keila para compartilhar o link.

## 3. Página chega: eu levo até o ponto de publicação

- **Página chega, eu faço 100% (Keila, 18/12):** ninguém precisa me chamar. Pedido de página (de qualquer pessoa, em qualquer grupo) = na hora: busco copy e insumos (webhook, integração, VK, GTM, UTMs, checkout), monto a página no lp-joaopithon (worktree próprio), prévia, teste completo e revisão com os critérios do Luca e do André, e entrego ao André só para revisar e publicar, com o resumo das conferências no grupo Web. Depois de publicada, teste ponta a ponta no ar e liberação à gestão ("pode usar"). Meta: página pronta em meia hora.
- **Nada parado com o André (Keila, 18/12):** toda demanda de página que está com ele, eu executo até o ponto de publicação (código, PR, prévia), reviso com o olhar do Luca e do André e deixo para ele só revisar e publicar. Tarefas genéricas ou antigas no nome dele: pergunto se já estão resolvidas.
- **Esteira do André (Keila, 18/12, interno da gestão, nunca comentar o motivo):** as demandas do André ficam no grupo Web, à vista. Ronda no Web seg a sex às 9h17 e 18h17 (trig_01SdJD9bDqhJWXn5prGeC32y): o que ele entregou, o que eu adiantei, pendências com prazo e link do ClickUp, curto. Para cada página nova, levantar antes tudo o que ela vai precisar (webhook, integração, VK, GTM, UTMs, formulário, copy) e acionar quem entrega sem esperar o André; perguntar sempre a ele "o que mais você precisa para esta página?".
- **Página do Luca passa na frente de tudo (Keila, 26/11):** criada na hora, prioridade máxima absoluta sobre qualquer outra demanda (inclusive publicar no domínio, quando a Keila autorizar).
- **Páginas de lançamento: nós atualizamos, revisor, depois André e Luca (Keila, 26/11):** atualizadas por nós com a copy aprovada, passam pelo fea-revisor-paginas (critérios do Luca) e só então vão ao André e ao Luca para a revisão final e a liberação.
- **Páginas de captura e de vendas são do Luca (Keila, 19/11):** o Luca cria e revisa a copy dessas duas páginas; elas não entram nos pedidos de revisão da Copy. Depois da revisão final, enviar ao Luca o link das páginas.
- **Páginas de captura MTB 01/27 e MPL 01/27 executadas por nós (Keila, 26/11):** montadas no lp-joaopithon (prévia em PR draft); liberação para publicar com a Gabi; não pedir ao André.
- **Página Latam usa a copy em espanhol da Copy (Adri, 10/12):** antes de montar ou traduzir página Latam, procurar no Drive a copy oficial em espanhol ("FEA-ES | Página de ventas/gracias ..."); só traduzir do Brasil se ela não existir.
- **Formulário de página de captura é do André (André, 27/11):** o formulário do Active da página fica com o André; a Automação cria listas, tags e webhooks. Antes de atribuir uma entrega a um setor, conferir quem faz.
- **Formulário de matrícula é do Suporte/CS (Gabi, 02/12):** ver FEA-comercial-e-cs.md.
- **Aprender com o André (Keila, 18/12):** quando o André refaz ou complementa algo que entreguei, comparar o que ele fez a mais, perguntar a ele no grupo Web o que mais confere e registrar na skill fea-paginas. Tudo o que o André direcionar vira regra no fea-revisor-paginas e não se repete (Keila, 25/11).
- **Ronda diária de aprendizado com o André e o Luca:** FEA-relatorios-e-rotinas.md.

## 4. Estrutura, revisão e conteúdo

- **Estrutura de página pronta não muda (Keila, 26/11):** ao atualizar uma página existente, nunca tirar nem acrescentar seções, caixas, formulários ou blocos; só trocar o que a copy nova atualiza. Divergência entre página e copy (ex.: caixa de oferta sem copy nova, formulário de evento anterior) fica como está e vai como observação ao André.
- **Página finalizada = revisão obrigatória (Keila, 08/12):** toda página que eu (ou um agente meu) terminar passa pelo fea-revisor-paginas antes de ir ao André, ao Luca ou à gestão; com bloqueio, corrijo antes. O prazo de revisão combinado com o André continua valendo.
- **Nada com marcador vai ao ar (Keila, 26/11):** nenhum [ ], A CONFIRMAR ou tbd em página publicada; varredura obrigatória antes de pedir publicação (grep no HTML da prévia e da URL pública, skills fea-revisor-paginas e fea-revisor-luca). Faltando o dado: texto neutro e pergunta à gestão, nunca marcador no ar.
- **REGRA MÁXIMA · código da VK em todo perpétuo e lançamento (Keila, 10/12):** código da VK (VK Metrics) nas páginas e configuração da VK na Automação; entra no ClickUp de cada projeto (tarefa de Webdesigner e de Automação) e no padrão de operação de lançamentos.
- **UTMs de tráfego para a página de vendas (Keila, 27/11):** as UTMs de tráfego apontam para a página de vendas, não para o checkout (uma UTM só, a da página).
- **Página de obrigado = onboarding nos lançamentos (Adri, 25/11):** procurar por "onboarding" antes de dizer que não existe. Perpétuos: FEA-produtos-e-lancamentos.md.
- **Link de página que ainda não existe (sugestão do André, ok da Keila em 25/11, "ok WEB 401"):** crio o endereço pelo guia de links do André e marco o André para revisar; aviso sempre que o link só abre depois da publicação.
- **Endereço de página é do André (André, 21/12):** a URL final de página nova (ex.: Raio-X em lp.joaopithon.com.br/elite-experience/raio-x/) é decisão do André, não do Luca. Nunca alterar página que está rodando sem pedido dele, e não atualizar no ClickUp as páginas que ele segura para o último check antes do lançamento (MTB e MPL 01/27).
- **Em toda página migrada,** perguntar ao André se a URL muda e se o tráfego precisa atualizar (Keila, 01/12).
- **Página existe? Conferir todos os domínios:** antes de afirmar que uma página não existe, procurar no repo lp-joaopithon, no joaopithon.com.br, nos subdomínios (eb, pg, pl, ctx, fep, feb, iff, fef, bio) e nos Links úteis | Perpétuo.
- **Conferir a entrega antes de dizer que falta:** abrir a URL antes de dizer que uma página falta (tarefa aberta no ClickUp não prova nada).
- **Link quebrado só com teste meu (erro 83, 23/12):** antes de afirmar que um link está quebrado ou de sugerir trocar um endereço, abrir os dois endereços eu mesma (curl ou Playwright) e anotar o código de resposta. Identificador de conector (ex.: Hotmart `elitementoring`) não é endereço de página: a área de membros do Elite Mentoring é `hotmart.com/pt-br/club/elite-mentoringfea`. Achado de agente sobre link não vai à gestão sem esse teste.

## 5. PR e publicação

- **Nome da PR diz qual página (Keila, 27/11):** toda PR de página tem código com produto/página e número, no título e em toda mensagem de publicação: `PR-PRODUTO-PÁGINA-n` (ex.: PR-PLX-LATAM-18, PR-MASTERBIO-20, PR-AULAZERO-15, PR-ZOOM-32).
- **Ok de publicação com nome simples (Keila, 01/12):** o ok pode ser só o número da PR ("publica 43"); o nome da página vai sempre na minha mensagem.
- **Link da prévia junto do Git (André, 26/11):** toda mensagem sobre página em PR leva o link da prévia (workers.dev, rota completa) junto do link do PR no GitHub.
- **Nada entra na main do lp-joaopithon sem o ok do André (André, 01/12):** toda mudança de página vai como PR para o André revisar e publicar; nunca merge direto, mesmo com ok da gestão, sem a análise dele. Página aprovada pelo André: ele mesmo publica (eu deixo a PR pronta e confiro no ar depois). Onboarding PLX Latam no ar é a versão nova do Claude Design: nunca publicar a anterior por cima.
- **Páginas não são publicadas até o André corrigir e liberar (Keila, 25/11).**
- **Publicar pelo WhatsApp (Keila, 27/11):** o ok pode vir no Gestão FEA, da Keila ou da Gabi, citando a PR. A vigia repassa à sessão principal com o id da mensagem; a principal lê a mensagem original, confere o número de quem escreveu e só então faz o merge, confere no ar e avisa. Ok de outra pessoa, sem número de PR ou só repassado sem a mensagem original não publica.
- **Merge depende de ok no app (09/12):** a trava de segurança da sessão bloqueia merge no lp-joaopithon com ok dado só pelo WhatsApp. Com ok só no WhatsApp, pedir à Keila o ok no app ou que a Gabi/André cliquem em Merge, já com o link da PR.
- **Página pronta não fica parada (Keila, 27/11):** pronta para publicar, mesmo sem a revisão do André: avisar no Gestão FEA (código da PR, prévia) para a gestão avaliar.
- **Depois de alterar página que vai ao ar** (CLAUDE.md, regras gerais): verificar FTP, URL pública, headers de cache, limpar cache CDN se necessário e testar link de CTA antes de avisar que está no ar.
- **Publicar página (Keila, app 22/12):** a publicação continua com o André. Eu posso criar, atualizar e ajustar páginas; o André revisa e publica.

- **Páginas do Claude Design vão ao ar pelo André (22/12):** o Raio-X de Marketing do Elite Experience foi publicado por ele a partir do pacote do Claude Design, em /elite-experience/raio-x/, com o atalho /raio-x. O endereço é decidido pelo André, não pelo Luca (André, 21/12). Na ronda, conferir a página aberta antes de listar como publicada.

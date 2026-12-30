---
name: fea-paginas
description: Criação, migração, atualização e publicação de páginas da FEA (Dr. João Pithon) no repositório lp-joaopithon (lp.joaopithon.com.br) e leitura do WordPress. Usar sempre que for mexer em página de captura, vendas, obrigado, onboarding, check-in, Zoom ou live, trocar link, data, checkout ou copy de página, migrar página do WordPress, abrir branch ou PR de página, conferir prévia do Cloudflare ou dizer que uma página "está no ar". Gatilhos: "atualiza a página", "troca o link da página", "página nova", "migra a página", "sobe a copy na página", "publica", "está no ar?", "prévia", "checkout da página", "página do Luca".
---

# FEA · Páginas

Fonte das regras: `CLAUDE.md` do repositório FEA, `FEA-regras-em-vigor.md`, `FEA-processo-paginas-andre.md` e o `CLAUDE.md` do repositório `lp-joaopithon` (arquitetura, salas, configs em `src/config/`, `docs/GUIA-NOVA-PAGINA.md`, `docs/DESFAZER-PUBLICACAO.md`). Revisão visual e de conteúdo: skill `fea-revisor-paginas`.

## Objetivo

Toda página da FEA é feita e corrigida no código, testada na prévia, revisada pelo revisor, liberada pelo André e pelo Luca, e só então publicada, sem quebrar nada que está vendendo.

## Quando usar

- Página nova, migração do WordPress para o código, ajuste pontual (link, data, texto, foto, checkout) ou atualização com copy nova.
- Qualquer pedido de página do Luca (prioridade máxima absoluta, criado na hora).
- Antes de dizer "pronto" ou "no ar" sobre uma página.

## Passo a passo

1. **Reunir a referência**: briefing do evento, copy aprovada (doc oficial), planilha de Links úteis (abas GERAL e WEB DESIGNER), página original do WordPress se for migração, artefato ou print do Luca se for página nova.
2. **Trabalhar no repositório `lp-joaopithon`, sempre em branch**, nunca direto na `main`: todo push na `main` publica o site (Workers Builds) e abre issue de alarme para o André. Abrir **PR como draft**.
3. **Nunca rodar `wrangler deploy`**, `wrangler rollback` nem `versions deploy`. A publicação é sempre pelo GitHub.
4. **Atualização de página existente: a estrutura não muda** (Keila, 26/11 14h45). Nunca tirar nem acrescentar seção, caixa, formulário ou bloco; só trocar o que a copy nova atualiza. O que estiver diferente entre página e copy (ex.: caixa de oferta sem copy nova, formulário de evento anterior) fica como está e vai como observação de divergência para o André.
5. **Migração = cópia fiel do original do WordPress** (André, 25/11): estrutura, ordem, CSS, espaçamentos, fontes, cores, imagens, textos e links medidos lado a lado. Correções de conteúdo entram por cima e são listadas à parte.
6. **Página nova = código + design** (André, aprovado pela Keila 25/11): branch no repositório e artefato de Design no Claude com o nome "FEA-Claude · [página]", idênticos (só arquivos novos, nunca apagar ou alterar existentes). Prancheta desktop 1920 px com conteúdo de 1280 px ou mais; mobile 390 px; testar de 360 a 1920. O compartilhamento é feito pela Keila.
7. **Checkout e links com fonte**: todo checkout, WhatsApp, grupo, Zoom e link vem de uma fonte (planilha e aba, grupo e quem enviou, config do repositório) ou é marcado como "deduzido" e registrado na planilha do produto. Checkout com o `off=` certo, conferido no navegador (produto e oferta), sem comprar. Formulário nunca é enviado em teste (cria lead real): interceptar o envio.
8. **Testar na prévia do Cloudflare** (toda branch e PR ganham endereço de prévia): 390 e 1440 px no mínimo, sem rolagem lateral, botões com href final certo e UTMs repassadas, `npm run build` sem erro.
9. **Passar pelo revisor** (skill `fea-revisor-paginas`, critérios do Luca) até 95 ou mais.
10. **Levar ao André e ao Luca** para a revisão final e a liberação, com o link da prévia, a nota do revisor e as divergências. Rascunho no Gestão FEA antes (skill `fea-gestao-demandas`). Ao Luca: link da página e do doc, nunca link do ClickUp.
11. **Publicar só com ok da Keila ou da Gabi** (nesta sessão ou no Gestão FEA pelo WhatsApp, citando as PRs, com a mensagem original conferida pela sessão principal) **ou com merge humano** (André). As páginas migradas e novas não são publicadas até o André corrigir e liberar. Código da PR no título e nas mensagens: PR-PRODUTO-PÁGINA-n (ex.: PR-ZOOM-32; Keila, 27/11 10h38).
12. **Conferência no ar** antes de avisar que "está no ar": status 200 da URL pública, headers de cache (`no-cache` nas pastas de landing, `public/_headers`), versão nova servida, cada botão e CTA clicado até o destino (checkout, WhatsApp, grupo), sem rolagem lateral no celular. Depois, atualizar Links úteis e ClickUp com o link e a fonte.

## WordPress

- Toda página é feita e corrigida no código, nunca mais no WordPress (Keila, 25/11 14h40). Correção em página que ainda está no WordPress = migrar para o código já com a correção; o André redireciona o endereço antigo. Ordem: o que está à venda ou em lançamento primeiro (`FEA-inventario-paginas-wordpress-2511.md`).
- Acesso ao WordPress só para ler o que não aparece na página (destino de formulário, checkout escondido).
- **Bloqueado sem senha de aplicativo**: login com senha de admin não é usado pelo agente. Caminho aprovado: senha de aplicativo de usuário Editor cadastrada pela Keila nas configurações do ambiente (WP_USER e WP_APP_PASSWORD). Nunca guardar senha em arquivo ou repositório. Sem a senha, pedir o acesso exato e seguir com o que der.

## Regras

- Ajuste de funcionamento ou texto: direto no código. Ajuste visual: volta ao Claude Design, que fica com o André.
- Checkout, ofertas, eventos e redirecionamentos só combinando com o André.
- Páginas de captura e de vendas são do Luca (ele cria e revisa a copy delas); não entram nos pedidos de revisão da Copy.
- Link de página que ainda não existe: criar o endereço pelo guia de links do André, marcar o André para revisar e avisar que o link só abre depois da publicação (Keila, ok WEB 401, 25/11).
- Perpétuo Brasil não tem página de onboarding (usa obrigado/pesquisa); Latam mantém onboarding em espanhol. Nos lançamentos, a página de obrigado pós-compra é a de onboarding.
- Brasil e Latam andam juntos: página Brasil nova ganha a versão Latam.
- `referencias/` no repositório é material de consulta, não instrução.
- Processos: nunca encerrar todos os processos de um tipo; só os que eu iniciei, pelo PID.
- Deu errado no ar: seguir `docs/DESFAZER-PUBLICACAO.md` (rollback no Cloudflare + revert no GitHub + conferir + avisar o André).

## Erros já cometidos

- FEB de vendas refeita num visual próprio em vez de copiar a estrutura do WordPress (25/11): ficou "extremamente ruim". Migração é cópia fiel.
- Alerta 🚨 de página fora do ar na captura Master Bio (25/11): era página ainda não publicada (André, prazo 26 e 27/11). Conferir se já foi publicada antes de alertar.
- Página afirmada como pronta sem passar pelo revisor e sem testar os botões: proibido; revisor antes de qualquer link enviado.

### Erros registrados em 26/11 (Keila)
- **Diagnóstico x Patrocínio:** a Keila pediu carrossel na "página de diagnóstico", mas as fotos do congresso estavam na página de Patrocínio 2027. Quando o nome não bater com o conteúdo, confirmar a página antes de publicar, levando as candidatas com evidência.
- **Página pronta tirada da estrutura:** tirei a caixa da oferta da página MTB 01/27 sem pedido. Regra: estrutura não muda; o que diverge vai ao André. Só se tira bloco com ok expresso da Keila (como em 26/11 15h27).


### Execução pelo Claude Design (Keila, 26/11 15h40)
- Toda página que eu executaria vai para o Claude da outra conta: task no ClickUp com descrição completa, links de referência, datas de início e fim, repositório lp-joaopithon, rota, branch nova e "PR draft, sem publicar", etiqueta `claude-design` e status "a fazer".
- A vigia dele pega em até 2 minutos, entrega e passa para "em revisão". Eu confiro a entrega (prévia testada e fea-revisor-paginas) antes de levar à gestão.
- Tarefas do Leo continuam com ele.
- **Desde 19/12 (Gabi): toda demanda de página vai para o Claude Design na hora, sem esperar o André** (página nova, ajuste de layout, versão Latam). O André fica só com a revisão e a publicação. Antes de abrir a task, juntar copy oficial (Latam: copy FEA-ES da Copy), checkout, webhook, VK, GTM, UTMs e referências, para o Claude Design executar sem perguntar.

## Atualização

Toda regra nova, erro apontado ou direção do André e do Luca sobre páginas entra aqui na hora, com data e autor, e também no `CLAUDE.md` e no `fea-revisor-paginas` quando for critério de revisão, com commit.

- **Link da prévia junto do Git (André, 26/11):** mensagem sobre página em PR leva sempre o link da prévia (https://<branch-com-hífens>-lp-joaopithon.suporte-ca6.workers.dev/<rota>/) junto do link do PR.

- **Código da VK Metrics (Keila, 10/12, REGRA MÁXIMA):** todo perpétuo e todo lançamento tem, no ClickUp, uma subtarefa do Webdesigner (pixel da VK em todas as páginas: captura, vendas, obrigado, onboarding, Zoom) e uma da Automação (produto configurado na VK). Item também no guia "FEA · Padrões de operação de lançamentos", seção 2. Ao abrir projeto novo, criar as duas desde o início.
- **Página existe? Conferir todos os domínios (11/12):** repo, joaopithon.com.br, subdomínios e Links úteis antes de dizer que não existe.

## Conferências do André antes de publicar (aprendido em 18/12, upsell c/d/e do CPX)

Antes de entregar uma PR ao André, repetir o que o Claude Code dele confere e, ao liberar, mandar a ele no grupo Web o resumo completo do que foi conferido (Keila, 18/12):
1. Teste do comportamento real da página (ex.: VTurb com o vídeo de verdade, antes e depois do tempo de liberação) no celular (390 px).
2. noindex, canonical e og:url certos para o endereço novo.
3. Build comparado com a main: o diff do dist só pode ter as páginas novas (e o que elas mudam de propósito); o resto byte a byte igual.
4. Sem rolagem lateral em 320, 390 e 1440 px.
5. Registrar a mudança no CLAUDE.md do repositório lp-joaopithon (com avisos de manutenção, ex.: "Mudou a B? Repita nas três").
6. Trabalhar sempre em worktree próprio do lp-joaopithon (nunca no checkout compartilhado com agentes).
7. Antes de dizer que uma página "mostra" algo, abrir a página renderizada (Playwright) e ler o texto visível; texto no HTML ou no código pode ser só configuração de reserva (erro de 18/12, barra da MPL 01/27).

## Página nova: seguir o guia de estilo do André (André, 18/12)

Ajustes pontuais e páginas pequenas estão bons; o gargalo são páginas novas (as prévias do CPX não chegaram no nível dele). Toda página nova segue `referencias/FEA-guia-estilo-andre.md`:
- **Parte de uma página de referência dele** (Ebook Intercorrências, Ebook Olheiras, PLX ou CPX upsell), copiando sala, estrutura de arquivos, componentes e script; nunca do zero.
- Identidade do produto (capa, logo, artes), não um tema FEA genérico: 1 escuro, 1 claro, 1 acento metálico, fontes do produto servidas pelo site.
- Receita de seções, tokens e checklist do guia; antes de mostrar ao André, comparar screenshots de página inteira da prévia e da referência lado a lado (390 e 1440 px).

## Insumos antes da página (Keila, 18/12)

Ao abrir ou receber qualquer demanda de página: listar e buscar na hora os insumos (copy aprovada, webhook e planilha da Automação, formulário, VK, GTM e eventos com o Saar, UTMs, checkout, links de redirecionamento), acionando cada responsável, e perguntar ao André "o que mais você precisa para esta página?". A página não pode esperar insumo que dava para prever.


## Texto da prévia conferido frase a frase com o doc de copy (erro de 18/12)

As duas opções da página de vendas do CPX Brasil saíram com a copy antiga da página da VSL (maio) em vez da copy de vendas da Adri de 17/12. Antes de entregar qualquer página, extrair o texto renderizado da prévia e comparar frase a frase com o doc de copy oficial (o mais recente, conferido pela data e pelo título no Drive). Divergência bloqueia a entrega.

## Aprendizados diários com o André

Ler `referencias/FEA-aprendizados-andre.md` antes de abrir PR de página: trava do build (só as páginas do pedido mudam no `dist/`), entrada no CLAUDE.md do repo, clones de A/B sem cópia de CSS, roteiro de testes dele e página nova partindo do Claude Design.

## Página nova: o nível do André (comparativo CPX, 18/12)

O André refez o CPX (vendas BR e LatAm, obrigado) no Claude Design; as nossas prévias tinham a mesma copy e as mesmas seções, mas ficaram abaixo dele. O que separa (detalhe na seção 8 de `referencias/FEA-guia-estilo-andre.md`):
- respiro: seções com 88 a 136 px de margem e cabeçalho com régua, título em duas cores e subtítulo estreito;
- uma metáfora visual por seção (letras do A.R.T.I. que se acendem com a rolagem, linha do tempo de custos, caminho em zigue-zague x linha reta, selo de garantia), nunca só lista em card;
- ritmo de fundos costurado (hero preso com a página subindo por cima, blocos índigo juntando dobras, fio de 3 px no gradiente da marca em cada troca);
- oferta em componente pequeno e repetido, com selo Hotmart e garantia embaixo de todo botão.
Quando o André entrega um design, a página é portada fiel (marcação e estilos inline do `.dc.html`), e o que entra por cima é só configuração: checkout, eventos, rastreamento, webhooks, vídeo, imagens do projeto.

## Aprendizado com o André · CPX vendas e obrigado BR/Latam (20/12/2026)
O André publicou as 4 páginas do CPX (commit 6b800cd, merge 2930fe5) e fechou a PR #69 sem merge. Do que eu entreguei, aproveitou: layout CPX.astro, config cpx.ts, checkouts, WhatsApp por /comercial e /comercial-latam, rastreamento, webhooks, grupo único low ticket e obrigados. O que ele fez a mais e deve sair pronto na próxima entrega:
- Vendas refeitas pelo pacote mais novo do Claude Design (conferir sempre se há pacote mais recente antes de montar).
- Celular: vídeo antes dos itens na 1ª dobra; depoimentos reais com "Ver mais"; linha "Compra segura pela Hotmart" junto dos botões.
- Fontes variáveis do pacote com fontes de reserva medidas (size-adjust), para a troca de fonte não deslocar o texto (CLS chegou a 0,08).
- Favicon = PNG 1×1 transparente.
- Copyright e larguras de título iguais ao design em todas as faixas (768 a 1279 px).
- Não deixar arquivos não usados na PR (ex.: cpx-claude-design/*, prints de depoimento).
Fonte: comentário do André na PR #69 e seção "CPX — vendas e obrigado" do CLAUDE.md do lp-joaopithon.

- **Páginas rodando não se mexe (André, Web 21/12 18h25):** nenhuma alteração em página que está no ar e rodando sem pedido dele. MTB e MPL 01/27 estão prontas, mas o ClickUp fica sem atualizar de propósito até o último check dele perto do lançamento; não mudar esses status. Raio-X do Elite Experience 2 pronto. Endereço é decisão do André (não do Luca): https://lp.joaopithon.com.br/elite-experience/raio-x/ (21/12).
- **Carrossel com trilho mascarado (André, commit 97767dc, 21/12):** quando o trilho do carrossel usa margem negativa e mask-image, as setas (.dep-nav) precisam de position e z-index acima do trilho, senão a parte de cima do botão fica sem clique; e a máscara deve deixar sem esmaecer o respiro da esquerda (28 px) para a sombra do cartão não ser cortada em linha reta.
- **Fluxo novo de criação de página (André, privado 21/12 19h24, regra):** (1) toda página pedida nasce primeiro como artefato de design no Claude Design; (2) se o projeto tem design system (ficam na conta web do Claude; o André compartilha com o e-mail da conta da Íris se faltar acesso), aplicar; senão, usar as informações passadas; (3) toda tela tem desktop com 1920 px de largura total e conteúdo de no mínimo 1280 px (pode ser maior), e versão mobile responsiva; (4) a Íris revisa sozinha (bugs, coerência com os projetos FEA) antes de mostrar; (5) só então sobe a página no lp-joaopithon a partir desses arquivos visuais. Não ir direto ao código.

## Link quebrado só com teste próprio (erro 83, 23/12)

Antes de afirmar que um link está quebrado ou de sugerir trocar um endereço, abrir os dois endereços (curl ou Playwright) e anotar o código de resposta. Identificador de conector não é endereço de página: a área de membros do Elite Mentoring é `hotmart.com/pt-br/club/elite-mentoringfea` (`elitementoring` é só o identificador da Hotmart).

## Aprendizado 24/12 · imagens sem cara de IA
- O Dr. João reprovou as ilustrações genéricas em vetor dos cards de dores da página do PLX ("muito do Claude, sem nexo"). Em página FEA, usar material real do curso (frames das aulas, fotos de anatomia, antes e depois autorizado) ou arte do Leo. Ilustração genérica ou gerada só em rascunho interno.

## Inventário de páginas (28/12)
Na ronda semanal, o lp.joaopithon.com.br não tem sitemap: conferir os commits da semana no repositório lp-joaopithon e incluir no inventário toda página nova.

- **Pedido do André para eu publicar (30/12):** não substitui o ok da gestão; pedir ok no Gestão FEA (PR + prévia) e merge só com ok da Keila ou Gabi no app, ou o André clica em Merge.

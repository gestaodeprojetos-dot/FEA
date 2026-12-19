# FEA · Mapa da página de diagnóstico do Elite Mentoring

Levantamento de 16/12/2026 para o André, só leitura (nada foi alterado, publicado ou enviado).
Página: https://lp.joaopithon.com.br/elite-mentoring/diagnostico/

Fontes conferidas: HTML no ar (baixado hoje), código do repositório lp-joaopithon (main em `5704185`), branch da PR #60, HTML da aplicação no Google Apps Script (aberto hoje, público), CLAUDE.md do repositório e as tarefas do ClickUp [Ajustes na página de diagnóstico da Elite Mentoring (pedido do Luca)](https://app.clickup.com/t/17th71zacjy) e [Elite Mentoring · Ajustes no diagnóstico: tirar o logo, subir a imagem e "Sessão estratégica gratuita"](https://app.clickup.com/t/17th71zb282).

---

## (a) O que a página é hoje

**A página de captura já é código, no repositório lp-joaopithon (Astro), e é ela que está no ar.** O HTML servido em lp.joaopithon.com.br bate com o build do repo (mesmas classes `dg-root v2 rt-c rt-d`, mesmo script `/_astro/index.astro_astro_type_script_...js`, mesmos 6 botões com `data-aplicacao`). Não é WordPress nem página do Claude Design hospedada à parte.

O que **não** está em código no repo é a **aplicação de 10 perguntas**: ela roda num Web App do Google Apps Script, fora do repositório, numa conta do domínio **thetrinity.com.br** (agência do Saar). A página só leva a pessoa até lá.

Então, na prática, existem dois blocos:

| Bloco | Onde está | Quem controla |
|---|---|---|
| Página de captura `/elite-mentoring/diagnostico/` | repo lp-joaopithon (Astro), no ar | nós (PR + André publica) |
| Páginas de obrigado `/aprovado/` e `/nao-aprovado/` | repo, no ar (status 200), **mas ninguém chega nelas** | nós |
| Página `/obrigado/?resultado=...` | só na PR #60 (aberta, sem merge); no ar dá **404** | nós |
| Aplicação de 10 perguntas, regra de aprovação e gravação dos dados | Google Apps Script (`script.google.com/macros/s/AKfycbxx.../exec`) | dono do Apps Script (The Trinity) |

Se o pedido "recriar como página via código" for **trazer a aplicação para dentro do nosso código** (formulário nativo na página, sem Apps Script), esse é o trabalho real: a captura já está pronta em código. Ver a dúvida 1 no item (f).

### Arquivos no repositório

- Rota: `src/pages/elite-mentoring/diagnostico/index.astro` (+ `aprovado/index.astro` e `nao-aprovado/index.astro`).
- Sala (layout): `src/layouts/EliteDiagnostico.astro`. Sala própria de propósito: não usar a `EliteMentoring.astro`, que puxa o CSS inteiro da página de vendas, o rodapé "A pré-matrícula do congresso não é reembolsável." e a VK de vendas.
- Peças: `src/components/elite-diagnostico/` (Topo, OProblema, ODiagnostico, Prova, QuemE, ParaQuemE, ComoFunciona, Perguntas, Vagas, RodapeDiagnostico, Obrigado, Botao, Selo, Logo, Icone + icones.ts).
- Dados: `src/config/elite-diagnostico.ts` (URL da aplicação, parâmetros repassados, WhatsApp, nomes dos eventos, rodapé).
- Interações: `src/scripts/elite-diagnostico.js`.
- CSS: `src/styles/elite-diagnostico.css` e `src/styles/elite-diagnostico-obrigado.css`.
- Imagens: `src/assets/elite-diagnostico/`. Fontes: `src/assets/fonts/elite/` (Canela Deck **Trial** e Galano Grotesque).
- Documentação detalhada (versões V1, V2, V2.1, V2.2, testes): seção "Elite Mentoring, diagnóstico de vendas gratuito" do `CLAUDE.md` do repo.

### Seções da página (ordem no ar)

1. **Topo**: faixa "Sessão estratégica gratuita" + selo "Diagnóstico de vendas gratuito para profissionais da Harmonização Facial · Só com aprovação"; foto do Dr. João Pithon com paciente (uma foto para desktop, outra para celular); título, subtítulo, botão "Quero o meu diagnóstico" e microtexto "Aplicação de 2 minutos · Só 10 diagnósticos por semana"; seta para a próxima seção. **Sem logo no topo** (pedido do Luca, página "velada"; a logo ficou só no rodapé e nas páginas de obrigado).
2. **O problema** (`#o-problema`).
3. **O diagnóstico**: 4 blocos (Atrair, Converter, Entregar, Plano de ação) + botão.
4. **Prova**: números (52.754 alunos, 44 países, +7.000 ml, +30 mi visualizações, 100% de conversão), prints de alcance, 3 depoimentos + botão "Quero ser a próxima".
5. **Quem é** (Dr. João Pithon).
6. **Para quem é / não é** (fundo claro).
7. **Como funciona** (4 etapas) + botão.
8. **Perguntas frequentes** (`<details>/<summary>`, abre sem JS).
9. **Vagas** (chamada final) + botão.
10. **Rodapé**: Formação Especialista Academy LTDA, CNPJ 50.297.444/0001-09, links de política de privacidade e termos de uso.
11. **Barra fixa no celular** com o botão (aparece depois de rolar 85% da primeira tela; nunca a partir de 821px).

Página com `noindex, nofollow`, sem atalho, título "Diagnóstico de Vendas Gratuito · Elite Mentoring".

---

## (b) Fluxo do lead, passo a passo

1. A pessoa chega do anúncio na `/elite-mentoring/diagnostico/?utm_source=...&fbclid=...`.
2. Carregam GTM (`GTM-PFCMG8V3`), VK de captura e Clarity (este 3 s depois do load).
3. Clica em um dos 6 botões ("Quero o meu diagnóstico" ou "Quero ser a próxima"). O script empurra `elite_diagnostico_aplicacao { cta }` no dataLayer, espera o GTM até 1 s e leva a pessoa, **na mesma aba**, para o Apps Script, com `utm_source`, `utm_medium`, `utm_campaign`, `utm_term`, `utm_content`, `fbclid` e `gclid` copiados da URL.
4. No Apps Script, a pessoa vê uma **capa própria** (outra identidade visual: fontes Fraunces e Urbanist, título "Diagnóstico de vendas *gratuito*", "Para donos de clínicas e consultórios de harmonização facial") e clica de novo em "Quero o meu diagnóstico →". Ou seja, hoje há **dois cliques e duas capas** até a primeira pergunta.
5. Responde as 10 perguntas, uma por tela (barra de progresso, "n de 10", Voltar/Continuar; nas perguntas de opção, avança sozinho ao escolher).
6. Clica em "Enviar". O navegador chama a função `enviarDiagnostico` no servidor do Apps Script com todas as respostas.
7. O servidor devolve `resultado` = `Aprovado`, `Encerrado` ou outro valor (não aprovado), e a tela final aparece **dentro do próprio Apps Script**:
   - **Aprovado**: "Parabéns, [primeiro nome]: a sua clínica tem o perfil." + botão "Escolher meu horário →" que abre o **Google Agenda (agendamento de horários) em nova aba**.
   - **Encerrado** (escolheu "Prefiro não seguir agora" na pergunta 10): "Tudo bem, [nome]." **Sem botão nenhum.**
   - **Não aprovado**: "Recebemos a sua aplicação." + botão "Falar com o time no WhatsApp" (wa.me/5511966256272 com mensagem pronta), em nova aba.
8. **O fluxo para aí.** Ninguém é levado para `/aprovado/`, `/nao-aprovado/` nem `/obrigado/`, porque o redirecionamento nunca foi configurado no Apps Script. Consequência: o Meta não tem página nossa para medir o lead (causa do "não sai dessa tela" que o Saar relatou em 10/12).
9. Depois do agendamento no Google Agenda, o time comercial chama no WhatsApp para confirmar (texto da página; quem dispara isso não está no código).

---

## (c) O formulário (aplicação no Apps Script)

**Ainda é o Apps Script, não o Respondi.** Os 6 botões da página no ar apontam para `https://script.google.com/macros/s/AKfycbxxQpCFf-oQwJWMUnI8dkixlH-dok0mMVKYrbDljfbIrvHck5d6N3YSfkqUTjK6rWbQ/exec`. A v3 do Luca no Respondi (`form.respondi.app/ogx17YZf`) é hoje o formulário do **Elite Experience** (título "3 dias de imersão em São Paulo", régua de faturamento nova com R$ 5 mil, 15 mil, 30 mil, 60 mil, 100 mil, 200 mil); não aparece em nenhuma página do diagnóstico. A página do Elite Experience no repo aponta para outro Respondi, `form.respondi.app/VA8LyRzI`.

Acesso: o endereço com `/a/macros/thetrinity.com.br/` e o com `/macros/s/` abriram sem login (status 200) e mostram o mesmo app. O que **não** dá para ver é o código do servidor (`Code.gs`): só o dono da conta The Trinity acessa o editor. Funções expostas pelo app: `doGet`, `configurar`, `enviarDiagnostico`.

### Campos (na ordem, todos obrigatórios)

| # | Pergunta | Tipo | Opções / validação |
|---|---|---|---|
| 1 | Qual o seu nome? | texto | não pode ficar vazio |
| 2 | Qual o seu WhatsApp e e-mail? | 2 campos | WhatsApp com 10 dígitos ou mais (com DDD); e-mail no formato x@y.z |
| 3 | Qual o seu perfil no Instagram? | texto | não pode ficar vazio |
| 4 | Qual a sua área de atuação? | opção | Médico, Dentista, Biomédico, Enfermeiro, Farmacêutico, Esteticista, Outra (abre "Qual?", obrigatório) |
| 5 | Como é a sua estrutura de atendimento hoje? | opção | Sala alugada, sozinha · Sala alugada, com secretária · Clínica própria, sozinha · Clínica própria, com equipe · Ainda não atendo |
| 6 | Qual o faturamento médio mensal do seu consultório? | opção | Até R$ 3 mil · R$ 3 mil a R$ 10 mil · R$ 10 mil a R$ 30 mil · R$ 30 mil a R$ 60 mil · R$ 60 mil a R$ 100 mil · Acima de R$ 100 mil |
| 7 | O que mais te incomoda hoje e te fez buscar esta consultoria? | texto longo | mínimo 3 caracteres |
| 8 | Em qual prazo você quer resolver isso? | opção | Quero começar imediatamente · Dentro de 30 dias · Dentro de 3 meses · Muito futuramente |
| 9 | Se a consultoria mostrar o caminho, você tem condições de investir na aceleração da sua clínica agora? | opção | Sim, tenho o valor disponível · Sim, parcelado no cartão · Talvez, depende do valor · Não, no momento não |
| 10 | Confirmação de compromisso (texto sobre 40 minutos e vaga perdida se não comparecer) | opção | Sim, estou comprometido(a) e vou honrar o meu horário · Prefiro não seguir agora |

Chaves enviadas ao servidor: `nome`, `whatsapp`, `email`, `instagram`, `area`, `areaOutra`, `estrutura`, `faturamento`, `incomodo`, `prazo`, `investimento`, `compromisso`. **UTMs, fbclid e gclid não vão junto**: o app não lê os parâmetros da URL, então a atribuição se perde na gravação.

Atenção: a régua de faturamento do Apps Script é a **antiga** (começa em "Até R$ 3 mil"), diferente da v3 do Luca (a partir de R$ 30 mil, faixas A, B e C).

### Regras de aprovação e reprovação

- A regra **é calculada no servidor** (dentro de `enviarDiagnostico`) e não aparece no HTML. O navegador só recebe `resultado`.
- O que se sabe por documentação do repo: aprovado com **8 pontos ou mais** (corte 8). O CLAUDE.md do repo registra isso como pendência a confirmar ("confirmar se é ele que calcula a pontuação (corte 8)"). Pesos de cada resposta: **desconhecidos**.
- "Prefiro não seguir agora" na pergunta 10 gera `Encerrado` (dedução pelo texto da tela final, que diz "Tudo bem").

### Para onde vão os dados

Não visível. Pelo padrão do Apps Script, quase certamente uma planilha Google da conta The Trinity (a função `configurar` sugere a criação ou o ajuste dessa planilha). Confirmar com o Saar: planilha, se dispara e-mail ou WhatsApp, se entra na Clint ou no ActiveCampaign.

### O que acontece depois do envio

Ver passo 7 do fluxo. Resumo: a tela final é trocada dentro do iframe do Google; o aprovado vai à agenda em nova aba; o não aprovado vai ao WhatsApp em nova aba; o encerrado fica parado. Nenhuma página nossa é aberta.

Agenda de aprovados: `https://calendar.google.com/calendar/appointments/schedules/AcZssZ3XTXlEy64XBPw94z_ImeVODfepIrBMzwbd1znNUv-VZHl0csr2HvtMK5vCZCvH13f8o5kCnSa9` (agendamento do Google Agenda; de quem é a agenda, não está no código).

---

## (d) Funções específicas

| Função | Como funciona hoje | Onde |
|---|---|---|
| **Repasse de UTMs** | ao carregar e de novo no clique, os 6 links ganham `utm_source`, `utm_medium`, `utm_campaign`, `utm_term`, `utm_content`, `fbclid`, `gclid` da URL. Nada pessoal (`xcod`, e-mail, nome) é repassado. Sem JS, o link puro funciona. | `elite-diagnostico.js` (`urlAplicacao`, `iniciarCliques`), lista em `PARAMETROS_REPASSE` |
| **Eventos no dataLayer** | `elite_diagnostico_aplicacao { cta: topo, diagnostico, depoimentos, como_funciona, vagas, barra_mobile }`; nas páginas de obrigado, `elite_diagnostico_whatsapp` e `elite_diagnostico_copiar_numero`. Todos levam `utm_source` e `utm_campaign`. | `elite-diagnostico.js` |
| **Espera do GTM** | link que sai da página na mesma aba espera o `eventCallback` do GTM até 1 s (segurança de 1,2 s); sem GTM, segue na hora | `iniciarCliques` |
| **GTM** | `GTM-PFCMG8V3` no head + noscript iframe | sala `EliteDiagnostico.astro` via `Base.astro` |
| **Pixel do Meta** | **não está no código**: só via GTM. Os acionadores dos eventos acima e os eventos do Meta do briefing (`IniciouAplicacao` no clique; `Lead`, `AplicacaoAprovada`, `Schedule` nas páginas de obrigado) estão listados como pendência no CLAUDE.md do repo | GTM (conta do tráfego) |
| **VK Metrics** | VK de **captura** (`cf.vkdigital.com.br/pixel.js?v=55`, conta `Kh0GtoE9badrTRrQBdUw`), não a de vendas (não há checkout Hotmart aqui) | componente `VK.astro` na sala |
| **Clarity** | projeto `z7vaawqr5t` (o mesmo do Elite Mentoring), carregado 3 s depois do load | componente `Clarity.astro` |
| **Barra fixa do celular** | aparece depois de rolar 85% da primeira tela, some ao voltar | `iniciarBarra` |
| **Copiar número** (página aprovado) | botão copia `+55 11 96625-6272`, mostra "Copiado" por 2,2 s, aviso para leitor de tela | `iniciarCopiar` |
| **Fotos do topo** | duas `<picture>`, uma por faixa; na faixa errada a fonte é um GIF vazio (não baixa) | `Topo.astro` |
| **Redirecionamentos** | nenhum hoje (ver item b, passo 8) | Apps Script |
| **Agendamento** | Google Agenda (schedules), aberto pelo Apps Script em nova aba | Apps Script |

### A PR #60 (aberta, sem merge)

PR-ELITE-DIAGNOSTICO-1, branch `claude/elite-diagnostico-envio`, pedido do Saar de 10/12:

- Cria `/elite-mentoring/diagnostico/obrigado/?resultado=aprovado|nao-aprovado|encerrado` (+ UTMs, fbclid, gclid). Uma URL só para todos que terminam. Script inline escolhe a tela antes da primeira pintura; sem `resultado`, tela neutra com o número para copiar.
- Aprovada: botão "Escolher meu horário" (Google Agenda, **mesma aba**), evento `elite_diagnostico_agenda`.
- Empurra `elite_diagnostico_lead { resultado }` ao abrir.
- **Depende de colar um trecho no Apps Script** (o código está na descrição da PR): ler os parâmetros com `google.script.url.getLocation`, montar a URL do obrigado e fazer `window.top.location.href` + botão `target="_top"` de reserva. Motivo testado: o Chrome só deixa o iframe redirecionar a aba até uns 5 s depois do clique em "Enviar" (4 s passou, 7 s foi barrado em silêncio).
- Depois de colar: Implantar > Gerenciar implantações > editar a implantação atual > Nova versão, para a URL `/exec` não mudar.

---

## (e) Checklist de atenção na recriação

**Se for manter a captura e só ligar o fim do fluxo (caminho mais curto):**

- [ ] Revisar e publicar a PR #60 (ou refazer a `/obrigado/`) e pedir ao dono do Apps Script para colar o trecho e criar a nova versão **na mesma implantação** (URL `/exec` não pode mudar, os 6 botões apontam para ela).
- [ ] Testar o redirecionamento com envio real em celular (Safari e Chrome): resposta do servidor lenta passa dos 5 s e o redirecionamento automático é barrado; o botão `target="_top"` precisa aparecer.
- [ ] Alinhar a regra do evento de lead com o Saar (ver dúvida 4).

**Se for trazer a aplicação para dentro do nosso código (formulário nativo):**

- [ ] Recriar as 10 perguntas com as mesmas validações (tabela do item c), uma por tela, avanço automático nas opções, "Outra" com campo obrigatório, Voltar, progresso.
- [ ] Definir o **destino dos dados** antes de começar (planilha atual da The Trinity via webhook do Apps Script, ActiveCampaign, Clint ou outro). Sem isso, a aplicação não grava nada.
- [ ] Pegar a **regra de pontuação exata** (pesos por resposta e corte) com quem tem o `Code.gs`; não chutar. Calcular no servidor ou no destino, não só no navegador, se a aprovação der acesso à agenda (no navegador qualquer um burla).
- [ ] Decidir a **régua de faturamento**: a antiga (Até R$ 3 mil...) ou a v3 do Luca (a partir de R$ 30 mil, faixas A, B, C).
- [ ] Gravar `utm_*`, `fbclid`, `gclid` junto com as respostas (hoje se perdem).
- [ ] Tela final com redirecionamento para nossa página de obrigado (mais simples sem iframe: `location.href` direto, sem a trava dos 5 s).
- [ ] Agenda: manter o Google Agenda (abrir na mesma aba ou embutir) e saber de quem é a agenda.
- [ ] Eliminar a capa duplicada (hoje a pessoa vê a página e depois outra capa no Apps Script).
- [ ] Usar a identidade da página (Canela + Galano, cores `#011A24` e `#86F9F8`), não a do Apps Script (Fraunces + Urbanist).
- [ ] LGPD: o rodapé do Apps Script diz "suas respostas são usadas só para preparar o seu diagnóstico"; manter aviso equivalente e link de política.
- [ ] Não mandar dados pessoais para a URL nem para o dataLayer (regra do repo).

**Em qualquer caminho (o que já funciona e não pode quebrar):**

- [ ] Sala própria `EliteDiagnostico.astro` (não usar a `EliteMentoring.astro`).
- [ ] GTM `GTM-PFCMG8V3`, VK de **captura** (não a de vendas), Clarity `z7vaawqr5t` com 3 s de espera.
- [ ] `noindex, nofollow`; cache já coberto por `/elite-mentoring/*` no `_headers`.
- [ ] Repasse das 7 chaves de UTM/click id em todos os botões, inclusive na barra do celular; eventos `elite_diagnostico_aplicacao` com o `cta` certo (o GTM e os relatórios dependem desses nomes).
- [ ] Página "velada": **sem logo no topo**, "Sessão estratégica gratuita" no lugar (aprovado pelo Luca em 24/11); logo só no rodapé e nos obrigados.
- [ ] "R$" sempre com espaço sem quebra (`&nbsp;`) para não ficar sozinho no fim da linha.
- [ ] Sempre "Dr. João Pithon" (nunca só "Dr. João"); sem travessão. A tela de não aprovado do Apps Script ainda diz "do Dr. João", a do repo já diz "do Dr. João Pithon".
- [ ] Minificador do CSS: `animation-timeline: view()` em regra separada, senão as entradas por rolagem param (armadilha registrada no CLAUDE.md).
- [ ] Fontes: Canela Deck é **Trial** (sem acentos; "ó", "ã", "ç" caem na Georgia) e falta licença web da Canela e da Galano.
- [ ] As páginas `/aprovado/` e `/nao-aprovado/` estão no ar e órfãs: decidir se ficam, se viram redirecionamento para `/obrigado/` ou se saem.
- [ ] Antes de mandar ao Luca: revisor de páginas (fea-revisor-paginas e fea-revisor-luca), celular e desktop, prévia aberta.

---

## (f) Dúvidas que só o Luca, a Sabrina ou o Saar respondem

1. **(André, Keila ou Gabi)** "Recriar via código" é trazer a **aplicação** para dentro da página (sem Apps Script) ou refazer a captura? A captura já está em código no repo e no ar.
2. **(Saar)** Quem é o dono do Apps Script na conta thetrinity.com.br e quem pode colar o trecho da PR #60 e criar a nova versão? Pode compartilhar o `Code.gs` (regra de pontuação e destino dos dados)?
3. **(Saar)** Para onde vão as respostas hoje (planilha, link) e se alguma automação (e-mail, WhatsApp, Clint, ActiveCampaign) lê essa planilha.
4. **(Saar)** Evento de lead: a regra é "URL contém `/elite-mentoring/diagnostico/obrigado/`". Ele quer contar **todos** que terminam (como está desenhado na PR #60) ou **só aprovados** (`resultado=aprovado`)? Se for só aprovados, o acionador precisa da condição do parâmetro, e vale um segundo evento para todos (ex.: `AplicacaoConcluida`).
5. **(Luca)** A aplicação do diagnóstico deve passar a usar a v3 (régua a partir de R$ 30 mil, faixas A, B, C, no Respondi `ogx17YZf`, hoje no Elite Experience) ou continua com as 10 perguntas atuais? Se for a v3, quais faixas aprovam e vão para a agenda?
6. **(Luca)** Manter o corte de 8 pontos e os pesos atuais, ou a régua nova substitui?
7. **(Sabrina)** De quem é a agenda do Google Agenda dos aprovados, quantos horários por semana (a página promete "Só 10 diagnósticos por semana") e quem do comercial confirma no WhatsApp `(11) 96625-6272`?
8. **(Sabrina)** O não aprovado e o "encerrado" devem receber algum contato do comercial? Hoje o encerrado fica sem botão nenhum.
9. **(Luca)** O redirecionamento para nossa página de obrigado deve acontecer **antes** da agenda (aprovado vê o obrigado e escolhe o horário lá, como na PR #60) ou **depois** do agendamento (como previa a `/aprovado/`, "Seu diagnóstico está agendado")? O Google Agenda não redireciona para página nossa depois de marcar.

---

Links de apoio:

- Página no ar: https://lp.joaopithon.com.br/elite-mentoring/diagnostico/
- Aplicação (Apps Script): https://script.google.com/macros/s/AKfycbxxQpCFf-oQwJWMUnI8dkixlH-dok0mMVKYrbDljfbIrvHck5d6N3YSfkqUTjK6rWbQ/exec
- PR #60: https://github.com/oandrevivas/lp-joaopithon/pull/60
- Respondi v3 (Elite Experience): https://form.respondi.app/ogx17YZf

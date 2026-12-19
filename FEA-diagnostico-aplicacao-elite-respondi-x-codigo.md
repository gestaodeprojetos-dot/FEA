# FEA · Diagnóstico técnico: aplicação do Elite (Respondi x código no lp.joaopithon)

**Para:** André Vivas (Web) · **Data:** 06/12/2026 · **Produto:** Elite Experience / Elite Mentoring · **Formulário atual:** https://form.respondi.app/VA8LyRzI ("Aplicação Elite Experience")

**Critério de sucesso:** dizer por que a aplicação não filtrou, comparar Respondi, código próprio e híbrido com base no que foi conferido (não em suposição) e fechar com recomendação, prazo e próximos passos.

---

## 1. O que foi conferido

| Fonte | Como | Resultado |
|---|---|---|
| Formulário do Respondi | Leitura da configuração pública que a página carrega (payload da página) | Perguntas, pontos por opção, regras de salto, telas finais e apps ativos lidos na íntegra |
| Repositório `oandrevivas/lp-joaopithon` | Clone e leitura do código | Stack, formulários em código já existentes, Worker e destinos de envio identificados |
| Aplicação v3 do Luca (artefato) | Leitura do artefato | 21 perguntas, 8 cortes, pontuação máxima 30, faixas A/B/C |

O que **não** dá para ver de fora (fica **a confirmar** no painel do Respondi): integrações configuradas fora do payload público (ex.: Pluga, ações internas), plano contratado, limite de respostas, preço e política de retenção de dados.

---

## 2. Por que a aplicação "não filtrou" (causa raiz)

O problema principal está na **regra de pontuação**, não na ferramenta. O Respondi já tem lógica condicional, pontuação e tela final por faixa de pontos, e o formulário usa os três.

**Como funciona hoje:**
- A pergunta de presença nos dois dias vale **100 pontos**; as demais somam no máximo **22**. As telas finais saem por faixa: 114 a 122 = "aprovada", 110 a 113 = "em análise", até 109 = "lista de interessados". Na prática, **aprovada = 14 de 22 pontos (64%)**.
- **Cortes diretos (vão para a lista):** só 4. Estudante, "ainda não atendo pacientes", faturamento até R$ 5 mil, e não poder ir nos dois dias ou não assumir o compromisso.
- **Não são corte (valem 0, mas a pessoa segue):** menos de 1 ano de harmonização, "só toxina", investimento até R$ 5 mil, "sozinha" na execução, "conheci agora".
- **Pesos frouxos:** "consultório próprio, sozinha" e "sala alugada com secretária" valem o mesmo que "consultório próprio, com equipe" (3). Faturamento de R$ 5 a 15 mil já vale 2. "Ainda não sei" na execução vale 1. O ticket médio (pergunta 11) **não pontua**.

**Exemplo real de perfil aprovado automaticamente:** sala alugada sozinha (2) + 1 a 2 anos (1) + preenchimentos isolados (1) + faturamento R$ 5 a 15 mil (2) + já é aluna (2) + "pedir ajuda de uma mentoria" (2) + com especialistas (3) + investir R$ 5 a 15 mil (1) = **14 pontos: tela "Parabéns, você foi aprovada!"**, com redirecionamento direto para o grupo de aprovados.

**Dois agravantes de processo:**
1. **Aprovação 100% automática:** a faixa A vai direto para o link do grupo de WhatsApp, sem revisão humana. Respostas autodeclaradas (faturamento, investimento) não têm nenhum filtro de conferência.
2. **Link do grupo de aprovados exposto:** o link `chat.whatsapp.com/...` da tela de aprovada está no código público da página do formulário. Qualquer pessoa que abra o código-fonte (ou receba o link de uma aprovada) entra no grupo sem aplicar. No Respondi a pontuação roda no navegador, então isso não se resolve escondendo a tela.

**Integrações hoje (payload público):** Pixel da Meta ativo (`292992498976118`), captura de UTMs ativa, GTM desligado, **webhook desligado**, notificação por e-mail ao dono desligada. Não há envio automático visível para ActiveCampaign ou Clint (**a confirmar** se existe algo via Pluga ou ação interna).

**Conclusão do diagnóstico:** trocar de ferramenta sem corrigir a regra repete o problema. A v3 do Luca ataca exatamente a causa (mais cortes, pesos revistos, faixa B com revisão de Instagram e ligação do SDR).

**Pontos a corrigir na própria v3 antes de implementar (em qualquer opção):**
- Pergunta 10: a opção A diz "Até 100", o texto fala em "até 10" pacientes.
- Pergunta 11: "acima de R$ 200 mil" vale 3, menos que R$ 60 a 200 mil (4). Confirmar se é intencional.
- Faixa A: "entra no grupo e recebe ligação do SDR". Recomendação: o link do grupo sai **depois** da ligação, ou por link que só o SDR envia, para não repetir o vazamento.

---

## 3. O que o repositório já tem (viabilidade da opção B)

- **Stack:** Astro 7 (site estático), publicado por Cloudflare Workers (static assets). Existe um Worker (`worker/index.ts`), hoje usado só nas rotas de encerramento da Black Friday. **Sem banco (D1/KV) e sem segredos configurados.**
- **Formulários em código já em produção, com o mesmo padrão necessário:**
  - Check-in Black Friday Latam (`src/scripts/checkin-latam.js`): multietapas, envio por POST a webhook com 2 novas tentativas, `sendBeacon` de reserva e evento de **abandono parcial** ("checkin_parcial").
  - Check-in FEBio e pesquisa FEB Latam: POST ao webhook do integrador do Júlio (`integrator.juliocouto.com.br`).
  - Formulário do ActiveCampaign reutilizável (`src/components/FormularioAC.astro`), com UTMs, dataLayer e validação.
  - Elite Mentoring · diagnóstico: a aplicação de 10 perguntas roda em **Google Apps Script**, fora do repositório.
- **Rastreamento:** componente GTM pronto (`Rastreamento.astro`) e repasse de UTMs, fbclid e gclid já implementado em outras páginas do Elite.

Ou seja: a parte visual multietapas e o envio para webhook são **reaproveitamento**, não do zero. O que falta construir é a parte de servidor (pontuação, armazenamento, antispam e painel).

---

## 4. Comparativo

| Critério | (A) Respondi, como está ou com v3 | (B) Código no lp.joaopithon | (C) Híbrido: Respondi com v3 + correções de processo |
|---|---|---|---|
| **Filtro e qualificação** | Lógica condicional, pontuação e tela por faixa já existem e funcionam | Total liberdade (cortes, pesos, regras compostas como "faturamento x pacientes") | Igual ao A; regras compostas da v3 viram faixa B por revisão humana |
| **Segurança da regra** | Pontuação e telas no navegador: regra e link visíveis no código | Pontuação no servidor (Worker): regra e link nunca expostos | Link do grupo sai da tela; só o SDR envia |
| **Integrações (AC, Clint, planilha)** | Webhook nativo existe, hoje **desligado**; ActiveCampaign/Clint nativos **a confirmar** | Webhook ao integrador do Júlio ou API do AC/Clint; mesmo padrão dos check-ins | Ligar o webhook do Respondi para o integrador do Júlio |
| **Rastreamento** | Pixel Meta e UTMs ativos; GTM disponível, desligado; eventos por etapa **a confirmar** | GTM, Pixel, evento por etapa e abandono parcial (já feito no check-in Latam) | Ligar GTM no Respondi; eventos por etapa **a confirmar** |
| **LGPD e dados** | Dados ficam no Respondi (retenção e local **a confirmar**) | Dados no destino que escolhermos (AC, planilha, D1); exige política e controle de acesso nossos | Igual ao A |
| **Antispam** | **A confirmar** recursos do Respondi | Construir (Cloudflare Turnstile, honeypot, limite por IP) | Igual ao A |
| **Quem edita perguntas** | Time não técnico, pelo painel | Só dev (André ou Claude), por PR | Time não técnico |
| **Custo** | Plano atual (**valor a confirmar**) | Sem licença; custo é hora de desenvolvimento e manutenção | Plano atual |
| **Prazo** | v3 no ar em **0,5 a 1 dia útil** | **5 a 8 dias úteis** (estimativa, ver seção 6) | **1 a 2 dias úteis** |
| **Risco** | Baixo técnico; alto de repetir o "não filtrou" se a regra não mudar | Médio: código novo em fluxo de alto ticket, sem painel pronto | Baixo |
| **Marca e UX** | Visual limitado ao tema do Respondi (já sem marca Respondi) | Identidade do Elite, multietapas e mobile sob controle total | Igual ao A |

---

## 5. Recomendação

**Fazer a opção C agora e tratar a B como fase 2, só se a C não resolver.**

O motivo é direto: o vazamento de leads veio da regra (pesos e poucos cortes) e da aprovação automática com link exposto, e as duas coisas se corrigem no Respondi em 1 a 2 dias, com o time editando sem depender de dev. Migrar para código leva de 5 a 8 dias úteis, adiciona manutenção e só se paga se precisarmos de algo que o Respondi não entrega: pontuação escondida no servidor, regras compostas automáticas, eventos por etapa no GTM e dados sob nosso controle.

**Gatilho para a fase 2 (B):** se, depois de um ciclo de captação com a v3, a faixa A ainda trouxer leads fora do perfil, ou se o link/regra continuar sendo burlado, migrar para código usando o padrão do check-in Latam (front) + Worker (pontuação e envio).

---

## 6. Próximos passos e prazo

**Fase 1 · Opção C (1 a 2 dias úteis)**

| # | Ação | Responsável sugerido | Prazo estimado |
|---|---|---|---|
| 1 | Luca confirma os pontos da v3 (pergunta 10, pergunta 11, link do grupo só após SDR) | Luca | antes da implementação |
| 2 | Duplicar o formulário atual e montar a v3 (cortes, pesos, faixas A/B/C) | André | 0,5 dia |
| 3 | Tirar o link do grupo da tela de aprovada; a tela passa a "aprovada, o SDR liga em até 24h" | André | junto do item 2 |
| 4 | Trocar o link do grupo de aprovados atual (já exposto) | Automação / CS | 1 hora |
| 5 | Ligar o webhook do Respondi para o integrador do Júlio (AC + Clint + planilha) | André + Júlio | 0,5 dia |
| 6 | Ligar GTM no Respondi e conferir Pixel e UTMs | André + Saar | 2 horas |
| 7 | Testar 3 perfis (A, B, C) e 1 corte de cada tipo, conferindo tela final e chegada no AC/Clint | André + Gabi | 0,5 dia |

**Fase 2 · Opção B, se acionada (5 a 8 dias úteis, estimativa)**

| Etapa | Estimativa |
|---|---|
| Página multietapas na identidade do Elite (reaproveitando o padrão do check-in Latam) | 1,5 a 2 dias |
| Rota no Worker: validação, pontuação e cortes no servidor, retorno só da faixa | 1 a 1,5 dia |
| Antispam (Turnstile + honeypot) e repasse de UTMs, fbclid, gclid | 0,5 dia |
| Envio ao integrador do Júlio (AC, Clint, planilha) com novas tentativas e registro de falha | 1 dia |
| Eventos por etapa e abandono parcial no GTM | 0,5 dia |
| LGPD (aviso, consentimento, onde o dado fica e quem acessa) e testes ponta a ponta | 1 a 2 dias |

Pontos a definir antes da fase 2: onde ficam as respostas (AC, planilha ou D1), quem tem acesso, como o comercial edita uma pergunta sem PR e quem mantém o código.

---

**Rastreamento de funil:** hoje não existe medição fim a fim da aplicação (de clique no anúncio até venda no Elite Mentoring). Com webhook ligado e UTMs chegando no AC/Clint, dá para medir conversão por faixa (A, B, C) e por origem, e ajustar os pesos com dado. Sem métrica, otimização é palpite.

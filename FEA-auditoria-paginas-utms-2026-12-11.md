# FEA · Auditoria de páginas ativas e links rastreados (11/12/2026)

Só leitura, nada foi alterado. Fontes: planilha "Criativos para Tráfego - Perpétuo" (abas Perpétuo - BRASIL e Perpétuo - LATAM; a aba NOV é modelo antigo, sem produto FEA), planilhas "Links úteis" de cada produto, repositório lp-joaopithon (main em `8dd9126`, 10/12 22h23, CLAUDE.md do repo) e teste de cada link pelo terminal (`curl -L`, 11/12). Destino = para onde o link rastreado leva de fato, depois dos redirecionamentos.

## Achado principal (causa do caso Intercorrências)

O redirecionamento feito pelo André em `eb.joaopithon.com.br/intercorrencias/` (301 para `lp.joaopithon.com.br/ebook-intercorrencias/`) **só funciona quando o endereço vem sem parâmetros**. Com qualquer UTM (`?utm_...`, até `?x=1`), o WordPress devolve 200 e mostra a **página antiga** (título "Intercorrências no Preenchimento Facial – Ebook – João Pithon"). Os 5 links rastreados do Saar (`joaopithon.com.br/ebint-*`) continuam apontando para `eb.joaopithon.com.br/intercorrencias/?utm_...`, então **quem clica neles hoje ainda cai na página antiga**.

## (A) Tabela completa

| Produto | Página oficial | UTMs e destino | Status | Observação |
|---|---|---|---|---|
| Ebook Intercorrências Brasil | lp.joaopithon.com.br/ebook-intercorrencias/ (no ar 03/12) | ebint-bio, ebint-manychat, ebint-live-ig, ebint-stories, ebint-canal-injetores → eb.joaopithon.com.br/intercorrencias/?utm... (página antiga) | ALERTA | Redirect do André não pega URL com UTM. Criativos para Tráfego (Perpétuo - BRASIL) e Links úteis Perpétuo (aba EBOOK INTERCORRÊNCIAS, "LINKS PÁGINAS") ainda registram a página antiga. Páginas antigas ainda no ar: eb./intercorrencias-l/ (versão longa) e eb./upsell-cac/ (o lp tem /cac/upsell/). Faltam UTMs de WhatsApp, e-mail, YouTube, TikTok, Telegram, API e lista de espera (o Latam tem todas). |
| Ebook Olheiras Brasil | lp.joaopithon.com.br/ebook-olheiras/ (v2, no ar 03/12) | eb.joaopithon.com.br/ebook-bio → eb./ebook-pto-h/ (WordPress) · eb./ebook-manychat → eb./ebook-pto-h// (barra dupla) | ALERTA | Duas versões de vendas ativas com o mesmo checkout (S97800165C?off=1lg7jeno): a do lp e as do WordPress (ebook-pto, -a, -h, -l, mais -b a -e de teste). Criativos para Tráfego aponta ebook-pto/ e ebook-pto-l/; Links úteis aponta ebook-pto-a. Nenhum link rastreado leva ao lp. Validar qual é a oficial. Sem UTMs de live, stories, canal etc. |
| CTX Glabela Brasil | ctx.joaopithon.com.br/curso-de-toxina-express/ (versão A, Elementor) + lp.joaopithon.com.br/ctx/vendas-b/ (versão B do teste A/B 50/50) | ctx.joaopithon.com.br/ctx-bio → versão A | ALERTA (leve) | Duas vendas ativas por desenho (teste A/B), mesmo checkout X105748129H?off=zzgv77dj. Confirmar se o teste ainda está valendo e se a divisão 50/50 é feita pelo tráfego. Só existe UTM de bio. |
| PLX Brasil | lp.joaopithon.com.br/plx/ | 12 links joaopithon.com.br/plx-* (live, bio, stories, manychat, canal, telegram, e-mail, wpp, yt, tiktok, api, lista) → lp./plx/ | OK | Tudo no destino certo. |
| PLX Latam | lp.joaopithon.com.br/plx-latam/ | 12 links joaopithon.com.br/plx-latam-* → lp./plx-latam/ | OK | Tudo no destino certo. |
| Ebook Intercorrências Latam | lp.joaopithon.com.br/ebook-intercorrencias-latam/ (longa) | 12 links joaopithon.com.br/ebint-latam-* → lp./ebook-intercorrencias-latam/ | OK | Existe também a versão curta /ebook-intercorrencias-latam/corta/ (com o André para correção), sem link rastreado. Aba WEB DESIGNER dos Links úteis ainda diz "ainda não publicada" (desatualizada). |
| Ebook Olheiras Latam | lp.joaopithon.com.br/ebook-olheiras-latam/ | nenhum: os 12 canais estão "pendente: Saar" | ALERTA | Página no ar desde 10/12 sem nenhum link rastreado. |
| CTX Glabela Latam | ctx.joaopithon.com.br/curso-de-toxina-express-latam/ (só WordPress, sem versão no lp) | 11 links ctx.joaopithon.com.br/ctx-l-* → página Latam · ctx-l-bio/ → página Latam · ctx-checkout-l-hotwebinar e -suport → checkout E107212688I?off=bfsu34ha | OK | O `sck` sai sem separador (ex.: CTX-LATAMIGORGIGbio), diferente dos outros produtos (com "|"): conferir se atrapalha a leitura de origem na Hotmart. Na aba GERAL os links rastreados aparecem como "pendente: Saar", mas a aba TRÁFEGO já tem todos. |
| Masterclass Bioestimuladores 12/26 · Combo FEB + FEBio Vitalício (vendas) | lp.joaopithon.com.br/febio/combo/ | 12 links bio.joaopithon.com.br/fbio-* → lp./febio/combo/ | OK com observação | `utm_campaign=FBIO0626` (código da campanha de junho) em todos os links de vendas de dezembro: os relatórios vão misturar as duas campanhas. Links de captação (bio.joaopithon.com.br/bio, /stories etc.) seguem levando à captação /febio/masterclass/ (MBIO26), mesmo com a aula já feita em 08/12. |
| Elite Mentoring | lp.joaopithon.com.br/elite-mentoring/diagnostico/ (captação) e lp./elite-mentoring/ (vendas) | nenhum: aba TRÁFEGO só tem os nomes dos canais (meta ads, google ads, stories, bio, api, e-mail; checkout: sessão estratégica, whatsapp, e-mail), sem link | ALERTA | Status "Agendar" na planilha de tráfego e nenhum link rastreado registrado. |
| MTB 01/27 e MPL 01/27 | ainda em preparação | abas TRÁFEGO vazias | Não é alerta hoje | Conferir antes do início da captação. |

Links não verificáveis pelo terminal: nenhum (o WAF não bloqueou; os encurtadores do joaopithon.com.br respondem 404 só no HEAD, mas redirecionam no acesso normal).

## (B) Alertas

1. **Ebook Intercorrências Brasil, redirect com UTM (crítico).** O redirect de eb./intercorrencias/ não vale quando o endereço tem parâmetros, e todo link rastreado tem. Quem resolve: **André** (fazer o redirect valer para qualquer query string, mantendo as UTMs, ou despublicar a página antiga) e **Saar** (trocar o destino dos 5 links ebint-* para lp.joaopithon.com.br/ebook-intercorrencias/ e criar os canais que faltam). Também atualizar a página registrada nas planilhas (Criativos para Tráfego e Links úteis Perpétuo).
2. **Ebook Intercorrências Brasil, páginas antigas ainda no ar.** eb./intercorrencias-l/ e eb./upsell-cac/. **André**: redirecionar ou despublicar (o upsell novo é lp./cac/upsell/; confirmar qual upsell está configurado na Hotmart).
3. **Ebook Olheiras Brasil, duas versões ativas.** lp./ebook-olheiras/ (v2, aprovada pelo André em 03/12) e as do WordPress eb./ebook-pto, -a, -h, -l (+ testes -b a -e). Os links rastreados (bio, ManyChat) levam ao WordPress ebook-pto-h, e o ManyChat com barra dupla. **André**: confirmar qual é a oficial e redirecionar as demais (o redirect precisa funcionar com UTM). **Saar**: apontar bio e ManyChat para a oficial e criar os canais que faltam.
4. **CTX Glabela Brasil, duas vendas ativas.** Versão A (Elementor) e versão B (lp./ctx/vendas-b/) por teste A/B. **André**: confirmar se o teste segue ativo e quem faz a divisão. **Saar**: hoje o link de bio só leva à versão A.
5. **Ebook Olheiras Latam sem links rastreados.** **Saar**: criar os links para lp.joaopithon.com.br/ebook-olheiras-latam/.
6. **Elite Mentoring sem links rastreados.** **Saar**: criar os links do diagnóstico e da vendas.
7. **Combo FEB + FEBio Vitalício com campanha de junho nas UTMs (`FBIO0626`).** **Saar**: confirmar se é proposital ou se o código deveria ser o de dezembro.

## (C) Mensagem pronta para o André

@André, oi! Fizemos uma auditoria de todas as páginas ativas e dos links rastreados, para o caso do Ebook Intercorrências não se repetir. Precisamos da sua validação nestes pontos:

📘 *Ebook Intercorrências Brasil*

O redirecionamento da página antiga funciona sem UTM, mas com UTM a página antiga ainda abre.

Teste: https://eb.joaopithon.com.br/intercorrencias/?utm_source=teste

Consegue fazer o redirecionamento valer também com UTM, mantendo os parâmetros?

As páginas antigas eb.joaopithon.com.br/intercorrencias-l/ e eb.joaopithon.com.br/upsell-cac/ também seguem no ar: redirecionamos ou despublicamos?

👁️ *Ebook Olheiras Brasil*

Estão no ar a página nova (lp.joaopithon.com.br/ebook-olheiras/) e as antigas do WordPress (eb.joaopithon.com.br/ebook-pto/, -a, -h, -l e as de teste -b a -e). Os links de bio e ManyChat levam para a ebook-pto-h.

Qual é a oficial? As demais podem ser redirecionadas para ela?

💉 *CTX Glabela Brasil*

As duas versões seguem no ar (ctx.joaopithon.com.br/curso-de-toxina-express/ e lp.joaopithon.com.br/ctx/vendas-b/). O teste A/B continua valendo?

Assim que você validar, alinhamos com o Saar a troca dos links rastreados.

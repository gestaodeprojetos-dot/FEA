# FEA · Comparativo de produtos Brasil x Latam e upsells do Brasil (11/12/2026)

Pedido da Keila (áudios de 11/12): saber o que existe no Brasil, o que existe no Latam, o que só existe no Brasil e quais são todos os upsells do Brasil, para o Latam ficar 100% igual (tripwire, low ticket, perpétuo, upsell). Código: GERAL-1994.

**Fontes (só leitura, nada foi alterado):** Hotmart (lista de produtos e resumo de vendas por produto), planilha dos low tickets da Grazi, planilha "Links úteis | Perpétuo" e demais Links úteis no Drive, docs de copy de upsell no Drive, repositório lp-joaopithon (origin/main), inventário de páginas WordPress de 25/11 e teste de cada página pelo terminal em 11/12 (status HTTP, título, checkout e preço visíveis no HTML).

**Limitações:** (1) a consulta de ofertas da Hotmart (`product_offers_list`) devolveu erro 500 em todos os produtos testados, então os checkouts vêm das páginas e das planilhas, não da Hotmart; (2) a configuração de funil, upsell de um clique e order bump dentro da Hotmart não é lida pela API: onde a tabela diz "upsell", a fonte é a página no ar ou a planilha, e a ligação na Hotmart fica "não confirmado"; (3) "vendas 90 dias" é a soma de transações aprovadas + completas de 12/09 a 11/12/2026 no resumo da Hotmart, e inclui parcelas de assinatura e de parcelamento recorrente (por isso o Combo Vitalício aparece com 1.851); não é número de alunos.

---

## 1. Resumo

| Indicador | Número |
|---|---|
| Produtos ativos na Hotmart | 39 (mais 7 pausados) |
| Produtos ativos Brasil | 29 |
| Produtos ativos Latam (espanhol, US$) | 10 |
| Linhas de produto que existem nos dois | 10 (FEB, FEBio, FEP, IFF5, CPX, PLX, CTX, Ebook Olheiras, Ebook Intercorrências, combo da Black Friday) |
| Linhas de produto só Brasil | 15 (19 produtos na Hotmart) |
| Linhas só Latam | 0 |
| Upsells do Brasil com página no ar | 6 páginas (2 em uso confirmado pelas planilhas: Ebook Olheiras → CPX e Ebook Intercorrências → CAC) |
| Upsells do Latam no ar | 0 |

**Leitura rápida:** no low ticket e no perpétuo o Latam já espelha quase todo o Brasil (CTX, PLX, os dois ebooks e o IFF5 como tripwire). A diferença está em três frentes: (1) **nenhum upsell Latam está no ar**, e o do Ebook Olheiras Latam já tem copy pronta; (2) o **CPX Latam existe na Hotmart e vende (29 transações em 90 dias) sem página de vendas**; (3) as formações de ticket alto e os produtos de curso gravado (FEA Anatomia, CAC, Fios, Corporal, Imersões em aulas, Pós) só existem no Brasil.

**Correção de premissa:** existe página de upsell do CPX no ar **no Brasil**: `eb.joaopithon.com.br/upsell-cpx/` responde 200, com checkout do CPX, e é a "Página de Upsell" registrada na aba EBOOK OLHEIRAS dos Links úteis | Perpétuo. O que não existe é a versão Latam.

---

## 2. Tabela por produto

Legenda: **Página no ar** = respondeu 200 no teste de 11/12. "Antiga" = página que ainda abre, mas o inventário de 25/11 classificou como antiga (2024/2025, fora de uso). Preço = o que a página mostra hoje. Vendas = transações aprovadas + completas em 90 dias (BRL e USD separados como a Hotmart devolve).

### 2.1 Linhas que existem nos dois

| Produto | Categoria | Brasil (ID · preço · página · checkout) | Latam (ID · preço · página · checkout) | Status | Vendas 90 dias BR / Latam |
|---|---|---|---|---|---|
| CTX · Protocolo Glabela | Low ticket / perpétuo | 7700738 · R$ 67 · ctx.joaopithon.com.br/curso-de-toxina-express/ (A) e lp./ctx/vendas-b/ (B), no ar · X105748129H?off=zzgv77dj | 8337333 ("Curso de Toxina Express - Protocolo Glabela") · US$ 19 ou 2x US$ 9,98 · ctx.joaopithon.com.br/curso-de-toxina-express-latam/, no ar · E107212688I?off=bfsu34ha | Nos dois | 877 (+4 em USD) / 6 |
| PLX · Preenchimento Labial Express | Low ticket / perpétuo | 8429688 · R$ 67 ou 9x R$ 8,80 · lp./plx/, no ar · P107410854L?off=whzgr6uz | 9017936 · 2x US$ 9,98 (US$ 19) · lp./plx-latam/, no ar · X108571796G?off=8i188enk | Nos dois | 14 / 3 |
| Ebook Olheiras | Ebook / tripwire | 5021699 · R$ 97 ou 12x R$ 9,68 · lp./ebook-olheiras/ e eb./ebook-pto(-a…-h)/, no ar · S97800165C?off=1lg7jeno | 9205014 · US$ 19 · lp./ebook-olheiras-latam/, no ar · E108879303D?off=dscy3fpe | Nos dois | 1.004 (+10 em USD) / 0 |
| Ebook Intercorrências | Ebook / tripwire | 9027126 · R$ 97 ou 12x R$ 9,68 · lp./ebook-intercorrencias/, no ar · Q108587831O?off=0ek9rexm | 9204939 · US$ 19 ou 2x US$ 9,98 · lp./ebook-intercorrencias-latam/ (e /corta/), no ar · U108879182S?off=8onecnr3 | Nos dois | 6 / 0 |
| CPX · Preenchimento Express | Low ticket / perpétuo (e upsell) | 3678035 · R$ 497 ou 12x R$ 30,72 na vendas; R$ 297 no upsell · joaopithon.com.br/cpx/ (antiga, no ar) e eb./upsell-cpx/ (no ar) · O89651368W?off=ugzaamhx | 6702892 ("Curso Express de Relleno Facial") · não confirmado (copy do upsell prevê US$ 97) · **sem página** (cpx-latam, cpx-l e lp./cpx-latam/ dão 404) · não confirmado | Nos dois na Hotmart; Latam sem página | 87 (+1 em USD) / 29 |
| IFF5 · Imersão Full Face menos de 5 ml | Imersão (no Latam funciona como tripwire) | 5411729 · R$ 97 · iff.joaopithon.com.br/iff/ e lp./iff/, no ar (edição de julho encerrada) · não aparece no HTML | 8456188 · ingresso US$ 19 (página mostra US$ 19 a US$ 49 por lote) · iff.joaopithon.com.br/ e lp./iff/latam-c/, no ar · não aparece no HTML | Nos dois | 1 (+2 em USD) / 524 (+4 em BRL) |
| FEB · Formação Especialista em Botox | Formação / perpétuo | 1769990 · R$ 997 ou 12x R$ 99,50 · feb./feb/ e lp./feb/vendas/, no ar · H62237207S?off=ucifa4pg | 6663130 · US$ 197 à vista · feb./feb-latam/, no ar (só WordPress) · não aparece no HTML | Nos dois | 584 (+4 em USD) / 309 |
| FEBio · Formação Especialista em Bioestimuladores | Formação | 7646849 · página própria não está no ar: bio./fbio/ redireciona para o Combo (lp./febio/combo/) | 8134919 · US$ 197 · bio./fbio-latam/, no ar · I106759959E?off=n2gnxcep | Nos dois (Brasil vende hoje só pelo Combo) | 203 (+1 em USD) / 45 (+3 em BRL) |
| FEP · Formação Especialista em Preenchimento | Formação principal | 3977383 ("FEP") e 7357913 ("Formação Especialista em Preenchimento", assinatura) · R$ 3.997 ou 12x R$ 398,92 · lp./fep/ e fep./fep/, no ar · S104838892W?off=7wyts8cv (qual dos dois IDs é este checkout: não confirmado) | 8560662 ("Formación Especialista en Rellenos") · US$ 697 ou 12x US$ 69,90 · lp./fep-latam/ e fep./fep-latam/, no ar · U107692293D?off=6ni7zw17 | Nos dois | 422 + 396 (+5 em USD) / 54 |
| Combo da Black Friday | Combo / campanha | Combo Vitalício 4636748 · lote alunos R$ 4.697 / não alunos R$ 5.697 · lp./black-friday/vitalicia/, no ar · checkout não aparece no HTML | Combo Total 8674440 · US$ 447 (lote especial) · lp./black-friday-latam/total/, no ar · H107920724W?off=oy0peo9b | Nos dois (equivalência de conteúdo entre os dois combos: não confirmada) | 1.851 (+35 em USD) / 54 |

### 2.2 Só Brasil

| Produto | ID | Categoria | Preço visto | Página (status 11/12) | Checkout visto | Vendas 90 dias |
|---|---|---|---|---|---|---|
| Formação Especialista em Anatomia (FEA) | 7646786 | Formação (lançamento) | R$ 1.997 ou 12x R$ 199,31 | fea.joaopithon.com.br/fea/, no ar | G105608419G?off=vq5e15eo | 67 |
| Combo 2 em 1: FEB + FEBio Vitalício | 9018165 | Combo / lançamento | R$ 1.997 ou 12x R$ 198 | lp./febio/combo/, no ar | K108572218R?off=6obnst32 | 80 (+1 em USD) |
| Curso Avançado de Complicações (CAC) | 4505261 | Curso | R$ 997 ou 12x R$ 99,50 | joaopithon.com.br/cac/ (antiga, no ar) | não aparece no HTML | 0 |
| Assinatura Curso Avançado de Complicações | 4530566 | Upsell (assinatura) | R$ 997 ou 12x R$ 99,50 | lp./cac/upsell/ e eb./upsell-cac/, no ar | D95593160T | 16 (+2 em USD) |
| Formação Especialista em Fios (FEF) | 3472372 | Formação / perpétuo | R$ 997 ou 12x R$ 99,50 | fef.joaopithon.com.br/fef/ (antiga, no ar) | I87892739U (2 ofertas) | 26 |
| Formação Especialista em Corporal (FEC) | 4120181 | Formação / perpétuo | R$ 1.997 ou 12x R$ 199,31 | joaopithon.com.br/fec/ (antiga, no ar) | R93001147K?off=q7gnqrr8 | 4 |
| Imersão Olheiras em formato de aulas | 4471279 | Imersão gravada | R$ 3.997 (valor visto na página) | joaopithon.com.br/ipo/ (antiga, no ar) | não aparece no HTML | 0 |
| Imersão Preenchimento Labial em formato de aulas | 4862803 | Imersão gravada | R$ 3.997 (valor visto na página) | joaopithon.com.br/ipl/ (antiga, no ar) | não aparece no HTML | 4 |
| Imersão Avançada em Rinomodelação | 4203325 | Imersão | não confirmado (página mostra lotes) | joaopithon.com.br/imersao-avancada-em-rinomodelacao/ (antiga, no ar) | B93605296S?off=yk3ek6hh | 7 |
| Atenda Todo Santo Dia (ATSD) | 3507487 | Curso | não confirmado | joaopithon.com.br/atsd/ (antiga, no ar) | hotm.art/atsd | 0 |
| Pós-Graduação em Técnicas Injetáveis | 4981790 | Pós (assinatura) | R$ 20.000 ou 12x R$ 2.000; condição 12x R$ 1.250 | pg.joaopithon.com.br/ e /carta/, no ar | não aparece no HTML | 62 |
| [Pré-Matrícula] Pós-Graduação | 4990406 | Pré-matrícula | não confirmado | não identificada | não confirmado | 0 |
| FEP Experience | 4254125 | Evento presencial | não confirmado | joaopithon.com.br/fep-experience/, no ar | não aparece no HTML | 9 (+2 em USD) |
| FEP Experience [Pré-Matrícula] | 4235720 | Pré-matrícula | não confirmado | não identificada | não confirmado | 1 (em USD) |
| FEP Direct | 3532919 | Formação | não confirmado | não identificada | não confirmado | 0 |
| Elite Injectors Congress 2027 | 7955059 | Evento presencial | pré-venda R$ 497 e VIP R$ 998 | lp./elite/pre-venda/, no ar | X106376430V (off=9oyuyaet e i2firk11) | 398 |
| Elite Mentoring | 8795899 | Mentoria | não confirmado na página | lp./elite-mentoring/, no ar | L108167800G?off=vlka0n1r | 44 |
| Elite Experience | 8958125 | Evento presencial | não confirmado | lp./elite-experience/, no ar (evento de 4 e 5/12) | não aparece no HTML | 0 |

Pausados na Hotmart (fora da contagem): Combo Vitalício - Assinatura, FEP 1.0, Formação Especialista em Escultura Labial, Imersão Full Face com mais de 10 ml, Imersão Olheiras - Ingresso, Imersão Preenchimento Labial (evento), Mentor Pitha.

---

## 3. Upsells do Brasil

| # | Entrada → ofertado | Página | No ar? | Checkout e preço | Fonte que liga ao funil | Equivalente Latam |
|---|---|---|---|---|---|---|
| 1 | **Ebook Olheiras Brasil → CPX** | eb.joaopithon.com.br/upsell-cpx/ (WordPress, "Upsell · CPX · Ebook") | Sim (200) | O89651368W?off=ugzaamhx · R$ 297 à vista ou 12x R$ 30,72 (de R$ 497) · bônus "Full Face guiado por ultrassom ao vivo" | Links úteis Perpétuo, aba EBOOK OLHEIRAS ("Página de Upsell"); copy "Página de UPSell - Cpx" | **Não no ar.** Copy pronta: "[DEZ-26] FEA-ES · Página de upsell - eBook Ojeras" (Adri, 30/11), CPX Latam por US$ 97, checkout em US$ "pendente". Produto CPX Latam existe (6702892) |
| 2 | **Ebook Intercorrências Brasil → CAC (Assinatura)** | lp.joaopithon.com.br/cac/upsell/ (nova, migrada em 25/11) e eb.joaopithon.com.br/upsell-cac/ (antiga) | Sim, as duas (200) | D95593160T (Assinatura CAC, 4530566) · R$ 997 à vista ou 12x R$ 99,50 (de R$ 1.997) | Links úteis Perpétuo, aba EBOOK INTERCORRÊNCIAS (aponta a antiga eb./upsell-cac/); repositório diz "upsell do CAC depois da compra do ebook". Qual das duas a Hotmart usa: não confirmado | **Não existe.** Sem produto CAC Latam na Hotmart e sem copy em espanhol |
| 3 | **FEP → Pós-Graduação** (pelo nome "Upsell - FEP" no subdomínio da Pós) | pg.joaopithon.com.br/upsell-fep/ | Sim (200), atualizada 04/05/2026 | Upsell de um clique pelo funil da Hotmart (script `hotmart-sales-funnel`), sem link de checkout no HTML; produto e preço: não confirmados | Copy "Página de UPSell - Pós-graduação" (Drive, 09/2025) | Não existe |
| 4 | FEC → produto não confirmado ("condição exclusiva para você aluno da FEC") | joaopithon.com.br/upsell-fec/ | Abre (200), classificada antiga (2024) | Sem checkout no HTML | Inventário 25/11 | Não existe |
| 5 | FEP Experience → produto não confirmado | joaopithon.com.br/upsell-fep-exp/ | Abre (200), classificada antiga (2023/2024) | Sem checkout no HTML | Inventário 25/11 | Não existe |
| 6 | Entrada não confirmada → CPX (versão 2024) | joaopithon.com.br/upsell-cpx/ | Abre (200), classificada antiga (2024) | Sem checkout no HTML | Inventário 25/11 | Não existe |
| 7 | FEP → FEF (Fios) e upsell da Imersão em Fios | sem página identificada | Não confirmado | Não confirmado | Só pastas no Drive ("15. Upsell FEP - FEF", "16. Upsell Imersão em Fios", material de 2024) | Não existe |

**Order bumps:** não foi possível confirmar nenhum. A API de ofertas da Hotmart deu erro e as páginas não mostram order bump. Conferir no painel da Hotmart (Ferramentas > Funil de vendas e Order Bump de cada produto).

**Sem upsell no Brasil (para não criar demanda inventada no Latam):** CTX e PLX têm o campo "Página de Upsell" vazio nos Links úteis; o Brasil também não tem upsell neles.

---

## 4. Lacunas para o Latam ficar igual ao Brasil (prioridade)

Critério de prioridade: primeiro o que já tem copy ou tradução pronta e produto criado (só falta execução), depois o que depende de produto novo, por último o que depende de decisão estratégica.

### Prioridade 1 · copy pronta, produto existe

1. **Upsell CPX Latam depois do Ebook Olheiras Latam.** Tem: copy em espanhol pronta (doc "[DEZ-26] FEA-ES · Página de upsell - eBook Ojeras"), produto CPX Latam 6702892 e vídeo de vendas citado na copy. Falta: oferta e checkout em US$ 97 no produto 6702892, página (pode partir do componente de upsell do repositório, o mesmo da /cac/upsell/), configurar o funil na Hotmart (Ebook Olheiras Latam 9205014 → CPX Latam), arte do bônus em espanhol e teste de compra.
2. **Página de vendas do CPX Latam.** O produto vende (29 transações em 90 dias, provavelmente por link direto ou comercial: origem não confirmada) e não tem página. Não foi achada copy de vendas em espanhol do CPX; a pasta "[ANTIGO 20-10] FEA-ES Página de Upsell CPX (HTML + JSON)" é de upsell, não de vendas. Falta: copy (Copy), página, checkout público.
3. **Combo FEB + FEBio Latam.** No Brasil o FEBio hoje é vendido no Combo 2 em 1 (80 transações em 90 dias); no Latam existem FEB e FEBio separados (US$ 197 cada), sem combo. Falta decisão de oferta e produto na Hotmart.

### Prioridade 2 · depende de produto novo no Latam

4. **Upsell CAC Latam depois do Ebook Intercorrências Latam.** Falta tudo: produto CAC (ou assinatura) em espanhol na Hotmart, conteúdo dublado, copy em espanhol, página e funil. É o par natural do ebook de intercorrências, como no Brasil.
5. **Ebook Intercorrências Latam e Ebook Olheiras Latam sem venda em 90 dias** (0 transações; os produtos foram criados em dezembro). Não é lacuna de catálogo, mas é sinal para conferir tráfego (a auditoria de 11/12 apontou o Ebook Olheiras Latam sem nenhum link rastreado).

### Prioridade 3 · decisão estratégica da gestão (produtos só Brasil)

6. **Formações e cursos gravados:** FEA Anatomia (lançamento semestral), Fios, Corporal, CAC, Imersões em aulas (Olheiras, Labial, Rinomodelação), ATSD. Cada um exigiria produto, dublagem, copy, página e checkout em espanhol.
7. **Pós-Graduação e upsell FEP → Pós:** ticket alto e com componente presencial; avaliar se faz sentido para o Latam.
8. **Presenciais (FEP Experience, Elite Injectors Congress, Elite Experience) e Elite Mentoring:** dependem de operação física no Brasil; provavelmente fora do escopo Latam (não confirmado, decisão da gestão).

### Pontos para confirmar no painel da Hotmart (não legíveis pela API)

- Quais funis de upsell e order bump estão ativos hoje, e para qual página cada um aponta (eb./upsell-cac/ ou lp./cac/upsell/).
- Qual produto o checkout S104838892W da FEP Brasil vende (3977383 ou 7357913).
- Se o Combo Total (Latam) e o Combo Vitalício (Brasil) entregam o mesmo conteúdo.
- Preço e oferta pública do CPX Latam (6702892).

---

**Rastreamento de funil:** (1) hoje não dá para medir, fim a fim, quanto do upsell vem de cada ebook, porque a ligação do funil fica no painel da Hotmart e as páginas de upsell antigas não têm evento próprio (a lp./cac/upsell/ já dispara `upsell_checkout`); (2) o Hotmart Club permite acompanhar leitura e progresso do ebook, o que ajuda a escolher o momento do upsell por e-mail e WhatsApp; (3) cada QR code e link de upsell pode levar UTM único (`sck`) para separar Brasil e Latam; (4) entra no plano: rastrear ebook → upsell → formação, Brasil e Latam, no mesmo painel. Sem métrica, otimização é palpite.

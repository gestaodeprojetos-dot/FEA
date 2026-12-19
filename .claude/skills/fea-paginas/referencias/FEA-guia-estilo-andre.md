# FEA · Guia de estilo do André para páginas novas

Mapeado em 18/12/2026 a partir da `main` do `lp-joaopithon` (código) e das páginas no ar (Playwright, 390 e 1440 px), a pedido do André: "com base no material que já temos no repositório, descobrir um padrão, mapear o meu estilo de design, para criar prévias melhores". Ajustes pontuais e páginas pequenas da Íris já estão bons; o gargalo são **páginas novas** (as prévias do CPX não chegaram no nível dele).

Quando o código e este guia discordarem, vale o código da página de referência.

---

## 1. A ideia central (o que diferencia a página do André)

1. **Cada produto tem identidade própria, não um "tema FEA" genérico.** Intercorrências é azul-marinho com ouro; Olheiras é verde-floresta com ouro e creme; PLX é grafite com vermelho e creme; CPX é cinza claro com gradiente índigo → malva → ouro. A paleta, as fontes e os ornamentos saem da **capa, do logo e das artes do produto**. Nunca usar o roxo FEA (`#5B4599`) nem Sora/Montserrat "por padrão" numa página de produto: ver a identidade do evento/produto primeiro.
2. **Toda página nova nasce de um pacote do Claude Design** (artefato com desktop e mobile), e o código copia a marcação e o texto do pacote sem mudar nada; o que é "fora do design" (checkout, eventos, `<main>`, imagens AVIF/WebP) fica comentado no topo do arquivo.
3. **Ritmo escuro/claro.** Primeira dobra escura e rica (gradientes radiais, grade sutil ou textura, produto em 3D), depois seções alternando fundo escuro da marca e fundo claro neutro, com o bloco de preço sempre no escuro e "vidro".
4. **Acabamento premium em todo detalhe**: título com metade em gradiente metálico, régua curta acima do título, botões com gradiente vertical e brilho interno, cards com borda dourada e sombra longa, ícones SVG finos desenhados à mão, selo giratório, contadores grandes, nada de caixa cinza crua.
5. **Densidade de prova**: depoimento logo na segunda dobra (print real, nunca placeholder), números do Dr. João (52.754 alunos, 44 países, +12.000 ml sem intercorrências isquêmicas), bio com foto de palestra.

---

## 2. Páginas de referência (abrir antes de começar)

| Página | No ar | Código | Quando copiar |
|---|---|---|---|
| Ebook Intercorrências BR (vendas longa, perpétuo) | https://lp.joaopithon.com.br/ebook-intercorrencias/ | `src/pages/ebook-intercorrencias/index.astro`, sala `src/layouts/EbookIntercorrenciasVendas.astro`, CSS `src/styles/ebook-intercorrencias-v2.css`, JS `src/scripts/ebook-intercorrencias-v2.js`, peças em `src/components/ebook-intercorrencias-v2/` | **Modelo principal** de vendas de produto digital (ebook, curso low ticket) |
| Ebook Olheiras BR (vendas longa) | https://lp.joaopithon.com.br/ebook-olheiras/ | `src/pages/ebook-olheiras/index.astro`, sala `EbookOlheiras.astro`, CSS `ebook-olheiras-v2.css`, JS `ebook-olheiras-v2.js`, `src/components/ebook-olheiras-v2/` | Mesma receita do Intercorrências, com outra identidade (prova que a estrutura se repete e só a pele muda) |
| PLX (vendas, curso) | https://lp.joaopithon.com.br/plx | `src/pages/plx/index.astro`, sala `PLX.astro`, CSS `plx-vendas.css`, JS `plx-vendas.js` | Vendas de curso com antes/depois, carrossel de resultados, hero centralizado com logo |
| CPX vendas, obrigado BR e LatAm (Claude Design do André, 18/12) | prévia da PR #69 (`/cpx/`, `/cpx-latam/`, `/cpx/obrigado/`, `/cpx-latam/obrigado/`) | `src/components/cpx-claude-design/VendasBR.astro` e `VendasLatam.astro`, CSS `cpx-claude-design-vendas.css`, JS `cpx-claude-design.js`; artefato `DPFmcp8NAYmAESxojuSNmZ` | **Referência mais recente de vendas de curso low ticket**: ritmo, respiro e uma metáfora visual por seção (ver seção 8) |
| CPX upsell (pós-compra com VSL) | https://lp.joaopithon.com.br/cpx/upsell/ | `src/pages/cpx/upsell/index.astro` (e `upsell-b` a `-e`), sala `CPXUpsell.astro`, CSS `cpx-upsell-ebook-olheiras.css`, JS `cpx-upsell-ebook-olheiras.js` | Upsell e página curta com vídeo (VTurb) e oferta |
| Versões LatAm | `/ebook-intercorrencias-latam/`, `/ebook-olheiras-latam/`, `/plx-latam/` | mesmas peças com props de texto em espanhol | Página Latam: reusar a BR trocando textos pelas props |

Screenshots de comparação desta análise: `/tmp/claude-0/s/967741242387/scratchpad/estilo-andre/` (temporários; refazer com o script do item 7 quando precisar).

---

## 3. Tokens

### 3.1 Paletas por produto (valores reais do CSS)

| Papel | Intercorrências (`.eib.nb`) | Olheiras (`.eo2`) | PLX (`.plx`) | CPX upsell (`.cpu`) |
|---|---|---|---|---|
| Fundo da dobra / seção escura | `#0A2340` → `#0C2A4C` (nav, nav3), radial azul `#0F6FA8` | `#223F30` → `#1C3426`; seções `#0C1A13`, `#0A3D24` | `#11121A` (deeper), `#1A1C27`, `#242735` (navy) | dobra `#EDEDED`; oferta `#1C1C1D`/`#212121`; dúvida radial `#2B1E..` |
| Seção clara | `#F2F5F9` (cinza) | `#F6EEE4` (creme) | `#FFF8F3` → `#FFF5EF` (creme) | `#F4F4F4` |
| Destaque (acento) | ouro `#E8962E`, claro `#F6C26B`, escuro `#B8701B` | ouro `#D9A22E`, escuro `#8C6212` | vermelho `#EF233C` | índigo `#3F44B8`, malva `#9A8494`, ouro `#E6B064` |
| Gradiente metálico de título | `--og: linear-gradient(115deg,#FBD38A,#F3AC4C 28%,#D27F1C 52%,#F6C26B 78%,#C8761A)`; versão para fundo claro `--og-d` (`#B8701B`→`#8A5210`) | `--goldgrad` (`#F8E08E`,`#E3B23C`,`#B8801A`…) e `--goldgrad-d` | sem gradiente: palavra em vermelho | `--grad-brand: #3F44B8 → #9A8494 → #E6B064` |
| Texto em fundo claro | `#1B2B40`, apoio `#52627A` | `#13261C`, apoio `#4A5C52` | `#242735`, apoio `#566074` | `#4A4A4A`, forte `#0B0B0B` |
| Texto em fundo escuro | `#FFFFFF`, apoio `#DCE6F2`/`#9FB3CC` | `#EAF1EC` | `#FFF5EF` (cream), apoio `#8D99AF` | `#FFFFFF`, apoio `#CFCFCF` |
| Botão de compra | gradiente vertical `#FFCF7E → #F3AC4C → #D27F1C`, texto `#0A2340` | `#F6D673 → #E3B23C → #C48C1C`, texto `#0A3D24` | sólido `#EF233C`, texto branco | `linear-gradient(100deg,#3F44B8,#6E64A6,#9A8494,#C99A64)`, texto branco |
| Rodapé | `#061528`, texto `#9FB3CC`, link `#DCE6F2` | `#072B19` | `#0B0C12` | `#0B0B0B` |
| Vermelho de alerta | só no ícone de aviso do bloco de preço | não usa | é a cor da marca | não usa |

Regra para produto novo: tirar 1 cor de fundo escuro, 1 neutro claro, 1 acento (metálico quando o produto é premium) e montar o gradiente metálico do acento em 5 paradas, como `--og`.

### 3.2 Tipografia

- **Duas ou três famílias por página, todas da identidade do produto**: uma de título com personalidade (Rajdhani 600/700 no Intercorrências; Montserrat 800 + Playfair Display 500 itálico no Olheiras; ZCOOL XiaoWei 400 no PLX; Outfit 500/700 no CPX) e uma de texto limpa (system-ui; Urbanist; Exo 2; Inter).
- **Fontes servidas pelo próprio site** em `src/assets/fonts/<produto>/` (woff2 latin + licença OFL), com `<link rel="preload">` na sala e fonte "Fallback" com métricas ajustadas para não pular a dobra (CLS). Nada de Google Fonts por `<link>` nessas páginas.
- Títulos de seção (`.t`): caixa alta, peso 700 a 800, `line-height` 1,02 a 1,1, `letter-spacing` ~0,005em, `text-wrap: balance`. Exceções que são escolha da marca: PLX e CPX usam caixa baixa (serif ou geométrica, peso 400 a 500, letter-spacing levemente negativo).
- Título de seção em **duas linhas de cor**: 1ª linha na cor do texto, 2ª no gradiente metálico (`<span>` em bloco). Ex.: "PROVAVELMENTE VOCÊ / JÁ PASSOU POR ISSO:".

| Medida | Celular (390) | Desktop (1440) |
|---|---|---|
| h1 da dobra | 21 a 29 px (Interc. 26; Olheiras 21; PLX 25; CPX 29) | 30 a 56 px (Interc. 42; Olheiras 30; PLX 50; CPX 56) |
| h2 de seção (`.t`) | 26 a 32 px | 44 a 58 px |
| Texto corrido | 15 a 16 px, `line-height` 1,6 | 15 a 17 px |
| Sobretítulo / pill / rótulo | 11 a 13 px, caixa alta, `letter-spacing` 0,14 a 0,38em | 12 a 15 px |
| Preço grande | ~48 px | ~64 a 72 px, no gradiente metálico ou no acento |

### 3.3 Grid, largura e espaçamento

- Contêiner `.wrap`: `max-width` 1360 a 1376 px, `padding-inline` 20 px no celular (32 a 48 px no desktop). Hero do PLX vai a 1480 px.
- Os blocos de leitura (FAQ, lista de capítulos, "conversa séria") ficam estreitos, ~680 a 760 px, centralizados.
- **Responsivo por container query**, não por media query: a raiz da página tem `container: nb / inline-size` (ou `pg`, `lp`) e os pontos são 720, 1000/1100 e 1200 px (`@container nb (min-width: 720px)`). Media query só para `prefers-reduced-motion` e casos do PLX (767/768 px).
- Seção `.sec`: `padding-block` 64 px (celular) → 88 px (720+) → 104 a 112 px (1100+). PLX: 72 → 104 → 136 px.
- Cabeçalho de seção `.head`: régua + título em coluna, `gap` 16 px, `margin-bottom` 36 px (64 px antes de trilhas de passos).
- Primeira dobra: `min-height` 760 a 800 px no desktop, conteúdo centralizado na vertical; no celular texto primeiro e produto embaixo.

### 3.4 Componentes visuais recorrentes

- **Régua (`.rule`)**: 64 a 72 × 3 a 4 px, raio 2 a 3 px, gradiente metálico vertical com brilho `inset 0 1px 0 rgba(255,255,255,.55)`. Fica acima de todo título de seção.
- **Botão (`.btn` / `.cta`)**: largura 100% no celular (auto no desktop, até ~500 px), `min-height` 60 a 62 px, `padding` 16 a 18 × 22 a 36 px, raio 12 a 14 px, fonte do título 700/800 em 15 a 22 px (caixa alta no Interc./CPX), gradiente vertical do acento, sombra `inset 0 1px 0 rgba(255,255,255,.55), 0 12px 28px rgba(acento,.32)`; hover sobe 2 px e a sombra cresce; `focus-visible` com contorno de 3 px no acento claro. Texto em primeira pessoa e concreto ("Quero o meu manual de intercorrências", "Garantir o protocolo por R$ 67", "Quero ter segurança").
- **Pill de abertura**: chip dourado "∞ Acesso vitalício" + texto pequeno "Livro digital do Dr. João Pithon", com versões curtas que trocam por largura.
- **Bullets com moeda**: círculo dourado com check SVG (`.coin`), primeira parte em negrito.
- **Card de vidro (`.glass`, `.qa`)**: raio 18 a 24 px, borda 1 px no acento a 35%, fundo `linear-gradient(165deg, rgba(255,255,255,.07), rgba(255,255,255,.02))`, `backdrop-filter: blur(8px)`, sombra `0 30px 60px rgba(0,0,0,.3)`.
- **Card claro de destaque**: fundo branco, borda 2 px dourada, raio 16 a 20 px, sombra longa suave (depoimento, "Este livro é para você se").
- **Transição da dobra**: entalhe em SVG com botão redondo de seta dupla animada (`.cue`) levando para os depoimentos.
- **Fundos**: radial gradients sobrepostos + grade de 64 px a 3,5% com máscara radial (Interc.), pontilhado mascarado (PLX `.v2::before`), faixa de foto de olhos (Olheiras), faixa diagonal com gradiente da marca (CPX). Nada de cor chapada sem textura na dobra.
- **Produto em 3D**: tablet com capa (`Tablet.astro`), livro + Kindle (Olheiras), selo giratório "Acesso vitalício" (`Selo.astro`), chips flutuantes de número ("29 intercorrências", "+60 figuras").
- **Animação**: entrada ao rolar com `.rv` (`animation-timeline: view()`, `animation-range: entry 0% entry 55%`; PLX usa IntersectionObserver com `.rv-on .rv.in`), linha de progresso que se preenche na seção da dor, brilho correndo no infinito, selo girando. Tudo desligado em `prefers-reduced-motion`.
- **WhatsApp flutuante**: 56 px, `#25D366`, canto inferior direito, **some quando um bloco de preço está na tela** (`.wpp.is-oculto`).

---

## 4. Receita de página de vendas, seção a seção

Ordem comum do Intercorrências e do Olheiras (o PLX segue a mesma lógica com mais prova visual). Fundo indicado entre parênteses.

1. **Primeira dobra** (escuro): pill → h1 longo e específico com o número em destaque metálico (`<em>`) → produto 3D com selo e chips → subtítulo (1 parágrafo) → 4 bullets com moeda. No PLX: logo do produto, pill, h1 centralizado, CTA já na dobra, 4 chips de benefício e o antes/depois arrastável. Entalhe com seta para a próxima seção.
2. **Depoimentos** (claro): título centralizado em duas cores; à esquerda contador grande "01 / 03", citação em destaque, setas, barras de progresso e miniaturas; à direita o print real num card branco com borda dourada. Só prints reais da pasta do André.
3. **"Provavelmente você já passou por isso"** (escuro): lista numerada 01 a 04 com ícone fino e linha vertical que se preenche ao rolar, depois a frase-virada grande ("Você não tem falta de técnica. Você tem falta de...").
4. **"E a culpa não é sua"** (escuro, mesma linha do tempo ou bloco próprio): os cursos, a informação, e "A saída" num card com borda dourada.
5. **Como usar / em 3 passos** (claro): trilha horizontal com anéis 01, 02, 03 ligados por linha dourada; título curto em caixa alta + 1 frase.
6. **O que você recebe** (escuro): Parte 1 em sanfona (`<details>` numerado, contagem à direita, "+"), Parte 2 com mockup de notebook e lista com ícone de play, Parte 3 num card de borda dourada com o infinito animado.
7. **Para quem é** (claro): card branco com borda dourada "É para você se" (checks) ao lado de card neutro "Não é para você se" (X cinza).
8. **Ancoragem e preço 1** (escuro): produto 3D à esquerda; card de vidro com a lista de itens e valores, "Valor total" riscado, título curto, "De R$ X" riscado, `12x` pequeno + parcela gigante metálica, "ou R$ Y à vista", botão, selos de pagamento e uma nota de risco com ícone de alerta.
9. **Conversa séria** (claro): régua, "Me responda com sinceridade:", pergunta grande, bifurcação desenhada em SVG tracejado para dois cards (caminho 1 neutro, caminho 2 escuro com borda dourada e o preço).
10. **Autoridade** (escuro): foto de palestra do Dr. João (braços cruzados, luz azul) em moldura arredondada; sobretítulo "Quem organizou este material", nome enorme em duas cores, 1 parágrafo e 3 números grandes separados por divisores.
11. **Preço 2** (escuro, logo abaixo da autoridade): o mesmo card de preço, centralizado, com borda dourada.
12. **Perguntas frequentes** (escuro): sobretítulo "Antes de garantir o seu", "PERGUNTAS FREQUENTES" em duas cores, 6 a 8 `<details>` de vidro com botão redondo "+", o primeiro aberto, e "Não encontrou a sua dúvida? Fale com a equipe no WhatsApp" embaixo.
13. **Rodapé** (mais escuro): assinatura "DR. JOÃO PITHON" espaçada no acento, © ano do build, Formação Especialista Academy LTDA, CNPJ 50.297.444/0001-09, Política de privacidade, Termos de uso, suporte@joaopithon.com.br. O rodapé é do design, dentro da página (a sala passa `<Fragment slot="rodape" />`).

**Upsell curto (CPX)**: tarja "Não feche ou atualize essa página" no topo, logo pequeno, h1 com palavra em gradiente, subtítulo "Assista o vídeo abaixo", VSL vertical numa moldura com borda em gradiente sobre faixas diagonais, botão e logo Hotmart; depois oferta (fundo escuro, foto grande do Dr. João à direita, chip "Bônus exclusivo", h2 com gradiente, card de preço de vidro, botão, Hotmart + "Garantia de 7 dias"); "Você ficou com alguma dúvida?" com botão verde do WhatsApp; rodapé com logo e aviso "Conteúdo exclusivo para profissionais habilitados". Blocos depois do vídeo ficam em invólucros `cta-upsell` (o VTurb mostra no tempo configurado).

Garantia: no FAQ ("Tem garantia? 7 dias") e nos selos ao lado do botão; não existe seção grande de garantia nessas páginas.

---

## 5. Componentes e arquivos para reusar (nunca reescrever)

| O quê | Caminho | Props / uso |
|---|---|---|
| Escola (head, GTM, OG, canonical) | `src/layouts/Base.astro` | `titulo`, `descricao`, `idioma`, `ogImage`, `favicon`, `gtmId`; slots `head`, padrão e `rodape` |
| Sala de produto (modelo para copiar) | `src/layouts/EbookIntercorrenciasVendas.astro` | constantes `GTM_ID`, `VK_ID`, `VK_TIPO` (`vendas`/`captura`), `CLARITY_ID`, `RODAPE`; props `titulo`, `descricao`, `imagemOg`, `indexar` (padrão false), `idioma`. Copiar para `src/layouts/<Produto>.astro`; nunca importar sala de outra marca (traz o CSS dela) |
| GTM | `src/components/Rastreamento.astro` | já entra pela escola |
| VK | `src/components/VK.astro` | `id`, `tipo` |
| Clarity | `src/components/Clarity.astro` | `id`, `esperaMs` (3000 nas de vendas) |
| Formulário ActiveCampaign | `src/components/FormularioAC.astro` | popup ou inline, destino com UTMs (ver comentário do arquivo) |
| Rodapé padrão | `src/components/Rodape.astro` | `logo`, `empresa`, `cnpj`, `idioma`, `layout` (`empilhado`/`linha`); nas de vendas do André o rodapé é do design |
| Foto responsiva | `src/components/elite-experience/Foto.astro` | `src`, `alt`, `larguras`, `sizes`, `eager` (descarta larguras maiores que o original) |
| Tablet 3D com capa | `src/components/ebook-intercorrencias-v2/Tablet.astro` | `alt`, `prioridade`, `capa` (666×936) |
| Selo giratório | `src/components/ebook-intercorrencias-v2/Selo.astro` | `idCaminho` (único por selo), `classe`, `anel`, `centro`, `rotulo` |
| Selos de pagamento | `src/components/ebook-intercorrencias-v2/SelosPagamento.astro` (e `ebook-olheiras-v2/Selos.astro`) | `textos` (3) |
| Infinito animado | `src/components/ebook-intercorrencias-v2/InfinitoVitalicio.astro` | sem props |
| Upsell migrado (modelo antigo) | `src/components/upsell/PaginaUpsell.astro` | só para upsell no padrão do WordPress (CAC); upsell novo copia o `/cpx/upsell/` |
| Checkout com repasse | `urlCheckout` + `iniciarCheckout` em `src/scripts/ebook-intercorrencias-v2.js` | `a[data-checkout][data-cta]`; repassa UTMs e `xcod`, monta `sck` e `src`; evento no dataLayer com `utm_source`/`utm_campaign`, espera o GTM até 1 s |
| WhatsApp flutuante | `iniciarWhatsApp` no mesmo script | some sobre `[data-bloco-preco]` |
| Depoimentos com miniaturas | `iniciarDepoimentos` + marcação `.dp` da página | lista `DEPOIMENTOS` no topo do `.astro` (n, tag, img, q) |

Estrutura do `.astro` no padrão dele: comentário de cabeçalho (rota, origem do design, o que é fora do design, decisões com data e autor), imports, constantes `TITULO`, `DESCRICAO`, `CHECKOUT` (com a data em que foi conferido e os valores), `WHATSAPP`, listas de conteúdo, `CONFIG` de eventos do dataLayer em `data-config`; marcação com comentários `<!-- 1 · Primeira dobra -->`; `<main>` em volta das seções; `<script>` que importa o módulo do produto. Prefixo curto de classe por página (`.eib`, `.eo2`, `.plx`, `.cpu`) para isolar o CSS; o CSS reverte o `global.css` da escola dentro do prefixo.

---

## 6. Checklist antes de mostrar uma página nova ao André

1. [ ] Partiu de uma página de referência dele (seção 2), copiando sala, estrutura de arquivos, componentes e o script; nada recomeçado do zero.
2. [ ] Identidade tirada da capa, logo e artes do produto: 1 escuro, 1 claro, 1 acento com gradiente metálico; fontes do produto em `src/assets/fonts/<produto>/` com preload e fallback.
3. [ ] Ordem de seções da receita (seção 4), alternando escuro e claro, preço duas vezes, FAQ e rodapé do design.
4. [ ] Todos os títulos de seção com régua e duas cores; h1 longo e específico com o número em destaque.
5. [ ] Tamanhos dentro das faixas da tabela 3.2 em 390 e 1440 px; `.wrap` de 1360 a 1376 px; seções com 64/88/112 px.
6. [ ] Botão no padrão (altura 60+, raio 12 a 14, gradiente, brilho, hover), texto em primeira pessoa, `data-checkout` com repasse.
7. [ ] Depoimentos são prints reais; números do Dr. João conferidos; foto de palestra na autoridade.
8. [ ] Animações `.rv` e `prefers-reduced-motion`; WhatsApp flutuante some sobre o preço.
9. [ ] **Comparação lado a lado**: screenshot de página inteira da prévia e da referência dele em 390 e 1440 px (script abaixo), olhadas juntas. Se a prévia parecer "mais simples" que a referência (fundo chapado, card cinza, botão sem brilho, título sem régua, espaço apertado), não mostrar ainda.
10. [ ] Sem rolagem lateral em 320, 390 e 1440 px; build sem erro; diff do `dist` só com a página nova.
11. [ ] `fea-revisor-paginas` (95+) e `fea-revisor-luca` sem bloqueio; nada de `[A CONFIRMAR]` visível.
12. [ ] Mensagem ao André com prévia, PR, os prints lado a lado e a pergunta "o que mais você precisa para esta página?".

### Script de comparação (Playwright)

```js
// node comparar.cjs <url-previa> <url-referencia>  → prints em ./cmp/
const { chromium } = require('playwright');
(async () => {
  const [a, b] = process.argv.slice(2);
  const br = await chromium.launch();
  for (const [nome, url] of [['previa', a], ['referencia', b]]) for (const w of [390, 1440]) {
    const p = await br.newPage({ viewport: { width: w, height: w === 390 ? 844 : 900 } });
    await p.goto(url, { waitUntil: 'networkidle' });
    const h = await p.evaluate(() => document.body.scrollHeight);
    for (let y = 0; y < h; y += 400) { await p.evaluate((y) => scrollTo(0, y), y); await p.waitForTimeout(100); }
    await p.evaluate(() => document.querySelectorAll('.rv').forEach((e) => { e.style.animation = 'none'; e.style.opacity = 1; e.style.transform = 'none'; }));
    await p.screenshot({ path: `cmp/${nome}-${w}.png`, fullPage: true });
    await p.close();
  }
  await br.close();
})();
```

---

## 7. Quando a página é muito diferente das referências

Captura, obrigado, check-in, Zoom e páginas de evento têm modelos próprios (tabela "Modelo por marca" em `docs/GUIA-NOVA-PAGINA.md` do repositório). O estilo deste guia continua valendo (identidade do produto, régua, botões, vidro, ritmo escuro/claro), mas a estrutura vem do modelo da marca. Ajuste visual de layout com mais controle continua indo pelo Claude Design (André, 10/12).

---

## 8. Comparativo CPX (18/12/2026): design do André x prévias da gestão (PRs #65 e #68)

O André refez as páginas do CPX no Claude Design. Mesma copy, mesmo preço, mesmas seções; o que muda é o tratamento. Lido lado a lado em 1440 e 390 px:

1. **Respiro**: a página dele tem cerca de 50% mais altura que a nossa com o mesmo texto (1440 px: ~15.800 px x ~10.400 px). Seção com `padding-block: clamp(88px, 8vw, 136px)`, cabeçalho de seção com 20 px entre régua, título e subtítulo e 56 px até o conteúdo. Nas nossas, as dobras ficavam coladas e o texto ocupava a largura toda.
2. **Uma ideia visual por seção, não uma lista**: cada dobra vira uma metáfora desenhada. A.R.T.I.: as quatro letras gigantes (até 290 px) que se acendem uma a uma enquanto a seção fica presa na rolagem (`position: sticky` + progresso de 0 a 1), com barra de progresso e um painel por letra. "Você deixa de perguntar / passa a perguntar": dois cards com a pergunta antiga riscada e seta no meio. Custo separado: linha do tempo por mês com cards que descem em escada e o total grande no fim. Conversa séria: caminho 1 com linha em zigue-zague apagada x caminho 2 com linha reta e ponto dourado. Garantia: selo "7" com anel tracejado em gradiente. Nós usávamos cards com texto e ícone para tudo.
3. **Ritmo claro/escuro com transição**: hero claro (`#EDEDED`) preso no topo e o resto sobe por cima "como uma folha" (borda arredondada de 28 px e sombra); depois escuro (relatos, `#1C1C1D`), claro (`#F4F4F4`), índigo profundo (`#2A1A7A` → quase preto) que junta duas ou três dobras seguidas num fundo só, claro de novo, faixa índigo da garantia e rodapé preto. Toda troca de fundo leva um fio de 3 px no gradiente da marca. Nós alternávamos fundos chapados, um por seção, sem costura.
4. **Hierarquia de título**: Outfit 500 em caixa alta, `letter-spacing: -0.02em`, segunda parte num `<span>` com o gradiente índigo → malva → ouro (`.gl` no claro, `.gd` no escuro), régua de 56 × 2 px acima; texto em Inter 17 a 19 px cinza (`#4A4A4A` / `#C9C9CC`) com `max-width` de ~680 px. Os nossos títulos tinham peso e cor iguais ao texto e régua ausente.
5. **Oferta em componentes pequenos e repetidos**: chip "Oferta especial", "DE R$ 497 POR" pequeno, "12x de" pequeno e a parcela grande; o mesmo bloco aparece em card de vidro, na faixa da garantia e num card final dividido (WhatsApp branco à esquerda, oferta índigo à direita). Selo Hotmart + "Garantia de 7 dias" embaixo de todo botão. Botão com gradiente índigo → ouro em 100 graus, caixa alta, sombra longa colorida.
6. **Técnica do design**: estilos inline com `clamp()` em quase tudo (tamanho, espaçamento, largura), poucas classes globais (`.gl`, `.gd`, `.cta`, `.pane`, `.l1`) e media queries de 760, 860, 1000 e 1100 px. Para portar: copiar a marcação como está (estilos inline incluídos), normalizar no parser do navegador (o `.dc.html` pode ter `div` sem fechar, que o Astro recusa), trocar `/_blob/` pelos arquivos do projeto (conferir o hash: muitos já existem), reescrever o script do canvas em JS puro e reverter o `global.css` da escola dentro de uma classe raiz (box-sizing, fonte e cor dos títulos, `img` em bloco).

**Para a próxima página nova:** antes de escrever código, desenhar (ou pedir ao Claude Design) uma metáfora visual por seção e o roteiro de fundos com as costuras; conferir se a altura total ficou na faixa da página do André (respiro) e se nenhuma seção ficou como "lista em card". Se a prévia parecer uma sequência de caixas iguais, ainda não está no nível dele.

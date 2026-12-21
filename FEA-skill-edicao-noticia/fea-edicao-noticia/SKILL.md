---
name: fea-edicao-noticia
description: Edita Reels verticais da FEA (Dr. João Pithon) no "modelo notícia": título em caixas brancas no meio da tela, estilo texto de stories, tela dividida com esfumaçado no meio (imagem em cima, Dr. embaixo), legenda sobre o esfumaçado, cartões de produto ou tratamento, artigo científico rolando com destaque roxo e música baixa. Usar quando pedirem para editar vídeo do Dr. no modelo notícia, "igual esse que você faz", vídeo de lista ("3 melhores produtos", "3 melhores tratamentos"), vídeo de artigo científico ("o que diz o artigo") ou "edição estilo notícia/Volpe".
---

# FEA: edição de Reels no modelo notícia

Quem pede e aprova as edições é a **Gabi (Gabriela Costa, editora da FEA)**. Responder em português, sem travessão, sempre "para" e nunca "pra".

Este estilo foi construído em revisões com a Gabi e a Keila entre outubro e novembro de 2026. Cada regra abaixo veio de um pedido delas; o histórico completo, vídeo a vídeo, está em `references/historico-videos.md`.

## Três formatos

| Formato | Painel de cima mostra | Exemplo de projeto |
|---|---|---|
| **Melhores produtos** | takes do procedimento + foto oficial do produto sem fundo, com etiqueta roxa, na hora em que o Dr. fala o nome; grade numerada no resumo | `references/projetos-exemplo/FEA-projeto-noticia-mandibula.json` |
| **Melhores tratamentos** | takes do procedimento + cartão branco com número em círculo roxo ("1 Ácido hialurônico"); os 3 cartões empilhados no fim | `references/projetos-exemplo/FEA-projeto-tratamento-codigo-barras.json` |
| - **Ritmo de imagem** (Gabi, 09/12/2026: "tá muito parado numa mesma imagem", "precisa ser um vídeo que as pessoas ficam de boca aberta"): trocar de imagem a cada 3 a 5 s; nenhum gráfico ou figura mais de ~6 s seguidos; alternar gráfico, take de procedimento, textura e Dr. em tela cheia.
- **Inserts do Dr. fazendo o procedimento** sempre que ele fala da técnica ou do produto em uso (brutos de aula e de live com agulha ou cânula na região; ex.: lábio com Revanesse Kiss, mento com Yvoire Contour). Sem quadro com sangue.
- **Insert de lábio aprovado** (Gabi, 09/12/2026, Kiss: "essa edição sim ficou legal"): o Dr. passando a **cânula dentro do lábio** de boca cheia e bem desenhada, live `Lives/Lábios Naturais com volumização .mp4` (1ijNA2LkzrIg2LWjf76xkdwXUC9_Yqatr): trechos limpos 12-15 s, 19,5-23,6 s, 70-72,5 s, 144-149,5 s (gotinha de sangue em 6-11, 40-44 e depois de 24 s; faixa de cabelo com a marca Rennova no fim, não usar). **Nunca** boca seca ou muito clara, nem take do Dr. em pé sem mostrar a boca no lugar de insert de procedimento.
- **Abertura bonita**: o primeiro quadro é a imagem mais bonita e chamativa do tema (ex.: boca vermelha bem desenhada para produto labial), nunca gráfico ou texto.
- **Cartões** (`cartao()` em `scripts/fea_artigo_lib.py`): figura de artigo e caixa de produto entram num cartão branco arredondado com sombra sobre gradiente lavanda e etiqueta roxa; a função corta as margens brancas da foto sozinha. Nunca a página crua com linhas do PDF aparecendo.
- **Gráfico em português no lugar de figura em inglês**: refazer o dado como barras (`fea_grafico_reologia.py`, `FEA_X0` para rótulos longos), citando a fonte no subtítulo.

**Série Pithon avalia: obrigatório**
- **Caixa do produto** na tela nos primeiros 5 s e de novo quando ele cita o nome (Gabi, 09/12/2026: "cadê? que produto é esse?"). Foto oficial em cartão.
- **Textura do gel** do próprio produto quando existir (ex.: Yvoire Contour na bandeja e entre os dedos), senão a da pasta de G' correspondente.
- Insert do Dr. aplicando (ou de procedimento na região de indicação do produto).

**Vídeo de artigo** | fotos e figuras do artigo, página rolando com destaque roxo nos trechos que o Dr. comenta, takes clínicos do tema | `references/projetos-exemplo/FEA-projeto-artigo-palpebra.json` |

## Padrão visual (não mudar sem pedido)

| Item | Regra |
|---|---|
| Formato | 1080x1920, 30 fps, H.264 CRF 18, AAC 192k. Nunca HEVC |
| Tela dividida | painel de cima de 1000 px; esfumaçado de 820 a 1000 px. **O Dr. fica em largura total e mais baixo**: `dr_escala` 1,0 + `dr_desce` ~580 (topo do cabelo em y ~1080, logo abaixo da legenda; Keila, 10/12/2026: 720 ficou "muito baixo", marcou a linha). Conferir com `--quadros`: o topo da cabeça varia com o quanto o Dr. está perto da câmera no bruto. Valores que deram certo: Ammi Defyne, Hyafilia, Artfiller 620; Nódulos e Swift 720 (Dr. mais longe da câmera). **Nunca reduzir o Dr. com bordas laterais desfocadas** (Gabi, 09/12/2026: "ficou horrível"; substitui a regra anterior de `dr_escala` 0,68 a 0,72). Bruto já aberto (Dr. de corpo inteiro na mesa): `dr_escala` 1,0 com `dr_desce` padrão (480) |
| **Velocidade** | **1,2x** (Keila, 10/12/2026: 1,1x "ainda muito lento"; antes Gabi, 09/12/2026, pediu 1,1x): o render acelera vídeo e voz no final (`atempo`), `velocidade` 1,2 no projeto. Os tempos do projeto continuam sendo do bruto; `--quadros` usa o tempo antes de acelerar |
| Movimento | todo insert tem um empurrão lento de 7% (`empurrar` 0,07), nada fica parado |
| Transição | deslizante de 0,38 s, o painel novo empurra o antigo pela direita |
| **Título** | **Estilo "nativo"** (escolhido pelo Dr. João em 02/12/2026: a barra dourada com caixas "tem muita cara de edição de inteligência artificial"; referência aprovada: "A dupla que transforma a pele da noite para o dia"): caixas brancas **retas**, coladas uma na outra, texto preto em negrito (Sora Bold 62), **cada linha centralizada**, **sem barra dourada**, bloco **acima da cabeça do Dr.**: a última linha termina no fim do esfumaçado (y 985), sobre a parte de baixo da imagem de cima (Gabi, 02/12/2026: "o título ficou na cara do doutor"; conferir o quadro de 1 s, porque em brutos com o Dr. enquadrado alto o meio da tela cai na testa). Entra e sai com fade curto, como texto de stories. **Linhas equilibradas** (Gabi, 09/12/2026: "grande na primeira, pequeno na segunda, grande na terceira fica feio"): o script redistribui as palavras sozinho (`equilibrar_linhas`): 2 ou 3 linhas de largura parecida, quebra de preferência depois de ":" ou "?", nunca artigo ou preposição no fim da linha, nunca linha do meio mais curta que as outras. Fica ~5 s (`headline_fim` 4,6). Nunca no topo. O estilo antigo (barra dourada deslizando) só volta com `"estilo_titulo": "telejornal"` no projeto, se pedirem |
| Legenda | padrão FEA (Montserrat Bold 56, contorno preto). **Na tela dividida fica no meio, sobre o esfumaçado, acima do cabelo do Dr.** (nunca na cabeça ou no rosto; conferir um quadro de tela dividida antes do render); em tela cheia, na altura padrão. **Sem legenda enquanto o título está na tela** |
| Título x tela cheia | se a cena vira `cheio` antes do fim do título, o título sai antes (automático), para não passar pelo rosto do Dr. |
| Produto | foto oficial (pasta do Drive `2. Produtos > REOLOGY MAP > 30. Imagens de produtos` ou site do fabricante), recortada sem fundo (`scripts/fea_recortar_produto.py`), etiqueta roxa `#5B4599` com o nome oficial. **Mostrar todos os produtos que o Dr. cita**: a grade tem o mesmo número que ele fala |
| Cartão de tratamento | `scripts/fea_cartoes_tratamento.py` (número em círculo roxo, texto Sora azul-escuro) |
| Fundo do painel de produto | quadro do próprio bruto, desfocado, com 35% de lavanda `#D0D1E9` |
| Música | só licença livre (Mixkit, CC0). Produtos e tratamentos: "Cat Walk" (Mixkit 371, a partir de 12 s, 28 dB abaixo da voz, `nivelar`). **Tema tenso (intercorrência, nódulo, necrose) e vídeos de artigo: música neutra estilo notícia, baixa**: "Relaxation 03" (Mixkit 747, 30 dB abaixo da voz). Nunca música alegre em tema tenso, nunca trilha de terror |

## Regras de edição (todas vieram de revisões da Gabi e da Keila)

**Imagens**
- O B-roll mostra **exatamente o que o Dr. está falando** (falou de lábio, aparece lábio). Nada de B-roll genérico.
- **Primeiros inserts de impacto**: o take mais forte abre o vídeo; nos 2 primeiros, só a região do tema, bem evidente (zoom 1,4 a 1,7 recortando os olhos fora).
- Cada insert dura de 2 a 4 s; nunca trocas de 1 s. No máximo 2 inserts seguidos da mesma paciente.
- **Quando o Dr. cita intercorrência, mostrar imagem de intercorrência do tema** (banco da equipe `3. Conteúdos/5. INSERTS VIDEOS/Intercorrências`: necrose nasal, edema periorbital).
- **PROIBIDO: a paciente de cabelo escuro do vídeo `ptose por toxina botulínica .mp4`** (banco de Intercorrências): não tem autorização de imagem (Isabela, Social Media, e Gabi, 02/12/2026: "essa moça não pode colocar"). Nunca usar, em nenhum recorte. Já saiu no vídeo da pálpebra; nos próximos, não. Antes de usar qualquer pessoa do banco de inserts, confirmar com a Gabi se tem autorização.
- Antes e depois entra **sem aviso de "imagem ilustrativa"** (o público é profissional).
- Insert de procedimento = agulha ou cânula trabalhando dentro da região; não serve anestesia, agulha só se aproximando, sangue escorrendo ou cara de dor.
- Vídeo já editado (com legenda gravada) só serve recortado com `cy`/`zoom` para a legenda gravada ficar fora do quadro.
- **Textura do gel (reologia)**: quando o Dr. falar de reologia, G', viscosidade ou textura do ácido hialurônico, usar os takes da pasta `2. Produtos > REOLOGY MAP > APLICATIVO > INSTRUÇÕES > IMAGENS > GERAL > analise visual` (1Cbz7Xt47Q4-YDMlJ6vDhm1H1VJUVbOPW), indicada pelo Dr. em 02/12/2026, com subpastas **Alto G'** (mais durinho, textura grumosa e resistente: IMG_0653, Rennova Lift Plus, Yvoire Contour), **moderado G'** (entre o mel e o alto: IMG_0647, IMG_5825, IMG_5826) e **baixo G'** (mais viscoso, como mel: IMG_0666, Neuramis Deep, Belotero Intense). Mostrar a textura que corresponde ao que ele está falando.
- **Nada de B-roll de banco com pessoas idosas genéricas** (Gabi, 02/12/2026: "esses takes desse pessoal velho, não gostei"): preferir sempre takes de pacientes do próprio Dr. que mostrem o que ele fala; banco livre só para objetos ou cenas sem rosto.
- **Zoom moderado** (Gabi, 03/12/2026: "muito zoom, não dá nem para ver direito o lábio"): takes de 720p ficam com `zoom` 1,0 a 1,15 e a região inteira no quadro (lábio completo, com nariz ou queixo de referência). Se a legenda gravada do vídeo original entrar no quadro, trocar o take, não subir o zoom.
- **Rugas**: quando ele falar de rugas, linhas finas ou pele fina, mostrar pele com rugas de paciente da FEA (ex.: `00 - Brutos/B roll Boca com código de barras/IMG_8292`).
- Fontes permitidas: brutos da FEA (pacientes com autorização), bancos de licença livre (Pexels, Mixkit, Wikimedia Commons com crédito) e figuras de artigo de acesso aberto (CC BY, citando). **Nunca foto de paciente achada no Google** e **nunca imagem gerada por IA**. Nunca pastas "NÃO AUTORIZADO".
- Imagem que pareça estranha ou fora de contexto sai (ex.: câmara hiperbárica com fileiras de poltronas "parecia um avião"; cápsulas e central de controle "pareciam coisa de astronauta").

**Vídeo de artigo**
- **O artigo sempre aparece rolando na tela nos trechos em que o Dr. fala do estudo** (título, métodos, resultado, conclusão), com destaque roxo no trecho que ele cita. Imagens clínicas ficam no começo, nos trechos de explicação.
- Usar o PDF que veio na pasta do bruto. Conferir a licença (selo CC BY ou "open access"). Renderizar a 220 dpi (`pdftoppm -r 220 -png artigo.pdf p`) e achar as coordenadas do destaque com `pdftotext -bbox-layout` (pontos x 220/72).
- Clipes com `scripts/fea_artigo_lib.py` (página rolando, figura inteira, foto cheia, figura em faixa A|B|C deslizando, vídeo de baixa resolução recortado). O clipe de rolagem tem que durar mais que a cena, senão reinicia.
- Figura de baixa resolução que fica borrada ao ampliar: trocar por take do tema.
- Na entrega, colocar o PDF do artigo na mesma pasta do vídeo (o CTA é "comenta QUERO e eu te mando o artigo").

**Cortes e áudio**
- **Começo**: o vídeo abre com o Dr. já falando. O `manter` começa na primeira sílaba de verdade (energia acima de ~-30 dB), não num clique ou respiro antes dela.
- **Fim**: termina ~0,15 s depois do fim da última palavra (o render soma 0,4 s de folga). Colado na palavra fica "rápido"; mais de 1 s fica "espaçado". Se a gravação para no meio da palavra, terminar na frase inteira anterior.
- **Tropeços**: retranscrever com `vad_filter=False`, `condition_on_previous_text=False` e olhar palavras com probabilidade < 0,6; frase sem sentido sai do `manter` (bordas `"exato"`). Nunca cortar no meio da palavra.
- **Gaguejo ("o o o o")**: o Whisper esconde a repetição numa palavra só; sinal é uma palavra curta com duração longa demais (ex.: "a" de 1,4 s) e vários picos no envelope de energia. Cortar do início ao último pico, deixando só a última repetição (Gabi, 09/12/2026: "ele precisa falar direto"). Conferir retranscrevendo o áudio emendado. Não usar prompt com repetições (alucina).
- **Ritmo**: nenhum take de cobertura passa de ~4 s no bruto (~3,3 s no vídeo final); cena longa vira duas com takes diferentes (Keila, 10/12/2026: "muito monótono, não prende"). Nunca usar gravação antiga do Dr. (camisa azul no quadro branco, `yv_adp.mov`) nem do carro de óculos (`yv_mand.mov`).
- **Variedade de paciente e de reologia** (Keila, 10/12/2026: "takes muito repetitivos da paciente", "vídeos de reologia muito repetitivos"): no máximo ~1/4 das coberturas com a mesma paciente; alternar 4 ou 5 pacientes diferentes do mesmo procedimento, sem a mesma paciente em cenas seguidas. Gel/bandeja/reômetro somados no máximo ~9 aparições em 2,5 min. Banco de mento com outras pacientes: reels já publicados no Drive (`3. Conteúdos / 2. INSTAGRAM / 0 2026`, ex.: "13- Mento com 0,3 mL", "2-, 4- e 6- Mento feminino"); recortar com `cy` ~0,54 e `zoom` 1,1 para não pegar a legenda gravada nem o título dos primeiros segundos.
- **Não repetir paciente entre vídeos da mesma série** (Keila, 10/12/2026: Bio diluído repetia as imagens de paciente do Nódulos): antes de montar, listar os `arquivo`+`src` dos projetos irmãos e usar pacientes diferentes. Banco de bioestimulador com outras pacientes: reels publicados "4- Bioestimulador para região cervical", "5- ... para papada", "9- ... em moldura facial", "9- ... em pescoço" (os dois últimos também têm o Dr. de camisa escura misturando seringas, bom para diluição).
- **Take de procedimento mostra a ação**: diluição = mãos com seringas e conector; nunca o Dr. só segurando a caixa no lugar do preparo.
- **Ritmo**: `"tirar_silencios": {"minimo": 0.18, "folga": 0.06, "limiar_db": 50}`.
- **Chiado**: medir o bruto **inteiro** com `scripts/fea_medir_chiado.py` (pausas e durante a fala). Se der chiado: `"limpar_ruido": "<pasta>/models/sh.rnnn"` + `"limpar_ruido_forte": true`. Se o filtro forte apagar a pergunta final falada baixo: `"limpar_ruido_suave_depois": <s do vídeo final>`. Não medir chiado no vídeo pronto (os silêncios foram cortados).
- **Ácido hialurônico na legenda** (Gabi, 03/12/2026: "várias vezes ácido lurônico"): a transcrição erra a palavra de vários jeitos e às vezes a separa de "ácido" na quebra de linha. Corrigir **palavra por palavra**: `["\\b(lor|alur|lur|hilur|halur)[ôo]nicos\\b","hialurônicos"]`, `["\\b(lor|alur|lur|hilur|halur)[ôo]nico\\b","hialurônico"]`, `["\\b[aá]ça\\b","ácido"]` e hialuronidase (hidrondase, hialuridase, aluronidase, hidrodase). Depois do render, procurar no `.ass` se sobrou alguma grafia errada.
- **Legenda**: corrigir pelas `correcoes` do projeto: "pra" vira "para", nomes técnicos (ácido hialurônico, hidroxiapatita, câmara hiperbárica), CTA em maiúsculas ("QUERO").
- Grafias oficiais de produtos já estão em `CORRECOES` do `scripts/fea_editar_video.py`.

## Fluxo

1. **Ambiente** (uma vez por máquina): `bash scripts/fea_preparar_ambiente.sh TRABALHO` baixa as fontes (Sora e Montserrat), o modelo de ruído RNNoise, as duas músicas e instala as bibliotecas. Anotar o caminho do ffmpeg que ele imprime.
2. **Bruto**: baixar o vídeo (e o PDF, se for artigo) para `TRABALHO/dl/`. Extrair o áudio: `ffmpeg -i bruto.MOV -ac 1 -ar 16000 TRABALHO/an/X.wav` e `-ar 48000` para a medição.
3. **Transcrever**: `FEA_MODELOS=TRABALHO/models python3 scripts/fea_transcrever.py TRABALHO/tr TRABALHO/an/X.wav` (o modelo Whisper tem 1,6 GB e é baixado na primeira vez; a variável `FEA_MODELOS` faz ele ficar na pasta de trabalho, nunca dentro da skill). Ler a fala inteira e marcar os tempos de cada assunto.
4. **Medir o chiado** no bruto inteiro (`scripts/fea_medir_chiado.py`).
5. **Procurar takes** para cada trecho da fala (brutos do Dr., banco de inserts, B-roll livre). Conferir cada take a 1 quadro/s antes de usar.
6. **Montar o projeto JSON** copiando o exemplo do formato (`references/projetos-exemplo/`): `headline`, `manter`, `correcoes`, `fundo_produto` (quadro do bruto), `musica`, `cenas` (tempos em segundos do BRUTO; tipos `broll`, `produto`, `produtos`, `cheio`). Trocar `TRABALHO` e `ffmpeg` pelos caminhos reais.
7. **Conferir quadros** sem renderizar: `python3 scripts/fea_editar_noticia.py projeto.json --quadros 1,3,6,12,20`.
8. **Render**: `python3 scripts/fea_editar_noticia.py projeto.json` (~1 min a cada 20 s de vídeo).
9. **Revisão obrigatória antes de entregar**:
   - mosaico 1 quadro a cada 2-3 s (`ffmpeg -i out.mp4 -vf "fps=1/2.5,scale=150:-2,tile=14x2" -frames:v 1 mosaico.png`);
   - transcrever o MP4 pronto: começo na primeira palavra, fim inteiro, nenhuma palavra cortada, pergunta final audível;
   - conferir que o título não cobre o ponto importante do insert (ajustar `cx`/`cy` do take, não o título).
10. **Entregar** no Drive (pasta do mês indicada pela Gabi, numeração `1-`, `2-`...), com o mesmo link ao corrigir (substituir o arquivo), registrar na planilha de edições e avisar a Gabi com uma tabela "fala do Dr. / o que aparece".

## Scripts

| Script | Função |
|---|---|
| `scripts/fea_preparar_ambiente.sh` | fontes, modelo RNNoise, músicas e bibliotecas |
| `scripts/fea_transcrever.py` | transcrição com tempo por palavra (faster-whisper) |
| `scripts/fea_medir_chiado.py` | decide se o bruto precisa de filtro de voz |
| `scripts/fea_editar_noticia.py` | render do modelo notícia (usa `fea_editar_video.py` para cortes e legenda) |
| `scripts/fea_cartoes_tratamento.py` | cartões numerados dos tratamentos e resumo dos 3 |
| `scripts/fea_recortar_produto.py` | foto de produto sem fundo |
| `scripts/fea_cartao_foto.py`, `scripts/fea_antes_depois.py` | cartão de foto e quadro de antes e depois |
| `scripts/fea_artigo_lib.py` | clipes de artigo (rolagem com destaque, figuras, fotos, faixa, cartão de figura ou produto) |
| `scripts/fea_grafico_reologia.py` | gráfico de barras em português (G', oclusão, comparativos) |
| `scripts/fea_ilustracao_particulas.py` | ilustração vetorial de morfologia de partículas (sem IA) |
| `references/exemplos-clipes-artigo/` | scripts reais dos vídeos de artigo já aprovados |

Requisitos: Python 3 com numpy, pillow, scipy, faster-whisper (PyAV entre 12 e 14), ffmpeg com `arnndn` e `libass`, poppler-utils (pdftoppm, pdftotext) para artigos.

## Conteúdos especiais (pasta de brutos `0000- conteúdos especiais`, dezembro de 2026)

Pedido da equipe: um por dia. **Entrega** (Gabi, 09/12/2026): tudo numa pasta só, `12- Dezembro/31- Conteúdos especiais` (1-5hz2tQLLjKd0FYLDsS5qr1f9hoHqKAo); quando o vídeo tem artigo ou material, criar dentro dela uma subpasta com o nome do vídeo, com o vídeo e o material juntos (ex.: `1- Nódulos de bioestimulador: como se formam`, com o PDF). Não criar uma pasta nova em 12- Dezembro para cada vídeo.

**Série "Pithon avalia"** (Gabi, 09/12/2026): abrir com uma entrada "Pithon avalia: [nome do produto]" (título nativo, ex.: linhas "Pithon avalia:" / "Revanesse Kiss"); seguir o formato da série de 2025 (`2025/07 - Julho/00 - Postados/01 - Pithon avalia - ...`, `12 - Dezembro/00 - Postados/07 - Pithon Avalia - Ellense`). Brutos: Yvoire Contour, Ammi Defyne, Revanesse Kiss, Artfiller Universal e Lips, Hyafilia S (cada um com o vídeo do Dr. e uma gravação de tela).

Feitos: artigo nódulos (IMG_9963, McCarthy et al. 2024, `FEA-projeto-artigo-nodulos-caha.json`, takes `OK. Bioestimulador radiesse` IMG_4714 36 s diluição e IMG_4718 9-26 s cânula; sem mostrar a caixa do produto).

**Aprendizados de 10/12/2026 (Keila: "aplica essas orientações nos próximos")**: velocidade 1,2x (padrão do script); Dr. em largura total com o cabelo na linha azul; takes de no máximo ~4 s do bruto; nunca a mesma paciente em cenas seguidas, cada paciente no máximo ~1/4 da cobertura e **nunca repetir paciente dentro da mesma série** (Pithon avalia: Kiss lábios naturais/cânula; Yvoire mento p1, p2, p3, p5; Ammi a24, a22, a12; Hyafilia f10, f11, f23; Artfiller Universal u_bc da pasta `11- Novembro/21- 3mL, bio e toxina` (11- Bigode chinês), Artfiller Lips l_pjul `07 - Julho/48- Preenchimento full face/4- Pertuito no lábio feminino`, l_pset `09- Setembro/17- 4mL e toxina/8- Pertuito para labios`, l_barbie `06 - Junho/27- Paciente Barbie/23- Pertuito nos lábios` (f10 = `12- Dezembro/10- Full face 5mL` e f11 = `11- Novembro/11- Full face mais fios`, não reutilizar). Artigo: Nódulos r4714/r4718, Bio b1 a b4, Swift f26, f10, f11, f23); no máximo ~9 takes de gel ou reologia; nada de takes antigos do Dr.; take de procedimento mostrando a ação; sem sangue (descartar o take inteiro se a gota aparece); legenda queimada dos reels de origem cortada com `cy` 0,45 e `zoom` 1,1.
- **Palavra sumindo da legenda depois de um respiro cortado**: o Whisper puxa o início da palavra para antes da pausa; o render agora joga a palavra para depois do corte (corrigido em `fea_editar_noticia.py`). Nome de produto no começo de bloco ficava minúsculo ("ammi"): incluir o nome em `NOMES_PROPRIOS` de `fea_editar_video.py` (já tem Ammi, Hyafilia, Artfiller, Swift).
- **Gráficos**: `FEA_MD=240` (margem direita) para o valor da barra mais longa não sair do painel; `FEA_H=130` para 5 barras (linha inteira do fabricante). Valores sempre da tabela do estudo reológico (0,7 Hz); se o Dr. fala outro número, a legenda segue a fala e a observação vai para a planilha (Artfiller Universal: ele fala 31 de viscosidade, a tabela tem 35,15).
- **Caixa do produto sem foto oficial**: recortar o quadro do bruto em que o Dr. segura a caixa e usar `cartao()` (Ammi, Artfiller).
- Bruto em que o celular filma o notebook (Hyafilia, Artfiller): nesse trecho a parte de baixo mostra a tela; usar `cheio` só onde a tela ajuda e gráficos próprios no painel.
- Paciente idosa do próprio bruto (Artfiller Universal 69 a 90 s): trecho cortado inteiro, junto com a promessa "acompanhe a técnica" que não existe no reel. Elogio à seringa e "produto fantástico" cortados (tom comercial).
- Antes de editar um bruto, procurar no Drive se ele já foi editado: o Artfiller Volume (IMG_9996) já existe em `12- Dezembro/29- Art Filler Volume` (modelo antigo).
- **Palavra sumindo depois de respiro (2ª causa)**: `ancorar_na_voz` pode puxar o início da palavra para dentro do respiro cortado e o meio cai fora do trecho mantido ("metodologia", Artfiller Lips). `remapear_palavras` agora joga a palavra para o lado do respiro curto (< 0,6 s) onde ela mais aparece; corte de edição maior continua fora. Conferir sempre no `.ass` as palavras perto de cortes.
- **Gráfico com 5 barras**: `FEA_H=105`, `FEA_Y0=235`, `FEA_GAP=18` deixam a 5ª barra acima do esfumado (y < 820).
- **Série Tratamentos (IMG_7928 ponta do nariz, IMG_7929 glabela)**: takes do banco de procedimentos com ação visível (agulha ou cânula entrando); take aberto de sala não serve. Take com split-screen do Dr. antigo embaixo (Rinomodelação columela): recortar só a metade de cima (`cy` 0,3, `zoom` 1,3). Marcação vermelha grossa na pele lê como sangue no celular: escolher o trecho do take em que a marcação aparece fina (Glabela com cânula, 34 a 46 s). Pacientes usados: n_dep, n_dep2 (`8- Aplicação depressor do septo nasal`), n_col, n_rino; g_tox, g_pad, g_fios, g_can.
- **Microfone do Dr. estourando ("chiando")** (Keila, 10/12/2026, série Tratamentos IMG_7922 a IMG_7929): o microfone sem fio satura nas sílabas fortes e vira chiado de banda larga até 19 kHz, colado na voz; o RNNoise não tira. Diagnóstico: `showspectrumpic` do bruto mostra faixas verticais cheias até 19,2 kHz. Correção: `"tirar_estalo": true` no projeto (adeclip + `fea_tirar_estalo.py`, que rebaixa o agudo acima de ~3,5 kHz só nos quadros estourados, detectados pela energia de 11 a 18 kHz), e então uma passada só do RNNoise com afftdn leve, lowpass 8 kHz e de-esser. Vídeo já entregue sem o bruto: `fea_tirar_estalo.py audio.wav saida.wav -22` no áudio final e remux com `-c:v copy` (limiar fixo -22 dB quando o vídeo inteiro está estourado, senão o automático fica alto demais).

- **Notícia sensível (morte ou intercorrência grave de terceiros, 10/12/2026):** sem música; checar os fatos na imprensa e pôr "causa ainda em investigação" no cartão de notícia; nunca nomear nem mostrar a vítima; cortar da fala afirmação absoluta sobre a causa e julgamento da conduta da vítima, e listar esses cortes para a Keila aprovar. Cascata fisiopatológica em cartões numerados (`fea_cartoes_morte_botox.py` é o modelo). Take de seringa com rótulo legível ou pele avermelhada fica de fora.

- **Take segue a fala, região por região** (Keila, 21/12/2026, Art Filler Lips): produto de lábio leva take de lábio; quando o Dr. fala de outra região ("vou usar para a têmpora"), o take daquele trecho é da região citada. Nada de região aleatória "para variar".
- **Abrir falando** (Keila, 21/12/2026): respiração antes da primeira frase ou logo depois do título sai do corte (o `tirar_silencios` não pega respiração, é preciso ajustar o `manter`). Primeiro take com boca bem desenhada e chamativa.
- **Caixa do produto = foto oficial** (Keila, 21/12/2026): nunca recorte do bruto com o Dr. segurando; baixar a foto do site de distribuidor (ex.: glowhealth.eu) e montar com `A.cartao`.
- **Não cortar o fim no meio da frase** (Keila, 21/12/2026): o vídeo termina quando a frase do Dr. termina, mesmo que seja chamada para a técnica; corte no meio dá sensação de vídeo interrompido.

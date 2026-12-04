# FEA: padrão de edição de vídeos verticais (Reels de procedimento)

Versão 1.0 · criado em 23/09/2026 · responsável: Keila Quaresma (aprovação) · execução: Claude

## De onde veio o padrão

As referências analisadas foram as pastas de setembro "2- Full face 3ml", "4- Full face 4ml", "17- 4mL e toxina" e "19- Full face e toxina". A pasta "4- Full face 4ml" é a edição anterior do mesmo material bruto da pasta de julho (IMG_5481 a IMG_5489). O alinhamento quadro a quadro deu entre 97% e 100% de correspondência, então os cortes da editora foram reproduzidos exatamente.

## O que a editora faz (e o script replica)

| Item | Padrão |
|------|--------|
| Formato | vertical 1080x1920, 30 fps, sem zoom nem reenquadramento, áudio original sem trilha nem normalização |
| Cortes | remove conversa fora do tema (agenda, assuntos pessoais) e trechos repetidos; mantém fala clínica e também trechos sem fala em que o procedimento aparece |
| Título | nos primeiros 3 segundos, branco, centralizado; a legenda só entra depois que o título sai |
| Legenda | frases curtas (1 a 2 linhas), brancas, centralizadas no terço inferior, começando com minúscula, sem ponto final |
| Encerramento | as edições de agosto e começo de setembro tinham CTA da Imersão Full Face 10 mL; as de 16/09 em diante não têm mais. **Padrão atual: sem CTA** |

## Ajustes pedidos pela Keila (23/09/2026)

| Item | Referência | Novo padrão |
|------|-----------|-------------|
| Fonte | sans-serif padrão do app | **Montserrat** (título ExtraBold, legenda Bold) |
| Título | cerca de 95 px | **ExtraBold 116 (ASS), entrelinha 0,78**, centralizado, 2 linhas equilibradas acima de 14 caracteres (até ~22 por linha), contorno preto sólido 4 px; medido na referência de 24/09 |
| Legenda | cerca de 40 px, a 78% da altura | **Montserrat Bold 56 px, contorno preto, a ~80% da altura** (ajuste de 24/09: a versão de 36 px ficou pequena) |
| Duração máxima | sem regra | **3 minutos**. Corta o máximo possível; se ainda passar, divide em Parte 1 e Parte 2 |
| Divisão | não havia | Título igual com "Parte 1" (ou "Parte 2") embaixo; nos 3 s finais da Parte 1 entra "Parte 2 no perfil" no estilo do título |
| Títulos | editora | exatamente os da imagem enviada na pasta de brutos |

## Regras de texto nas legendas

- Nunca "pra": sempre "para" (também "pro" vira "para o").
- Correções técnicas fixas no script: carpule, têmpora, interfascial, bolus, mL, nomes de produto com grafia oficial.
- Trechos em que a transcrição automática "inventa" fala sobre silêncio (por exemplo, "tchau" repetido) são removidos da legenda.
- A interjeição "ó" não entra na legenda.
- Cânula em calibre x comprimento (22x70); G linha = G', G duas linhas = G''.
- Entrelinha 0,78 no título e 0,80 na legenda, medidas em pixels nas referências da Keila.
- Vídeo começa assim que o Dr. começa a falar (sem silêncio no início) e nunca termina com frase cortada; trecho silencioso repetindo o procedimento do outro lado é cortado.
- Cortar: espelho para a paciente se ver, pedido de "fecha o olho", conversa de fundo (ou silenciar) e conversa pessoal ou de histórico da paciente.
- Cortar tudo que dá errado: sangramento visível, agulha estourando, intercorrência, dor, fala ao fundo, e o tempo procurando o pertuito.
- Corte sempre no respiro entre palavras, nunca com o começo da palavra seguinte.
- Legenda só aparece quando há voz no áudio: nada de palavra solta no silêncio.
- Gemido ou expressão de dor da paciente: cortar ou silenciar; no meio do procedimento, zoom no ponto tratado.
- A Keila revisa as legendas antes de finalizar.

## Pontos de atenção de compliance

- Menção falada a marcas de ácido hialurônico (Neuramis Volume, Revanesse Kiss) nos vídeos de bigode chinês, pré-jowl, têmporas e preenchimento labial: mantida com aprovação da Keila em 23/09/2026.
- Nome da paciente é falado no vídeo 1 (mantido na edição anterior).

## Fluxo técnico

1. Baixar brutos e referências (pastas com "qualquer pessoa com o link"; voltar para Restrito depois).
2. Transcrever com Whisper large-v3-turbo (palavras com tempo).
3. Definir trechos mantidos (`manter`) por vídeo no `projeto.json`.
4. `python3 fea_editar_video.py projeto.json --previa` para revisão (720p, abaixo de 30 MB); sem `--previa` para o final em qualidade total.
5. Revisão da Keila, correções, render final e envio para a pasta de destino no Drive.

Passo a passo completo na skill `.claude/skills/fea-edicao-reels/SKILL.md`.

## Versão em espanhol de criativo já editado (04/12/2026)

Pedido da Keila: "a mesma edição, só que dublado e legendado em espanhol" (criativos do ebook de intercorrências, editados por designer, voz do Dr. em off).

- Dublagem: HeyGen `create_video_translation` sobre o vídeo editado, Spanish, só áudio, sem duração dinâmica (mantém o tempo da edição).
- Todo texto em português sobreposto (título, legenda, pílulas laranja, rótulos e cartelas dos casos clínicos, CTA) é removido quadro a quadro e redesenhado em espanhol no mesmo estilo e posição. Remoção usa o quadro do bruto alinhado por homografia quando é filmagem e inpainting em fundo liso ou desfocado.
- Legenda em espanhol segue a posição da legenda original em cada quadro, com as mesmas palavras de destaque em laranja.
- Script: `fea_versao_espanhol.py` (`palavras`, `analisar`, `renderizar`; instruções no topo do arquivo). Saída H.264 CRF 18, AAC 192k.
- Capa do ebook e textos dentro das páginas filmadas ficam em português (fazem parte da filmagem).

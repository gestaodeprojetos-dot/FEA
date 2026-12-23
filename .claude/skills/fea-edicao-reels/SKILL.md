---
name: fea-edicao-reels
description: Edita vídeos verticais de procedimento da FEA (Dr. João Pithon) no padrão da equipe - cortes, título Montserrat grande e centralizado, legenda automática em Montserrat Bold com contorno preto, limite de 3 minutos com divisão em Parte 1/Parte 2. Usar quando a Keila pedir para editar vídeos, Reels, cortes de procedimento, legendar vídeos ou "editar a pasta" de brutos do Drive (full face, toxina, preenchimento, anestesia etc.).
---

# FEA: edição de Reels de procedimento

Padrão aprovado pela Keila em 23/09/2026 ("é assim mesmo que quero"). Detalhes visuais e histórico em `FEA-edicao-videos/FEA-padrao-edicao-videos.md`. Scripts em `FEA-edicao-videos/`.

## Entrada que a Keila manda

1. **Link da pasta de brutos** no Drive (vídeos .MOV do iPhone + uma **imagem com os títulos**).
2. **Pasta de destino** e o **nome da subpasta** a criar (ex.: dentro de "Setembro", `20- Full face 6mL e toxina`). Criar com o MCP do Drive (`create_file`, mimeType de pasta).
3. Às vezes, pastas de referência.

Os títulos são **exatamente** os da imagem (ler com `read_file_content` do Drive, que faz OCR). Às vezes o nome de cada arquivo já é o título. Numerar `1- Título`, `2- Título`... na ordem da imagem, contínuo mesmo se a imagem reiniciar a numeração.

**Títulos inventados (quando não há imagem de títulos):** nunca colocar nome de produto na headline (ex.: "mento feminino com Volumax" errado; "mento feminino" certo). Exceção: se a headline já veio pronta na imagem de títulos, manter como está (pedido da Keila, 02/10/2026).

**Atenção à ordem (pedido da Keila, 26/09/2026):** a imagem de títulos às vezes está na **ordem de postagem**, e não na ordem dos arquivos. Nunca casar título e vídeo só pela posição. Para cada vídeo, ler a transcrição (o que o Dr. fala e faz) e escolher o título que descreve aquele conteúdo. Montar uma tabela `arquivo -> título -> motivo (frase do Dr. que confirma)` e conferir que cada título foi usado uma vez só. A numeração da saída (`1-`, `2-`...) segue a ordem da imagem, a de postagem. Vídeos sem título correspondente, ou títulos sem vídeo, vão para a Keila decidir antes de renderizar.

## Padrão visual (não mudar sem pedido)

| Item | Valor |
|---|---|
| Formato | 1080x1920, 30 fps, H.264, áudio original (sem trilha, sem normalizar) |
| Título | Montserrat **ExtraBold 116** (tamanho ASS), branco, contorno preto sólido 4 px + sombra 1 px, centro exato do quadro, **2 linhas equilibradas** sempre que passar de 14 caracteres (até ~22 por linha; 3 linhas só se não couber), **entrelinha 0,78** (linhas bem próximas). Medido em pixels na referência da Keila em 24/09/2026: a linha mais longa ocupa ~2/3 da largura. Nos **3 primeiros segundos** |
| Legenda | Montserrat **Bold 56 px**, branca, contorno preto 3,5 px, centralizada a ~80% da altura, 1 a 2 linhas de até 22 caracteres (cada linha ocupa ~1/3 da largura), entrelinha 0,80 (medida na referência da Keila), começa minúscula, sem ponto final, **sem a interjeição "ó"**. **Só entra depois que o título sai**. Ajustada em 24/09/2026: a de 36 px ficou pequena demais. **Legendar toda fala audível, incluindo a do paciente** quando o Dr. pergunta e o paciente responde (ex.: "como ficou a anestesia?", paciente: "não senti nada"). Não pular a resposta do paciente (Keila, 02/10/2026) |
| Sem CTA autoral | não colocar chamada de imersão criada pela edição (padrão desde 16/09). Quando houver CTA de campanha (ex.: `blackfriday_cta.mp4`), ele é concatenado ao final pelo `fea_render_com_cta.py` |
| **Limite de 3 min inclui CTA** | a duração total do vídeo final (conteúdo + CTA concatenado) **não pode passar de 3 minutos** (180 s). Como o CTA tem ~60 s, o conteúdo editado deve caber em ~120 s. Se não couber, dividir em Parte 1/Parte 2 (pedido da Keila, 02/10/2026) |
| Parte 1/2 | se, depois de cortar, o conteúdo + CTA passar de 3 min: dividir; título igual com "Parte 1"/"Parte 2" embaixo; nos 3 s finais da Parte 1, cartela "Parte 2 no perfil" no estilo do título (`parte` e `cartela_final` no projeto.json). Cada parte + CTA ≤ 3 min |

## Regras de corte (critério da editora da equipe)

- **Limite: 3 minutos no total (conteúdo + CTA).** Cortar o máximo necessário para caber. Como o CTA de campanha tem ~60 s, o conteúdo editado deve ter no máximo ~120 s. Se não couber, dividir em Parte 1/Parte 2 (Keila, 02/10/2026).
- Manter: explicação clínica, técnica, dosagens, planejamento, falas de autoridade do Dr. João, e trechos **sem fala** mostrando o procedimento.
- Tirar: conversa fora do tema (agenda, assuntos pessoais), trechos parados sem ação ("deixa eu segurar"), repetições, final arrastado.
- Tirar falas que atacam colegas ou concorrentes (ex.: "é tudo marketing, todo mundo finge"). Linha vermelha FEA: atacar o sistema, nunca pessoas.
- **Deixar o Dr. mostrar a técnica (regra principal, Keila 26/09/2026):** só cortar quando o Dr. **não está fazendo nada** (parado, esperando, limpando longamente, conversando fora do tema). Procedimento acontecendo, com cânula ou agulha trabalhando, marcação sendo feita ou resultado sendo mostrado, **fica, mesmo sem fala**. Silêncio não é motivo de corte: olhar os quadros antes de cortar qualquer pausa. Vídeo picotado ou curto demais foi reprovado nos casos "4mL e bio" (olheiras, labial, bioestimulador, bigode chinês).
- **Outro lado do rosto**: se o Dr. repete o procedimento do outro lado, a repetição mostra técnica e fica. Só encurtar se passar de 3 min e o trecho for idêntico ao primeiro lado.
- **Início do vídeo**: começa assim que o Dr. começa a falar (cerca de 0,25 s antes da voz). Medir o início da voz no áudio (volume acima de ~42 dB por 0,5 s), não pelo Whisper, que erra o tempo da primeira palavra depois de silêncio (pedido de 24/09/2026).
- **Ponto de corte exato**: o script encaixa cada corte no respiro entre palavras medido no áudio (`encaixar_cortes`; o tempo das palavras da transcrição erra até 0,3 s e não é usado), para não pegar o início de outra palavra ("básico bem feito" do vídeo 10).
- **Final do vídeo**: nunca terminar com frase ou palavra cortada, nem com cara de que falta algo ("vamos lá", "agora a gente vai para..." sem concluir). Se ele não conclui a frase, o vídeo acaba na última frase completa antes dela.
- **Espelho**: cortar quando o Dr. pede o espelho ("espelhinho para ela ver") e a paciente se olha, a não ser que ele esteja explicando algo técnico.
- **"Fecha o olho/olhinho"**: cortar o pedido para a paciente fechar os olhos.
- **Conversa de fundo** (outras pessoas, não o Dr.): cortar; se estiver no meio do procedimento e não der para cortar, silenciar o áudio daquele trecho.
- **Conversa pessoal ou histórico da paciente** (ex.: "fez cirurgia há pouco tempo? não"), queixa de dor fora de contexto técnico, "sou ruim de agulha": cortar.
- **Nunca cortar no meio de uma frase do Dr.**, nem para tirar sangue: o corte espera a frase terminar.
- **Tudo que dá "errado" sai** (pedido de 24/09/2026): sangramento visível (gota escorrendo, gaze ou cotonete com sangue), agulha que estoura, intercorrência, cara ou gemido de dor, fala ao fundo. Revisar com folha de contato (`fea_folha.sh`: 1 quadro a cada 3 s) e depois 1 quadro por segundo nos trechos suspeitos para achar início e fim. Gotinha ou pequeno filete no ponto da picada **fica**; só sai o sangue que escorre de verdade (pinga, desce pelo lábio ou queixo). Detecção automática de vermelho não funciona (embalagens vermelhas, gota pequena).
- **Procurando o pertuito**: o tempo em que o Dr. tenta achar o ponto de entrada sai; o vídeo vai direto para o procedimento.
- **Gemido ou expressão de dor da paciente**: cortar ou silenciar (`silenciar` no projeto.json). Se a cara de dor aparecer no meio do procedimento e não der para cortar, dar zoom no ponto tratado para tirar a expressão do quadro (`zoom`: `[inicio, fim, fator, cx, cy]`, cx/cy em fração do quadro). Procurar: interjeições na transcrição (ai, ui, hum), trechos com voz no áudio sem fala transcrita, e conferir o rosto nesses quadros (pedido de 24/09/2026).
- Vídeo que já cabe e é todo clínico fica **inteiro** (respeitando as duas regras acima).
- Se existir edição anterior **do mesmo material**, reproduzir os cortes dela por alinhamento de quadros (ver abaixo). Sempre conferir que é o mesmo paciente antes.

## Regra fixa: procurar o retorno antes de editar (Keila, 21/12/2026)

Em **todo** caso clínico (e **sempre** em refinamento, retoque, reavaliação ou retorno: Keila, 21/12/2026), antes de montar os cortes, procurar no Drive se existe **retorno ou foto de antes/depois do mesmo paciente**:

1. Nas pastas de BRUTOS (`1ikhzNlHAhsVaJ95LGvQ7V3FtwxMmIyO8`), buscar pastas com "Retorno", "Reavaliação" ou o mesmo procedimento em datas próximas, e fotos HEIC/JPG dentro do próprio bruto (fotos de documentação de outra data costumam ser o "antes").
2. Confirmar que é o **mesmo paciente** comparando o rosto em quadros dos dois vídeos (nunca assumir pelo nome da pasta).
3. Se houver retorno, o **vídeo 1 do caso abre com antes e depois**: tela dividida desde o primeiro segundo, "Antes" em cima e "Retorno"/"Depois" embaixo (`fea_tela_dividida.py` para fotos; montagem própria para vídeo x vídeo, como no caso 23 de dezembro). O take do antes mostra claramente o problema (ex.: espasmo, o paciente piscando muito) e o do depois mostra a diferença (olho aberto, sem piscar). Legenda na linha da divisão durante a tela dividida. Rótulos "Antes"/"Depois" em **preto** (nunca roxo). Se houver vídeo do antes, usar vídeo (`antes` = .MOV/.mp4 com `antes_ss`/`antes_vy` no `fea_tela_dividida.py`); foto só quando não houver vídeo, podendo alternar as duas.
4. Se não houver retorno, seguir normal e registrar na planilha "sem retorno no Drive em <data>". Se o retorno aparecer depois, refazer o vídeo 1 mantendo o mesmo link (atualizar o arquivo no Drive, não criar outro).

## Fluxo

1. **Ambiente**: `bash FEA-edicao-videos/fea_preparar_ambiente.sh <scratchpad>`. Se faltar rede, pedir à Keila para liberar os domínios listados no topo do script (menu do ambiente > Edit > Network access).
2. **Acesso aos vídeos**: os arquivos do Drive da FEA são privados. Pedir à Keila para colocar a pasta de brutos (e as referências) em **"Qualquer pessoa com o link: Leitor"** e depois voltar para Restrito. Baixar em paralelo com
   `curl -sSL -o arq.MOV "https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t"`
   e conferir com `file` (se vier HTML "Sign-in", o link não está aberto). IDs pelo `search_files` do Drive com `parentId = 'ID_DA_PASTA'`.
3. **Áudio e transcrição**: extrair WAV mono 16 kHz com o FFmpeg de `env.sh` e rodar `python3 FEA-edicao-videos/fea_transcrever.py tr/ wav/*.wav` (roda em segundo plano; com VAD fica rápido).
4. **Mesmo material já editado?** Comparar quadros (miniaturas 27x48 em cinza a 5 fps, correlação normalizada). Correlação ~0,99 = mesmo material: mapear offset quadro a quadro a 30 fps e extrair os trechos `manter`. Zero correspondência = outro paciente, decidir os cortes pela transcrição.
5. **Cortes**: ler a transcrição com tempos, escolher `manter` (segundos do bruto) cortando em pausas entre palavras. Marcar em `remover_legenda` trechos em que a transcrição inventou fala sobre silêncio.
6. **projeto.json** (ver o docstring de `fea_editar_video.py`): `entrada`, `transcricao`, `saida`, `titulo`, `parte`, `cartela_final`, `manter`, `remover_legenda`, `correcoes` (regex extras do lote).
7. **Render final**: `python3 fea_render_com_cta.py projeto.json CTA.mp4` (H.264 1080p qualidade total + CTA). Conferir visualmente um mosaico de quadros (título aos 1,5 s e legenda aos ~12 s de cada vídeo) antes de subir.
8. **Revisão da Keila**: ela revisa direto na pasta de destino do Drive. Pontos para ela decidir vão no resumo final da conversa, sem travar a entrega.
9. **Revisão obrigatória**: rodar a skill `fea-revisao-reels` (`python3 FEA-edicao-videos/fea_revisar.py projeto.json --folhas PASTA`) e olhar as folhas de contato. Só entrega com 0 ERRO e cada ATENÇÃO resolvida.
10. **Final**: aplicar as correções, rodar `fea_render_com_cta.py` (qualidade total) e subir com `fea_drive.py upload` para a pasta de destino.
11. **Planilha de controle de edições** (obrigatório, Keila 02/10/2026): atualizar a planilha `1RYzwrbbCFZCTVZ-pJosMhDpwNdSDLoFEZVHpIQjWzNQ` na aba EDIÇÕES com:
    - **Link da pasta de brutos** (não só o nome, o link clicável `https://drive.google.com/drive/folders/ID`)
    - **Link da pasta do vídeo editado** (link clicável da pasta de destino)
    - Quantidade de vídeos e nome da pasta
    - A planilha vai para quem posta nas redes sociais: sem link, a pessoa não acha os vídeos
    - Se a numeração de pastas ficou com buraco (ex.: 1, 2, 4 sem o 3), renomear para ficar sequencial ao criar a próxima pasta, ou criar a pasta com o número faltante

## Pontos para sempre levar à Keila antes de finalizar

- Marcas faladas (ácido hialurônico, toxina, bioestimulador, distribuidoras). Ela aprovou manter nos lotes de setembro, mas confirmar grafia. Confirmadas: Neuramis Volume, Revanesse Kiss, Neauvia Stimulate, Yvoire Contour, Letybo, Seryntox, Vietri.
- Afirmações absolutas de resultado ou segurança ("zero intercorrência, zero necrose"): recomendar cortar por compliance CFM/CFO; a decisão é dela.
- Recomendação comercial (ex.: distribuidora): perguntar se é parceria.
- Nome de paciente falado ou legendado: confirmar grafia.
- Quantidade de vídeos diferente da quantidade de títulos na imagem.

## Correções de texto

**Nome de produto: sempre pesquisar a grafia oficial** (site do fabricante ou distribuidor) antes de legendar, e adicionar em `CORRECOES`. Confirmados: Kirialys (Pharmaesthetics), Restylane Volyme (Galderma), Perfectha Subskin, Neauvia Intense e Stimulate, Yvoire Contour, Neuramis, Revanesse, Letybo, Seryntox. Termos: ácido hialurônico, bolus.

Grafias fixas (Keila, 26/09/2026): **Neauvia** (nunca Nuvia), **tear trough**, **1%** e **0,2** (número inteiro na legenda, o script junta "0" + ",2"). Legenda nunca tira palavra no meio da fala (só a palavra solta inventada no silêncio), para ficar sincronizada com o áudio.

Grafias fixas (Keila, 02/10/2026): **pertuito** (nunca "hipertuito"), **picadinha** (nunca "picadinho"), **anestesia** (nunca "parestesia" quando o contexto é anestesia; Whisper confunde), **desse mento** (duas palavras, nunca "descimento" junto). Quando o Dr. enumera algo (ex.: "pertuito 1, 2, 3, 4, 5, 6"), legendar **todos os números**, não parar na metade.

Notação técnica (pedido da Keila, 24/09/2026): cânula se escreve **calibre x comprimento** ("2270", "22 70" ou "24-70" viram `22x70`, `24x70`); "G linha" vira `G'` e "G duas linhas" vira `G''`. Quando o Dr. fala "prédio" (a transcrição ouve assim), é **pré-jowl** (pedido de 25/09/2026). "Entre os prés" nas anestesias é pré-molar e fica como está.

`CORRECOES` em `fea_editar_video.py` aplica a regra FEA (nunca "pra", sempre "para") e termos técnicos (carpule, têmpora, interfascial, hidroxiapatita, tecidual, sulco nasolabial, tan delta, mL...). Toda grafia nova confirmada pela Keila entra ali e, se for nome próprio, em `NOMES_PROPRIOS`. Conferir na tela do vídeo (caixa do produto) quando houver dúvida de marca.

## Entrega e limites conhecidos

- **Qualidade total, sem limite de tamanho** (Keila, 02/10/2026: "não é para limitar, quero qualidade"). `--entrega` gera H.264 CRF 18, áudio AAC 192k 48 kHz, e o CTA entra por stream copy, sem recompressão. Nunca voltar a mirar 30 MB nem 2 passadas por bitrate. **Nunca HEVC/H.265**: no computador dela o vídeo abre com tela preta e só áudio (24/09/2026).
- **Nunca entregar vídeo pelo chat** (`SendUserFile`): a entrega é sempre direto na pasta de destino do Drive.
- **CTA Black Friday** (válido até 09/10/2026): todo vídeo editado termina com o CTA (`1FKH9yu_5Dyz31hmeSKIgyu-WzHcR2Nn8` no Drive, ~60 s). Renderizar com `python3 FEA-edicao-videos/fea_render_com_cta.py projeto.json CTA.mp4`.
- **Limite de 3 min é do vídeo final, com o CTA** (Keila, 02/10/2026). Com CTA de ~60 s, o conteúdo fica em até ~120 s. O script acusa ERRO se passar.
- **Upload, pasta e renomear**: `python3 FEA-edicao-videos/fea_drive.py upload PASTA_ID arquivos... [--substituir]`, `pasta PAI_ID "nome"`, `renomear ID "OK. nome"`, `testar`. Chaves só nas variáveis do ambiente (`FEA_GDRIVE_CLIENT_ID`, `FEA_GDRIVE_CLIENT_SECRET`, `FEA_GDRIVE_REFRESH_TOKEN`), nunca no código nem no git. Se `testar` falhar ou não mostrar Drive inteiro e Sheets, rodar `bash FEA-edicao-videos/fea_setup_google_oauth.sh` (link para a Keila autorizar uma vez).
- Permissões do Drive e dos scripts ficam em `.claude/settings.json` (no git), então valem em toda conversa nova sem pedir confirmação.
- A máquina é temporária: vídeos só na nuvem se perdem se a sessão ficar parada. Scripts e projeto.json ficam no git.

## Autonomia total no Drive (Keila, 02/10/2026)

Autorização total para mexer no Drive sem perguntar: criar pasta, baixar vídeo, subir vídeo, renomear pasta. Não perguntar nada. Executar direto. A Keila não vai aceitar perguntas sobre permissão de Drive.

## Planilha de controle de edições

Planilha `1RYzwrbbCFZCTVZ-pJosMhDpwNdSDLoFEZVHpIQjWzNQ`, aba EDIÇÕES. Atualizar após cada caso clínico com:
- **Link da pasta de brutos** (clicável: `https://drive.google.com/drive/folders/ID_DA_PASTA`)
- **Link da pasta do vídeo editado** (clicável)
- Quantidade de vídeos e nome da pasta
- Se uma pasta de destino for excluída e deixar buraco na numeração (ex.: 1, 2, 4), renumerar ao criar a próxima pasta para ficar sequencial

Atualizar com `python3 FEA-edicao-videos/fea_atualizar_planilha.py append ...` (mesmas chaves do Drive, escopo `spreadsheets`). Links sempre clicáveis: a planilha vai para quem posta nas redes.

## Armadilhas

- Nunca `pkill -f fea_editar_video.py`: mata o próprio shell que contém o texto. Usar o PID do processo.
- **Palavra solta na legenda sem o Dr. falar** (pedido de 24/09/2026): o script confere cada palavra no áudio (`ancorar_na_voz`): sem voz no tempo da palavra, ela sai; palavra esticada fica só no trecho com voz; palavra de ligação sozinha na tela ("e", "o", "para") não aparece. Conferir depois medindo a voz durante cada legenda (meta: nenhuma com menos de 35% de voz).
- Transcrição sem VAD inventa "tchau"/"obrigado" em trechos silenciosos. Com VAD, palavras podem ficar "esticadas"; o script já limita a 1,2 s e quebra a legenda no início de cada frase.
- Renderizar leva cerca de 1 min por minuto de vídeo nesta máquina (4 CPUs). Avisar a Keila do tempo estimado e usar tarefas em segundo plano.
- Os 8 vídeos do lote "20- Full face 4mL" estão encerrados: não editar mais (pedido da Keila em 23/09/2026).

## Redução de ruído de fundo (Keila, 23/12/2026)

Usar **RNNoise** (`arnndn`), modelo `std.rnnn` de github.com/richardpl/arnndn-models (baixar para o scratchpad, não versionar): `highpass=f=70,arnndn=m=std.rnnn:mix=0.9`, e depois `volume=+6dB` com `alimiter` se a voz estiver baixa (pico abaixo de -8 dB). Baixa o fundo em cerca de 16 dB sem tirar palavra. **Não usar** `afftdn` + `agate`: a Keila reprovou ("ficou pior"), o som fica metalizado e as pausas com efeito de "abre e fecha". Conferir passando o áudio no `fea_transcrever.py` (nenhuma palavra pode sumir em relação ao original).

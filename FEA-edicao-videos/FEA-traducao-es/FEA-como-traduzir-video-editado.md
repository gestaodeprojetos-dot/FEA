# FEA: traduzir para espanhol um vídeo JÁ EDITADO (com legenda e título gravados)

Criado em 04/12/2026 para os 11 criativos PLX. Usar quando a Keila pedir "a mesma edição, só que dublado e legendado em espanhol" e o vídeo editado tiver texto em português gravado na imagem.

## Lógica

1. **Dublagem**: HeyGen `create_video_translation` (Spanish, `precision`, `speakerNum` 1, `enableDynamicDuration` **false**, `keepTheSameFormat` true). Com duração fixa, o vídeo dublado tem os mesmos quadros do editado, então tudo que se mede no editado vale para o dublado.
2. **Achar o bruto de cada editado**: `fea_tr_achar_bruto.py brutos/ editados/` (miniaturas e correlação).
3. **Alinhar quadro a quadro**: `fea_tr_alinhar.py editado.mp4 bruto.MOV al.json` (ORB + ECC: para cada quadro do editado, qual quadro do bruto e qual transformação, inclusive zoom e tela dividida).
4. **Apagar o texto em português**: `fea_tr_limpar_texto.py dublado.mp4 bruto.avi al.json limpo.mp4`. Detecta legenda e título (branco ou vermelho com contorno preto), remenda com os pixels do bruto alinhado (ganho de cor local para manter gradiente e correção de cor) e, onde o bruto não cobre (B-roll), usa inpaint. Repinta a linha vermelha da tela dividida. Gera `limpo.mp4.info.json` com posição das legendas, rótulos e pílula final. O bruto precisa estar em MJPEG: `ffmpeg -i IMG.MOV -vf fps=30 -c:v mjpeg -q:v 2 -an bruto.avi`.
5. **Transcrever o espanhol**: `fea_tr_transcrever_es.py NN` (Whisper com tempo por palavra). Conferir com o SRT do HeyGen e corrigir no JSON do projeto (`rep` por índice de palavra, `drop` para palavra inventada).
5b. **Fade de entrada do título**: o detector normal não pega o título enquanto ele entra (fade e subida de ~40 px nos primeiros ~20 quadros). `fea_tr_caixas_titulo.py NN` grava as caixas das linhas do título; rodar de novo `fea_tr_limpar_texto.py ... clean/NN_head.mp4 --force clean/NN_head.json --stopat N --ref 25` (ref = quadro com o título completo). Ele casa o desenho exato das letras do quadro de referência com cada quadro inicial (deslocamento vertical) e remove só as letras, sem manchar o rosto. O legendador usa `clean/NN_head.mp4` nesses quadros e faz o título em espanhol entrar a partir do quadro 2, junto com o original.
5c. **Rótulos largos ("Moderado G'")**: a caixa vermelha larga tem preenchimento abaixo de 80% e escapava do detector. `fea_tr_rotulos_largos.py NN` completa o info.json; o legendador cobre a caixa original com a traduzida, com rampa de opacidade nas bordas.
6. **Legendar**: `fea_tr_legendar_es.py NN`. Título traduzido no lugar do original (mesmas linhas, palavra-chave em vermelho entre chaves no JSON), legenda karaokê de até 3 palavras na mesma altura da original com a palavra falada em vermelho, rótulos G' traduzidos, pílula final "Toca en “Más información”" com efeito de digitação. Áudio do HeyGen.

## Padrão visual PLX (medido no editado)

Fonte Ubuntu Bold 70 a 71 px; vermelho `#EF383C`; legenda branca com contorno preto 5 px e sombra (4,5); título com sombra suave, entrelinha ~113 px; rótulos G' em caixa vermelha com texto branco.

## Regra principal (Keila, 07/12/2026): nada de sombra da edição em português

A primeira entrega (04/12) deixou "sombras" do português: onde o bruto principal não cobria (abertura com faixa escura, transições com desfoque, metade de cima das telas divididas com B-roll), o texto era apagado por inpaint e ficava um borrão. A Keila mandou os brutos justamente para isso não acontecer. Desde 07/12 **todo pixel remendado vem de um vídeo de origem** (bruto ou B-roll), nunca de inpaint, exceto a faixa de poucos pixels da linha vermelha, que é repintada.

**Áudio**: reaproveitar sempre o espanhol que já existe (`es/NN.mp4` do HeyGen). Nunca chamar o HeyGen de novo para refazer edição: gasta crédito à toa (pedido da Keila).

Passos extras, depois do alinhamento (passo 3):

- **3b. Localizar a origem de cada trecho sem bruto**: `fea_tr_localizar_fonte.py NN` busca cada quadro em um índice ORB de todos os brutos e de todos os B-rolls da pasta "analise visual" (B1 a B9). Gera `src/loc_NN.json`.
- **3c. Realinhar com desfoque**: `fea_tr_realinhar_trechos.py NN` acha quadro, transformação (ORB + ECC) e o desfoque gaussiano que a edição aplicou (sigma escolhido pelo menor erro). Grava `src`, `j`, `A` e `sig` no al.json; o limpador confia no bruto nesses quadros.
- **3d. Telas divididas**: `fea_tr_telas_divididas.py` acha a linha vermelha (y ≈ 956) e `fea_tr_alinhar_broll.py NN` alinha a metade de cima ao clipe de origem (B-roll ou outro bruto), seguindo o clipe quadro a quadro. Grava `al[k]["top"]`. O limpador usa duas camadas: em cima o B-roll, embaixo o bruto principal.
- Todos os clipes de origem precisam estar em MJPEG (`rawm/<id>.avi`), inclusive os B-rolls.
- **Pílula falsa**: a caneta de marcação vermelha era confundida com a pílula final e sumia a legenda na abertura. A pílula agora só vale no trecho final contínuo do vídeo.

## Base da imagem: o editado, nunca o vídeo do HeyGen (07/12/2026)

O vídeo do HeyGen **não** é quadro a quadro igual ao editado, mesmo com duração fixa: em 10 a 30% dos quadros ele reamostra o tempo e mistura quadros vizinhos (luva "transparente" sobre o rosto da paciente, foi a sombra que a Keila viu). Por isso:

1. A limpeza roda sobre o **editado em português** (`fea_tr_limpar_texto.py e/NN.mp4 ...`), que veio dos brutos; o alinhamento já foi feito contra ele.
2. `fea_tr_deslocamento_heygen.py NN` mede, quadro a quadro, se o HeyGen deslocou o tempo.
3. `fea_tr_boca_heygen.py NN limpo_base.mp4 limpo.mp4` cola **só a boca** do Dr. João vinda do HeyGen (sincronia labial em espanhol), e só quando o quadro não foi deslocado (±2 quadros), o bloco alterado é compacto e está dentro de um rosto detectado (Haar `haarcascade_frontalface_default.xml`). Correção de cor linear por canal. Paciente, produto e cartela final nunca recebem a boca. Trechos a excluir à mão: `code/nolip.json`.
4. O áudio é sempre o espanhol do HeyGen já gerado.
5. Legenda em tela dividida: sempre sobre a linha vermelha (o detector perde a legenda original quando as letras encostam na linha).

## Limites conhecidos

- Os caminhos dos scripts apontam para o scratchpad da sessão (variável `B`): ajustar antes de reutilizar.
- Se algum trecho não tiver origem em nenhum bruto ou B-roll, o limpador ainda cai no inpaint: conferir na folha de contato e pedir à Keila o clipe que falta.

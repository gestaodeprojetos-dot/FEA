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

## Limites conhecidos

- Os caminhos dos scripts apontam para o scratchpad da sessão (variável `B`): ajustar antes de reutilizar.
- Onde a legenda original passava sobre B-roll que não está nos brutos, o fundo é reconstruído por inpaint (fica levemente borrado, coberto pela legenda nova na maior parte do tempo).

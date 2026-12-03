# FEA: movimentação de arquivos no Drive, Ebook Olheiras LATAM (03/12/2026)

Organização autorizada pela Keila. Nada foi apagado, renomeado ou enviado para a lixeira, só mudança de pasta.
Ferramenta: `FEA-edicao-videos/fea_drive.py` (escopo confirmado: "Drive inteiro: sim").

## Movimentos executados

| # | O que | De | Para | Itens | Resultado |
|---|-------|----|------|-------|-----------|
| 1 | Imagens "ADS 016" a "ADS 056" (png e jpg) | ESTÁTICOS `1RibhoTeWsYU5wf4q__1aV_QGXGCia2n4` | v1 13-11 (com defeito, não usar) `1sqVySED5fesqihdku6bQl8-bdF2-YRNJ` | 56 | 56 OK |
| 2 | Vídeos "ADS 001" a "ADS 015 - Olheiras Latam.mp4" | 1. VENDAS `1X-L9FIcWXnPpHDhFuRhQBjSbLJqXDdFz` | VÍDEOS `1mtlacE3-ydOZKGIu5-TTKxIAa-5f9KRU` | 15 | 15 OK |
| 3 | Pasta "EM AJUSTE - Leo (não usar no tráfego)" `169nnqwOt_uqa6cNemu8BAF6d2i80hEsW` | 2. ARTES | ESTÁTICOS | 1 pasta (27 itens dentro, intactos) | OK |
| 4 | "Inventario_QR_Videos_Olheiras_UNICA_ABA (2).xlsx" `1TQCXah72zTGVg_3mjS_ITvsJe1e6kaTv` | raiz do projeto | 4. TRÁFEGO `1dsNl_SZq_LFbuqeI94ChQ7Mv1P8Jrt44` | 1 | OK |

Falhas: nenhuma. Nenhuma nova tentativa foi necessária.

## Contagens antes e depois (via `listar`)

| Pasta | Antes | Depois | Conferência |
|-------|-------|--------|-------------|
| ESTÁTICOS | 58 (56 imagens ADS + 2 subpastas) | 3 subpastas: v1, v2, EM AJUSTE | OK |
| v1 13-11 (com defeito, não usar) | 0 | 56 imagens ADS | OK |
| ESTÁTICOS v2 (corrigidas 03-12) | 73 | 73 (não tocada) | OK |
| 1. VENDAS | 17 (15 mp4 + ESTÁTICOS + VÍDEOS) | 2 pastas: ESTÁTICOS e VÍDEOS | OK |
| VÍDEOS | 0 | 15 mp4 | OK |
| EM AJUSTE - Leo | 27 | 27 (conteúdo preservado) | OK |
| 4. TRÁFEGO | 5 | 6 (+ planilha de inventário QR) | OK |

Observação: as pastas de origem dos itens 3 e 4 (2. ARTES e raiz do projeto) não tinham ID informado, então não foram listadas; a chegada nos destinos confirma o movimento.

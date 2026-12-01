# FEA: 12- Dezembro / 26- Full face 2mL em paciente jovem (estoque, sem CTA)

Numeração: conferida antes de criar; 1 a 17 e 19 a 25 ocupadas, 18 reservado ao artigo "Língua", 28 da outra sessão ("Toxina para enxaqueca"); 26 estava livre. 27 reservada à outra sessão.

- Pasta 26: `1ENj1xdqa2OUqfknRiX36oOZ8hRONSxNm` · bruto "OK. 2ml artfiller" (`1nOq1_-2zRVHWCQuz3gimcfee__9ISWrf`, dentro de BRUTOS `1ikhzNlHAhsVaJ95LGvQ7V3FtwxMmIyO8`; 5 vídeos IMG_9997, IMG_9998, IMG_9999, IMG_0001, IMG_0002 + IMG_0003.PNG de títulos; listado de novo antes de renomear: nada novo) · planilha "🔴 EDIÇÕES" linhas 319 a 322.
- Duplicata: os 5 .MOV procurados pelo nome em todo o Drive; cada um existe só nesta pasta.
- Imagem de títulos "2mL" (30/11/2026 16:19) com 4 títulos para 5 brutos, casados pela transcrição e pelos quadros; a ordem coincidiu com a dos arquivos. IMG_0002 (mento, espelho e análise do resultado) ficou sem título e não foi editado: decisão da Keila.
- Paciente: mulher jovem, a mesma nos 5 brutos (marcações em caneta vermelha nas olheiras e no mento).
- Produto do IMG_0001 e IMG_0002: caixa "FILLMED ART FILLER VOLUME" na tela; grafia oficial ART FILLER (Laboratoires FILLMED), legendado "Art Filler Volume".
- Linhas 314 a 318 da planilha (outra sessão, 30/11, "Em revisão", upload pendente) apontam para o mesmo bruto e para "11- Novembro / 31- 2mL em paciente jovem" (`1y-u5OGbwIakT3TPW5DTEYd22cr9aQbX2`), pasta vazia. Não alterei.

| Vídeo | Bruto | ID | Duração (s) | MD5 |
|---|---|---|---|---|
| 1- Planejamento 2mL em paciente jovem | IMG_9997f (fea_pad_fim 32,51 + 0,35) | `1lx0IKx_BMtEUEk4EeytXGQo6RXA1bTXa` | 29,9 | ac99253f5e74b716d5ea58912be3187f |
| 2- Anestesia apenas para o mento | IMG_9998p (fea_pad_inicio 0,37) | `1Tas-LApiv45Nj6QSzrj7t7140F0Ptack` | 23,9 | 86ff9497264f71506c6d5b78ec43cb63 |
| 3- Olheiras em paciente jovem: devo fazer? | IMG_9999 | `1D2arAIHj_Ly5QpfJc9JAX6lDGjhtiNYw` | 118,6 | 8cdcb6d7db35fcc707dd9998c62cca41 |
| 4- Arco zigomático é sobre continuidade | IMG_0001tf (corte em 14,20 + 0,15 congelado no começo; fea_pad_fim 41,78 + 0,25) | `1saFGi0eImpanlaJJvakFIXrwt7a6iGV8` | 42,0 | 5e384170bcf7f54fb9387848f2c07ae7 |

## Ajustes à mão nas transcrições (tempos medidos no áudio, janelas de 10 a 50 ms)

- IMG_9997f: "e" esticado de 2,68 a 3,42 levado para 2,68 a 2,95 e fechado com ponto (a voz do "A ideia" entra em 3,35); "A" em 3,36; "2ml" virou "2 mL."; "perfeito" em 31,84 a 32,47 com ponto; "acompanhem" (32,59, depois do corte) removido.
- IMG_9998p: "vá" virou "vou" ("Como que eu vou fazer só o queixo").
- IMG_9999: "olhinho," virou "olhinho."; "e" em 3,77 (voz real); "Ótimo." levado para 121,15 a 121,65 (estava em 120,20, no silêncio).
- IMG_0001tf: "Vou colocar um pouquinho aqui na iminência malar dela" levado para a voz real (20,48 s; estava 0,6 s adiantado e o "Vou" saía da legenda); "Um pouquinho no arco" em 24,73; "Beleza," inventado em 25,73 (sem voz) removido; "Beleza," real em 33,88; "dela." e "Fantástico." (40,65 a 41,46) com ponto; "Vou" seguinte em 41,85.
- Correções do lote: "ArtFiller" para "Art Filler", "iminência" para "eminência", "arco azigomático" para "arco zigomático", "1.2 mL" para "1,2 mL", "0.3 mL" para "0,3 mL".

## Silenciado

Nada. Sem gemido: `fea_sons_paciente.py` achou 3 trechos agudos. Dois estão dentro da fala do Dr. (IMG_9997 29,9 s, fraco, 45 dB; IMG_0001 31,4 s). O terceiro (IMG_9999 95,5 s) fica entre o "Tudo bem?" e o "Perfeito." do Dr.; o Whisper (trecho isolado com 0,5 s de silêncio em volta) não ouve palavra nele, e a paciente está de olhos fechados, sem expressão de dor.

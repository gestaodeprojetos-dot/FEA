# FEA · MPL 01/27: edição das artes de março/2026

Scripts que editaram os 14 criativos reaproveitados (001 a 007 e 009 a 015) a partir das bases `Ads08` a `Ads21` da MPL 03/26.
`fea_edlib.py` faz o inpaint do texto antigo (OpenCV TELEA, fundo interpolado pelas bordas) e redesenha o texto novo com PIL na mesma altura de caixa-alta.
Cada `fea_eNNN.py` corresponde a um criativo; `fea_folha_contato.py` monta a folha de comparação (`python3 fea_folha_contato.py pasta/ 001,002 saida.jpg 360`).
Os novos (008, 016 a 063) saem de `../fea_est_mpl0127_captacao.py` e `../fea_est_mpl0127_antecipacao_lembrete.py`.

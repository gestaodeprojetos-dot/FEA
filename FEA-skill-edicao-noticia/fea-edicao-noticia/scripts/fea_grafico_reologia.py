#!/usr/bin/env python3
"""FEA: gráfico de barras de reologia (G', tan delta) para o painel do Pithon avalia, 1166x1080.
Uso: python3 fea_grafico_reologia.py FONTES SAIDA.png "Título" "subtítulo" '[["Revanesse Kiss",131.06],...]' [casas]"""
import os
import sys, json
from PIL import Image, ImageDraw, ImageFont
FT, OUT, tit, sub, dados = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], json.loads(sys.argv[5])
casas = int(sys.argv[6]) if len(sys.argv) > 6 else 0
W, H = 1166, 1080
ROXO, CINZA, AZUL = (91, 69, 153), (200, 200, 212), (30, 27, 75)
im = Image.new("RGB", (W, H), (249, 249, 249)); d = ImageDraw.Draw(im)
f_t = ImageFont.truetype(f"{FT}/Sora-700.ttf", 64); f_s = ImageFont.truetype(f"{FT}/Montserrat-SemiBold.ttf", 36)
f_n = ImageFont.truetype(f"{FT}/Sora-700.ttf", 52); f_l = ImageFont.truetype(f"{FT}/Montserrat-Bold.ttf", 36)
d.text((W / 2, 120), tit, font=f_t, fill=AZUL, anchor="mm"); d.text((W / 2, 185), sub, font=f_s, fill=(110, 110, 130), anchor="mm")
x0, x1, y = int(os.environ.get("FEA_X0", 400)), W - int(os.environ.get("FEA_MD", 150)), int(os.environ.get("FEA_Y0", 280))
vmax = max(v for _, v in dados); h = int(os.environ.get("FEA_H", 150))   # 5 barras: FEA_H=130
for i, (nome, v) in enumerate(dados):
    yc = y + i * (h + int(os.environ.get("FEA_GAP", 30)))   # 5 barras: FEA_Y0=235 FEA_H=105 FEA_GAP=18 (tudo acima do esfumaçado, y < 820)
    cor = ROXO if i == 0 else CINZA
    d.text((x0 - 25, yc + h / 2), nome, font=f_l, fill=AZUL if i == 0 else (90, 90, 105), anchor="rm")
    larg = max(8, (x1 - x0) * v / vmax)
    d.rounded_rectangle([x0, yc + 25, x0 + larg, yc + h - 25], 14, fill=cor)
    txt = f"{v:.{casas}f}".replace(".", ",")
    d.text((x0 + larg + 18, yc + h / 2), txt, font=f_n, fill=ROXO if i == 0 else (90, 90, 105), anchor="lm")
im.save(OUT)

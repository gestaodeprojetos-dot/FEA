#!/usr/bin/env python3
"""FEA: clipes do Pithon avalia Ammi Defyne (tabela de reologia da gravação de tela + gráficos em português).
Uso: python3 fea_pithon_avalia_ammi_clipes.py PASTA FFMPEG FONTES   (PASTA tem T20.png, quadro da gravação de tela)"""
import sys, os, json, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "FEA-skill-edicao-noticia", "fea-edicao-noticia", "scripts"))
import fea_artigo_lib as A
from PIL import Image, ImageDraw, ImageFont
P, F, FT = sys.argv[1], sys.argv[2], sys.argv[3]
A.configurar(ffmpeg=F, saida=f"{P}/prod")
AQUI = os.path.dirname(os.path.abspath(__file__))
os.environ.setdefault("FEA_MD", "240")   # margem direita maior: o valor da barra mais longa não sai do painel

# tabela do estudo reológico com a linha do Ammi Defyne em destaque
t = A.pagina(f"{P}/T20.png")
A.faixa("v_tabela", A.realce(t, [(70, 500, 2900, 592)]).crop((60, 250, 2920, 1000)), 10)

def barras(nome, tit, sub, dados, casas=0):
    subprocess.run(["python3", f"{AQUI}/fea_grafico_reologia.py", FT, f"{P}/{nome}.png", tit, sub, json.dumps(dados), str(casas)], check=True)
    A.cheia(nome, f"{P}/{nome}.png", 8)

barras("g_tan", "Tan delta", "Acima de 0,2: espalha melhor no tecido", [["Ammi Defyne", 0.26], ["Referência", 0.20]], 2)
barras("g_cmp_g", "G' (firmeza)", "Medido a 0,7 Hz, em Pa", [["Ammi Defyne", 221.91], ["Restylane Lyft", 718.22]], 2)
barras("g_cmp_t", "Tan delta", "Maior tan delta: volumiza se espalhando", [["Ammi Defyne", 0.26], ["Restylane Lyft", 0.18]], 2)

# faixas de G' com o Ammi Defyne marcado no moderado
W, H = 1166, 1080
im = Image.new("RGB", (W, H), (249, 249, 249)); d = ImageDraw.Draw(im)
ROXO, AZUL, LAV = (91, 69, 153), (30, 27, 75), (208, 209, 233)
f_t = ImageFont.truetype(f"{FT}/Sora-700.ttf", 64); f_s = ImageFont.truetype(f"{FT}/Montserrat-SemiBold.ttf", 36)
f_b = ImageFont.truetype(f"{FT}/Sora-700.ttf", 46); f_n = ImageFont.truetype(f"{FT}/Montserrat-Bold.ttf", 34)
d.text((W / 2, 120), "G' (firmeza do gel)", font=f_t, fill=AZUL, anchor="mm")
d.text((W / 2, 185), "Classificação usada pelo Dr. João, em Pa", font=f_s, fill=(110, 110, 130), anchor="mm")
faixas = [("Baixo", "0 a 200", LAV), ("Moderado", "200 a 300", ROXO), ("Alto", "acima de 300", LAV)]
x0, y0, bw, bh = 110, 300, 300, 170
for i, (n, v, cor) in enumerate(faixas):
    x = x0 + i * (bw + 23)
    d.rounded_rectangle([x, y0, x + bw, y0 + bh], 22, fill=cor)
    c = (255, 255, 255) if cor == ROXO else AZUL
    d.text((x + bw / 2, y0 + 62), n, font=f_b, fill=c, anchor="mm")
    d.text((x + bw / 2, y0 + 120), v, font=f_n, fill=c, anchor="mm")
xm = x0 + (bw + 23) + bw * 21.91 / 100
d.polygon([(xm - 30, y0 + bh + 70), (xm + 30, y0 + bh + 70), (xm, y0 + bh + 18)], fill=ROXO)
d.text((xm, y0 + bh + 130), "Ammi Defyne", font=f_b, fill=ROXO, anchor="mm")
d.text((xm, y0 + bh + 190), "221,91 Pa", font=f_b, fill=AZUL, anchor="mm")
im.save(f"{P}/g_faixa.png")
A.cheia("g_faixa", f"{P}/g_faixa.png", 8)

# caixa do produto: recorte do próprio bruto (o Dr. segura a caixa em 1,5 s)
A.cartao("k_caixa", Image.open(f"{P}/caixa.png"), 6, "Ammi Defyne", f"{FT}/Sora-700.ttf")

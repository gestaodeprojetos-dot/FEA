#!/usr/bin/env python3
"""FEA: clipes do vídeo "Agulha ou cânula? O artigo de Arthur Swift" (Mckee, Remington, Swift et al.,
Plast. Reconstr. Surg. 2019;143:1277e). Página rolando com destaque roxo nos trechos que o Dr. comenta,
cartão com a frase do Swift e cartão do PDF para o CTA. Uso: python3 fea_artigo_swift_clipes.py PASTA FFMPEG FONTES
(PASTA tem hi/p-01.png ... a 220 dpi)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "FEA-skill-edicao-noticia", "fea-edicao-noticia", "scripts"))
import fea_artigo_lib as A
from PIL import Image, ImageDraw, ImageFont
P, F, FT = sys.argv[1], sys.argv[2], sys.argv[3]
A.configurar(ffmpeg=F, saida=f"{P}/prod")
fb = f"{FT}/Sora-700.ttf"
pg = lambda n: A.pagina(f"{P}/hi/p-{n:02d}.png")
p1, p3 = pg(1), pg(3)

# título e autores, destaque em "Arthur Swift, M.D."
r = A.realce(p1, [(130, 236, 1530, 405), (268, 496, 538, 544)])
A.scroll("s_titulo", r.crop((60, 150, 1760, 1800)), 0, 200, 6)
# compartimentos de gordura que esvaziam "como um pneu furado lentamente"
r = A.realce(p1, [(132, 1298, 876, 1455)])
A.scroll("s_gordura", r.crop((100, 1000, 900, 2100)), 0, 300, 6)
# "injetor avançado domina microcânula e agulha"
r = A.realce(p3, [(132, 1636, 876, 1760)])
A.scroll("s_tecnica", r.crop((100, 1350, 900, 2450)), 0, 250, 6)
# cânula em zona de perigo é mais segura e causa menos hematoma
r = A.realce(p3, [(132, 1784, 876, 1834), (132, 1936, 876, 2020)])
A.scroll("s_hematoma", r.crop((100, 1500, 900, 2600)), 0, 250, 6)

# cartão com a frase do Swift
w, h = 1500, 760
im = Image.new("RGB", (w, h), "white")
d = ImageDraw.Draw(im)
f1 = ImageFont.truetype(f"{FT}/Sora-800.ttf", 112)
f2 = ImageFont.truetype(f"{FT}/Sora-600.ttf", 58)
f3 = ImageFont.truetype(f"{FT}/Montserrat-SemiBold.ttf", 44)
def centro(y, txt, ft, cor):
    l, t, rr, b = d.textbbox((0, 0), txt, font=ft)
    d.text(((w - (rr - l)) / 2 - l, y), txt, font=ft, fill=cor)
centro(90, "“If you bruise it,", f1, (91, 69, 153))
centro(230, "you lose it.”", f1, (91, 69, 153))
centro(430, "Se você causa hematoma, perde o paciente.", f2, (30, 27, 75))
centro(560, "Arthur Swift", f3, (56, 70, 187))
A.cartao("k_frase", im, 6, "A frase de Arthur Swift", fb)

# cartão do PDF para o CTA
A.cartao("k_pdf", p1.crop((0, 0, p1.width, int(p1.height * 0.62))), 6, "Comente TÉCNICAS e receba o PDF", fb)

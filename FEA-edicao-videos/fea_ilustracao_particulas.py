#!/usr/bin/env python3
"""FEA: ilustração vetorial (desenhada em código, sem IA) da morfologia das partículas dos bioestimuladores:
hidroxiapatita de cálcio (esferas lisas), ácido polilático (fragmentos irregulares) e policaprolactona
(esferas lisas). Uso: python3 fea_ilustracao_particulas.py FONTES SAIDA.png [destaque: 0|1|2|-1]"""
import math, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

F, SAIDA = sys.argv[1], sys.argv[2]
DEST = int(sys.argv[3]) if len(sys.argv) > 3 else -1
K = 2                                     # desenha em 2x e reduz (antisserrilhado)
W, H = 1166 * K, 1080 * K
ROXO, AZUL, LAV, VERM = (91, 69, 153), (56, 70, 187), (208, 209, 233), (187, 56, 56)
im = Image.new("RGB", (W, H))
d = ImageDraw.Draw(im)
for y in range(H):
    f = y / H
    d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * f) for a, b in zip(LAV, (249, 249, 249))))
tit = ImageFont.truetype(f"{F}/Sora-700.ttf", 58 * K)
lab = ImageFont.truetype(f"{F}/Sora-700.ttf", 34 * K)
sub = ImageFont.truetype(f"{F}/Montserrat-Medium.ttf", 27 * K) if __import__("os").path.exists(f"{F}/Montserrat-Medium.ttf") \
    else ImageFont.truetype(f"{F}/Sora-700.ttf", 26 * K)
t = "Morfologia das partículas"
l, tp, r, b = d.textbbox((0, 0), t, font=tit)
d.text(((W - (r - l)) / 2 - l, 70 * K), t, font=tit, fill=ROXO)
cols = [("Hidroxiapatita", "de cálcio", "esferas lisas"), ("Ácido", "polilático", "irregular e rugoso"),
        ("Policapro-", "lactona", "esferas lisas")]
R = 165 * K
cy = 470 * K
random.seed(7)


def esfera(dd, x, y, r, cor):
    for i in range(r, 0, -1):            # gradiente radial simples (luz em cima à esquerda)
        k = i / r
        c = tuple(int(255 - (255 - v) * (0.35 + 0.65 * k)) for v in cor)
        dd.ellipse([x - i - (r - i) * 0.35, y - i - (r - i) * 0.35, x + i - (r - i) * 0.35, y + i - (r - i) * 0.35], fill=c)


def fragmento(dd, x, y, r, cor):
    n = random.randint(6, 9)
    a0 = random.random() * 6.28
    pts = []
    for j in range(n):
        a = a0 + j * 6.283 / n + random.uniform(-0.25, 0.25)
        rr = r * random.uniform(0.55, 1.25)
        pts.append((x + rr * math.cos(a), y + rr * 0.8 * math.sin(a)))
    sombra = [(px + 3 * K, py + 4 * K) for px, py in pts]
    dd.polygon(sombra, fill=tuple(int(v * 0.6) for v in cor))
    dd.polygon(pts, fill=cor, outline=tuple(int(v * 0.7) for v in cor))
    for _ in range(3):                    # rugosidade
        px, py = random.choice(pts)
        dd.line([(x, y), ((x + px) / 2, (y + py) / 2)], fill=tuple(min(255, int(v * 1.25)) for v in cor), width=2 * K)


for i, (a, b2, c) in enumerate(cols):
    cx = int(W * (i + 0.5) / 3)
    apagado = DEST >= 0 and DEST != i
    cam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dc = ImageDraw.Draw(cam)
    dc.ellipse([cx - R - 10 * K, cy - R - 10 * K, cx + R + 10 * K, cy + R + 10 * K], fill=(255, 255, 255, 255),
               outline=(VERM if i == DEST else ROXO) + (255,), width=(9 if i == DEST else 6) * K)
    disco = Image.new("RGB", (2 * R, 2 * R), (246, 240, 236))
    dd = ImageDraw.Draw(disco)
    pos = []
    for _ in range(400):
        x, y = random.uniform(30, 2 * R - 30), random.uniform(30, 2 * R - 30)
        if math.hypot(x - R, y - R) < R - 34 * K and all(math.hypot(x - u, y - v) > 62 * K for u, v in pos):
            pos.append((x, y))
    for x, y in pos:
        if i == 1:
            fragmento(dd, x, y, random.uniform(24, 34) * K, (214, 170, 120))
        else:
            esfera(dd, x, y, int(random.uniform(22, 30) * K), (120, 140, 220) if i == 0 else (150, 120, 210))
    mask = Image.new("L", (2 * R, 2 * R), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, 2 * R - 1, 2 * R - 1], fill=255)
    cam.paste(disco, (cx - R, cy - R), mask)
    for k, (txt, ft, cor) in enumerate([(a, lab, ROXO), (b2, lab, ROXO), (c, sub, (60, 60, 70))]):
        l, tp, r, bb = dc.textbbox((0, 0), txt, font=ft)
        dc.text((cx - (r - l) / 2 - l, cy + R + (40 + 46 * k + (10 if k == 2 else 0)) * K), txt, font=ft,
                fill=(VERM if (i == DEST and k == 2) else cor) + (255,))
    if apagado:
        a_ = cam.split()[3].point(lambda v: int(v * 0.35))
        cam.putalpha(a_)
    im.paste(cam, (0, 0), cam)
nota = "Ilustração esquemática · fora de escala"
l, tp, r, b = d.textbbox((0, 0), nota, font=sub)
d.text(((W - (r - l)) / 2 - l, H - 80 * K), nota, font=sub, fill=(110, 110, 125))
im.resize((W // K, H // K), Image.LANCZOS).save(SAIDA)
print(SAIDA)

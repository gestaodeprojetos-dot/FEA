#!/usr/bin/env python3
"""FEA: cartões do vídeo "Morte após toxina botulínica" (10/12/2026). Uso: python3 fea_cartoes_morte_botox.py PASTA_FONTES PASTA_SAIDA"""
import sys
from PIL import Image, ImageDraw, ImageFont

FON, P = sys.argv[1], sys.argv[2]
ROXO, AZUL, TXT, VERM, CINZA = (91, 69, 153), (56, 70, 187), (30, 27, 75), (187, 56, 56), (110, 110, 130)
f = lambda n, s: ImageFont.truetype(f"{FON}/{n}", s)
d0 = ImageDraw.Draw(Image.new("RGB", (1, 1)))
larg = lambda t, ft: d0.textbbox((0, 0), t, font=ft)[2]


def cartao(nome, linhas, rotulo=None, cor_rot=ROXO, num=None, cor_num=ROXO, W=None):
    """linhas: [(texto, fonte, cor)], rótulo em pílula opcional, número em círculo opcional."""
    pad, x0 = 60, (200 if num else 60)
    W = W or max([larg(t, ft) for t, ft, _ in linhas] + [0]) + x0 + pad
    alturas = [ft.size + 22 for _, ft, _ in linhas]
    h_rot = 90 if rotulo else 0
    H = sum(alturas) + 2 * 48 + h_rot
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, W - 1, H - 1], 30, fill=(255, 255, 255, 255))
    y = 48
    if rotulo:
        fr = f("Montserrat-Bold.ttf", 34)
        lw = larg(rotulo, fr) + 50
        d.rounded_rectangle([x0, y, x0 + lw, y + 60], 30, fill=cor_rot + (255,))
        b = d.textbbox((0, 0), rotulo, font=fr)
        d.text((x0 + 25, y + 30 - (b[1] + b[3]) / 2), rotulo, font=fr, fill=(255, 255, 255, 255))
        y += h_rot
    if num:
        fn = f("Sora-700.ttf", 70)
        cy = h_rot + 48 + sum(alturas) // 2
        d.ellipse([50, cy - 55, 160, cy + 55], fill=cor_num + (255,))
        b = d.textbbox((0, 0), num, font=fn)
        d.text((105 - (b[0] + b[2]) / 2, cy - (b[1] + b[3]) / 2), num, font=fn, fill=(255, 255, 255, 255))
    for (t, ft, cor), a in zip(linhas, alturas):
        d.text((x0, y), t, font=ft, fill=cor + (255,))
        y += a
    im.save(f"{P}/{nome}.png")


T, M, MB = (lambda s: f("Sora-700.ttf", s)), (lambda s: f("Montserrat-Medium.ttf", s)), (lambda s: f("Montserrat-SemiBold.ttf", s))
cartao("noticia", [("Técnica de enfermagem morre", T(58), TXT), ("após aplicação de", T(58), TXT),
                   ("toxina botulínica", T(58), TXT), ("São Paulo, 06/12/2026", MB(38), CINZA),
                   ("Causa ainda em investigação", MB(38), VERM)], rotulo="NOTÍCIA", cor_rot=VERM)
cartao("ambiente", [("Fora do consultório", T(60), TXT), ("Aplicação no intervalo do almoço,", M(42), TXT),
                    ("sem ambiente padronizado", M(42), TXT)], rotulo="CONTEXTO")
cartao("produto", [("Origem do produto", T(60), TXT), ("e do diluente desconhecida", T(60), TXT),
                   ("Preparo também desconhecido", M(42), TXT)], rotulo="CONTEXTO")
cartao("hipotese", [("Anafilaxia", T(80), ROXO), ("Reação alérgica grave e sistêmica", M(42), TXT)],
       rotulo="HIPÓTESE DIAGNÓSTICA")
casc = [("1", "Reação alérgica grave"), ("2", "Vasodilatação"), ("3", "Aumento da permeabilidade"),
        ("4", "Edema generalizado"), ("5", "Queda da contração cardíaca"), ("6", "Parada cardiorrespiratória")]
Wc = max(larg(t, T(56)) for _, t in casc) + 260
for n, t in casc:
    linhas = [(t, T(56), VERM if n == "6" else TXT)]
    if n == "3":
        linhas.append(("capilar", T(56), TXT))
    cartao(f"c{n}", linhas, num=n, cor_num=VERM if n == "6" else ROXO, W=Wc)
cartao("adrenalina", [("Adrenalina", T(80), ROXO), ("intramuscular", T(60), TXT),
                      ("Primeira escolha na anafilaxia", M(42), TXT)], rotulo="CONDUTA")
cartao("grave", [("Anafilaxia", T(72), VERM), ("A intercorrência mais grave", T(52), TXT),
                 ("da harmonização facial", T(52), TXT)], rotulo="ATENÇÃO", cor_rot=VERM)
cartao("checklist", [("Medicação à mão", T(56), TXT), ("Diagnóstico rápido", T(56), TXT),
                     ("Tratamento imediato", T(56), TXT)], rotulo="PROTOCOLO")
print("ok")

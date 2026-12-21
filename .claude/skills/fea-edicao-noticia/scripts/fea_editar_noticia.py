#!/usr/bin/env python3
"""FEA: edição de Reels no modelo "notícia" (tela dividida, headline que desliza, B-roll e produtos).

Uso:
    python3 fea_editar_noticia.py projeto.json [--previa] [--quadros t1,t2,...]

--previa      720p rápido, só para conferir (a entrega é sempre em 1080p, H.264 CRF 18)
--quadros     só gera PNGs dos instantes pedidos (segundos do vídeo final), sem render

Pedido da Keila (26/10/2026), vídeo "Melhores produtos" (IMG_7934):
  - headline no modelo do "1- Olheiras" (pasta 20- Entrevistas mito ou verdade): barra dourada
    à esquerda e o texto em caixas brancas que sai de trás da barra, deslizando para o lado,
    como faixa de telejornal;
  - tela dividida com esfumaçado no meio (B-roll ou produto em cima, Dr. João embaixo);
  - quando o Dr. fala um produto, a foto do produto aparece sem fundo e sem borda;
  - música calma de fundo, baixa;
  - B-roll do banco "FEA-B-roll pele flácida e envelhecida (face)".
A legenda é a mesma do padrão FEA (fea_editar_video.py: correções, voz, blocos), só entra
depois que a headline sai.

projeto.json:
{
  "ffmpeg": "...", "fontsdir": "fonts",
  "fonte_headline": "fonts/Sora-700.ttf",
  "video": {
    "entrada": "bruto.MOV", "transcricao": "tr/x.json", "saida": "out/1- Titulo.mp4",
    "headline": ["Linha 1", "Linha 2"], "headline_fim": 4.6,          # s do vídeo final
    "manter": [[5.0, 18.4], ...], "correcoes": [[regex, troca], ...],
    "fundo_produto": {"imagem": "quadro.png", "crop": [x, y, w, h]},  # fundo desfocado do painel
    "cenas": [                                                         # tempos em s do BRUTO
      {"ini": 5.0, "tipo": "broll", "arquivo": "b.mp4", "src": 1.0, "cx": 0.5, "cy": 0.5, "zoom": 1},
      {"ini": 11.2, "tipo": "produto", "imagem": "p.png", "nome": "Neuramis Deep"},
      {"ini": 17.0, "tipo": "produtos", "imagens": ["a.png", "b.png", "c.png"], "numerar": true},
      {"ini": 33.6, "tipo": "cheio"}
    ],
    "musica": {"arquivo": "m.mp3", "ini": 0, "abaixo_da_voz_db": 20}
  }
}
"""
import json
import math
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fea_editar_video as base  # noqa: E402

W, H, FPS = 1080, 1920, 30
PAINEL_H = 1000          # altura do painel de cima (B-roll ou produto)
ESF_INI, ESF_FIM = 820, 1000   # faixa do esfumaçado entre o painel e o Dr.
DESCE = 480              # quanto o Dr. desce na tela dividida (cabeça logo abaixo do esfumaçado)
TRANS = 0.38             # duração da transição deslizante (s)
POP = 0.30               # entrada do produto (s)

# headline: medida em pixels no "1- Olheiras" (barra 18 px, caixas a 14 px da barra, ~72 px por linha)
HL_BARRA_X, HL_BARRA_L = 143, 18
HL_CAIXA_X = 175
HL_LINHA_H, HL_LINHA_GAP = 80, 6
HL_FONTE = 60
HL_Y = 846               # recalculado em render_headline: bloco centrado na tela; a legenda só entra
                         # quando o título sai (legenda_depois_headline)
HL_DOURADO = (219, 208, 147)
# estilo do título: "nativo" (padrão desde 02/12/2026, pedido do Dr. João) ou "telejornal" (barra dourada)
ESTILO_TITULO = "nativo"
NAT_FONTE, NAT_LINHA_H, NAT_PAD = 62, 84, 20
NAT_BASE = 985          # y da base do título nativo (fim do esfumaçado; o Dr. começa logo abaixo)
# Dr. menor na tela dividida (Gabi, 09/12/2026, nódulos: "o doutor ficou muito perto, o rosto compete com as
# imagens"): o quadro do Dr. encolhe para DR_ESCALA, centrado, com o topo da cabeça em DR_CABECA_Y; as
# laterais ficam com o próprio Dr. desfocado e escurecido. DR_TOPO = y do topo do cabelo no bruto 1080x1920.
DR_ESCALA, DR_TOPO, DR_CABECA_Y = 0.72, 260, 1085
VELOCIDADE = 1.2         # Keila, 10/12/2026: 1.1 ainda lento, subir para 1.2
EMPURRAR = 0.07          # zoom lento em toda imagem do painel (Gabi: "tá muito parado numa mesma imagem")
ROXO = (91, 69, 153)     # #5B4599, identidade FEA
LAVANDA = (208, 209, 233)


def ease(p):
    p = min(1.0, max(0.0, p))
    return 1 - (1 - p) ** 3


def ease_io(p):
    p = min(1.0, max(0.0, p))
    return 4 * p ** 3 if p < 0.5 else 1 - (-2 * p + 2) ** 3 / 2


# ---------- tempo: bruto -> vídeo final ----------

def legenda_no_meio(ass, cenas):
    """Na tela dividida o Dr. desce 480 px e a legenda padrão (~80% da altura) caía no rosto dele
    (Keila, 03/11/2026: "a legenda na cara do doutor"). Ali a legenda vai para o meio da tela, sobre o
    esfumaçado; em tela cheia fica na altura padrão (no colete). Uma fala que atravessa uma troca de
    cena é partida na troca."""
    def seg(t):
        h, m, s = t.split(":")
        return int(h) * 3600 + int(m) * 60 + float(s)

    def fmt(x):
        cs = int(round(x * 100))
        return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"

    dividida = [(c["t0"], c["t1"]) for c in cenas if c["tipo"] != "cheio"]
    saida = []
    for ln in open(ass, encoding="utf-8"):
        m = re.match(r"(Dialogue: \d+),([\d:.]+),([\d:.]+),(Legenda,.*?\\pos\(\d+,)(\d+)(\).*)", ln, re.S)
        if not m:
            saida.append(ln)
            continue
        a, b, y = seg(m.group(2)), seg(m.group(3)), int(m.group(5))
        cortes = sorted({a, b, *[t for d in dividida for t in d if a < t < b]})
        for t0, t1 in zip(cortes, cortes[1:]):
            meio = (t0 + t1) / 2
            # Dr. reduzido (DR_ESCALA < 1): a cabeça fica mais baixa e a legenda sobe para o esfumaçado,
            # sem encostar no cabelo (Gabi, 09/12/2026: "a legenda quase na cara do doutor")
            yy = (y - 1560 + ESF_FIM + (20 if DR_ESCALA >= 0.999 else -5)) if any(d0 <= meio < d1 for d0, d1 in dividida) else y
            saida.append(f"{m.group(1)},{fmt(t0)},{fmt(t1)},{m.group(4)}{yy}{m.group(6)}")
    open(ass, "w", encoding="utf-8").writelines(saida)


def legenda_depois_headline(ass, corte):
    """O título ocupa a faixa da legenda e já diz a frase de abertura ("os 3 melhores produtos para..."):
    nenhuma legenda enquanto ele está na tela; fala que atravessa a saída do título começa no corte."""
    def seg(t):
        h, m, s = t.split(":")
        return int(h) * 3600 + int(m) * 60 + float(s)

    def fmt(x):
        cs = int(round(x * 100))
        return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"

    saida = []
    for ln in open(ass, encoding="utf-8"):
        m = re.match(r"(Dialogue: \d+),([\d:.]+),([\d:.]+),(Legenda,.*)", ln, re.S)
        if m:
            a, b = seg(m.group(2)), seg(m.group(3))
            if b <= corte + 0.15:
                continue
            if a < corte:
                ln = f"{m.group(1)},{fmt(corte)},{m.group(3)},{m.group(4)}"
        saida.append(ln)
    open(ass, "w", encoding="utf-8").writelines(saida)


def mapa_tempo(manter):
    def f(t):
        off = 0.0
        for a, b in manter:
            if t < a:
                return off          # caiu num trecho cortado: vai para o começo do próximo
            if t <= b:
                return off + t - a
            off += b - a
        return off
    return f


# ---------- headline ----------

def render_headline(linhas, fonte):
    """Bloco centralizado no vídeo (Gabi, 10/11/2026: "a linha do meio precisa estar no meio e toda a
    headline no meio do vídeo"), com as linhas alinhadas à esquerda, encostadas na barra dourada
    (Gabi, 19/11/2026: "mantém o título todo à esquerda"); bloco centrado na vertical."""
    global HL_CAIXA_X, HL_BARRA_X, HL_Y
    if ESTILO_TITULO == "nativo":
        return render_headline_nativo(linhas, fonte)
    ft = ImageFont.truetype(fonte, HL_FONTE)
    camadas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(camadas)
    caixas = []
    for ln in linhas:
        l, t, r, b = d.textbbox((0, 0), ln, font=ft)
        caixas.append((ln, r - l + 2 * 16, l, t, b))
    maxw = max(c[1] for c in caixas)
    gap = HL_CAIXA_X - HL_BARRA_X - HL_BARRA_L          # distância barra-caixa do "1- Olheiras"
    HL_CAIXA_X = (W - maxw) // 2                        # texto no centro exato; a barra fica à esquerda
    HL_BARRA_X = HL_CAIXA_X - gap - HL_BARRA_L
    centro = HL_CAIXA_X + maxw / 2
    alt = len(linhas) * HL_LINHA_H + (len(linhas) - 1) * HL_LINHA_GAP
    HL_Y = H // 2 - alt // 2
    y = HL_Y
    for ln, larg, l, t, b in caixas:
        x0 = HL_CAIXA_X                                 # alinhado à esquerda
        d.rectangle([x0, y, x0 + larg, y + HL_LINHA_H], fill=(255, 255, 255, 255))
        ty = y + (HL_LINHA_H - (b - t)) / 2 - t
        d.text((x0 + 16 - l, ty), ln, font=ft, fill=(0, 0, 0, 255))
        y += HL_LINHA_H + HL_LINHA_GAP
    barra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(barra).rectangle([HL_BARRA_X, HL_Y, HL_BARRA_X + HL_BARRA_L - 1, y - HL_LINHA_GAP],
                                    fill=HL_DOURADO + (255,))
    larg_total = max(np.nonzero(np.asarray(camadas)[:, :, 3].max(0))[0]) - HL_CAIXA_X + 1
    return np.asarray(camadas).astype(np.float32), np.asarray(barra).astype(np.float32), larg_total


def equilibrar_linhas(linhas, ft, d, larg_max=900):
    """Redistribui as palavras do título em linhas de largura parecida (Gabi, 09/12/2026: "linha grande,
    linha pequena, linha grande fica feio"). Quebra de preferência depois de ":" ou "?", nunca deixa
    artigo ou preposição no fim da linha, e usa 2 ou 3 linhas, a combinação mais equilibrada."""
    import itertools
    pal = " ".join(linhas).split()
    fracas = {"a", "o", "as", "os", "de", "do", "da", "dos", "das", "e", "em", "no", "na", "para", "com",
              "por", "que", "um", "uma", "se", "ao", "à"}
    larg = lambda s: d.textbbox((0, 0), s, font=ft)[2]
    melhor = None
    for n in (1, 2, 3):
        if n > len(pal):
            break
        for cortes in itertools.combinations(range(1, len(pal)), n - 1):
            ls = [" ".join(pal[a:b]) for a, b in zip((0,) + cortes, cortes + (len(pal),))]
            ws = [larg(s) for s in ls]
            if max(ws) > larg_max:
                continue
            nota = max(ws) - min(ws) if n > 1 else 0
            for s in ls[:-1]:
                ult = s.split()[-1]
                if ult.lower() in fracas:
                    nota += 400
                if ult[-1] in ":?!,":
                    nota -= 120
            if n == 1 and ws[0] > 620:
                nota += 300            # uma linha só, comprida demais
            nota += 60 * (n - 2) if n > 2 else 0
            if n == 3 and ws[1] < min(ws[0], ws[2]) - 60:
                nota += 600            # linha do meio mais curta que as outras duas: o que a Gabi reprovou
            if melhor is None or nota < melhor[0]:
                melhor = (nota, ls)
    return melhor[1] if melhor else linhas


def render_headline_nativo(linhas, fonte):
    """Título "nativo" (Dr. João, 02/12/2026: a barra dourada com caixas "tem muita cara de edição de
    inteligência artificial"; escolheu o modelo "A dupla que transforma a pele da noite para o dia"):
    caixas brancas retas coladas uma na outra, texto preto em negrito, cada linha centralizada no vídeo,
    sem barra; o bloco fica no meio da tela, sobre a emenda da tela dividida."""
    global HL_Y
    ft = ImageFont.truetype(fonte, NAT_FONTE)
    camadas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(camadas)
    linhas = equilibrar_linhas(linhas, ft, d)
    alt = len(linhas) * NAT_LINHA_H
    # o bloco termina acima do Dr. (Gabi, 02/12/2026: "o título ficou na cara do doutor"): a última linha
    # encosta no fim do esfumaçado, sobre a parte de baixo da imagem de cima, como na referência aprovada
    HL_Y = NAT_BASE - alt
    y = HL_Y
    for ln in linhas:
        l, t, r, b = d.textbbox((0, 0), ln, font=ft)
        larg = r - l + 2 * NAT_PAD
        x0 = int(round(W / 2 - larg / 2))
        d.rectangle([x0, y, x0 + larg, y + NAT_LINHA_H - 1], fill=(255, 255, 255, 255))
        d.text((x0 + NAT_PAD - l, y + (NAT_LINHA_H - (b - t)) / 2 - t), ln, font=ft, fill=(0, 0, 0, 255))
        y += NAT_LINHA_H
    return np.asarray(camadas).astype(np.float32), None, 0


def aplicar_headline(quadro, hl, t, fim):
    caixas, barra, larg = hl
    if barra is None:
        # título nativo: aparece e some com fade curto, como texto de stories
        a = ease((t - 0.05) / 0.25) * (1 - ease((t - fim) / 0.3))
        if a <= 0:
            return quadro
        al = caixas[:, :, 3:4] / 255 * a
        return (quadro.astype(np.float32) * (1 - al) + caixas[:, :, :3] * al).astype(np.uint8)
    # entrada: barra aparece (0,05-0,25 s) e o texto sai de trás dela (0,20-0,75 s);
    # saída: o texto volta para trás da barra e a barra some
    if t > fim + TRANS + 0.2:
        return quadro
    a_barra = ease((t - 0.05) / 0.2) * (1 - ease((t - fim - TRANS) / 0.2))
    p = ease((t - 0.20) / 0.55) if t < fim else 1 - ease_io((t - fim) / TRANS)
    dx = int(round(-(larg + 20) * (1 - p)))
    if a_barra <= 0:
        return quadro
    out = quadro.astype(np.float32)
    if p > 0:
        cam = np.zeros_like(caixas)
        if dx < 0:
            cam[:, :W + dx] = caixas[:, -dx:]
        else:
            cam[:] = caixas
        cam[:, :HL_CAIXA_X, 3] = 0          # o texto nunca aparece à esquerda da barra
        al = cam[:, :, 3:4] / 255
        out = out * (1 - al) + cam[:, :, :3] * al
    al = barra[:, :, 3:4] / 255 * a_barra
    out = out * (1 - al) + barra[:, :, :3] * al
    return out.astype(np.uint8)


# ---------- painel de produto ----------

def fundo_produto(cfg_fundo):
    im = Image.open(cfg_fundo["imagem"]).convert("RGB")
    if cfg_fundo.get("crop"):
        x, y, w, h = cfg_fundo["crop"]
        im = im.crop((x, y, x + w, y + h))
    im = im.resize((W, PAINEL_H)).filter(ImageFilter.GaussianBlur(28))
    lav = Image.new("RGB", im.size, LAVANDA)
    return np.asarray(Image.blend(im, lav, 0.35)).astype(np.float32)


def com_sombra(im):
    """Produto recortado com sombra suave embaixo (sem caixa branca nem borda)."""
    pad = 60
    tela = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    a = im.split()[3]
    sombra = Image.new("RGBA", tela.size, (20, 10, 40, 0))
    s_alpha = Image.new("L", tela.size, 0)
    s_alpha.paste(a.point(lambda v: v * 0.45), (pad + 8, pad + 22))
    sombra.putalpha(s_alpha.filter(ImageFilter.GaussianBlur(18)))
    tela = Image.alpha_composite(tela, sombra)
    tela.alpha_composite(im, (pad, pad))
    return tela


def etiqueta(nome, fonte, tam=40):
    ft = ImageFont.truetype(fonte, tam)
    d = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    l, t, r, b = d.textbbox((0, 0), nome, font=ft)
    w, h = r - l + 2 * 30, tam + 30
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=ROXO + (255,))
    d.text((30 - l, (h - (b - t)) / 2 - t), nome, font=ft, fill=(255, 255, 255, 255))
    return im


def caber(im, mw, mh):
    f = min(mw / im.width, mh / im.height)
    return im.resize((max(1, int(im.width * f)), max(1, int(im.height * f))), Image.LANCZOS)


class PainelProduto:
    def __init__(self, cena, fundo, fonte):
        self.fundo = fundo
        self.itens = []          # (imagem RGBA, centro x, centro y, atraso)
        if cena["tipo"] == "produto":
            im = com_sombra(caber(Image.open(cena["imagem"]).convert("RGBA"), 700, 470))
            self.itens.append((im, W // 2, 430, 0.0))
            if cena.get("nome"):
                self.itens.append((etiqueta(cena["nome"], fonte), W // 2, 760, 0.10))
        else:
            imgs = cena["imagens"]
            # até 4 numa fileira; 5 ou mais em duas fileiras (3 em cima, 2 embaixo) para não miniaturizar
            fileiras = [imgs] if len(imgs) <= 4 else [imgs[:(len(imgs) + 1) // 2], imgs[(len(imgs) + 1) // 2:]]
            alt, ys = (400, [470]) if len(fileiras) == 1 else (300, [280, 620])
            i = 0
            for fil, cy in zip(fileiras, ys):
                larg = (W - 80) // len(fil)
                for j, f in enumerate(fil):
                    im = com_sombra(caber(Image.open(f).convert("RGBA"), larg - 40, alt))
                    cx = 40 + larg * j + larg // 2
                    self.itens.append((im, cx, cy, 0.12 * i))
                    if cena.get("numerar"):
                        self.itens.append((numero(i + 1, fonte), cx, cy - alt // 2 - 50, 0.12 * i + 0.05))
                    i += 1

    def quadro(self, tl):
        tela = Image.fromarray(self.fundo.astype(np.uint8)).convert("RGBA")
        for im, cx, cy, atraso in self.itens:
            p = ease((tl - atraso) / POP)
            if p <= 0:
                continue
            esc = 0.86 + 0.14 * p
            imr = im if esc >= 0.999 else im.resize((max(1, int(im.width * esc)), max(1, int(im.height * esc))))
            if p < 1:
                a = imr.split()[3].point(lambda v: int(v * p))
                imr = imr.copy()
                imr.putalpha(a)
            tela.alpha_composite(imr, (int(cx - imr.width / 2), int(cy - imr.height / 2)))
        return np.asarray(tela.convert("RGB")).astype(np.float32)


def numero(n, fonte):
    ft = ImageFont.truetype(fonte, 44)
    im = Image.new("RGBA", (84, 84), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, 83, 83], fill=ROXO + (255,))
    l, t, r, b = d.textbbox((0, 0), str(n), font=ft)
    d.text((42 - (r - l) / 2 - l, 42 - (b - t) / 2 - t), str(n), font=ft, fill=(255, 255, 255, 255))
    return im


# ---------- B-roll ----------

class Broll:
    def __init__(self, ff, cena, dur):
        z = cena.get("zoom", 1.0)
        cx, cy = cena.get("cx", 0.5), cena.get("cy", 0.5)
        asp = W / PAINEL_H
        vf = (f"fps={FPS},crop=w='min(iw,ih*{asp})/{z}':h='min(iw,ih*{asp})/{z}/{asp}':"
              f"x='max(0,min(iw-ow,{cx}*iw-ow/2))':y='max(0,min(ih-oh,{cy}*ih-oh/2))',"
              f"scale={W}:{PAINEL_H}:flags=lanczos,setsar=1" + (",hflip" if cena.get("espelhar") else ""))
        # "espelhar": só em banco de imagem (Pexels, Mixkit), para a linha mostrada não ficar atrás da headline
        self.p = subprocess.Popen([ff, "-v", "error", "-stream_loop", "-1", "-ss", str(cena.get("src", 0)),
                                   "-i", cena["arquivo"], "-t", f"{dur + 1:.2f}", "-an", "-vf", vf,
                                   "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL)   # fechado no meio de propósito
        self.ultimo = np.zeros((PAINEL_H, W, 3), np.float32)
        self.dur, self.emp = max(dur, 0.5), cena.get("empurrar", EMPURRAR)

    def quadro(self, tl):
        b = self.p.stdout.read(W * PAINEL_H * 3)
        if len(b) == W * PAINEL_H * 3:
            self.ultimo = np.frombuffer(b, np.uint8).reshape(PAINEL_H, W, 3).astype(np.float32)
        f = 1 + self.emp * min(1.0, max(0.0, tl / self.dur))
        if f < 1.002:
            return self.ultimo
        cw, ch = W / f, PAINEL_H / f
        im = Image.fromarray(self.ultimo.astype(np.uint8))
        im = im.resize((W, PAINEL_H), Image.BILINEAR, box=((W - cw) / 2, (PAINEL_H - ch) / 2,
                                                          (W + cw) / 2, (PAINEL_H + ch) / 2))
        return np.asarray(im).astype(np.float32)

    def fechar(self):
        self.p.stdout.close()
        self.p.kill()


# ---------- composição ----------

def mascara_esfumado():
    y = np.arange(H, dtype=np.float32)
    m = np.clip((ESF_FIM - y) / (ESF_FIM - ESF_INI), 0, 1)
    m = m * m * (3 - 2 * m)                     # suave nas duas pontas
    return m[:, None, None]


def dr_reduzido(dr, p):
    """p = 0: Dr. em tela cheia; p = 1: Dr. encolhido e com a cabeça logo abaixo do esfumaçado."""
    s = 1 - (1 - DR_ESCALA) * p
    y0 = (DR_CABECA_Y - DR_ESCALA * DR_TOPO) * p
    im = Image.fromarray(np.clip(dr, 0, 255).astype(np.uint8))
    fundo = im.resize((W // 24, H // 24), Image.BILINEAR).resize((W, H), Image.BILINEAR)
    out = np.asarray(fundo).astype(np.float32) * 0.45
    sw, sh = int(round(W * s)), int(round(H * s))
    peq = np.asarray(im.resize((sw, sh), Image.BILINEAR)).astype(np.float32)
    x0, yy = (W - sw) // 2, int(round(y0))
    h = min(sh, H - yy)
    borda = 48
    rampa = np.clip(np.minimum(np.arange(sw), np.arange(sw)[::-1]) / borda, 0, 1).astype(np.float32)
    rampa = (rampa * rampa * (3 - 2 * rampa))[None, :, None] if s < 0.999 else np.ones((1, sw, 1), np.float32)
    reg = out[yy:yy + h, x0:x0 + sw]
    out[yy:yy + h, x0:x0 + sw] = reg * (1 - rampa) + peq[:h] * rampa
    return out


def compor(dr, painel, desce, dx_painel, mascara):
    """dr: quadro inteiro do Dr.; painel: imagem do painel de cima (ou None); desce: quanto o Dr.
    desceu (0 = tela cheia); dx_painel: deslocamento horizontal do painel (transição)."""
    if painel is None and desce == 0:
        return dr
    out = np.empty((H, W, 3), np.float32)
    d = int(round(desce))
    if d > 0 and DR_ESCALA < 0.999:
        out = dr_reduzido(dr, desce / DESCE)
    elif d > 0:
        out[d:] = dr[:H - d]
        out[:d] = dr[d - 1::-1] if d <= H - d else dr[0:1]   # topo espelhado (fica por baixo do painel)
    else:
        out[:] = dr
    if painel is not None:
        pl = np.zeros((H, W, 3), np.float32)
        alfa = mascara.copy()
        pl[:PAINEL_H] = painel
        if dx_painel:
            dx = int(round(dx_painel))
            pl = np.roll(pl, dx, axis=1)
            alfa = np.repeat(alfa, W, axis=1)
            if dx > 0:
                alfa[:, :dx] = 0
            else:
                alfa[:, W + dx:] = 0
        out = out * (1 - alfa) + pl * alfa
    return out


def tirar_silencios(manter, db, limiar, passo, minimo=0.30, folga=0.08, limiar_db=None):
    """Corte seco nos respiros (Keila, 26/10/2026: "está com muito silêncio, o vídeo precisa ter um
    corte melhor"): toda pausa sem voz maior que `minimo` sai, deixando `folga` de cada lado da fala.
    `limiar_db` sobe o limiar de "voz" acima do ruído da sala (o eco depois da frase ficava como voz)."""
    limiar = limiar_db or limiar
    novo = []
    for a, b in manter:
        i0, i1 = int(a / passo), min(len(db), int(b / passo))
        voz = [db[i] >= limiar for i in range(i0, i1)]
        ini = a
        k = 0
        while k < len(voz):
            if voz[k]:
                k += 1
                continue
            j = k
            while j < len(voz) and not voz[j]:
                j += 1
            t0, t1 = (i0 + k) * passo, (i0 + j) * passo
            if j < len(voz) and k > 0 and t1 - t0 > minimo:
                novo.append([round(ini, 3), round(t0 + folga, 3)])
                ini = t1 - folga
            k = j
        novo.append([round(ini, 3), b])
    return [t for t in novo if t[1] - t[0] > 0.15]


def main():
    args = sys.argv[1:]
    previa = "--previa" in args
    quadros = None
    if "--quadros" in args:
        quadros = [float(x) for x in args[args.index("--quadros") + 1].split(",")]
    cfg = json.load(open([a for a in args if a.endswith(".json")][0], encoding="utf-8"))
    ff, v = cfg["ffmpeg"], cfg["video"]
    global ESTILO_TITULO, DR_ESCALA, DR_TOPO, DR_CABECA_Y, EMPURRAR, DESCE
    ESTILO_TITULO = v.get("estilo_titulo", "nativo")
    DR_ESCALA = v.get("dr_escala", DR_ESCALA)
    DR_TOPO = v.get("dr_topo", DR_TOPO)
    DR_CABECA_Y = v.get("dr_cabeca_y", DR_CABECA_Y)
    EMPURRAR = v.get("empurrar", EMPURRAR)
    DESCE = v.get("dr_desce", DESCE)   # Dr. em largura total, mais baixo (sem bordas desfocadas)
    os.makedirs(os.path.dirname(os.path.abspath(v["saida"])), exist_ok=True)
    fonte = cfg["fonte_headline"]

    # cortes no respiro e legenda: mesma lógica do padrão FEA
    db = base.perfil_voz(ff, v["entrada"])
    trans = json.load(open(v["transcricao"], encoding="utf-8"))
    manter = base.encaixar_cortes(v["manter"], db[0], db[2], [w for s in trans for w in s["words"]])
    if v.get("tirar_silencios"):
        manter = tirar_silencios(manter, *db, **v["tirar_silencios"])
        v = dict(v, manter=[[a, b, "exato"] for a, b in manter])
        # palavra cujo meio caiu num respiro cortado sumia da legenda ("podem", "na"): encosta a
        # palavra no trecho mantido mais próximo
        for seg in trans:
            for w in seg["words"]:
                for (a0, b0), (a1, b1) in zip(manter, manter[1:]):
                    # meio com o fim limitado a 1,2 s, como a legenda faz depois ("metodologia" esticada
                    # sobre o respiro sumia; Artfiller Lips, 10/12/2026)
                    if a1 - b0 < 0.6 and b0 <= (w["s"] + min(w["e"], w["s"] + 1.2)) / 2 < a1:   # só respiro, não corte de edição
                        # palavra que termina depois da pausa é falada depois dela (o Whisper puxa o
                        # início para antes do respiro): vai para depois do corte, senão some da
                        # legenda ("para", "produtos", "Pode"; Swift e Ammi, 10/12/2026)
                        if w["s"] < b0 and w["e"] <= a1:
                            w["e"] = b0 - 0.01
                        else:
                            w["s"], w["e"] = a1 + 0.01, max(w["e"], a1 + 0.2)
        tr_aj = v["saida"].rsplit(".", 1)[0] + "_tr.json"
        json.dump(trans, open(tr_aj, "w", encoding="utf-8"), ensure_ascii=False)
        v = dict(v, transcricao=tr_aj)
    # no modelo notícia a legenda roda junto com a headline (referência "1- Olheiras"): posições
    # diferentes na tela, e a fala do começo não fica sem legenda
    # cortes na grade de quadros (1/30 s): áudio e imagem do Dr. cortados exatamente nos mesmos pontos
    manter = [[round(a * FPS) / FPS, round(b * FPS) / FPS] for a, b in manter if round(b * FPS) > round(a * FPS)]
    v = dict(v, manter=[[a, b, "exato"] for a, b in manter])
    base.TITULO_DUR = 0.0
    vleg = dict(v, titulo="-", titulo_origem="imagem")
    dur = base.renderizar(cfg, vleg, "legenda")
    ass = v["saida"].rsplit(".", 1)[0] + ".ass"
    linhas = [ln for ln in open(ass, encoding="utf-8") if ",Titulo," not in ln]
    open(ass, "w", encoding="utf-8").writelines(linhas)
    print(f"cortes: {manter}  duração: {dur:.2f}s", flush=True)

    tmap = mapa_tempo(manter)
    cenas = sorted(v["cenas"], key=lambda c: c["ini"])
    for c in cenas:
        c["t0"] = tmap(c["ini"])
    for c, prox in zip(cenas, cenas[1:] + [None]):
        c["t1"] = prox["t0"] if prox else dur
    legenda_no_meio(ass, cenas)
    # tela cheia antes do fim do título: o Dr. sobe e o rosto passa por trás do título no meio da tela
    # (Gabi, 11/11/2026, têmporas): o título sai antes da troca para tela cheia
    cheio = [c["t0"] for c in cenas if c["tipo"] == "cheio" and c["t0"] < v["headline_fim"] + TRANS]
    if cheio:
        v = dict(v, headline_fim=max(1.5, cheio[0] - TRANS))
    legenda_depois_headline(ass, v["headline_fim"] + TRANS)

    hl = render_headline(v["headline"], fonte)
    fundo = fundo_produto(v["fundo_produto"])
    mascara = mascara_esfumado()

    # Dr. já cortado, direto do FFmpeg em quadros brutos
    partes, rot, arot = [], [], []
    for i, (a, b) in enumerate(manter):
        partes.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale={W}:{H}:force_original_aspect_ratio=increase,"
                      f"crop={W}:{H},setsar=1,fps={FPS}[v{i}]")
        partes.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,"
                      f"afade=t=out:st={max(0, b - a - 0.02)}:d=0.02[a{i}]")
        rot.append(f"[v{i}]")
        arot.append(f"[a{i}]")
    fc_v = ";".join(x for x in partes if x.startswith("[0:v]")) + ";" + "".join(rot) + \
        f"concat=n={len(rot)}:v=1:a=0[vc]"
    fc_a = ";".join(x for x in partes if x.startswith("[0:a]")) + ";" + "".join(arot) + \
        f"concat=n={len(arot)}:v=0:a=1[ac]"
    tmpdir = os.path.dirname(os.path.abspath(v["saida"]))
    voz = os.path.join(tmpdir, "_voz.wav")
    subprocess.run([ff, "-y", "-v", "error", "-i", v["entrada"], "-filter_complex", fc_a, "-map", "[ac]",
                    "-ar", "48000", "-ac", "2", voz], check=True)
    if v.get("tirar_estalo"):
        # microfone sem fio estourando nas sílabas fortes: chiado de banda larga até 19 kHz colado na voz
        # (Keila, 10/12/2026, tratamentos IMG_7928 e IMG_7929: "começa a chiar o microfone do doutor").
        # Reconstrói o pico cortado (adeclip) e rebaixa o agudo só nos quadros estourados (fea_tirar_estalo)
        import fea_tirar_estalo
        sem_clip = os.path.join(tmpdir, "_voz_declip.wav")
        subprocess.run([ff, "-y", "-v", "error", "-i", voz, "-af", "adeclip", "-ar", "48000", sem_clip], check=True)
        y, _, _ = fea_tirar_estalo.tirar_estalo(fea_tirar_estalo.ler(sem_clip))
        voz = os.path.join(tmpdir, "_voz_sem_estalo.wav")
        fea_tirar_estalo.gravar(voz, y)
    if v.get("limpar_ruido"):
        # bruto com chiado de fundo (Gabi, 12/11/2026, IMG_7922: "chiado muito grande, deixa só a voz do
        # doutor"): RNNoise (arnndn) tira o que não é fala; o modelo é baixado uma vez (ver skill)
        limpa = os.path.join(tmpdir, "_voz_limpa.wav")
        modelo = v["limpar_ruido"].replace("\\", "/").replace(":", "\\:")
        filtro = f"highpass=f=70,arnndn=m={modelo}"
        if v.get("limpar_ruido_forte"):
            # chiado também durante a fala (Gabi, 13/11/2026, IMG_7923: "isola mais a voz"): segunda passada
            # parcial do RNNoise e corte acima de 11 kHz, onde não há voz útil
            filtro = f"highpass=f=80,arnndn=m={modelo},arnndn=m={modelo}:mix=0.7,lowpass=f=11000"
        if v.get("tirar_estalo"):
            # depois do estalo: uma passada só do RNNoise (duas deixavam a voz metálica), redução espectral
            # leve do chiado contínuo, sem agudo acima de 8 kHz e com de-esser
            filtro = (f"highpass=f=80,afftdn=nr=12:nf=-45:tn=1,arnndn=m={modelo}:mix=0.9,"
                      f"lowpass=f=8000,deesser=i=0.5")
        if v.get("limpar_ruido_suave_depois") is not None:
            # trecho final falado baixo (pergunta de engajamento): o filtro forte apagava a voz; dali em diante
            # passa só uma vez o RNNoise a 50%, emendado com crossfade curto
            t = float(v["limpar_ruido_suave_depois"])
            filtro = (f"asplit=2[f][s];[f]{filtro},atrim=0:{t + 0.05},asetpts=PTS-STARTPTS[a];"
                      f"[s]highpass=f=80,arnndn=m={modelo}:mix=0.5,atrim={t - 0.05},asetpts=PTS-STARTPTS[b];"
                      f"[a][b]acrossfade=d=0.1")
            subprocess.run([ff, "-y", "-v", "error", "-i", voz, "-filter_complex", filtro,
                            "-ar", "48000", "-ac", "2", limpa], check=True)
        else:
            subprocess.run([ff, "-y", "-v", "error", "-i", voz, "-af", filtro,
                            "-ar", "48000", "-ac", "2", limpa], check=True)
        voz = limpa
    # o Dr. é lido numa passada só, selecionando os quadros mantidos: com trim + concat (um ramo por corte)
    # o ffmpeg guardava na memória os quadros de todos os trechos futuros e um bruto de 2 min com ~60 cortes
    # estourava 16 GB (hialuronidase, 02/12/2026)
    sel = "+".join(f"between(n\\,{round(a * FPS)}\\,{round(b * FPS) - 1})" for a, b in manter)
    vf_dr = (f"fps={FPS},select={sel},setpts=N/{FPS}/TB,scale={W}:{H}:force_original_aspect_ratio=increase,"
             f"crop={W}:{H},setsar=1")
    dr_pipe = subprocess.Popen([ff, "-v", "error", "-i", v["entrada"], "-an", "-vf", vf_dr,
                                "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)

    # música baixa, sempre ~20 dB abaixo da voz, com entrada e saída suaves
    mus = v.get("musica")
    audio = voz
    if mus:
        def media_db(arq, extra=()):
            r = subprocess.run([ff, "-v", "info", *extra, "-i", arq, "-t", f"{dur:.2f}", "-af", "volumedetect",
                                "-f", "null", "-"], capture_output=True, text=True).stderr
            return float(re.search(r"mean_volume: (-?[\d.]+) dB", r).group(1))
        arq_mus, ini_mus = mus["arquivo"], mus.get("ini", 0)
        if mus.get("nivelar"):
            # faixa com parte calma e refrão forte ("Cat Walk" varia 9 dB): nivela antes de medir,
            # para a música não crescer no meio do vídeo
            arq_mus = os.path.join(tmpdir, "_musica_nivelada.wav")
            subprocess.run([ff, "-y", "-v", "error", "-ss", str(ini_mus), "-i", mus["arquivo"], "-t", f"{dur + 1:.2f}",
                            "-af", "acompressor=threshold=-30dB:ratio=8:attack=20:release=400:makeup=6,"
                            "dynaudnorm=f=150:g=15:m=10", "-ar", "48000", arq_mus], check=True)
            ini_mus = 0
        ganho = media_db(voz) - mus.get("abaixo_da_voz_db", 20) - media_db(arq_mus, ("-ss", str(ini_mus)))
        audio = os.path.join(tmpdir, "_audio.wav")
        subprocess.run([ff, "-y", "-v", "error", "-i", voz, "-ss", str(ini_mus), "-i", arq_mus,
                        "-filter_complex",
                        f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume={ganho:.2f}dB,aresample=48000,"
                        f"aformat=channel_layouts=stereo,afade=t=in:d=1.2,afade=t=out:st={dur - 2:.3f}:d=2[m];"
                        f"[0:a][m]amix=inputs=2:normalize=0:duration=first[a]",
                        "-map", "[a]", "-ar", "48000", audio], check=True)
        print(f"música: {ganho:+.1f} dB", flush=True)

    saida = v["saida"]
    if previa:
        pasta, nome = saida.rsplit("/", 1)
        saida = f"{pasta}/PREVIA {nome}"
    esc = ass.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")
    # o vídeo termina depois da última sílaba (Gabi, 11/11/2026: terminava em "bigode chinê"): o último
    # quadro fica parado e o áudio ganha silêncio, 0,4 s além da fala; antes o -shortest cortava ~0,2 s
    vf = f"tpad=stop_mode=clone:stop_duration=1,ass='{esc}':fontsdir='{cfg['fontsdir']}'" + \
        (",scale=720:1280" if previa else "")
    enc = None
    if quadros is None:
        enc = subprocess.Popen([ff, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                                "-r", str(FPS), "-i", "-", "-i", audio, "-vf", vf, "-map", "0:v", "-map", "1:a",
                                "-c:v", "libx264", "-preset", "fast" if previa else "medium",
                                "-crf", "23" if previa else "18", "-profile:v", "high", "-pix_fmt", "yuv420p",
                                "-af", "apad", "-t", f"{dur + 0.4:.3f}", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                                "-movflags", "+faststart", saida], stdin=subprocess.PIPE)

    fontes = {}            # cena -> objeto (B-roll aberto ou painel de produto)

    def conteudo(c, t):
        if c["tipo"] == "cheio":
            return None
        k = id(c)
        if k not in fontes:
            fontes[k] = (Broll(ff, c, c["t1"] - c["t0"] + TRANS) if c["tipo"] == "broll"
                         else PainelProduto(c, fundo, fonte))
        return fontes[k].quadro(t - c["t0"])

    n = int(round(dur * FPS))
    alvo = {int(round(q * FPS)) for q in quadros} if quadros else None
    for i in range(n):
        b = dr_pipe.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        t = i / FPS
        dr = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32)
        k = max(j for j, c in enumerate(cenas) if c["t0"] <= t + 1e-6) if t >= cenas[0]["t0"] else None
        if k is None:
            quadro = dr
        else:
            c = cenas[k]
            ant = cenas[k - 1] if k > 0 else None
            p = ease_io((t - c["t0"]) / TRANS) if ant is not None else 1.0
            novo = conteudo(c, t)
            velho = conteudo(ant, t) if (ant is not None and p < 1) else None
            if p >= 1 or ant is None:
                quadro = compor(dr, novo, DESCE if novo is not None else 0, 0, mascara)
            elif novo is not None and velho is not None:
                # troca de painel: o novo entra pela direita empurrando o antigo (efeito notícia)
                meio = compor(dr, velho, DESCE, -W * p, mascara)
                quadro = compor_por_cima(meio, novo, W * (1 - p), mascara)
            elif novo is not None:
                # tela cheia -> dividida: o Dr. desce e o painel entra deslizando
                quadro = compor(dr, novo, DESCE * p, W * (1 - p), mascara)
            else:
                # dividida -> cheia: o painel sai pela esquerda e o Dr. sobe
                quadro = compor(dr, velho, DESCE * (1 - p), -W * p, mascara)
            for kk in list(fontes):
                if all(id(cc) != kk for cc in (c, ant)) and isinstance(fontes[kk], Broll):
                    fontes[kk].fechar()
                    del fontes[kk]
        quadro = aplicar_headline(np.clip(quadro, 0, 255).astype(np.uint8), hl, t, v["headline_fim"])
        if alvo is not None:
            if i in alvo:
                Image.fromarray(quadro).save(os.path.join(tmpdir, f"_quadro_{t:05.2f}.png"))
            if i > max(alvo):
                break
            continue
        enc.stdin.write(np.ascontiguousarray(quadro, np.uint8).tobytes())
        if i % 150 == 0:
            print(f"  {t:5.1f}/{dur:.1f}s", flush=True)
    dr_pipe.stdout.close()
    dr_pipe.kill()
    if enc:
        enc.stdin.close()
        enc.wait()
        vel = v.get("velocidade", VELOCIDADE)
        if abs(vel - 1) > 1e-3:
            tmp = saida.rsplit(".", 1)[0] + "_1x.mp4"
            os.replace(saida, tmp)
            subprocess.run([ff, "-y", "-v", "error", "-i", tmp, "-filter_complex",
                            f"[0:v]setpts=PTS/{vel}[v];[0:a]atempo={vel}[a]", "-map", "[v]", "-map", "[a]",
                            "-r", str(FPS), "-c:v", "libx264", "-preset", "fast" if previa else "medium",
                            "-crf", "23" if previa else "18", "-profile:v", "high", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", saida],
                           check=True)
            os.remove(tmp)
            dur = dur / vel
        print(f"{saida}: {dur:.1f}s", flush=True)


def compor_por_cima(fundo, painel, dx, mascara):
    pl = np.zeros((H, W, 3), np.float32)
    pl[:PAINEL_H] = painel
    alfa = np.repeat(mascara, W, axis=1).copy()
    d = int(round(dx))
    if d:
        pl = np.roll(pl, d, axis=1)
        alfa[:, :d] = 0
    return fundo * (1 - alfa) + pl * alfa


if __name__ == "__main__":
    main()

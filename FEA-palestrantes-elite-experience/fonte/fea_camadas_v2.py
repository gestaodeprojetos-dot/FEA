"""Camadas v2 (estilo referência Karlla): base sem nome, linha e logo; camadas separadas de nome, linha e logo.
Uso: python3 fea_camadas_v2.py pasta_in pasta_camadas(v1) pasta_out
"""
import os
import sys

import cv2
import numpy as np
from PIL import Image

IN, V1, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
NOMES = ['joao', 'luca', 'alessandra', 'priscilla', 'rodrigo', 'flavio', 'vitor']
k81 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (81, 81))


def dil(m, k):
    return cv2.dilate(m.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))) > 0


def rgba(im, m):
    a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2)
    return Image.fromarray(np.dstack([im, (np.clip(a, 0, 1) * 255).astype(np.uint8)]), 'RGBA')


for pre in ('C', 'L'):
    for n in NOMES:
        im = np.asarray(Image.open(f'{IN}/{pre}04-{n}.png').convert('RGB'))
        H, W, _ = im.shape
        yy, xx = np.mgrid[0:H, 0:W]
        nm = np.asarray(Image.open(f'{V1}/{pre}_{n}_nome.png'))[..., 3] > 30
        f = im.astype(np.float32) / 255; mx = f.max(-1); sat = (mx - f.min(-1)) / np.maximum(mx, 1e-3)
        letra = (sat < .30) & (mx > .45)          # letras claras, pouco saturadas (tecido é rosa saturado)
        nm &= dil(letra, 5)
        if pre == 'C':   # só o primeiro bloco de texto (corta brilhos do tecido à direita)
            cols = np.nonzero(nm.any(0))[0]
            cut = cols.max()
            for a, b in zip(cols[:-1], cols[1:]):
                if b - a > 100:
                    cut = a; break
            nm &= xx <= cut + 6
            zona = (xx >= 1760) & (xx <= 2300) & (yy >= 528) & (yy <= 730)
        else:
            zona = (xx >= 380) & (xx <= 780) & (yy >= 860) & (yy <= 1040)
        th = cv2.morphologyEx(cv2.cvtColor(im, cv2.COLOR_RGB2GRAY), cv2.MORPH_TOPHAT, k81) > 22
        el = th & zona
        rows = np.nonzero(el.any(1))[0]
        # linha = primeiro grupo de linhas (fino); logo = o resto
        y_l1 = rows[0]
        r = rows[0]
        for a, b in zip(rows[:-1], rows[1:]):
            if b - a > 4:
                r = a; break
        linha = el & (yy <= r + 1)
        logo = el & (yy > r + 1)
        logo = dil(logo, 3) & zona
        Image.fromarray(im).save if False else None
        rgba(im, dil(nm, 3) & (np.asarray(Image.open(f'{V1}/{pre}_{n}_nome.png'))[..., 3] > 0)).save(f'{OUT}/{pre}_{n}_nome.png')
        rgba(im, dil(linha, 3)).save(f'{OUT}/{pre}_{n}_linha.png')
        rgba(im, logo).save(f'{OUT}/{pre}_{n}_logo.png')
        tm = dil(nm, 11) | dil(linha, 9) | dil(logo, 9)
        base = cv2.inpaint(im, tm.astype(np.uint8), 11, cv2.INPAINT_TELEA)
        Image.fromarray(base).save(f'{OUT}/{pre}_{n}_base.png')
        print(pre, n, 'linha y', y_l1, r, 'ok', flush=True)

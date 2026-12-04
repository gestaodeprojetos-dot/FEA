"""Separa cada tela de identificação em: base (tela sem o nome), máscara da pessoa e camada do nome.

- nome: pixels claros na zona de texto que NÃO são comuns a todas as telas (a linha, o logo
  e os brilhos do tecido são iguais em todas e ficam na base);
- base: a própria tela com o nome retocado (inpaint), a pessoa continua no lugar;
- pessoa: máscara automática (rembg), usada para a pessoa surgir de uma sombra desfocada.
Uso: python3 fea_camadas.py pasta_in pasta_out
"""
import glob
import os
import sys

import cv2
import numpy as np
from PIL import Image
from rembg import new_session, remove

IN, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
sess = new_session('u2net_human_seg')


def dil(m, k):
    return cv2.dilate(m.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))) > 0


for pre in ('C', 'L'):
    files = sorted(glob.glob(f'{IN}/{pre}04-*.png'))
    ims = [np.asarray(Image.open(f).convert('RGB')) for f in files]
    H, W, _ = ims[0].shape
    yy, xx = np.mgrid[0:H, 0:W]
    zona_txt = (xx >= 1750) if pre == 'C' else (yy >= 745)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (81, 81))
    claros = [cv2.morphologyEx(cv2.cvtColor(im, cv2.COLOR_RGB2GRAY), cv2.MORPH_TOPHAT, k) > 24 for im in ims]
    comum = np.logical_and.reduce(claros)
    for f, im, c in zip(files, ims, claros):
        name = os.path.basename(f)[4:-4]
        tm = c & ~dil(comum, 3) & zona_txt
        if pre == 'C':
            # nome do LED central: faixa das linhas do nome, na largura que o nome ocupa
            faixa = zona_txt & (yy >= 230) & (yy <= 520)
            cols = np.nonzero((tm & faixa).any(0))[0]
            x0, x1 = cols.min() - 12, cols.max() + 12
            tm = c & faixa & (xx >= x0) & (xx <= x1)
        tm = dil(tm, 9)
        base = cv2.inpaint(im, tm.astype(np.uint8), 11, cv2.INPAINT_TELEA)
        Image.fromarray(base).save(f'{OUT}/{pre}_{name}_base.png')
        ta = cv2.GaussianBlur(tm.astype(np.float32), (0, 0), 1.5)
        Image.fromarray(np.dstack([im, (ta * 255).astype(np.uint8)]), 'RGBA').save(f'{OUT}/{pre}_{name}_nome.png')
        a = np.asarray(remove(Image.open(f).convert('RGB'), session=sess, only_mask=True, post_process_mask=True)).astype(np.float32) / 255
        a = a * (~zona_txt)
        Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(f'{OUT}/{pre}_{name}_mascara.png')
        print(pre, name, 'ok', flush=True)

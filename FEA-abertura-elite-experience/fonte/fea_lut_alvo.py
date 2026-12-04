"""LUTs que puxam o roxo/azul da abertura para o matiz do Elite Experience (~345°, vinho/rosé).
Em vez de girar a cor (que deixava sobra arroxeada), cada tom da janela é levado ao matiz-alvo.

Gera duas tabelas:
  geral.cube   : vídeo inteiro, protege o terno azul-marinho (escuro e saturado)
  pilula.cube  : só a área do @DRJOAOPITHON (aplicada com máscara), janela larga e sem proteção
Uso: python3 fea_lut_alvo.py pasta_saida [teste.png saida_teste.png]
"""
import os
import sys

import numpy as np
from PIL import Image

N, ALVO = 65, 345.0


def smooth(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def hsv(rgb):
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    mx = rgb.max(-1); mn = rgb.min(-1); d = mx - mn
    s = np.where(mx > 0, d / np.maximum(mx, 1e-6), 0); dd = np.maximum(d, 1e-6)
    h = np.where(mx == r, ((g - b) / dd) % 6, np.where(mx == g, (b - r) / dd + 2, (r - g) / dd + 4)) * 60
    return np.where(d < 1e-6, 0, h), s, mx


def rgb_from(h, s, v):
    c = v * s; hp = (h % 360) / 60; x = c * (1 - np.abs(hp % 2 - 1)); m = v - c; z = np.zeros_like(c)
    k = np.floor(hp).astype(int) % 6
    return np.stack([np.choose(k, [c, x, z, z, x, c]) + m, np.choose(k, [x, c, c, x, z, z]) + m, np.choose(k, [z, z, x, c, c, x]) + m], -1)


def transform(rgb, pilula=False):
    h, s, v = hsv(rgb)
    if pilula:
        w = smooth(h, 195, 215) * (1 - smooth(h, 338, 352))
    else:
        w = smooth(h, 238, 250) * (1 - smooth(h, 330, 345))
        terno = smooth(s, .30, .42) * (1 - smooth(v, .10, .18)) * (1 - smooth(h, 244, 254))
        w = w * (1 - terno)
    delta = ((ALVO - h + 180) % 360) - 180          # caminho mais curto até o alvo
    return rgb_from(h + w * delta, s * (1 - .10 * w), v)


def cube(path, pil):
    g = np.linspace(0, 1, N); B, G, R = np.meshgrid(g, g, g, indexing='ij')
    out = transform(np.stack([R, G, B], -1), pil).reshape(-1, 3)
    with open(path, 'w') as f:
        f.write('LUT_3D_SIZE %d\n' % N)
        f.writelines('%.6f %.6f %.6f\n' % tuple(v) for v in out)


if __name__ == '__main__':
    o = sys.argv[1]
    cube(os.path.join(o, 'geral.cube'), False); cube(os.path.join(o, 'pilula.cube'), True)
    print('ok')

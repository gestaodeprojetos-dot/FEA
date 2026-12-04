"""Gera a tabela de cor (LUT .cube) que troca o azul da abertura pelo vinho/rosé do Elite Experience.

Paleta do manual: vinho #8E1F3A, rosé #E48AA0, fundo #0F0507 (todos com matiz ~345°).
- Todo tom azul/ciano (luzes, brilho atrás dele, linhas, pílula, tinta azulada do fundo) gira para ~345°.
- O terno azul-marinho fica como está: escuro + muito saturado + matiz de marinho = protegido.
Uso: python3 fea_lut_vermelho.py saida.cube [teste_entrada.png teste_saida.png ...]
"""
import sys

import numpy as np
from PIL import Image

N = 65
ROT = 70.0             # 275° (roxo das luzes) -> 345° (vinho/rosé do manual)


def smooth(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def transform(rgb):
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    mx = rgb.max(-1); mn = rgb.min(-1); d = mx - mn
    s = np.where(mx > 0, d / np.maximum(mx, 1e-6), 0)
    dd = np.maximum(d, 1e-6)
    h = np.where(mx == r, ((g - b) / dd) % 6, np.where(mx == g, (b - r) / dd + 2, (r - g) / dd + 4)) * 60
    h = np.where(d < 1e-6, 0, h)
    # janela dos azuis/cianos
    w = smooth(h, 238, 250) * (1 - smooth(h, 318, 336))
    # proteção do terno marinho: escuro, saturado e com matiz de marinho
    terno = smooth(s, .30, .42) * (1 - smooth(mx, .10, .18)) * (1 - smooth(h, 244, 254))
    w = w * (1 - terno)
    h2 = (h + ROT * w) % 360
    s2 = s * (1 - .12 * w)
    # HSV -> RGB
    c = mx * s2; hp = h2 / 60; x = c * (1 - np.abs(hp % 2 - 1)); m = mx - c
    z = np.zeros_like(c)
    k = np.floor(hp).astype(int) % 6
    rr = np.choose(k, [c, x, z, z, x, c]); gg = np.choose(k, [x, c, c, x, z, z]); bb = np.choose(k, [z, z, x, c, c, x])
    return np.stack([rr + m, gg + m, bb + m], -1)


if __name__ == '__main__':
    g = np.linspace(0, 1, N)
    B, G, R = np.meshgrid(g, g, g, indexing='ij')            # .cube: R varia mais rápido
    out = transform(np.stack([R, G, B], -1)).reshape(-1, 3)
    with open(sys.argv[1], 'w') as f:
        f.write('TITLE "FEA Elite Experience vermelho"\nLUT_3D_SIZE %d\n' % N)
        for v in out:
            f.write('%.6f %.6f %.6f\n' % tuple(v))
    for a, b in zip(sys.argv[2::2], sys.argv[3::2]):
        im = np.asarray(Image.open(a).convert('RGB')).astype(float) / 255
        Image.fromarray((np.clip(transform(im), 0, 1) * 255).astype(np.uint8)).save(b)
    print('ok')

"""Anima as telas de identificação dos palestrantes (Elite Experience).

Camadas por palestrante (geradas por fea_camadas.py): base (tela sem o nome), véu (sombra
desfocada da pessoa) e nome. Animação, por palestrante:
  fundo entra do escuro com zoom lento · pessoa surge da sombra · faixa de luz cruza o tecido ·
  nome é escrito da esquerda para a direita · fim escurecendo (pode ficar em loop).
Uso: python3 fea_animar_palestrantes.py pasta_camadas saida.mp4 C|L nome|todos
"""
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image

CAM, OUT, F, N = sys.argv[1:5]
FPS = 30
ORDEM = ['joao', 'luca', 'alessandra', 'priscilla', 'rodrigo', 'flavio', 'vitor']
lista = ORDEM if N == 'todos' else [N]
SEG = 6.0 if N == 'todos' else 12.0
XF = .9


def load(n):
    base = np.asarray(Image.open(f'{CAM}/{F}_{n}_base.png').convert('RGB')).astype(np.float32) / 255
    veu = np.asarray(Image.open(f'{CAM}/{F}_{n}_veu.png')).astype(np.float32) / 255
    nome = np.asarray(Image.open(f'{CAM}/{F}_{n}_nome.png')).astype(np.float32) / 255
    cols = np.nonzero(nome[..., 3].max(0) > .1)[0]
    return dict(base=base, veu_rgb=veu[..., :3], veu_a=veu[..., 3:], nome_rgb=nome[..., :3], nome_a=nome[..., 3:],
                x0=cols.min(), x1=cols.max())


L = [load(n) for n in lista]
H, W, _ = L[0]['base'].shape
xx = np.arange(W, dtype=np.float32)[None, :]
yy = np.arange(H, dtype=np.float32)[:, None]
u = (xx * np.cos(np.radians(25)) + yy * np.sin(np.radians(25)))     # eixo da faixa de luz
umin, umax = float(u.min()), float(u.max())
COR_LUZ = np.array([1.0, .80, .86], np.float32)


def ease_out(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def ease_io(x): x = min(max(x, 0), 1); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2


def quadro(d, lt):
    """um palestrante no tempo local lt (0 = início do segmento)"""
    img = d['base'].copy()
    v = 1 - ease_io((lt - .2) / 1.5)                                  # véu some
    if v > 0:
        a = d['veu_a'] * v
        img = img * (1 - a) + d['veu_rgb'] * a
    p = ease_out((lt - 1.1) / 1.1)                                    # nome escrito
    if p > 0:
        edge = d['x0'] + (d['x1'] - d['x0'] + 40) * p
        reveal = np.clip((edge - xx) / 40, 0, 1)
        shift = int(round(-18 * (1 - p)))
        nr = np.roll(d['nome_rgb'], shift, axis=1); na = np.roll(d['nome_a'], shift, axis=1)
        a = na * reveal[..., None] * min(1, p * 1.6)
        img = img * (1 - a) + nr * a
    for t0, dur in ((.9, 2.2), (6.5, 2.6)) if SEG > 8 else ((.9, 2.2),):   # faixa de luz
        s = (lt - t0) / dur
        if 0 < s < 1:
            pos = umin + (umax - umin) * (-.15 + 1.3 * ease_io(s))
            band = np.exp(-((u - pos) / (W * .045)) ** 2) * .22 * np.sin(np.pi * s)
            img = 1 - (1 - img) * (1 - band[..., None] * COR_LUZ)
    return img


def zoom(img, s):
    M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, s)
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


total = len(lista) * SEG
n = int(round(total * FPS))
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT],
                     stdin=subprocess.PIPE)
for f in range(n):
    t = f / FPS
    out = np.zeros((H, W, 3), np.float32)
    for i, d in enumerate(L):
        t0 = i * SEG
        a0 = (t0 - XF) if i else 0
        if t < a0 or t > t0 + SEG + (XF if i < len(L) - 1 else 0):
            continue
        op = 1.0 if i == 0 else ease_io((t - a0) / XF)
        z = 1.06 - .06 * min(1, max(0, (t - a0) / (SEG + XF)))
        fr = zoom(quadro(d, t - t0), z)
        out = fr if op >= 1 else out * (1 - op) + fr * op
    fade = min(1, t / .9) * min(1, max(0, (total - t) / .8))
    out = out * (fade ** 1.3)
    p.stdin.write((np.clip(out, 0, 1) * 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
print('ok', OUT)

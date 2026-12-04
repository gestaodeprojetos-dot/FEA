"""Telas de palestrantes, estilo da referência aprovada pelo Luca (feixe de luz revelando o texto).
Pessoa e fundo já presentes (entram do escuro com push lento); o nome surge sob um feixe horizontal de luz
com brilho que assenta; depois a linha se desenha e o logo sobe. Fim escurecendo (loop sem salto).
Uso: python3 fea_animar_palestrantes_v2.py pasta_camadas saida.mp4 C|L nome|todos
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
LUZ = np.array([1.0, .88, .93], np.float32)


def rd(p):
    return np.asarray(Image.open(p)).astype(np.float32) / 255


def bbox(a):
    ys = np.nonzero(a.max(1) > .1)[0]; xs = np.nonzero(a.max(0) > .1)[0]
    return ys.min(), ys.max(), xs.min(), xs.max()


def load(n):
    d = dict(base=rd(f'{CAM}/{F}_{n}_base.png')[..., :3])
    for k in ('nome', 'linha', 'logo'):
        im = rd(f'{CAM}/{F}_{n}_{k}.png')
        d[k] = (im[..., :3], im[..., 3:])
        d[k + '_bb'] = bbox(im[..., 3])
    a = d['nome'][1][..., 0]
    d['glow'] = cv2.GaussianBlur(a, (0, 0), 14)[..., None] * 1.6 + cv2.GaussianBlur(a, (0, 0), 40)[..., None] * 1.2
    d['glow_logo'] = cv2.GaussianBlur(d['logo'][1][..., 0], (0, 0), 10)[..., None]
    return d


L = [load(n) for n in lista]
H, W, _ = L[0]['base'].shape
xx = np.arange(W, dtype=np.float32)[None, :]
yy = np.arange(H, dtype=np.float32)[:, None]


def cl(x): return min(max(x, 0.0), 1.0)
def eo(x): x = cl(x); return 1 - (1 - x) ** 3
def eio(x): x = cl(x); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2


def over(img, rgb, a):
    return img * (1 - a) + rgb * a


def screen(img, add):
    return 1 - (1 - img) * (1 - np.clip(add, 0, 1))


def quadro(d, lt):
    img = d['base'].copy()
    y0, y1, x0, x1 = d['nome_bb']
    cx, wn = (x0 + x1) / 2, (x1 - x0)
    # 1) nome sob o feixe (0.45 a 1.35 s): o feixe desce pelo nome e deixa o texto para trás
    s = (lt - .45) / .9
    if s > 0:
        pos = y0 - 40 + (y1 - y0 + 80) * eio(s)
        rev = np.clip((pos - yy) / 26, 0, 1)[..., None] if s < 1 else 1.0
        rgb, a = d['nome']
        img = over(img, rgb, a * rev * min(1, s * 1.4 + .15))
        g = np.exp(-((lt - 1.25) / .55) ** 2) * .42 + (eo((lt - .7) / .6) - eo((lt - 1.4) / 1.6)) * .25
        if g > .01:
            img = screen(img, d['glow'] * LUZ * g * (rev if s < 1 else 1))
        if s < 1.25:   # feixe: linha fina e brilhante, larga no eixo x, com ponto quente que corre
            k = np.sin(np.pi * cl(s / 1.25))
            dy = yy - pos
            perfil_y = np.exp(-(dy / 2.2) ** 2) * .95 + np.exp(-(dy / 16) ** 2) * .22
            perfil_x = np.exp(-((xx - cx) / (wn * .85)) ** 2)
            hot = np.exp(-((xx - (x0 - .1 * wn + 1.2 * wn * eio(s))) / (wn * .12)) ** 2) * .9
            beam = perfil_y * (perfil_x * .8 + hot) * k
            r0, r1 = max(0, int(pos) - 60), min(H, int(pos) + 60)
            if r1 > r0:
                img[r0:r1] = screen(img[r0:r1], beam[r0:r1, :, None] * LUZ)
    # 2) linha se desenha (1.55 a 2.25 s)
    p = eo((lt - 1.55) / .7)
    if p > 0:
        ly0, ly1, lx0, lx1 = d['linha_bb']
        if F == 'C':
            m = np.clip((lx0 + (lx1 - lx0 + 20) * p - xx) / 20, 0, 1)
        else:
            c, half = (lx0 + lx1) / 2, (lx1 - lx0) / 2 + 20
            m = np.clip((half * p - np.abs(xx - c)) / 20, 0, 1)
        rgb, a = d['linha']
        img = over(img, rgb, a * m[..., None])
    # 3) logo sobe e acende (2.0 a 2.9 s)
    q = eo((lt - 2.0) / .9)
    if q > 0:
        rgb, a = d['logo']
        sh = int(round(14 * (1 - q)))
        if sh:
            rgb = np.roll(rgb, sh, 0); a = np.roll(a, sh, 0)
        img = over(img, rgb, a * q)
        gl = np.exp(-((lt - 2.7) / .45) ** 2) * .35
        if gl > .01:
            img = screen(img, np.roll(d['glow_logo'], sh, 0) * LUZ * gl)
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
        op = 1.0 if i == 0 else eio((t - a0) / XF)
        z = 1.035 - .035 * cl((t - a0) / (SEG + XF))
        fr = zoom(quadro(d, t - t0), z)
        out = fr if op >= 1 else out * (1 - op) + fr * op
    fade = cl(t / .8) * cl((total - t) / .8)
    out = out * (fade ** 1.3)
    p.stdin.write((np.clip(out, 0, 1) * 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
print('ok', OUT)

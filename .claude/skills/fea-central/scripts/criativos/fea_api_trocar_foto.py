"""Troca a foto do Dr. João numa imagem de API pronta (1080x1080), mantendo texto, botão e logo da arte original.
Regra 3.7: foto de fundo preto fundida inteira com máscara suave (rembg só para achar a pessoa).
Uso: python3 fea_api_trocar_foto.py arte.png foto.jpg saida.png corte_x0,y0,x1,y1 destino_x,destino_y,largura y_texto"""
import sys, numpy as np, cv2
from PIL import Image, ImageFilter
from rembg import remove
arte, foto, out = sys.argv[1:4]
cx0, cy0, cx1, cy1 = map(int, sys.argv[4].split(','))
dx, dy, dw = map(int, sys.argv[5].split(','))
ytxt = int(sys.argv[6])  # a foto some antes desta linha, onde começa o texto
A = Image.open(arte).convert('RGB'); W, H = A.size
# fundo limpo: degradê vertical tirado da borda esquerda da própria arte (lado sem pessoa)
orig = np.array(A).astype(float)
col = orig[:, 0:30].mean(axis=1)
canvas = np.repeat(col[:, None, :], W, axis=1).copy()
bgl = canvas.max(axis=2)
P = Image.open(foto).convert('RGB').crop((cx0, cy0, cx1, cy1))
dh = int(dw * P.size[1] / P.size[0]); P = P.resize((dw, dh), Image.LANCZOS)
m = np.array(remove(P, only_mask=True)).astype(np.uint8)
m = cv2.dilate(m, np.ones((45, 45), np.uint8)); m = cv2.GaussianBlur(m, (0, 0), 28).astype(float) / 255
yy = np.arange(dh)[:, None] + dy
r = np.clip((ytxt - 20 - yy) / 260, 0, 1); m = m * (r * r * (3 - 2 * r))  # dissolve o peito antes do texto (smoothstep)
p = np.array(P).astype(float)
reg = canvas[dy:dy + dh, dx:dx + dw]
hh, ww = reg.shape[:2]
reg[:] = reg * (1 - m[:hh, :ww, None]) + p[:hh, :ww] * m[:hh, :ww, None]
# devolve da arte original só o que é conteúdo (texto, botão com brilho, logo): pixel mais claro ou mais
# saturado que o fundo. Corpo escuro da foto antiga fica de fora (não vira fantasma).
lum = orig.max(axis=2); sat = orig.max(axis=2) - orig.min(axis=2)
keep = np.clip((lum - bgl - 45) / 50, 0, 1) * 0 + np.clip((sat - 40) / 40, 0, 1)
keep = np.maximum(keep, np.clip((orig.min(axis=2) - 120) / 60, 0, 1))  # branco do texto
zona = np.zeros((H, W)); zona[ytxt:, :] = 1; zona[:140, 640:] = 1
keep = cv2.GaussianBlur((keep * zona).astype(np.float32), (0, 0), 1.2)[:, :, None]
canvas = canvas * (1 - keep) + orig * keep
R = Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8))
R.save(out)

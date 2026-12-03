#!/usr/bin/env python3
"""FEA: corrige legenda queimada em vídeo pronto e põe data no cartão final.

Para cada trecho de legenda a corrigir ("pra" vira "para", ou frase com data
que saiu da fala), apaga a linha antiga (inpaint só nos pixels do texto e do
contorno) e escreve a linha nova em Montserrat Bold, branca com contorno escuro,
centralizada no mesmo lugar e no tamanho medido da linha original.

Opcional: escreve uma linha de data no cartão final branco da campanha
("MASTERCLASS EM PREENCHIMENTO LABIAL / Toque em Saiba Mais"), entre o logo e o CTA.

Uso:
    python3 fea_vid_trocar_legenda.py jobs.json

jobs.json: lista de
  {"entrada": "in.mp4", "saida": "out.mp4",
   "trechos": [{"t": [7.2, 9.6], "box": [x0, y0, x1, y1], "novo": "do cupido mais para cima,",
                "orig": "do cupido mais pra cima,", "chave": "pra"}],
   "cartao": {"texto": "26 DE JANEIRO, ÀS 20H", "y": 1143, "tam": 58}}

Cada quadro do trecho só é corrigido se o OCR da caixa ler a linha antiga
("ocr" ou "orig", 75% dos caracteres em ordem), para não apagar legenda vizinha
nem escrever onde a legenda ainda não apareceu.
Fonte: FEA_FONTES (pasta com Montserrat-Bold.ttf).
"""
import difflib
import json
import unicodedata
import os
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONTES = os.environ.get("FEA_FONTES", os.path.join(os.path.dirname(__file__), "fonts"))
BOLD = os.path.join(FONTES, "Montserrat-Bold.ttf")
_ocr = None


def ocr(img):
    global _ocr
    if _ocr is None:
        from rapidocr_onnxruntime import RapidOCR
        _ocr = RapidOCR()
    r, _ = _ocr(img)
    return " ".join(x[1] for x in r) if r else ""


def sem_acento(s):
    s = unicodedata.normalize("NFD", s)
    return "".join(c for c in s if unicodedata.category(c) != "Mn").lower().replace(" ", "")


def tamanho_fonte(texto, largura):
    f = ImageFont.truetype(BOLD, 100)
    return max(20, int(round(100 * largura / f.getlength(texto))))


def apagar(fr, box):
    x0, y0, x1, y1 = box
    reg = fr[y0:y1, x0:x1]
    claro = (reg.min(axis=2) > 200).astype(np.uint8)
    perto = cv2.dilate(claro, np.ones((11, 11), np.uint8))
    escuro = (reg.max(axis=2) < 80).astype(np.uint8) & perto
    m = np.zeros(fr.shape[:2], np.uint8)
    m[y0:y1, x0:x1] = (claro | escuro) * 255
    m = cv2.dilate(m, np.ones((7, 7), np.uint8))
    bgr = cv2.inpaint(cv2.cvtColor(fr, cv2.COLOR_RGB2BGR), m, 7, cv2.INPAINT_TELEA)
    return cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)


def escrever(fr, texto, cx, cy, tam):
    im = Image.fromarray(fr).convert("RGBA")
    f = ImageFont.truetype(BOLD, tam)
    sombra = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sombra).text((cx + 2, cy + 3), texto, font=f, fill=(0, 0, 0, 170), anchor="mm")
    im = Image.alpha_composite(im, sombra.filter(ImageFilter.GaussianBlur(3)))
    ImageDraw.Draw(im).text((cx, cy), texto, font=f, fill="white", anchor="mm",
                            stroke_width=max(2, tam // 18), stroke_fill=(10, 10, 10))
    return np.array(im.convert("RGB"))


def cartao_final(fr, c):
    """Escreve a data se o quadro for o cartão branco (fundo claro e logo vermelho)."""
    h, w = fr.shape[:2]
    topo = fr[int(h * 0.08):int(h * 0.15), :].mean()
    vermelho = ((fr[:, :, 0] > 200) & (fr[:, :, 1] < 80) & (fr[:, :, 2] < 110)).mean()
    if topo < 235 or vermelho < 0.02:
        return fr, False
    im = Image.fromarray(fr)
    f = ImageFont.truetype(BOLD, c.get("tam", 58))
    ImageDraw.Draw(im).text((w / 2, c["y"]), c["texto"], font=f, fill=(2, 48, 61), anchor="mm")
    return np.array(im), True


def dimensoes(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
                        "stream=width,height,r_frame_rate", "-of", "csv=p=0", p],
                       capture_output=True, text=True, check=True).stdout.strip().split(",")
    n, d = o[2].split("/")
    return int(o[0]), int(o[1]), float(n) / float(d)


def processar(job):
    ent, sai = job["entrada"], job["saida"]
    W, H, fps = dimensoes(ent)
    dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", ent, "-f", "rawvideo",
                            "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{W}x{H}", "-r", f"{fps}", "-i", "-", "-i", ent, "-map", "0:v",
                            "-map", "1:a?", "-c:v", "libx264", "-crf", "17", "-preset", "medium",
                            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                            "-movflags", "+faststart", sai], stdin=subprocess.PIPE)
    n = corr = cart = 0
    while True:
        b = dec.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        t = n / fps
        n += 1
        fr = None
        for tr in job.get("trechos", []):
            a, z = tr["t"]
            if not (a <= t <= z):
                continue
            if fr is None:
                fr = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
            x0, y0, x1, y1 = tr["box"]
            alvo = sem_acento(tr.get("ocr", tr["orig"]))
            # o detector do OCR falha em faixas de certas alturas; tenta margens diferentes
            for mg in (8, 20, 80, 40):
                lido = sem_acento(ocr(fr[max(0, y0 - mg):y1 + mg, :]))
                casou = sum(m.size for m in difflib.SequenceMatcher(None, lido, alvo, autojunk=False).get_matching_blocks())
                if casou >= 0.75 * len(alvo):
                    break
            else:
                continue
            tam = tr.get("tam") or tamanho_fonte(tr["orig"], x1 - x0 - 24)
            fr = apagar(fr, tr["box"])
            fr = escrever(fr, tr["novo"], W / 2 if tr.get("centro", True) else (x0 + x1) / 2,
                          (y0 + y1) / 2, tam)
            corr += 1
        if job.get("cartao") and t > job.get("cartao_desde", 0):
            if fr is None:
                fr = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
            fr, ok = cartao_final(fr, job["cartao"])
            cart += ok
        enc.stdin.write(fr.tobytes() if fr is not None else b)
    enc.stdin.close()
    enc.wait()
    dec.wait()
    print(f"{sai}: {corr} quadros de legenda corrigidos, {cart} quadros de cartão com data", flush=True)


if __name__ == "__main__":
    for j in json.load(open(sys.argv[1])):
        processar(j)

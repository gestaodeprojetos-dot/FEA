#!/usr/bin/env python3
"""FEA - Retrospectiva 2026 (Dr. João Pithon), vídeo vertical 1080x1920.

Monta o vídeo quadro a quadro: fotos com movimento lento (Ken Burns), trechos de
vídeo, cartelas de texto, título por mês e trilha instrumental sincronizada
(crescendo na premiação de junho, fecho calmo em dezembro).

Uso:
    python3 fea_retrospectiva_2026.py --base PASTA --saida FEA-retrospectiva-2026.mp4

PASTA precisa conter:
    img/     fotos já em JPG (HEIC convertido, EXIF aplicado), nomes MM-mes_NN.jpg
    src/     vídeos originais (.mov/.mp4)
    fonts/   sora-latin-{600,800}-normal.ttf e montserrat-latin-{500,600}-normal.ttf
    trilha.mp3
"""
import argparse
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
XF = 0.4            # crossfade entre planos (s)
MUSIC_SS = 14.0     # ponto da trilha em que o vídeo começa
BASE = "."


def font(nome, tam):
    return ImageFont.truetype(f"{BASE}/fonts/{nome}-normal.ttf", tam)


# ---------------------------------------------------------------- planos
class Foto:
    """Foto com zoom lento. foco = centro horizontal do recorte (0 a 1)."""

    def __init__(self, arq, dur, foco=0.5, zoom_in=True, foco_y=0.5):
        self.dur = dur
        self.zoom_in = zoom_in
        im = Image.open(f"{BASE}/img/{arq}.jpg").convert("RGB")
        bw, bh = int(W * 1.25), int(H * 1.25)
        if im.width > im.height:  # paisagem: fundo desfocado + foto inteira
            self.base = self._cover(im, bw, bh, 0.5, 0.5).filter(ImageFilter.GaussianBlur(45))
            self.base = Image.eval(self.base, lambda v: int(v * 0.5))
            fg = im.resize((bw, round(im.height * bw / im.width)), Image.LANCZOS)
            self.base.paste(fg, (0, (bh - fg.height) // 2))
        else:
            self.base = self._cover(im, bw, bh, foco, foco_y)

    @staticmethod
    def _cover(im, bw, bh, fx, fy):
        s = max(bw / im.width, bh / im.height)
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        x = min(max(round(im.width * fx - bw / 2), 0), im.width - bw)
        y = min(max(round(im.height * fy - bh / 2), 0), im.height - bh)
        return im.crop((x, y, x + bw, y + bh))

    def frames(self, n):
        bw, bh = self.base.size
        total = (self.dur + XF) * FPS
        for i in range(n):
            p = min(i / total, 1.0)
            z = 1.0 + 0.10 * (p if self.zoom_in else 1 - p)
            cw, ch = bw / z, bh / z
            x0, y0 = (bw - cw) / 2, (bh - ch) / 2
            im = self.base.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
            yield np.asarray(im)


class Video:
    """Trecho de vídeo. modo: 'retrato' (preenche a tela) ou 'surf' (recorte 4:5 sobre fundo desfocado)."""

    def __init__(self, arq, ss, dur, modo="retrato", veloc=1.0, crop_x=0):
        self.arq, self.ss, self.dur, self.modo, self.veloc, self.crop_x = arq, ss, dur, modo, veloc, crop_x

    def frames(self, n):
        if self.modo == "surf":
            vf = (f"split[a][b];[a]scale=-2:{H},crop={W}:{H},boxblur=30:4,eq=brightness=-0.18[bg];"
                  f"[b]crop=864:1080:{self.crop_x}:0,scale={W}:1350[fg];[bg][fg]overlay=0:(H-h)/2")
        else:
            vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
        vf = f"setpts=PTS/{self.veloc}," + vf + f",fps={FPS},format=rgb24"
        cmd = ["ffmpeg", "-v", "error", "-ss", str(self.ss), "-i", f"{BASE}/src/{self.arq}",
               "-filter_complex", vf, "-frames:v", str(n), "-f", "rawvideo", "-"]
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
        ultimo = None
        for _ in range(n):
            buf = p.stdout.read(W * H * 3)
            if len(buf) == W * H * 3:
                ultimo = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
            yield ultimo
        p.stdout.close()
        p.wait()


class Cartela:
    """Cartela de texto sobre fundo roxo profundo da marca."""

    def __init__(self, linhas, dur, assinatura=None):
        self.dur = dur
        bg = np.zeros((H, W, 3), np.float32)
        yy = np.linspace(0, 1, H)[:, None]
        c1, c2 = np.array([16, 13, 40], np.float32), np.array([47, 35, 92], np.float32)
        bg[:] = (c1 * (1 - yy) + c2 * yy)[:, None, :]
        self.bg = bg
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        f = font("sora-latin-600", 68)
        alt = 96
        y = H // 2 - alt * len(linhas) // 2 - 40
        for ln in linhas:
            w = d.textlength(ln, font=f)
            d.text(((W - w) / 2, y), ln, font=f, fill=(255, 255, 255, 255))
            y += alt
        d.rectangle((W / 2 - 60, y + 28, W / 2 + 60, y + 31), fill=(208, 209, 233, 255))
        if assinatura:
            fa = font("montserrat-latin-500", 36)
            w = d.textlength(assinatura, font=fa)
            d.text(((W - w) / 2, y + 70), assinatura, font=fa, fill=(208, 209, 233, 255))
        a = np.asarray(lay).astype(np.float32)
        self.rgb, self.alpha = a[..., :3], a[..., 3:] / 255

    def frames(self, n):
        for i in range(n):
            t = i / FPS
            k = min(max((t - 0.25) / 0.7, 0), 1) * min(max((self.dur + XF - t) / 0.6, 0), 1)
            a = self.alpha * k
            yield (self.bg * (1 - a) + self.rgb * a).astype(np.uint8)


# ---------------------------------------------------------------- título do mês
def titulo(mes, sub):
    y0 = 1080
    lay = Image.new("RGBA", (W, H - y0), (0, 0, 0, 0))
    grad = np.zeros((H - y0, W, 4), np.uint8)
    grad[..., 3] = (np.linspace(0, 1, H - y0) ** 1.4 * 205)[:, None]
    lay = Image.alpha_composite(lay, Image.fromarray(grad, "RGBA"))
    d = ImageDraw.Draw(lay)
    x, y = 84, 1310 - y0
    fa = font("montserrat-latin-600", 30)
    for ch in "2026":
        d.text((x, y), ch, font=fa, fill=(208, 209, 233, 255))
        x += d.textlength(ch, font=fa) + 12
    d.text((80, y + 44), mes, font=font("sora-latin-800", 98), fill=(255, 255, 255, 255))
    d.rectangle((84, y + 176, 204, y + 179), fill=(208, 209, 233, 255))
    fs = font("montserrat-latin-500", 40)
    yy = y + 206
    for ln in sub.split("\n"):
        d.text((84, yy), ln, font=fs, fill=(255, 255, 255, 240))
        yy += 54
    a = np.asarray(lay).astype(np.float32)
    return y0, a[..., :3], a[..., 3:] / 255


# ---------------------------------------------------------------- roteiro
def roteiro():
    F, V, C = Foto, Video, Cartela
    return [
        (None, [C(["Alguns anos passam."], 2.6), C(["Outros ficam", "para sempre."], 2.6)]),
        (("JANEIRO", "O sim."),
         [F("01-jan_03", 2.6), F("01-jan_01", 2.6, zoom_in=False), F("01-jan_02", 2.6)]),
        (("FEVEREIRO", "A dois."),
         [F("02-fev_04", 2.3), F("02-fev_06", 2.3, zoom_in=False), F("02-fev_05", 2.3)]),
        (("MARÇO", "O mundo visto de perto."),
         [F("03-mar_07", 2.5, foco=0.42), F("03-mar_08", 2.5, foco=0.52, zoom_in=False)]),
        (("ABRIL", "AMWC Mônaco.\nA anatomia no palco do mundo."),
         [F("04-abr_09", 2.6, foco=0.45), F("04-abr_10", 2.4, foco=0.64, zoom_in=False)]),
        (("MAIO", "Quem caminha junto."),
         [F("05-mai_14", 2.6), F("05-mai_12", 2.2, foco=0.64, zoom_in=False),
          F("05-mai_13", 2.4), F("05-mai_11", 2.0, zoom_in=False)]),
        (("JUNHO", "O ano do reconhecimento."),
         [V("06-jun_20.mov", 8.6, 4.4), V("06-jun_19.mov", 0.5, 3.4, veloc=7.0),
          F("06-jun_21", 2.4), V("06-jun_16.mov", 9.5, 3.7),
          V("06-jun_16.mov", 21.5, 4.0), F("06-jun_17", 3.4)]),
        (("JULHO", "Entre palcos e afetos."),
         [F("07-jul_22", 2.1), F("07-jul_23", 2.3, zoom_in=False)]),
        (("AGOSTO", "Uma pausa para respirar."),
         [V("08-ago_24.mov", 0.3, 2.6), F("08-ago_25", 1.4), F("08-ago_28", 1.4, zoom_in=False),
          F("08-ago_26", 1.4)]),
        (("OUTUBRO", "De volta ao palco."),
         [F("10-out_30", 2.1), F("10-out_31", 1.9, zoom_in=False), F("10-out_32", 1.9),
          V("10-out_33.mp4", 7.0, 3.2, modo="surf", crop_x=568)]),
        (("NOVEMBRO", "Equilíbrio."),
         [V("11-nov_34.mp4", 11.5, 3.6, modo="surf", crop_x=413)]),
        (("DEZEMBRO", "Elite Experience.\nO ano termina no palco."),
         [F("12-dez_35", 2.8), F("12-dez_36", 2.8, zoom_in=False), F("12-dez_37", 3.2)]),
        (None, [C(["Obrigado, 2026."], 4.0), C(["Que venha 2027."], 4.4, assinatura="Dr. João Pithon")]),
    ]


def main():
    global BASE
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--saida", required=True)
    args = ap.parse_args()
    BASE = args.base

    planos, titulos, t = [], [], 0.0
    for tit, lista in roteiro():
        if tit:
            dur_mes = sum(p.dur for p in lista)
            titulos.append((t, min(2.9, dur_mes - 0.1), titulo(*tit)))
        for p in lista:
            planos.append((t, p))
            t += p.dur
    total = t
    nframes = round(total * FPS)
    print(f"duração total: {total:.1f}s, {nframes} quadros, {len(planos)} planos")

    # vinheta suave
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / 1.414
    vin = (256 * (1 - 0.22 * np.clip(r - 0.35, 0, 1) ** 1.5 / 0.65 ** 1.5)).astype(np.uint16)[..., None]

    fade_a = 3.5
    enc = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-ss", str(MUSIC_SS), "-i", f"{BASE}/trilha.mp3",
         "-af", f"afade=t=in:d=0.8,afade=t=out:st={total - fade_a}:d={fade_a},loudnorm=I=-14:TP=-1.5:LRA=11",
         "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-t", f"{total:.3f}",
         "-movflags", "+faststart", args.saida], stdin=subprocess.PIPE)

    idx, atual, prox = 0, None, None

    def abre(i):
        ini, p = planos[i]
        n = round((p.dur + XF) * FPS) + 2
        return p.frames(n)

    atual = abre(0)
    for f in range(nframes):
        tg = f / FPS
        if idx + 1 < len(planos) and prox is None and tg >= planos[idx + 1][0]:
            prox = abre(idx + 1)
        fr = next(atual)
        if prox is not None:
            k = (tg - planos[idx + 1][0]) / XF
            fb = next(prox)
            if k >= 1:
                atual.close()
                atual, prox, idx, fr = prox, None, idx + 1, fb
            else:
                k = k * k * (3 - 2 * k)
                fr = (fr.astype(np.float32) * (1 - k) + fb.astype(np.float32) * k).astype(np.uint8)
        if not isinstance(planos[idx][1], Cartela) or prox is not None:
            fr = ((fr.astype(np.uint16) * vin) >> 8).astype(np.uint8)
        else:
            fr = fr.copy()
        for t0, d, (y0, rgb, alpha) in titulos:
            if t0 <= tg < t0 + d + 0.01:
                k = min(max((tg - t0 - 0.15) / 0.5, 0), 1) * min(max((t0 + d - tg) / 0.5, 0), 1)
                a = alpha * k
                fr[y0:] = (fr[y0:].astype(np.float32) * (1 - a) + rgb * a).astype(np.uint8)
        k = min(tg / 0.6, 1.0) * min(max((total - tg) / 1.4, 0), 1.0)
        if k < 1:
            fr = (fr.astype(np.float32) * k).astype(np.uint8)
        enc.stdin.write(fr.tobytes())
        if f % 300 == 0:
            print(f"{tg:6.1f}s", flush=True)
    enc.stdin.close()
    enc.wait()
    print("ok:", args.saida)


if __name__ == "__main__":
    main()

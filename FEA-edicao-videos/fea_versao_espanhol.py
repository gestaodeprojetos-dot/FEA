#!/usr/bin/env python3
"""FEA: versão em espanhol de um vídeo JÁ EDITADO (mesma edição, dublado e legendado).

Pensado para criativos editados por designer (legenda animada, B-roll, pílulas, cartela
final), em que a voz é do Dr. em off (sem rosto na câmera, então sem lipsync).

Fluxo:
  1. Dublagem: HeyGen create_video_translation (Spanish, translateAudioOnly, sem duração
     dinâmica) sobre o vídeo editado. Baixar o MP4, separar áudio e o SRT embutido.
  2. Alinhar palavras: python3 fea_versao_espanhol.py palavras audio_es.m4a legenda.srt saida.json
     (Whisper com tempo por palavra, texto corrigido pelo SRT do HeyGen).
  3. Analisar: python3 fea_versao_espanhol.py analisar config.json
     Acha, quadro a quadro, todo texto em português sobreposto (legenda, título, rótulos,
     pílulas) e grava trilhas + recortes (trilhas.jpg) para traduzir.
  4. Preencher "traducoes" no config.json (id da trilha -> texto em espanhol).
  5. Renderizar: python3 fea_versao_espanhol.py renderizar config.json
     Remove o texto em português (preenche com o quadro do bruto alinhado por homografia
     quando é filmagem, ou inpainting em fundo liso/desfocado), redesenha título, pílulas,
     rótulos e legenda em espanhol no mesmo estilo e posição, e junta o áudio dublado.

config.json:
{
  "ffmpeg": "...", "fontsdir": "...",
  "editado": "ed/1- ....mp4", "bruto": "raw/IMG_9704.MOV", "offset_bruto": -0.005,
  "audio": "hg/1.m4a", "palavras": "hg/1.words.json", "trabalho": "w1",
  "saida": "out/1- ... .mp4",
  "titulo": "Más de [200] páginas sobre [complicaciones]",   # [] = laranja
  "destaques": ["200 páginas", "complicaciones", ...],         # palavras laranja na legenda
  "traducoes": {"7": "ACCESO INMEDIATO Y VITALICIO", ...}
}
"""
import json
import os
import re
import subprocess
import sys
import difflib

import cv2
from scipy.ndimage import distance_transform_edt
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
LARANJA = (255, 168, 38)


# ------------------------------------------------------------------ vídeo I/O
def ler_quadros(ff, arq, offset=0.0):
    args = [ff, "-nostdin", "-v", "error"]
    if offset > 0:
        args += ["-ss", str(offset)]
    args += ["-i", arq, "-vf", f"fps={FPS},scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    p = subprocess.Popen(args, stdout=subprocess.PIPE, bufsize=W * H * 3 * 4)
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    p.stdout.close()
    p.wait()


# ------------------------------------------------------------------ detecção de texto
def componentes_texto(E):
    """Letras sobrepostas: preenchimento branco ou laranja cercado de contorno escuro."""
    b, g, r = [E[:, :, i].astype(np.int16) for i in range(3)]
    branco = (b > 205) & (g > 205) & (r > 205)
    laranja = (r > 195) & (g > 100) & (g < 205) & (b < 120) & (r - b > 110)
    fill = (branco | laranja).astype(np.uint8)
    escuro = (E.max(2) < 75).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(fill, connectivity=4)
    ok = np.zeros(n, bool)
    k7 = np.ones((7, 7), np.uint8)
    k3 = np.ones((3, 3), np.uint8)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if a < 60 or a > 7000 or h > 95 or w > 220 or h < 9:
            continue
        x0, y0 = max(0, x - 6), max(0, y - 6)
        sub = (lab[y0:y + h + 6, x0:x + w + 6] == i).astype(np.uint8)
        anel = cv2.dilate(sub, k7) - cv2.dilate(sub, k3)
        s = anel.sum()
        if s == 0:
            continue
        if escuro[y0:y + h + 6, x0:x + w + 6][anel > 0].mean() > 0.72:
            ok[i] = True
    letras = ok[lab]
    return letras, lab, st, ok


def blocos(letras):
    """Agrupa letras em blocos de texto (palavras/linhas próximas)."""
    m = letras.astype(np.uint8)
    j = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_RECT, (31, 17)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(j)
    out = []
    for i in range(1, n):
        x, y, w, h, a = st[i]
        sub = m[y:y + h, x:x + w] & (lab[y:y + h, x:x + w] == i)
        if sub.sum() < 150:
            continue
        ys, xs = np.nonzero(sub)
        # altura típica de letra: mediana das alturas dos componentes de letra
        nn, ll, ss, _ = cv2.connectedComponentsWithStats(sub.astype(np.uint8))
        hs = [ss[k][3] for k in range(1, nn) if ss[k][4] > 40]
        lh = float(np.median(hs)) if hs else 0
        out.append({"bbox": [int(x + xs.min()), int(y + ys.min()), int(xs.max() - xs.min() + 1),
                             int(ys.max() - ys.min() + 1)], "lh": lh})
    return out


def pilulas(E):
    """Pílulas laranja preenchidas (rótulo/CTA) com texto escuro."""
    b, g, r = [E[:, :, i].astype(np.int16) for i in range(3)]
    lar0 = ((r > 200) & (g > 120) & (g < 200) & (b < 110) & (r - b > 140)).astype(np.uint8)
    lar = cv2.morphologyEx(lar0, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(lar)
    out = []
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if 30 <= h <= 110 and w >= 2.2 * h and w < 900 and a > 0.72 * w * h \
                and lar0[y:y + h, x:x + w].mean() > 0.62:
            out.append([int(x), int(y), int(w), int(h)])
    return out


# ------------------------------------------------------------------ análise
def analisar(cfg):
    ff = cfg["ffmpeg"]
    os.makedirs(cfg["trabalho"], exist_ok=True)
    dados = []
    amostras = {}
    for n, E in enumerate(ler_quadros(ff, cfg["editado"])):
        letras, *_ = componentes_texto(E)
        bl = blocos(letras)
        pl = pilulas(E)
        dados.append({"b": bl, "p": pl})
        if n % 3 == 0:
            amostras[n] = E.copy() if (bl or pl) else None
        if n % 150 == 0:
            print("analisar", cfg["editado"], n, flush=True)
    # trilhas: blocos pequenos (rótulos) e pílulas, ligados por sobreposição no tempo
    trilhas = []
    def iou(a, b):
        ax, ay, aw, ah = a; bx, by, bw, bh = b
        ix = max(0, min(ax + aw, bx + bw) - max(ax, bx)); iy = max(0, min(ay + ah, by + bh) - max(ay, by))
        i = ix * iy
        return i / float(aw * ah + bw * bh - i + 1e-6)
    for n, d in enumerate(dados):
        itens = [("pilula", p) for p in d["p"]]
        for b in d["b"]:
            tipo = "titulo" if b["lh"] >= 46 else ("legenda" if b["lh"] >= 27 else "rotulo")
            b["tipo"] = tipo
            if tipo == "rotulo":
                itens.append(("rotulo", b["bbox"]))
        for tipo, bb in itens:
            alvo = None
            for t in trilhas:
                if t["tipo"] == tipo and t["fim"] >= n - 4 and iou(t["ultimo"], bb) > 0.3:
                    alvo = t; break
            if alvo is None:
                alvo = {"id": len(trilhas), "tipo": tipo, "ini": n, "fim": n, "ultimo": bb, "quadros": {}}
                trilhas.append(alvo)
            alvo["fim"] = n; alvo["ultimo"] = bb; alvo["quadros"][n] = bb
    trilhas = [t for t in trilhas if t["fim"] - t["ini"] >= 5]
    # recortes para leitura
    recs = []
    for t in trilhas:
        meio = sorted(t["quadros"])[len(t["quadros"]) // 2]
        k = min(amostras, key=lambda q: abs(q - meio) if amostras[q] is not None else 1e9)
        x, y, w, h = t["quadros"].get(k, t["ultimo"])
        E = amostras[k]
        c = E[max(0, y - 12):y + h + 12, max(0, x - 20):x + w + 20]
        c = cv2.resize(c, (min(700, int(c.shape[1] * 60 / max(1, c.shape[0]))), 60))
        lab = np.full((60, 900, 3), 255, np.uint8)
        lab[:, 200:200 + c.shape[1]] = c[:, :700]
        cv2.putText(lab, f"{t['id']} {t['tipo']} {t['ini']/FPS:.1f}s", (5, 38), 0, 0.7, (0, 0, 0), 2)
        recs.append(lab)
    if recs:
        cv2.imwrite(os.path.join(cfg["trabalho"], "trilhas.jpg"), np.vstack(recs))
    for t in trilhas:
        t["quadros"] = {str(k): v for k, v in t["quadros"].items()}
        del t["ultimo"]
    json.dump({"quadros": dados, "trilhas": trilhas}, open(os.path.join(cfg["trabalho"], "analise.json"), "w"))
    print("trilhas:", [(t["id"], t["tipo"], round(t["ini"] / FPS, 1), round(t["fim"] / FPS, 1)) for t in trilhas])


# ------------------------------------------------------------------ palavras (Whisper + SRT)
def palavras(audio, srt, saida, ff, modelos):
    from faster_whisper import WhisperModel
    a = np.frombuffer(subprocess.run([ff, "-v", "error", "-i", audio, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                                     capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    m = WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo", download_root=modelos, device="cpu", compute_type="int8")
    segs, _ = m.transcribe(a, language="es", word_timestamps=True, beam_size=5, condition_on_previous_text=False)
    wh = [{"w": x.word.strip(), "s": x.start, "e": x.end} for s in segs for x in s.words if x.word.strip()]
    txt = re.sub(r"<[^>]+>", "", open(srt, encoding="utf-8").read())
    txt = " ".join(l for l in txt.splitlines() if l.strip() and not l.strip().isdigit() and "-->" not in l)
    ref = txt.split()
    norm = lambda s: re.sub(r"[^\wáéíóúñü]", "", s.lower())
    sm = difflib.SequenceMatcher(a=[norm(x["w"]) for x in wh], b=[norm(x) for x in ref], autojunk=False)
    out = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for k in range(i2 - i1):
                out.append({"w": ref[j1 + k], "s": wh[i1 + k]["s"], "e": wh[i1 + k]["e"]})
        elif op == "delete":
            for k in range(i1, i2):
                out.append(dict(wh[k]))
        elif j2 > j1:
            if i2 > i1:
                s, e = wh[i1]["s"], wh[i2 - 1]["e"]
            else:
                s = out[-1]["e"] if out else 0.0
                e = wh[i1]["s"] if i1 < len(wh) else s + 0.3 * (j2 - j1)
            d = (e - s) / (j2 - j1)
            for k in range(j2 - j1):
                out.append({"w": ref[j1 + k], "s": s + k * d, "e": s + (k + 1) * d})
    json.dump(out, open(saida, "w"), ensure_ascii=False, indent=0)
    print(" ".join(x["w"] for x in out))


# ------------------------------------------------------------------ legenda em blocos
def blocos_legenda(pal, max_linha=16, max_pal=5):
    j = []
    for p in pal:
        if j and re.sub(r"[^\wáéíóúñ]", "", p["w"].lower()) == "más" and \
                re.sub(r"[^\wáéíóúñ]", "", j[-1]["w"].lower()) == "saber":
            j[-1] = {"w": "Saber Más" + re.sub(r"[\wáéíóúñ]", "", p["w"].replace('"', "").replace("'", "")),
                     "s": j[-1]["s"], "e": p["e"]}
        else:
            j.append(dict(p))
    pal = j
    # orações: quebra em pontuação ou pausa
    oracoes, cur = [], []
    for p in pal:
        if cur and (p["s"] - cur[-1]["e"] > 0.35 or re.search(r"[.!?,;:]$", cur[-1]["w"])):
            oracoes.append(cur); cur = []
        cur.append(p)
    if cur:
        oracoes.append(cur)
    out = []
    for o in oracoes:
        n = len(" ".join(x["w"] for x in o))
        partes = max(1, -(-n // (2 * max_linha)))
        partes = max(partes, -(-len(o) // max_pal))
        alvo = n / partes
        cur, acc = [], 0
        for p in o:
            if cur and acc + len(p["w"]) / 2 > alvo and partes > 1:
                out.append(cur); cur, acc = [], 0; partes -= 1
            cur.append(p); acc += len(p["w"]) + 1
        if cur:
            out.append(cur)
    # bloco de 1 palavra curta gruda no anterior quando cabe
    m = []
    for b in out:
        if m and len(b) == 1 and b[0]["s"] - m[-1][-1]["e"] < 0.3 and \
                len(" ".join(x["w"] for x in m[-1] + b)) <= 2 * max_linha + 4 and \
                not re.search(r"[.!?]$", m[-1][-1]["w"]):
            m[-1] = m[-1] + b
        else:
            m.append(b)
    out = m
    res = []
    for k, b in enumerate(out):
        ini = b[0]["s"]
        fim = b[-1]["e"]
        prox = out[k + 1][0]["s"] if k + 1 < len(out) else fim + 0.6
        fim = min(max(fim + 0.15, ini + 0.7), prox)
        # legenda contínua como a do original: pausa curta não deixa a tela sem legenda
        # (a área onde estava a legenda em português fica sempre coberta)
        if prox - fim < 1.2:
            fim = prox
        palav = [x["w"] for x in b]
        # 2 linhas equilibradas
        melhor = None
        for c in range(1, len(palav)):
            l1, l2 = " ".join(palav[:c]), " ".join(palav[c:])
            sc = max(len(l1), len(l2))
            if melhor is None or sc < melhor[0]:
                melhor = (sc, [l1, l2])
        linhas = melhor[1] if (melhor and len(" ".join(palav)) > max_linha) else [" ".join(palav)]
        res.append({"ini": ini, "fim": fim, "linhas": linhas})
    return res


def limpar_legenda(t):
    t = re.sub(r"[.,;:!¡\"“”']", "", t)
    t = re.sub(r"(?i)\bdoscientas\b", "200", t)
    t = re.sub(r"(?i)\bcinco años\b", "5 años", t)
    t = re.sub(r"(?i)\bsaber más\b", "Saber Más", t)
    return re.sub(r"\s+", " ", t).strip()


# ------------------------------------------------------------------ desenho
class Desenho:
    def __init__(self, fontsdir):
        self.fd = fontsdir
        self.cache = {}

    def fonte(self, peso, tam):
        k = (peso, int(tam))
        if k not in self.cache:
            self.cache[k] = ImageFont.truetype(os.path.join(self.fd, f"Montserrat-{peso}.ttf"), int(tam))
        return self.cache[k]


def segmentos_destaque(linha, destaques):
    """Divide a linha em [(texto, laranja?)]."""
    if not destaques:
        return [(linha, False)]
    pad = "|".join(re.escape(d) for d in sorted(destaques, key=len, reverse=True))
    out, pos = [], 0
    for m in re.finditer(rf"(?i)(?<![\wáéíóúñ])({pad})(?![\wáéíóúñ])", linha):
        if m.start() > pos:
            out.append((linha[pos:m.start()], False))
        out.append((m.group(0), True)); pos = m.end()
    if pos < len(linha):
        out.append((linha[pos:], False))
    return out


def texto_contorno(dr, xy, segs, fonte, contorno, cor_base=(255, 255, 255), sombra=True):
    x, y = xy
    for txt, lar in segs:
        cor = LARANJA if lar else cor_base
        if sombra:
            dr.text((x + 2, y + 4), txt, font=fonte, fill=(0, 0, 0, 120), stroke_width=contorno, stroke_fill=(0, 0, 0, 120))
        dr.text((x, y), txt, font=fonte, fill=cor, stroke_width=contorno, stroke_fill=(0, 0, 0))
        x += dr.textlength(txt, font=fonte)


def largura_segs(dr, segs, fonte):
    return sum(dr.textlength(t, font=fonte) for t, _ in segs)


# ------------------------------------------------------------------ remoção
def feats(img):
    x = img.reshape(-1, 3).astype(np.float32) / 255.0
    return np.concatenate([x, x * x, np.ones((len(x), 1), np.float32)], 1)

class Removedor:
    """Reconstrói a área do texto em português a partir do bruto (filmagem) ou do fundo gráfico."""
    def __init__(self):
        self.orb = cv2.ORB_create(5000, fastThreshold=10)
        self.bf = cv2.BFMatcher(cv2.NORM_HAMMING)
        self.plate = None   # último valor limpo de cada pixel (fundo gráfico estático)
        self.idade = None

    def homografia(self, E, R):
        ge = cv2.resize(cv2.cvtColor(E, cv2.COLOR_BGR2GRAY), (540, 960))
        gr = cv2.resize(cv2.cvtColor(R, cv2.COLOR_BGR2GRAY), (540, 960))
        cl = cv2.createCLAHE(2.0, (8, 8))
        ge, gr = cl.apply(ge), cl.apply(gr)
        k1, d1 = self.orb.detectAndCompute(gr, None)
        k2, d2 = self.orb.detectAndCompute(ge, None)
        if d1 is None or d2 is None or len(k1) < 30 or len(k2) < 30:
            return None
        ms = self.bf.knnMatch(d1, d2, k=2)
        m = [a for a, b in (x for x in ms if len(x) == 2) if a.distance < 0.8 * b.distance]
        if len(m) < 25:
            return None
        p1 = np.float32([k1[x.queryIdx].pt for x in m]) * 2
        p2 = np.float32([k2[x.trainIdx].pt for x in m]) * 2
        Hm, inl = cv2.findHomography(p1, p2, cv2.RANSAC, 3.0, maxIters=4000)
        # cartela/fundo gráfico casa por acaso com poucos pontos: exige casamento forte
        if Hm is None or inl.sum() < 60 or inl.mean() < 0.2:
            return None
        return Hm

    def mapa_cor(self, E, Wr, ok):
        """Ajuste de cor bruto->editado (quadrático por canal), robusto a gráficos."""
        idx = np.flatnonzero(ok.ravel())
        if len(idx) < 3000:
            return None
        rng = np.random.default_rng(0)
        idx = rng.choice(idx, min(len(idx), 40000), replace=False)
        X = feats(Wr.reshape(-1, 3)[idx][None])
        Y = E.reshape(-1, 3)[idx].astype(np.float32)
        sel = np.ones(len(idx), bool)
        for _ in range(3):
            coef, *_ = np.linalg.lstsq(X[sel], Y[sel], rcond=None)
            res = np.abs(X @ coef - Y).max(1)
            sel = res < max(12.0, np.percentile(res, 60))
        return coef

    def remover(self, E, R, mascara):
        out = E.copy()
        if self.plate is None:
            self.plate = E.copy(); self.idade = np.full((H, W), 999, np.int32)
        self.idade += 1
        # corte de cena: o fundo guardado de antes não vale mais
        pq = cv2.resize(cv2.cvtColor(E, cv2.COLOR_BGR2GRAY), (68, 120)).astype(np.float32)
        if getattr(self, "ant", None) is not None and np.abs(pq - self.ant).mean() > 18:
            self.idade[:] = 999
        self.ant = pq
        if mascara.sum() == 0:
            self.plate[:] = E; self.idade[:] = 0
            return out
        livre = mascara == 0
        mapped = None
        foot = np.zeros((H, W), bool)
        if R is not None:
            Hm = self.homografia(E, R)
            if Hm is not None:
                Wr = cv2.warpPerspective(R, Hm, (W, H), flags=cv2.INTER_LINEAR)
                V = cv2.warpPerspective(np.full((H, W), 255, np.uint8), Hm, (W, H)) > 250
                V = cv2.erode(V.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
                ok = V & livre
                coef = self.mapa_cor(E, Wr, ok)
                if coef is not None:
                    mapped = np.clip((feats(Wr) @ coef).reshape(H, W, 3), 0, 255)
                    # filmagem x gráfico: diferença em escala grossa (ignora borda de letra)
                    pe = cv2.resize(E, (270, 480), interpolation=cv2.INTER_AREA).astype(np.float32)
                    pm = cv2.resize(mapped.astype(np.float32), (270, 480), interpolation=cv2.INTER_AREA)
                    d = np.abs(cv2.GaussianBlur(pm, (0, 0), 1.5) - cv2.GaussianBlur(pe, (0, 0), 1.5)).max(2)
                    f = (d < 14).astype(np.uint8)
                    f = cv2.morphologyEx(f, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
                    foot = V & (cv2.resize(f, (W, H), interpolation=cv2.INTER_NEAREST) > 0)
                    # a filmagem aparece num retângulo (tela cheia ou só a parte de cima, com
                    # cartões e painel azul embaixo): faixa contínua de linhas/colunas que batem
                    fo = cv2.morphologyEx(f, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)) > 0

                    def faixa(v):
                        ok_ = np.concatenate([[False], v > 0.3, [False]])
                        d_ = np.diff(ok_.astype(int))
                        ini_, fim_ = np.flatnonzero(d_ == 1), np.flatnonzero(d_ == -1)
                        if not len(ini_):
                            return None
                        k_ = int(np.argmax(fim_ - ini_))
                        return ini_[k_], fim_[k_]
                    fl = faixa(fo.mean(1))
                    if fl:
                        fc = faixa(fo[fl[0]:fl[1]].mean(0))
                        if fc and (fl[1] - fl[0]) > 25 and (fc[1] - fc[0]) > 25:
                            ry0, ry1, rx0, rx1 = fl[0] * 4, fl[1] * 4, fc[0] * 4, fc[1] * 4
                            # borda exata (o mapa grosso erra até 8 px): linha a linha em resolução cheia
                            dd = np.abs(mapped - E.astype(np.float32)).max(2)
                            dd[~livre] = np.nan
                            def lin_ok(r):
                                v = dd[r, rx0:rx1]
                                v = v[~np.isnan(v)]
                                return len(v) > 50 and np.median(v) < 20
                            def col_ok(c_):
                                v = dd[ry0:ry1, c_]
                                v = v[~np.isnan(v)]
                                return len(v) > 50 and np.median(v) < 20
                            if os.environ.get('FEA_DBG'): print([(r, round(float(np.nanmedian(dd[r, rx0:rx1])),1)) for r in range(ry1-40, min(H, ry1+10), 3)])
                            if ry1 < H:
                                while ry1 > ry0 + 20 and not lin_ok(ry1 - 1):
                                    ry1 -= 1
                                while ry1 < H and lin_ok(ry1):
                                    ry1 += 1
                            if ry0 > 0:
                                while ry0 < ry1 - 20 and not lin_ok(ry0):
                                    ry0 += 1
                                while ry0 > 0 and lin_ok(ry0 - 1):
                                    ry0 -= 1
                            if rx1 < W:
                                while rx1 > rx0 + 20 and not col_ok(rx1 - 1):
                                    rx1 -= 1
                            if rx0 > 0:
                                while rx0 < rx1 - 20 and not col_ok(rx0):
                                    rx0 += 1
                            # linha laranja da edição separando filmagem e painel: o corte é nela
                            Ei = E.astype(np.int16)
                            lar = (Ei[:, :, 2] > 180) & (Ei[:, :, 2] - Ei[:, :, 0] > 90) & livre
                            for r in range(max(0, ry1 - 60), min(H, ry1 + 20)):
                                if lar[r].mean() > 0.5:
                                    ry1 = r
                                    break
                            ret = np.zeros((H, W), bool)
                            ret[ry0:ry1, rx0:rx1] = True
                            if os.environ.get('FEA_DBG'): print('ret', rx0, ry0, rx1, ry1)
                            foot = ret & V
        # fundo gráfico estático: valor limpo recente do mesmo pixel
        plate_ok = (np.abs(self.plate.astype(np.int16) - E.astype(np.int16)).max(2) < 10) & (self.idade < 150)

        n, lab, st, _ = cv2.connectedComponentsWithStats(
            cv2.dilate(mascara, cv2.getStructuringElement(cv2.MORPH_RECT, (41, 41))))
        for i in range(1, n):
            x, y, w, h, _ = st[i]
            x0, y0, x1, y1 = max(0, x - 40), max(0, y - 40), min(W, x + w + 40), min(H, y + h + 40)
            m = (mascara[y0:y1, x0:x1] > 0) & (lab[y0:y1, x0:x1] == i)
            if not m.any():
                continue
            m8 = m.astype(np.uint8) * 255
            anel = (cv2.dilate(m8, np.ones((65, 65), np.uint8)) > 0) & ~(cv2.dilate(m8, np.ones((35, 35), np.uint8)) > 0)
            cls = np.zeros(m.shape, np.uint8)  # 1 filmagem, 2 fundo estático
            # fundo guardado: só se o anel inteiro bate e o miolo foi visto limpo há pouco
            po = anel & plate_ok[y0:y1, x0:x1]
            if po.sum() > 0.85 * anel.sum() and (self.idade[y0:y1, x0:x1][m] < 150).mean() > 0.98:
                cls[po] = 2
            usa_bruto = mapped is not None
            if usa_bruto:
                # a textura do bruto alinhado precisa bater com a do editado em volta do texto
                le = cv2.Laplacian(cv2.cvtColor(E[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.float32), cv2.CV_32F, ksize=3)
                lm = cv2.Laplacian(cv2.cvtColor(mapped[y0:y1, x0:x1].astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32), cv2.CV_32F, ksize=3)
                le, lm = cv2.GaussianBlur(np.abs(le), (0, 0), 3), cv2.GaussianBlur(np.abs(lm), (0, 0), 3)
                ra = anel & foot[y0:y1, x0:x1]
                if ra.sum() > 200 and le[ra].std() > 2.0:
                    cc = np.corrcoef(le[ra], lm[ra])[0, 1]
                    usa_bruto = cc > 0.5
                    if os.environ.get('FEA_DBG'): print('cc', cc, ra.sum(), anel.sum())
                else:
                    # fundo liso: o preenchimento suave resolve sem arriscar mancha do bruto
                    usa_bruto = False
            if usa_bruto:
                cls[anel & foot[y0:y1, x0:x1]] = 1
            # cada pixel do texto herda a classe do pixel de anel mais próximo
            src = np.where(anel, 0, 255).astype(np.uint8)
            if (src == 0).sum() < 10:
                out[y0:y1, x0:x1] = cv2.inpaint(E[y0:y1, x0:x1], m8, 6, cv2.INPAINT_TELEA)
                continue
            # fora da filmagem, cada pixel herda a classe do anel gráfico mais próximo
            dentro = foot[y0:y1, x0:x1]
            src = np.where(anel & ~dentro, 0, 255).astype(np.uint8)
            if (src == 0).sum() >= 10:
                _, (iy, ix) = distance_transform_edt(src > 0, return_indices=True)
                c = cls[iy, ix]
            else:
                c = np.zeros(m.shape, np.uint8)
            if usa_bruto:
                c[dentro] = 1
            if os.environ.get('FEA_DBG'): print('comp', i, (x, y, w, h), 'anel', anel.sum(), 'foot', (anel & foot[y0:y1, x0:x1]).sum(), 'mapped', mapped is not None, 'c1', (c[m] == 1).mean())
            e = E[y0:y1, x0:x1].astype(np.float32)
            # último recurso (fundo gráfico sem referência): inpainting suavizado, sem riscos
            m8g = cv2.dilate(m8, np.ones((9, 9), np.uint8))
            fill = cv2.inpaint(E[y0:y1, x0:x1], m8g, 9, cv2.INPAINT_NS).astype(np.float32)
            fill = np.where((m8g > 0)[:, :, None], cv2.GaussianBlur(fill, (0, 0), 7), fill)
            if mapped is not None:
                fill = np.where((c == 1)[:, :, None], mapped[y0:y1, x0:x1], fill)
            fill = np.where((c == 2)[:, :, None], self.plate[y0:y1, x0:x1].astype(np.float32), fill)
            mm = cv2.GaussianBlur(m8, (9, 9), 0).astype(np.float32)[:, :, None] / 255
            mm = np.maximum(mm, m[:, :, None].astype(np.float32))
            out[y0:y1, x0:x1] = np.clip(fill * mm + e * (1 - mm), 0, 255).astype(np.uint8)
        # linhas horizontais da arte (linha laranja do painel): refaz a linha por cima
        Ei = E.astype(np.int16)
        lar = (Ei[:, :, 2] > 180) & (Ei[:, :, 2] - Ei[:, :, 0] > 90)
        fr = (lar & livre).sum(1) / np.maximum(livre.sum(1), 1)
        for r in np.flatnonzero((fr > 0.6) & (livre.sum(1) > W * 0.3)):
            mr = mascara[r] > 0
            if mr.any():
                out[r, mr] = np.median(E[r, lar[r] & livre[r]], 0).astype(np.uint8)
        self.plate[livre] = E[livre]
        self.idade[livre] = 0
        return out


# ------------------------------------------------------------------ render
def renderizar(cfg):
    ff = cfg["ffmpeg"]
    an = json.load(open(os.path.join(cfg["trabalho"], "analise.json")))
    quadros = an["quadros"]
    trad = {int(k): v for k, v in cfg.get("traducoes", {}).items()}
    trilhas = {t["id"]: t for t in an["trilhas"]}
    porq = {}
    for t in an["trilhas"]:
        if t["id"] not in trad:
            continue
        qs = sorted(int(q) for q in t["quadros"])
        # mesma tradução logo depois, no mesmo lugar: cobre o intervalo entre as trilhas
        fim = qs[-1]
        prox = [u for u in an["trilhas"] if trad.get(u["id"]) == trad[t["id"]] and u["ini"] > t["fim"]
                and u["ini"] - t["fim"] <= 20]
        if prox:
            fim = min(u["ini"] for u in prox) - 1
        if fim >= len(quadros) - 1.5 * FPS:
            fim = len(quadros)
        for q in range(max(0, qs[0] - 2), min(len(quadros), fim + 3)):
            k = min(qs, key=lambda z: abs(z - q))
            porq.setdefault(q, []).append((t, t["quadros"][str(k)]))
    pal = json.load(open(cfg["palavras"]))
    legs = blocos_legenda(pal, cfg.get("max_linha", 16), cfg.get("max_palavras", 5))
    for l in legs:
        l["linhas"] = [limpar_legenda(x) for x in l["linhas"]]
    titulo_fim = cfg.get("titulo_fim")
    if titulo_fim is None:
        tq = [n for n, d in enumerate(quadros) if any(b.get("lh", 0) >= 46 for b in d["b"]) and n < 6 * FPS]
        titulo_fim = (max(tq) + 1) / FPS if tq else 0
    # a legenda em espanhol só entra depois do título (como na edição original)
    legs = [l for l in legs if l["fim"] > titulo_fim + 0.05]
    for l in legs:
        l["ini"] = max(l["ini"], titulo_fim)
    json.dump(legs, open(os.path.join(cfg["trabalho"], "legendas_es.json"), "w"), ensure_ascii=False, indent=1)

    # posição/tamanho da legenda PT por quadro (centro x, centro y, altura de letra)
    pos = [None] * len(quadros)
    for n, d in enumerate(quadros):
        lg = [b for b in d["b"] if 27 <= b.get("lh", 0) < 46]
        if lg:
            xs = [b["bbox"][0] for b in lg] + [b["bbox"][0] + b["bbox"][2] for b in lg]
            ys = [b["bbox"][1] for b in lg] + [b["bbox"][1] + b["bbox"][3] for b in lg]
            pos[n] = ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, float(np.median([b["lh"] for b in lg])))
    # preenche buracos com o vizinho mais próximo
    idx = [n for n, p in enumerate(pos) if p]
    padrao = (540.0, 1400.0, 36.0)
    for n in range(len(pos)):
        if pos[n] is None:
            if idx:
                k = min(idx, key=lambda q: abs(q - n))
                pos[n] = pos[k]
            else:
                pos[n] = padrao
    lh_med = float(np.median([p[2] for p in pos])) if pos else 36.0

    dw = Desenho(cfg["fontsdir"])
    rem = Removedor()
    os.makedirs(os.path.dirname(cfg["saida"]) or ".", exist_ok=True)
    enc = subprocess.Popen([ff, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-"] + (["-ss", str(cfg["trecho"][0])] if cfg.get("trecho") else []) + ["-i", cfg["audio"], "-map", "0:v", "-map", "1:a",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart",
                            cfg["saida"]], stdin=subprocess.PIPE)
    brutos = ler_quadros(ff, cfg["bruto"], max(0.0, cfg.get("offset_bruto", 0.0))) if cfg.get("bruto") else None
    titulo = cfg.get("titulo", "")
    destaques = cfg.get("destaques", [])
    caixa_titulo = None
    trecho = cfg.get("trecho")  # [ini, fim] em segundos: render de teste
    grande = None

    def preparar():
        for n, E in enumerate(ler_quadros(ff, cfg["editado"])):
            R = next(brutos, None) if brutos is not None else None
            letras, _, _, _ = componentes_texto(E)
            mk = letras.astype(np.uint8) * 255
            mk = cv2.dilate(mk, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21)))
            sh = np.zeros_like(mk); sh[7:, 5:] = mk[:-7, :-5]   # sombra projetada
            mk = mk | sh
            # caixa inteira de cada bloco de texto (pega letra em animação/transparente,
            # que a detecção por cor perde); a área é reconstruída pelo bruto ou pelo fundo
            for b in (quadros[n]["b"] if n < len(quadros) else []):
                x, y, w, h = b["bbox"]
                pad = 22
                cv2.rectangle(mk, (max(0, x - pad), max(0, y - pad)), (min(W - 1, x + w + pad), min(H - 1, y + h + pad)), 255, -1)
            yield n, E, R, letras, mk

    # texto animado (entrando/saindo, fade): a máscara de cada quadro soma os 3 anteriores
    # e os 3 seguintes, para apagar também as letras ainda transparentes
    def janelas():
        fila = []
        proc = 0
        for it in preparar():
            fila.append(it)
            while fila[-1][0] >= proc + 3:
                yield proc, fila
                proc += 1
                fila = [x for x in fila if x[0] >= proc - 3]
        while fila and proc <= fila[-1][0]:
            yield proc, fila
            proc += 1
            fila = [x for x in fila if x[0] >= proc - 3]

    for n, fila in janelas():
        _, E, R, letras, _ = next(x for x in fila if x[0] == n)
        mask = np.zeros((H, W), np.uint8)
        for x in fila:
            if abs(x[0] - n) <= 3:
                mask |= x[4]
        t = n / FPS
        # no fim do vídeo (fade-out), segura a última máscara grande
        if mask.sum() > 0.4 * (grande.sum() if grande is not None else 0) and mask.sum() > 0:
            if n < len(quadros) - 1.5 * FPS:
                grande = mask.copy()
        if n >= len(quadros) - 1.5 * FPS and grande is not None:
            mask = mask | grande
        # pílulas: o miolo é redesenhado, então não precisa remover
        for p in (quadros[n]["p"] if n < len(quadros) else []):
            x, y, w, h = p
            mask[y:y + h, x:x + w] = 0
        if trecho and not (trecho[0] <= t < trecho[1]):
            rem.remover(E, R, mask) if trecho[0] - 2 <= t < trecho[0] else None
            continue
        F2 = rem.remover(E, R, mask)
        if cfg.get("so_remocao"):   # depuração: só a limpeza, sem texto em espanhol
            enc.stdin.write(F2.tobytes())
            continue
        img = Image.fromarray(cv2.cvtColor(F2, cv2.COLOR_BGR2RGB)).convert("RGBA")
        camada = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dr = ImageDraw.Draw(camada)

        # pílulas e rótulos traduzidos
        for tr, bb in porq.get(n, []):
            texto = trad.get(tr["id"])
            if texto is None:
                continue
            x, y, w, h = bb
            if tr["tipo"] == "pilula":
                reg = E[y:y + h, x:x + w]
                cor = tuple(int(c) for c in np.median(reg.reshape(-1, 3), 0)[::-1])
                escuros = reg.reshape(-1, 3)[reg.reshape(-1, 3).max(1) < 120]
                cor_txt = tuple(int(c) for c in np.median(escuros, 0)[::-1]) if len(escuros) > 20 else (40, 30, 60)
                tam = max(10, h * 0.52)
                f = dw.fonte("ExtraBold", tam)
                tw = dr.textlength(texto, font=f)
                ww = max(w, tw + h * 0.9)
                cx = x + w / 2
                dr.rounded_rectangle([cx - ww / 2, y, cx + ww / 2, y + h], radius=h / 2, fill=cor + (255,))
                dr.text((cx, y + h / 2), texto, font=f, fill=cor_txt, anchor="mm")
            else:  # rótulo pequeno (legenda de foto em laranja, "acesso imediato..." em branco)
                reg = E[y:y + h, x:x + w].astype(np.int16)
                lt = letras[y:y + h, x:x + w]
                px = reg[lt] if lt.sum() > 10 else reg.reshape(-1, 3)
                lar = ((px[:, 2] - px[:, 0]) > 110).mean() > 0.4
                cor = LARANJA if lar else (255, 255, 255)
                peso = "ExtraBold" if texto.isupper() else "Bold"
                if texto.isupper():
                    # legenda de foto: repinta o miolo da pílula escura antes do texto novo
                    x0e, y0e = max(0, x - 14), max(0, y - 8)
                    viz = E[y0e:y + h + 8, x0e:x + w + 14].reshape(-1, 3)
                    esc = viz[viz.max(1) < 110]
                    if len(esc) > 30:
                        cf = tuple(int(c) for c in np.median(esc, 0)[::-1])
                        dr.rounded_rectangle([x - 8, y - 5, x + w + 8, y + h + 5], radius=(h + 10) / 2, fill=cf + (255,))
                tam = max(8, h * (1.4 if texto.isupper() else 1.2))
                f = dw.fonte(peso, tam)
                while dr.textlength(texto, font=f) > w * 1.08 and tam > 8:
                    tam -= 1; f = dw.fonte(peso, tam)
                dr.text((x + w / 2, y + h / 2), texto, font=f, fill=cor, anchor="mm")

        # título
        if titulo and t < titulo_fim:
            tb = [b for b in quadros[n]["b"] if b.get("lh", 0) >= 46] if n < len(quadros) else []
            if tb:
                xs = [b["bbox"][0] for b in tb] + [b["bbox"][0] + b["bbox"][2] for b in tb]
                ys = [b["bbox"][1] for b in tb] + [b["bbox"][1] + b["bbox"][3] for b in tb]
                lh = float(np.median([b["lh"] for b in tb]))
                caixa_titulo = (min(xs), min(ys), max(xs), max(ys), lh)
            if caixa_titulo:
                x0, y0, x1, y1, lh = caixa_titulo
                desenhar_titulo(dr, dw, titulo, (x0 + x1) / 2, (y0 + y1) / 2, lh, E, x0, y0, x1, y1)

        # legenda
        for l in legs:
            if l["ini"] <= t < l["fim"]:
                cx, cy, lh = pos[n]
                tam = cfg.get("legenda_tam") or lh * 1.85
                f = dw.fonte("ExtraBold", tam)
                linhas = l["linhas"]
                alt = tam * 0.98
                y = cy - alt * len(linhas) / 2
                for ln in linhas:
                    segs = segmentos_destaque(ln, destaques)
                    lw = largura_segs(dr, segs, f)
                    x = min(max(cx - lw / 2, 30), W - 30 - lw)
                    texto_contorno(dr, (x, y), segs, f, max(3, int(tam * 0.11)))
                    y += alt
                break
        img = Image.alpha_composite(img, camada).convert("RGB")
        enc.stdin.write(cv2.cvtColor(np.asarray(img), cv2.COLOR_RGB2BGR).tobytes())
        if n % 150 == 0:
            print("render", cfg["saida"], n, flush=True)
    enc.stdin.close()
    enc.wait()


def desenhar_titulo(dr, dw, titulo, cx, cy, lh, E, x0, y0, x1, y1):
    """Título em espanhol na caixa escura com borda laranja (cobre a caixa original)."""
    partes = re.split(r"(\[[^\]]+\])", titulo)
    segs_all = [(p[1:-1], True) if p.startswith("[") else (p, False) for p in partes if p]
    palavras = []
    for txt, lar in segs_all:
        for w in txt.split():
            palavras.append((w, lar))
    tam = lh * 1.62
    f = dw.fonte("ExtraBold", tam)
    # nunca mais largo que 86% do quadro (caixa original de borda a borda estourava)
    larg_max = min(max(x1 - x0, 300) * 1.15, 1080 * 0.86)
    # quebra em linhas que caibam na largura do título original
    linhas, cur = [], []
    for p in palavras:
        teste = cur + [p]
        if cur and dr.textlength(" ".join(w for w, _ in teste), font=f) > larg_max:
            linhas.append(cur); cur = [p]
        else:
            cur = teste
    if cur:
        linhas.append(cur)
    if len(linhas) == 2:
        # 2 linhas equilibradas (nunca uma palavra sozinha embaixo)
        def lw_(l):
            return dr.textlength(" ".join(w for w, _ in l), font=f)
        cands = [(max(lw_(palavras[:c]), lw_(palavras[c:])), c) for c in range(1, len(palavras))
                 if lw_(palavras[:c]) <= larg_max and lw_(palavras[c:]) <= larg_max]
        if cands:
            c = min(cands)[1]
            linhas = [palavras[:c], palavras[c:]]
    alt = tam * 1.0
    wmax = max(dr.textlength(" ".join(w for w, _ in l), font=f) for l in linhas)
    hh = alt * len(linhas)
    pad_x, pad_y = 26, 18
    bx0 = min(x0 - pad_x, cx - wmax / 2 - pad_x)
    bx1 = max(x1 + pad_x, cx + wmax / 2 + pad_x)
    by0 = min(y0 - pad_y, cy - hh / 2 - pad_y)
    by1 = max(y1 + pad_y, cy + hh / 2 + pad_y)
    dr.rounded_rectangle([bx0, by0, bx1, by1], radius=18, fill=(38, 40, 56, 255), outline=LARANJA + (255,), width=3)
    y = cy - hh / 2
    for l in linhas:
        segs = []
        for i, (w, lar) in enumerate(l):
            segs.append((w + (" " if i < len(l) - 1 else ""), lar))
        lw = largura_segs(dr, segs, f)
        texto_contorno(dr, (cx - lw / 2, y), segs, f, 0, sombra=False)
        y += alt


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "palavras":
        palavras(*sys.argv[2:5], ff=sys.argv[5], modelos=sys.argv[6])
    else:
        cfg = json.load(open(sys.argv[2]))
        {"analisar": analisar, "renderizar": renderizar}[cmd](cfg)

"""FEA: edição de criativos de anúncio do PLX (Preenchimento Labial Express).

Diferente dos Reels de procedimento (fea_editar_video.py): aqui o vídeo é anúncio, com a
identidade visual do PLX (azul-marinho #202433 a #0E0E15, vermelho #EF233C, fonte Exo 2,
logo com ícone vermelho), headline de gancho animada, legenda palavra a palavra, tela dividida
(imagem de apoio em cima, Dr. embaixo), cortes de respiro com punch-in e CTA final de 5 s
(logo PLX + "Toque em Saiba mais" digitando).

Uso:
    python3 fea_criativo_plx.py projeto.json [--so ID ...] [--previa] [--so-cta]

projeto.json:
{
  "ffmpeg": "...", "fontes": "pasta com Exo2-*.ttf", "logo_claro": "PLX LATAM - Logo - claro.png",
  "brutos": "pasta dos .MOV", "transcricoes": "pasta dos .json", "saida": "pasta",
  "broll": {"anatomia": ["IMG_6682", 1.5, 13.0, 0.37], ...},   # arquivo, início, fim, y do recorte (fração)
  "videos": [
     {"id": "IMG_6669", "nome": "1- ...", "headline": "Como escolher o|{produto certo}|para o lábio?",
      "rotulos": [[0, 3.4, "p"]], "remover": [[a, b]], "split": [[a, b, "anatomia"]],
      "fim": 41.0, "inicio": 0.3, "correcoes": [["regex", "troca"]]}
  ]
}
"""
import json
import math
import os
import re
import subprocess
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from fea_editar_video import CORRECOES, NOMES_PROPRIOS, perfil_voz  # noqa: E402

FPS = 30
W, H = 1080, 1920
VERMELHO = (239, 35, 60)
NAVY_TOPO = (32, 36, 51)
NAVY_BASE = (14, 14, 21)
CREME = (255, 245, 240)
CINZA_AZUL = (142, 155, 181)

# cor ASS é &HAABBGGRR
ASS_VERM = "&H003C23EF&"
ASS_NAVY = "&H00150E0E&"

PALAVRAS_SPLIT = {
    # takes de textura do gel (pasta de reologia do Dr. João): alto, moderado e baixo G'
    "reo_alto": r"G' (?:maior|mais alt)|gelinha (?:maior|mais alt)|proje[çc]|volumiz|nodula|bico de pato|artificial",
    "reo_baixo": r"baixo (?:G'|gelinha)|tan delta|naturalidade|movimento|espalhar",
    "reo_moderado": r"reolog|textura|par[aâ]metros|preenchedor|material|coesiv",
    "anatomia": r"anatomi|cad[aá]ver|art[eé]ria|mucosa|gordura",
    "tecnica": r"agulha|c[aâ]nula|t[eé]cnica|bolus|palito",
    "produto": r"reolog|produto|preenchedor|material|G'|tan delta",
    "natural": r"natural|movimento|l[aá]bio|nodula",
}

EXTRA_CORRECOES = [
    (r"\bSab[ae]r? ?[Mm]ais?\b", "Saiba mais"), (r"\bSaba ?[Mm]ais\b", "Saiba mais"),
    (r"\bSabama(?:is|i)\b", "Saiba mais"), (r"\bSaiba Mais\b", "Saiba mais"),
    (r"\bKissi\b", "Kiss"), (r"\bRestylane Kiss\b", "Restylane Kysse"),
    (r"\bDireto ao Ponto Express\b", "direto ao ponto, express"),
    (r"\bPreenchimento Labial Express\b", "preenchimento labial express"),
    (r"\bdelta mais alto\b", "tan delta mais alto"),
    (r"\bporquê\?", "por quê?"), (r"\bpreenchedores tem\b", "preenchedores têm"), (r"\bkysse\b", "Kysse"), (r"\bbelotero\b", "Belotero"),
]

NOMES_PLX = set(NOMES_PROPRIOS) | {"Belotero", "Kysse", "Intense", "PLX", "Saiba", "Dr.", "João", "Pithon",
                                   "Revanesse", "Restylane", "Kiss"}


def nome_proprio(t):
    base = t.split(" ")[0].strip(",.?!\"“”")
    return base in NOMES_PLX or (base.isupper() and len(base) > 1)


def rodar(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.stderr.write(r.stderr[-3000:])
        raise SystemExit(f"falhou: {' '.join(cmd[:6])}...")
    return r


# ---------------------------------------------------------------- análise visual

def rotular(ff, entrada):
    """Por 0,1 s: D = Dr. em quadro (camisa azul-marinho), m = giro de câmera, p = paciente/produto."""
    raw = subprocess.run([ff, "-v", "error", "-i", entrada, "-vf", "fps=10,scale=36:64", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, 64, 36, 3).astype(float)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    navy = ((b > r + 25) & (b > g + 5) & (r < 90) & (b > 50))[:, 28:, :].mean(axis=(1, 2))
    mot = np.r_[0, np.abs(np.diff(a, axis=0)).mean(axis=(1, 2, 3))]
    return ["D" if n > 0.25 else ("m" if m > 18 else "p") for n, m in zip(navy, mot)]


def suavizar(lab):
    """Tira rótulos isolados (< 0,4 s) e alarga o 'm' em 0,1 s para cada lado."""
    lab = list(lab)
    for _ in range(2):
        runs = runs_de(lab)
        for k, (a, b, c) in enumerate(runs):
            if b - a < 4 and 0 < k < len(runs) - 1:
                viz = runs[k - 1][2]
                for i in range(a, b):
                    lab[i] = viz
    out = list(lab)
    for i, c in enumerate(lab):
        if c == "m":
            for j in (i - 1, i + 1):
                if 0 <= j < len(lab):
                    out[j] = "m"
    return out


def runs_de(lab):
    runs, a = [], 0
    for i in range(1, len(lab) + 1):
        if i == len(lab) or lab[i] != lab[a]:
            runs.append((a, i, lab[a]))
            a = i
    return runs


# ---------------------------------------------------------------- texto

def corrigir_txt(t, extras=()):
    for p, n in list(CORRECOES) + EXTRA_CORRECOES + [tuple(x) for x in extras]:
        t = re.sub(p, n, t)
    return t


def palavras_de(trans):
    ws = []
    for s in trans:
        for w in s.get("words", []):
            txt = w["w"].strip()
            if txt:
                ws.append({"s": w["s"], "e": w["e"], "w": txt})
    return ws


def corrigir_palavras(ws, extras=()):
    """Aplica as correções no texto corrido e redistribui nas palavras (mantém o tempo de cada uma).
    Correção que junta/separa palavras ("Sabamais" -> "Saiba mais") vira uma palavra só com espaço."""
    out = []
    i = 0
    while i < len(ws):
        # tenta janelas de 3, 2, 1 palavras para correções de várias palavras
        feito = False
        for n in (3, 2):
            if i + n <= len(ws):
                bloco = " ".join(w["w"] for w in ws[i:i + n])
                novo = corrigir_txt(bloco, extras)
                if novo != bloco and len(novo.split()) != n:
                    out.append({"s": ws[i]["s"], "e": ws[i + n - 1]["e"], "w": novo})
                    i += n
                    feito = True
                    break
                if novo != bloco:
                    for k, t in enumerate(novo.split()):
                        out.append(dict(ws[i + k], w=t))
                    i += n
                    feito = True
                    break
        if not feito:
            out.append(dict(ws[i], w=corrigir_txt(ws[i]["w"], extras)))
            i += 1
    return out


def montar_blocos(ws, max_chars=17, max_pal=3):
    """Agrupa palavras em blocos curtos (1 a 3 palavras), quebrando em pontuação."""
    # "Saiba mais" nunca se separa: junta as duas palavras num token só
    juntos = []
    for w in ws:
        if juntos and w["w"].lower().startswith("mais") and juntos[-1]["w"].lower() == "saiba":
            juntos[-1] = dict(juntos[-1], e=w["e"], w="Saiba " + w["w"])
        else:
            juntos.append(dict(w, w="Saiba mais" + w["w"][10:] if w["w"].lower().startswith("saiba mais") else w["w"]))
    ws = juntos
    blocos, cur = [], []
    for k, w in enumerate(ws):
        cur.append(w)
        txt = " ".join(x["w"] for x in cur)
        prox = ws[k + 1] if k + 1 < len(ws) else None
        quebra = (w["w"][-1] in ".?!,;:" or len(cur) >= max_pal or
                  (prox and len(txt) + 1 + len(prox["w"]) > max_chars) or
                  (prox and prox["s"] - w["e"] > 0.45) or prox is None or
                  (prox and prox["w"][:1].isupper() and not nome_proprio(prox["w"])))
        if quebra:
            blocos.append(cur)
            cur = []
    return blocos


def limpar_palavra(t, primeira, ultima):
    t = t.replace("{", "(").replace("}", ")")
    if ultima:
        t = t.rstrip(".,;:")
    else:
        t = t.rstrip(".")   # ponto no meio do bloco some, vírgula fica
    if not nome_proprio(t):
        t = t[:1].lower() + t[1:]
    return t


# ---------------------------------------------------------------- cortes

def inicio_da_voz(db, limiar, passo, desde=0.0):
    """Primeiro quadro de voz sustentada (0,3 s com 70% acima do limiar), medido no áudio."""
    v = db > limiar
    n = int(0.3 / passo)
    for j in range(int(desde / passo), len(v) - n):
        if v[j] and v[j:j + n].mean() >= 0.7:
            return j * passo
    return desde


def calcular_manter(v, ws, db, limiar, passo, dur):
    """Cortes pelo áudio (Keila, 03/12: sem respiro no começo nem entre frases).
    Começa 0,04 s antes da voz; todo silêncio ou respiração > 0,22 s sai, deixando
    0,07 s depois da voz e 0,04 s antes da próxima. 'remover' tira erros e retomadas."""
    ini = v.get("inicio", max(0.0, inicio_da_voz(db, limiar, passo, max(0.0, ws[0]["s"] - 0.6)) - 0.04))
    fim = v.get("fim", min(dur, ws[-1]["e"] + 0.30))
    voz = db > (limiar + 4)            # respiração fica abaixo disso
    cortes, j, n = [], int(ini / passo), len(voz)
    while j < min(n, int(fim / passo)):
        if not voz[j]:
            k = j
            while k < n and not voz[k]:
                k += 1
            if (k - j) * passo > 0.22 and k < n:
                cortes.append([j * passo + 0.09, k * passo - 0.04])
            j = k
        else:
            j += 1
    cortes += v.get("remover", [])
    cortes.sort()
    manter, t = [], ini
    for c0, c1 in cortes:
        if c1 <= t or c0 >= fim:
            continue
        if c0 > t:
            manter.append([t, c0])
        t = max(t, c1)
    if t < fim:
        manter.append([t, fim])
    return [m for m in manter if m[1] - m[0] > 0.12]


# ---------------------------------------------------------------- pedaços de vídeo

def montar_pecas(v, manter, lab, ws, cfg):
    """Divide o tempo mantido em peças com modo visual: full (zoom), blur (giro), split (b-roll)."""
    rot = list(lab)
    for a, b, c in v.get("rotulos", []):
        for i in range(int(a * 10), min(len(rot), int(b * 10))):
            rot[i] = c

    def rotulo(t):
        return rot[min(len(rot) - 1, max(0, int(t * 10)))]

    corridas = runs_de(rot)

    def transicao(t):
        """Giro de câmera só vira transição com blur quando liga paciente/produto ao Dr. (ou volta)."""
        i = int(t * 10)
        for k, (a, b, c) in enumerate(corridas):
            if a <= i < b:
                antes = corridas[k - 1][2] if k else None
                depois = corridas[k + 1][2] if k + 1 < len(corridas) else None
                return antes != depois and None not in (antes, depois)
        return False

    splits = [list(s) for s in v.get("split", [])]
    if not splits and v.get("split_auto", True):
        splits = escolher_splits(v, manter, rot, ws, cfg)
    v["_splits"] = splits

    # pontos de quebra: rótulos, splits, inícios de frase (para o punch-in)
    quebras = set()
    for i in range(1, len(rot)):
        if rot[i] != rot[i - 1]:
            quebras.add(round(i / 10, 2))
    for a, b, _ in splits:
        quebras.update([a, b])
    frases = [w["s"] - 0.05 for k, w in enumerate(ws) if k and ws[k - 1]["w"][-1] in ".?!"]
    # respiros menores (vírgula ou pausa) também viram ponto de punch-in, espaçados >= 3,5 s
    cand = sorted(frases + [w["s"] - 0.04 for k, w in enumerate(ws) if k and
                            (ws[k - 1]["w"][-1] in ",;:" or w["s"] - ws[k - 1]["e"] > 0.18)])
    frases, ult = [], -9
    for c in cand:
        if c - ult >= 3.5:
            frases.append(c)
            ult = c
    pecas = []
    zoom_i = 0
    ultimo_zoom_t = -9
    for a, b in manter:
        pts = sorted(x for x in quebras if a + 0.2 < x < b - 0.2)
        # punch-in em início de frase, no máximo a cada 3 s
        for f in frases:
            if a + 1.0 < f < b - 1.0 and all(abs(f - p) > 1.0 for p in pts):
                pts.append(f)
        pts = sorted(pts)
        limites = [a] + pts + [b]
        # trecho longo sem troca de plano: divide no início de palavra mais perto do meio
        mudou = True
        while mudou:
            mudou = False
            for x0, x1 in zip(limites, limites[1:]):
                if x1 - x0 > 6.5:
                    alvo = (x0 + x1) / 2
                    cs = [w["s"] - 0.04 for w in ws if x0 + 2.5 < w["s"] < x1 - 2.5]
                    if cs:
                        limites = sorted(limites + [min(cs, key=lambda c: abs(c - alvo))])
                        mudou = True
                        break
        for x0, x1 in zip(limites, limites[1:]):
            meio = (x0 + x1) / 2
            sp = next((s for s in splits if s[0] <= meio < s[1]), None)
            r = rotulo(meio)
            if sp:
                modo, extra = "split", sp[2]
            elif r == "m" and transicao(meio):
                modo, extra = "blur", None
            else:
                modo, extra = "full", None
            if modo == "full":
                if x0 - ultimo_zoom_t >= 2.5 or x0 == a:
                    zoom_i += 1
                    ultimo_zoom_t = x0
                extra = (1.0, 1.13)[zoom_i % 2] if r == "D" else (1.0, 1.08)[zoom_i % 2]
            pecas.append({"a": x0, "b": x1, "modo": modo, "extra": extra, "rot": r})
    # junta peças vizinhas iguais e contíguas no bruto
    jun = []
    for p in pecas:
        if jun and jun[-1]["modo"] == p["modo"] and jun[-1]["extra"] == p["extra"] and abs(jun[-1]["b"] - p["a"]) < 1e-6:
            jun[-1]["b"] = p["b"]
        else:
            jun.append(dict(p))
    return jun


def escolher_splits(v, manter, rot, ws, cfg):
    """Até 2 janelas de tela dividida em trechos com o Dr. em quadro, puxadas por palavra-chave."""
    ini, fim = manter[0][0], manter[-1][1]
    usados, out = set(), []
    # frases do Dr.
    frases, cur = [], []
    for w in ws:
        cur.append(w)
        if w["w"][-1] in ".?!,":
            frases.append(cur)
            cur = []
    if cur:
        frases.append(cur)
    for fr in frases:
        a, b = fr[0]["s"] - 0.1, fr[-1]["e"] + 0.1
        txt = " ".join(w["w"] for w in fr)
        if a < ini + 4.5 or b > fim - 5.0 or b - a < 2.2:
            continue
        if any(rot[min(len(rot) - 1, int(t * 10))] != "D" for t in np.arange(a, b, 0.1)):
            continue
        if out and a - out[-1][1] < v.get("intervalo_split", 6):
            continue
        for chave, rx in PALAVRAS_SPLIT.items():
            if chave not in cfg["broll"] or chave in usados or cfg["broll"][chave][0] == v["id"]:
                continue
            # caixa de produto com marca só entra onde o Dr. já mostra os produtos (linha vermelha FEA 3)
            if chave == "produto" and v["id"] not in cfg.get("produto_permitido", []):
                continue
            if re.search(rx, txt, re.I):
                b = min(b, a + 5.5)
                out.append([round(a, 2), round(b, 2), chave])
                usados.add(chave)
                break
        if len(out) >= v.get("max_splits", 2):
            break
    return out


def render_peca(cfg, v, p, k, pasta, broll_pos):
    ff = cfg["ffmpeg"]
    entrada = os.path.join(cfg["brutos"], v["id"] + ".MOV")
    n = max(1, round((p["b"] - p["a"]) * FPS))
    p["n"] = n
    saida = os.path.join(pasta, f"p{k:03d}.mp4")
    base = ["-ss", f"{p['a']:.3f}", "-i", entrada]
    enc = ["-frames:v", str(n), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12",
           "-pix_fmt", "yuv420p", "-r", str(FPS)]
    if p["modo"] == "full":
        z = p["extra"]
        cy = v.get("cy", 0.40) if p["rot"] == "D" else 0.5
        if z == 1.0:
            vf = f"fps={FPS},scale={W}:{H}"
        else:
            cw, ch = round(W / z / 2) * 2, round(H / z / 2) * 2
            y = int(min(H - ch, max(0, cy * H - ch * cy)))
            vf = f"fps={FPS},scale={W}:{H},crop={cw}:{ch}:{(W - cw) // 2}:{y},scale={W}:{H}:flags=lanczos"
        cmd = [ff, "-y", "-v", "error"] + base + ["-vf", vf] + enc + [saida]
    elif p["modo"] == "blur":
        vf = (f"fps={FPS},scale={W}:{H},scale={int(W*1.1)}:{int(H*1.1)},crop={W}:{H},"
              f"gblur=sigma=28,eq=brightness=-0.05:saturation=1.15")
        cmd = [ff, "-y", "-v", "error"] + base + ["-vf", vf] + enc + [saida]
    else:  # split
        arq, b0, b1, by = cfg["broll"][p["extra"]][:4]
        etiqueta = cfg["broll"][p["extra"]][4] if len(cfg["broll"][p["extra"]]) > 4 else None
        dur = n / FPS
        pos = broll_pos.get(p["extra"], b0)
        disp = b1 - pos
        if disp < dur * 0.6:
            pos, disp = b0, b1 - b0
        fator = max(1.0, dur / disp)
        broll_pos[p["extra"]] = pos + dur / fator
        src = arq if os.path.isabs(arq) else os.path.join(cfg["brutos"], arq + ".MOV")
        ytop = int(by * H - 480)
        ytop = min(H - 960, max(0, ytop))
        ydr = v.get("split_dr_y", 330)
        fc = (f"[1:v]fps={FPS},scale={W}:{H},setpts={fator:.4f}*(PTS-STARTPTS),crop={W}:960:0:{ytop}[t];"
              f"[0:v]fps={FPS},scale={W}:{H},crop={W}:960:0:{ydr}[d];"
              f"[t][d]vstack=inputs=2,drawbox=x=0:y=957:w={W}:h=6:color=0xEF233C:t=fill[o0]")
        if etiqueta:
            fonte = os.path.join(cfg["fontes"], "Exo2-800.ttf").replace(":", "\\:")
            txt = etiqueta.replace("'", "\u2019").replace(":", "\\:")
            # etiqueta em pílula vermelha no canto do b-roll, entra com leve atraso
            fc += (f";[o0]drawtext=fontfile='{fonte}':text='{txt}':fontsize=58:fontcolor=0xFFF5F0:"
                   f"box=1:boxcolor=0xEF233C@0.95:boxborderw=22:x=60:y=800:"
                   f"alpha='min(1,max(0,(t-0.15)/0.25))'[o]")
        else:
            fc = fc.replace("[o0]", "[o]")
        cmd = [ff, "-y", "-v", "error"] + base + ["-ss", f"{pos:.3f}", "-i", src,
                                                  "-filter_complex", fc, "-map", "[o]"] + enc + [saida]
    rodar(cmd)
    return saida


# ---------------------------------------------------------------- ASS (headline + legenda)

def ts(t):
    t = max(0, t)
    h = int(t // 3600)
    m = int(t % 3600 // 60)
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def ass_cabecalho():
    return f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Leg,Exo 2 ExtraBold,100,&H00FFFFFF,&H00FFFFFF,{ASS_NAVY.strip('&')},&H96150E0E,0,0,0,0,100,100,0,0,1,8,3,5,40,40,0,1
Style: Head,Exo 2 ExtraBold,104,&H00FFFFFF,&H00FFFFFF,{ASS_NAVY.strip('&')},&H64150E0E,0,0,0,0,100,100,0,0,1,0,4,5,40,40,0,1
Style: Caixa,Exo 2 ExtraBold,10,&H00332420,&H00332420,&H00332420,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def headline_ass(texto, t_fim=4.0):
    """Headline em linhas ('|'), trecho entre {} em vermelho. Entra linha a linha subindo."""
    linhas = texto.split("|")
    lh = 112
    y0 = 470 - (len(linhas) - 1) * lh / 2
    ev = []
    # faixa escura suave atrás (desenho vetorial com blur)
    alt = int(y0 + len(linhas) * lh + 120)
    ev.append(f"Dialogue: 0,{ts(0)},{ts(t_fim)},Caixa,,0,0,0,,{{\\pos(0,0)\\an7\\bord0\\shad0\\blur70"
              f"\\1c&H150E0E&\\1a&H30&\\fad(200,300)\\p1}}m -100 -100 l 1180 -100 l 1180 {alt} l -100 {alt}{{\\p0}}")
    for i, ln in enumerate(linhas):
        y = y0 + i * lh
        corpo = re.sub(r"\{([^}]*)\}", lambda m: "{\\c" + ASS_VERM + "}" + m.group(1) + "{\\c&H00FFFFFF&}", ln)
        d = int(120 * i)
        ev.append(f"Dialogue: 2,{ts(0.05 + d / 1000)},{ts(t_fim)},Head,,0,0,0,,"
                  f"{{\\move(540,{y + 45:.0f},540,{y:.0f},0,380)\\fad(260,300)\\blur0.6}}{corpo}")
    return ev


def legendas_ass(blocos_out, splits_out):
    ev = []
    for k, bl in enumerate(blocos_out):
        ini = bl[0]["s"]
        prox = blocos_out[k + 1][0]["s"] if k + 1 < len(blocos_out) else bl[-1]["e"] + 0.4
        fim = min(prox, bl[-1]["e"] + 0.6)
        if fim - ini < 0.12:
            continue
        # qualquer pedaço do bloco na tela dividida: legenda no meio (na divisória), nunca no rosto
        y = 960 if any(min(fim, b) - max(ini, a) > 0.05 for a, b in splits_out) else 1330
        textos = [limpar_palavra(w["w"], i == 0, i == len(bl) - 1) for i, w in enumerate(bl)]
        for j, w in enumerate(bl):
            s = ini if j == 0 else w["s"]
            e = bl[j + 1]["s"] if j + 1 < len(bl) else fim
            if e - s < 0.04:
                continue
            partes = []
            for i, t in enumerate(textos):
                partes.append(("{\\c" + ASS_VERM + "}" + t + "{\\c&H00FFFFFF&}") if i == j else t)
            pop = "\\fscx88\\fscy88\\t(0,90,\\fscx100\\fscy100)" if j == 0 else ""
            ev.append(f"Dialogue: 1,{ts(s)},{ts(e)},Leg,,0,0,0,,{{\\pos(540,{y}){pop}}}" + " ".join(partes))
    return ev


# ---------------------------------------------------------------- logo e CTA

def logo_pt(cfg, destino, largura=760):
    """Logo PLX com o descritor em português (o arquivo da marca vem com 'Relleno Labial Express')."""
    from PIL import Image, ImageDraw, ImageFont
    im = Image.open(cfg["logo_claro"]).convert("RGBA")
    Wl, Hl = im.size
    a = np.array(im)
    a[int(Hl * 0.62):, int(Wl * 0.40):, 3] = 0     # tira "RELLENO LABIAL EXPRESS"
    im = Image.fromarray(a)
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(os.path.join(cfg["fontes"], "Exo2-500.ttf"), int(Hl * 0.135))
    x = int(Wl * 0.419)
    d.text((x, int(Hl * 0.665)), "PREENCHIMENTO", font=f, fill=CINZA_AZUL + (255,))
    d.text((x, int(Hl * 0.835)), "LABIAL EXPRESS", font=f, fill=CINZA_AZUL + (255,))
    bb = im.getbbox()
    im = im.crop(bb)
    im = im.resize((largura, int(im.height * largura / im.width)), Image.LANCZOS)
    im.save(destino)
    return destino


def logo_marca(cfg, destino, largura=210):
    """Só ícone + PLX (marca d'água pequena)."""
    from PIL import Image
    im = Image.open(cfg["logo_claro"]).convert("RGBA")
    Wl, Hl = im.size
    a = np.array(im)
    a[int(Hl * 0.62):, int(Wl * 0.40):, 3] = 0
    im = Image.fromarray(a).crop(Image.fromarray(a).getbbox())
    im = im.resize((largura, int(im.height * largura / im.width)), Image.LANCZOS)
    # opacidade 90%
    al = np.array(im)
    al[..., 3] = (al[..., 3] * 0.92).astype(np.uint8)
    Image.fromarray(al).save(destino)
    return destino


def gerar_cta(cfg, pasta, dur=5.0):
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
    ff = cfg["ffmpeg"]
    saida = os.path.join(pasta, "FEA-PLX-cta-5s.mp4")
    if os.path.exists(saida) and not cfg.get("refazer_cta"):
        return saida
    logo = Image.open(logo_pt(cfg, os.path.join(pasta, "logo_pt.png"), 760))
    fonte = ImageFont.truetype(os.path.join(cfg["fontes"], "Exo2-700.ttf"), 56)
    fonte_b = ImageFont.truetype(os.path.join(cfg["fontes"], "Exo2-800.ttf"), 56)
    # fundo: gradiente vertical + brilho vermelho atrás do logo
    yy = np.linspace(0, 1, H)[:, None]
    fundo = (np.array(NAVY_TOPO)[None, None, :] * (1 - yy[..., None]) + np.array(NAVY_BASE)[None, None, :] * yy[..., None])
    fundo = np.broadcast_to(fundo, (H, W, 3)).astype(np.float32)
    gx, gy = np.meshgrid(np.arange(W), np.arange(H))
    dist = np.sqrt(((gx - 540) / 620) ** 2 + ((gy - 820) / 520) ** 2)
    brilho = np.clip(1 - dist, 0, 1) ** 2
    frente = "Toque em "
    botao = "“Saiba mais”"
    texto_total = frente + botao
    pw, ph = 720, 118
    px, py = (W - pw) // 2, 1180
    tmp = os.path.join(pasta, "cta_frames")
    os.makedirs(tmp, exist_ok=True)
    n = int(dur * FPS)
    for i in range(n):
        t = i / FPS
        pulso = 0.22 + 0.06 * math.sin(t * 2 * math.pi / 2.2)
        img = fundo + brilho[..., None] * np.array(VERMELHO, np.float32)[None, None, :] * pulso
        quadro = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
        # logo: entra com escala e fade (0 a 0,6 s)
        k = min(1.0, t / 0.6)
        ease = 1 - (1 - k) ** 3
        esc = 0.86 + 0.14 * ease
        lw, lh = int(logo.width * esc), int(logo.height * esc)
        lg = logo.resize((lw, lh), Image.LANCZOS)
        if ease < 1:
            al = np.array(lg)
            al[..., 3] = (al[..., 3] * ease).astype(np.uint8)
            lg = Image.fromarray(al)
        quadro.alpha_composite(lg, ((W - lw) // 2, 820 - lh // 2 - int(30 * (1 - ease))))
        # botão: abre na horizontal de 0,8 a 1,1 s
        if t >= 0.8:
            kb = min(1.0, (t - 0.8) / 0.3)
            eb = 1 - (1 - kb) ** 3
            bate = 1.0
            for tp in (3.3, 4.3):        # pulso de "toque"
                if tp <= t < tp + 0.3:
                    bate = 1 - 0.05 * math.sin((t - tp) / 0.3 * math.pi)
            bw, bh = int(pw * eb * bate), int(ph * bate)
            if bw > ph // 2:
                cam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                dd = ImageDraw.Draw(cam)
                sx = (W - bw) // 2
                sy = py + (ph - bh) // 2
                # sombra
                sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                ImageDraw.Draw(sombra).rounded_rectangle([sx, sy + 10, sx + bw, sy + bh + 10], radius=bh // 2,
                                                         fill=(0, 0, 0, 110))
                sombra = sombra.filter(ImageFilter.GaussianBlur(14))
                quadro.alpha_composite(sombra)
                dd.rounded_rectangle([sx, sy, sx + bw, sy + bh], radius=bh // 2, fill=CREME + (255,))
                # texto digitando a partir de 1,15 s (~16 caracteres por segundo)
                if t >= 1.15:
                    nch = min(len(texto_total), int((t - 1.15) * 16) + 1)
                    vis = texto_total[:nch]
                    tw = dd.textlength(frente, font=fonte) + dd.textlength(botao, font=fonte_b)
                    x = (W - tw) / 2
                    ty = sy + bh / 2
                    a1 = vis[:len(frente)]
                    a2 = vis[len(frente):]
                    dd.text((x, ty), a1, font=fonte, fill=VERMELHO + (255,), anchor="lm")
                    x2 = x + dd.textlength(frente, font=fonte)
                    if a2:
                        dd.text((x2, ty), a2, font=fonte_b, fill=VERMELHO + (255,), anchor="lm")
                    xc = x2 + dd.textlength(a2, font=fonte_b) if a2 else x + dd.textlength(a1, font=fonte)
                    if nch < len(texto_total) or int(t * 2.4) % 2 == 0:
                        dd.rectangle([xc + 4, ty - 30, xc + 9, ty + 30], fill=VERMELHO + (255,))
                quadro.alpha_composite(cam)
        quadro.convert("RGB").save(os.path.join(tmp, f"{i:04d}.png"))
    rodar([ff, "-y", "-v", "error", "-framerate", str(FPS), "-i", os.path.join(tmp, "%04d.png"),
           "-f", "lavfi", "-t", f"{dur}", "-i", "anullsrc=r=48000:cl=stereo",
           "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS),
           "-c:a", "aac", "-b:a", "192k", "-shortest", saida])
    return saida


# ---------------------------------------------------------------- vídeo

def montar_trilha_sfx(cfg, pasta, pecas, total, dur_cta=5.0):
    """Trilha original bem baixa + efeitos sonoros, numa faixa só (48 kHz estéreo).
    Keila 04/12: "trilha baixinha no fundo, não é para colocar alta" e efeitos sonoros.
    Trilha a cerca de -30 dB da voz durante a fala; sobe um pouco no CTA (sem voz)."""
    import wave as _w
    som = cfg["som"]

    def ler(nome):
        w = _w.open(os.path.join(som, nome))
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
        return a.reshape(-1, 2)

    sr = 48000
    n = int((total + dur_cta) * sr) + sr
    mix = np.zeros((n, 2))
    tr = ler("trilha.wav")
    m = min(n, len(tr))
    ganho = np.full(m, 10 ** (cfg.get("trilha_db", -31) / 20))
    i_cta = int(total * sr)
    if i_cta < m:  # no CTA a trilha sobe para -22 dB em 0,4 s e some no fim
        rampa = np.clip((np.arange(m - i_cta)) / (0.4 * sr), 0, 1)
        ganho[i_cta:] = ganho[i_cta:] * (1 - rampa) + 10 ** (-22 / 20) * rampa
        fim = np.clip((total + dur_cta - np.arange(i_cta, m) / sr) / 1.2, 0, 1)
        ganho[i_cta:] *= fim
    mix[:m] += tr[:m] * ganho[:, None]

    def por(nome, t, db):
        x = ler(nome) * 10 ** (db / 20)
        i = int(t * sr)
        if 0 <= i < n:
            k = min(len(x), n - i)
            mix[i:i + k] += x[:k]

    por("pop.wav", 0.12, -20)                       # headline entra
    t = 0.0
    anterior = None
    for p in pecas:
        d = p["n"] / FPS
        if p["modo"] == "blur" and anterior != "blur":
            por("whoosh.wav", max(0, t - 0.15), -21)  # giro de câmera
        if p["modo"] == "split" and anterior != "split":
            por("whoosh.wav", max(0, t - 0.2), -23)   # abre a tela dividida
            por("pop.wav", t + 0.15, -26)             # etiqueta do b-roll
        if p["modo"] == "full" and anterior == "split":
            por("whoosh.wav", max(0, t - 0.2), -26)   # fecha a tela dividida
        anterior = p["modo"]
        t += d
    # CTA: impacto na entrada, whoosh na pílula, tecla por caractere, pop nos pulsos
    por("impacto.wav", total, -16)
    por("whoosh.wav", total + 0.6, -24)
    texto = 'Toque em "Saiba mais"'
    for k, c in enumerate(texto):
        if c != " ":
            por("tecla.wav", total + 1.15 + k / 16, -27)
    for tp in (3.3, 4.3):
        por("pop.wav", total + tp, -27)
    mix = np.clip(mix, -1, 1)
    saida = os.path.join(pasta, "trilha_sfx.wav")
    with _w.open(saida, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    return saida


def processar(cfg, v, previa=False):
    ff = cfg["ffmpeg"]
    entrada = os.path.join(cfg["brutos"], v["id"] + ".MOV")
    pasta = os.path.join(cfg["saida"], "trab", v["id"])
    os.makedirs(pasta, exist_ok=True)
    trans = json.load(open(os.path.join(cfg["transcricoes"], v["id"] + ".json"), encoding="utf-8"))
    brutas = palavras_de(trans)
    # trechos com retomada: o Whisper corrido "limpa" a repetição e estica a palavra; ali vale a
    # transcrição frase a frase (mais literal), para a legenda casar com o corte
    if v.get("trocar_palavras") and cfg.get("transcricoes_frases"):
        fr = json.load(open(os.path.join(cfg["transcricoes_frases"], v["id"] + ".json"), encoding="utf-8"))
        for a, b in v["trocar_palavras"]:
            brutas = [w for w in brutas if not a <= w["s"] < b] + [w for w in palavras_de(fr) if a <= w["s"] < b]
        brutas.sort(key=lambda w: w["s"])
    ws = corrigir_palavras(brutas, v.get("correcoes", []))
    ws = [w for w in ws if not any(a <= (w["s"] + w["e"]) / 2 < b for a, b in v.get("remover_legenda", []))]
    db, limiar, passo = perfil_voz(ff, entrada)
    dur = len(db) * passo
    lab = suavizar(rotular(ff, entrada))
    manter = calcular_manter(v, ws, db, limiar, passo, dur)
    pecas = montar_pecas(v, manter, lab, ws, cfg)

    # mapa bruto -> saída (por quadros inteiros)
    t_out, mapa = 0.0, []
    for p in pecas:
        n = max(1, round((p["b"] - p["a"]) * FPS))
        mapa.append((p["a"], p["b"], t_out, n / FPS))
        t_out += n / FPS
    total = t_out

    def para_saida(t):
        for a, b, o, d in mapa:
            if a - 1e-6 <= t <= b + 1e-6:
                return o + min(d, t - a)
        return None

    # palavras na linha do tempo final
    wo = []
    for w in ws:
        s, e = para_saida(w["s"]), para_saida(w["e"])
        if s is None and e is None:
            continue
        if s is None:
            s = e - 0.15
        if e is None:
            e = s + 0.2
        wo.append(dict(w, s=s, e=max(e, s + 0.08)))
    # janelas de tela dividida na linha do tempo final, direto das peças montadas
    # (o início do split pode cair numa pausa cortada; aí para_saida dava None e a legenda
    # ficava em cima do rosto do Dr., Keila 04/12)
    splits_out = []
    for p, (a, b, o, d) in zip(pecas, mapa):
        if p["modo"] == "split":
            if splits_out and abs(splits_out[-1][1] - o) < 1e-3:
                splits_out[-1] = (splits_out[-1][0], o + d)
            else:
                splits_out.append((o, o + d))

    ass = os.path.join(pasta, "leg.ass")
    with open(ass, "w", encoding="utf-8") as f:
        f.write(ass_cabecalho())
        f.write("\n".join(headline_ass(v["headline"], v.get("headline_fim", 4.0)) +
                          legendas_ass(montar_blocos(wo), splits_out)) + "\n")
    json.dump({"manter": manter, "pecas": pecas, "splits": v["_splits"], "duracao": total},
              open(os.path.join(pasta, "plano.json"), "w"), indent=1)
    if previa == "plano":
        return pasta

    # peças de vídeo
    broll_pos = {}
    lista = os.path.join(pasta, "lista.txt")
    with open(lista, "w") as f:
        for k, p in enumerate(pecas):
            f.write(f"file '{render_peca(cfg, v, p, k, pasta, broll_pos)}'\n")
    video = os.path.join(pasta, "video.mp4")
    rodar([ff, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", video])

    # áudio: mesmos trechos, com fade de 8 ms em cada emenda
    partes, fc = [], []
    for k, p in enumerate(pecas):
        d = p["n"] / FPS
        fc.append(f"[0:a]atrim={p['a']:.4f}:{p['a'] + d:.4f},asetpts=PTS-STARTPTS,"
                  f"afade=t=in:d=0.008,afade=t=out:st={max(0, d - 0.008):.4f}:d=0.008[a{k}]")
        partes.append(f"[a{k}]")
    fc.append("".join(partes) + f"concat=n={len(partes)}:v=0:a=1,aresample=48000[a]")
    audio = os.path.join(pasta, "audio.wav")
    fcs = os.path.join(pasta, "audio.fc")
    open(fcs, "w").write(";\n".join(fc))
    rodar([ff, "-y", "-v", "error", "-i", entrada, "-/filter_complex", fcs, "-map", "[a]",
           "-ac", "2", audio])

    # passada final: legenda + headline + marca + CTA
    cta = gerar_cta(cfg, os.path.join(cfg["saida"], "trab"))
    marca = os.path.join(cfg["saida"], "trab", "marca.png")
    if not os.path.exists(marca):
        logo_marca(cfg, marca)
    os.makedirs(cfg["saida"], exist_ok=True)
    saida = os.path.join(cfg["saida"], v["nome"] + ".mp4")
    fontes = cfg["fontes"]
    assp = ass.replace(":", "\\:").replace("'", "\\'")
    fc = (f"[0:v]ass='{assp}':fontsdir='{fontes}'[v1];"
          f"[2:v]format=rgba[lg];[v1][lg]overlay=x=(W-w)/2:y=150:shortest=1[v2];"
          f"[v2]format=yuv420p,setsar=1[vm];"
          f"[3:v]setsar=1,format=yuv420p[vc];[3:a]aformat=sample_rates=48000:channel_layouts=stereo[ac];"
          f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo[am];"
          f"[vm][am][vc][ac]concat=n=2:v=1:a=1[vo][av];"
          f"[4:a]aformat=sample_rates=48000:channel_layouts=stereo[ts];"
          f"[av][ts]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[ao]")
    q = ["-preset", "veryfast", "-crf", "23"] if previa else ["-preset", "slow", "-crf", "18"]
    trilha = montar_trilha_sfx(cfg, pasta, pecas, total)
    rodar([ff, "-y", "-v", "error", "-i", video, "-i", audio, "-loop", "1", "-i", marca, "-i", cta, "-i", trilha,
           "-filter_complex", fc, "-map", "[vo]", "-map", "[ao]", "-c:v", "libx264"] + q +
          ["-profile:v", "high", "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k",
           "-ar", "48000", "-movflags", "+faststart", "-t", f"{total + 5.0:.3f}", saida])
    print(f"OK {v['id']} -> {saida} ({total:.1f} s + CTA 5 s)")
    return saida


def main():
    args = sys.argv[1:]
    cfg = json.load(open(args[0], encoding="utf-8"))
    so = []
    if "--so" in args:
        i = args.index("--so")
        so = [x for x in args[i + 1:] if not x.startswith("--")]
    previa = "plano" if "--plano" in args else ("--previa" in args)
    if "--so-cta" in args:
        cfg["refazer_cta"] = True
        print(gerar_cta(cfg, os.path.join(cfg["saida"], "trab")))
        return
    for v in cfg["videos"]:
        if so and v["id"] not in so:
            continue
        processar(cfg, v, previa)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""FEA: Reels de antes e depois com "cascata" de comentários no gancho.

Modelo de referência: vídeo enviado pela Keila em 03/12/2026 (15h17). Estrutura:
  1. ANTES: imagem ou trecho do dia do procedimento, com os comentários
     "cadê o resultado?" aparecendo um a um por cima (cerca de 0,35 s cada).
  2. Transição em clarão branco.
  3. DEPOIS: trecho do retorno, com o áudio original.

Os cartões de comentário são redesenhados (não são print), no estilo do
Instagram, e por padrão ANONIMIZADOS: avatar vira círculo cinza com a inicial
e o @ fica parcialmente oculto (ex.: dra_p•••••). Motivo: os autores são, na
maioria, profissionais de saúde e potenciais alunos; expor nome e foto para
rebater em público é risco ético e de imagem. Para mostrar o @ inteiro, usar
"anonimizar": false no projeto (decisão da Keila e do Dr. João).

Uso:
    python3 fea_antes_depois.py projeto.json [--previa]

projeto.json:
{
  "ffmpeg": "ffmpeg",
  "saida": "out/FEA-antes-depois-caso-01.mp4",
  "antes": {"arquivo": "raw/D0.MOV", "inicio": 0.0, "fim": 3.0},   # ou "imagem": "d0.jpg", "duracao": 3.0
  "depois": {"arquivo": "raw/RET.MOV", "inicio": 2.5, "fim": 25.7},
  "comentarios": [
    {"usuario": "dra_pauliriamariz", "tempo": "4 h", "texto": "Posta os resultados...", "curtidas": 213}
  ],
  "intervalo": 0.35,          # s entre um comentário e o próximo
  "anonimizar": true,
  "titulo_depois": "Retorno, 15 dias depois"   # opcional, cartela nos 2 s iniciais do depois
}
"""
import json
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
FONTE = "/usr/share/fonts/opentype/inter/Inter-Regular.otf"
FONTE_B = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
FONTE_TIT = os.environ.get("FEA_FONTE_TITULO", "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf")


def anonimizar_usuario(u):
    vis = 5 if len(u) > 8 else 3
    return u[:vis] + "•" * min(6, max(3, len(u) - vis))


def quebrar(draw, texto, fonte, largura):
    linhas, atual = [], ""
    for p in texto.split():
        teste = (atual + " " + p).strip()
        if draw.textlength(teste, font=fonte) <= largura:
            atual = teste
        else:
            if atual:
                linhas.append(atual)
            atual = p
    if atual:
        linhas.append(atual)
    return linhas


def cartao(c, anon, largura=900, escala=1.0):
    """Desenha um cartão de comentário (PNG RGBA) no estilo do Instagram."""
    s = escala
    f_user = ImageFont.truetype(FONTE_B, int(30 * s))
    f_meta = ImageFont.truetype(FONTE, int(28 * s))
    f_txt = ImageFont.truetype(FONTE, int(36 * s))
    f_resp = ImageFont.truetype(FONTE_B, int(27 * s))
    pad, av = int(28 * s), int(76 * s)
    x_txt = pad + av + int(22 * s)
    larg_txt = largura - x_txt - pad - (int(70 * s) if c.get("curtidas") else 0)
    tmp = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    linhas = quebrar(tmp, c["texto"], f_txt, larg_txt)
    lh = int(46 * s)
    alt = pad + int(40 * s) + lh * len(linhas) + int(50 * s) + pad
    img = Image.new("RGBA", (largura, alt), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, largura - 1, alt - 1], radius=int(10 * s), fill=(255, 255, 255, 250))
    usuario = anonimizar_usuario(c["usuario"]) if anon else c["usuario"]
    # avatar: círculo cinza com a inicial (nunca a foto real)
    d.ellipse([pad, pad, pad + av, pad + av], fill=(205, 205, 212))
    ini = c["usuario"].lstrip("_.")[:1].upper()
    d.text((pad + av / 2, pad + av / 2), ini, font=f_user, fill=(255, 255, 255), anchor="mm")
    y = pad
    d.text((x_txt, y), usuario, font=f_user, fill=(20, 20, 20))
    if c.get("tempo"):
        d.text((x_txt + d.textlength(usuario, font=f_user) + 14 * s, y + 2 * s), c["tempo"], font=f_meta, fill=(140, 140, 150))
    y += int(40 * s)
    for ln in linhas:
        d.text((x_txt, y), ln, font=f_txt, fill=(20, 20, 20))
        y += lh
    d.text((x_txt, y + int(10 * s)), "Responder", font=f_resp, fill=(140, 140, 150))
    if c.get("curtidas"):
        cx = largura - pad - int(22 * s)
        d.text((cx, pad + int(40 * s)), "♡", font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", int(40 * s)),
               fill=(120, 120, 130), anchor="mm")
        d.text((cx, pad + int(86 * s)), str(c["curtidas"]), font=f_meta, fill=(120, 120, 130), anchor="mm")
    return img


def cartela(texto):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(FONTE_TIT, 96)
    linhas = quebrar(d, texto, f, W - 160)
    y = H / 2 - len(linhas) * 52
    for ln in linhas:
        d.text((W / 2, y), ln, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
        y += 104
    return img


def montar(cfg, previa=False):
    ff = cfg.get("ffmpeg", "ffmpeg")
    anon = cfg.get("anonimizar", True)
    passo = cfg.get("intervalo", 0.35)
    tmpd = tempfile.mkdtemp(prefix="fea_ad_")
    coms = cfg["comentarios"]
    # posições em cascata, alternando levemente a margem, como no modelo;
    # se não couberem todos na tela, reduz a escala dos cartões (nunca sobrepõe)
    topo, base, gap = 150, H - 120, 30
    escala = 1.0
    while True:
        ims = []
        for c in coms:
            larg = int((900 if len(c["texto"]) > 40 else 820) * escala)
            ims.append(cartao(c, anon, largura=larg, escala=escala))
        total = sum(im.height for im in ims) + gap * (len(ims) - 1)
        if total <= base - topo or escala < 0.6:
            break
        escala *= 0.92
    y, pos, pngs = topo + max(0, (base - topo - total) // 3), [], []
    for i, im in enumerate(ims):
        x = 60 if i % 2 else (W - im.width - 60)
        p = os.path.join(tmpd, f"c{i}.png")
        im.save(p)
        pngs.append(p)
        pos.append((x, y))
        y += im.height + gap
    a, dps = cfg["antes"], cfg["depois"]
    dur_antes = a.get("duracao") or (a["fim"] - a["inicio"])
    dur_antes = max(dur_antes, passo * len(coms) + 1.2)
    scale = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps=30"
    ins, filt = [], []
    if "imagem" in a:
        ins += ["-loop", "1", "-t", f"{dur_antes}", "-i", a["imagem"]]
        filt.append(f"[0:v]{scale},trim=0:{dur_antes},setpts=PTS-STARTPTS[a0]")
    else:
        # congela o último quadro se o trecho for mais curto que a cascata
        ins += ["-ss", str(a["inicio"]), "-t", str(a["fim"] - a["inicio"]), "-i", a["arquivo"]]
        filt.append(f"[0:v]{scale},tpad=stop_mode=clone:stop_duration={dur_antes},trim=0:{dur_antes},setpts=PTS-STARTPTS[a0]")
    ins += ["-ss", str(dps["inicio"]), "-t", str(dps["fim"] - dps["inicio"]), "-i", dps["arquivo"]]
    for p in pngs:
        ins += ["-i", p]
    ultimo = "a0"
    for i, (x, yy) in enumerate(pos):
        t0 = 0.25 + i * passo
        filt.append(f"[{ultimo}][{i + 2}:v]overlay={x}:{yy}:enable='gte(t,{t0:.2f})'[a{i + 1}]")
        ultimo = f"a{i + 1}"
    # clarão: branco nos 0,25 s finais do antes e nos 0,35 s iniciais do depois
    filt.append(f"[{ultimo}]fade=t=out:st={dur_antes - 0.25:.2f}:d=0.25:color=white[av]")
    filt.append(f"[1:v]{scale},fade=t=in:st=0:d=0.35:color=white[dv0]")
    dv = "dv0"
    if cfg.get("titulo_depois"):
        cp = os.path.join(tmpd, "cartela.png")
        cartela(cfg["titulo_depois"]).save(cp)
        ins += ["-i", cp]
        filt.append(f"[dv0][{len(pngs) + 2}:v]overlay=0:0:enable='between(t,0.3,2.3)'[dv1]")
        dv = "dv1"
    # áudio: silêncio no antes (o modelo não tem fala no gancho), original no depois
    filt.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{dur_antes}[sa]")
    filt.append("[1:a]aresample=48000,aformat=channel_layouts=stereo[da]")
    filt.append(f"[av][sa][{dv}][da]concat=n=2:v=1:a=1[vo][ao]")
    saida = cfg["saida"]
    if previa:
        saida = saida.replace(".mp4", "-previa.mp4")
    os.makedirs(os.path.dirname(saida) or ".", exist_ok=True)
    vq = ["-crf", "28", "-preset", "veryfast", "-vf", "scale=720:1280"] if previa else ["-crf", "18", "-preset", "medium"]
    cmd = [ff, "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(filt), "-map", "[vo]", "-map", "[ao]",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", *vq, "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", saida]
    if previa:
        # -vf não combina com -filter_complex: aplica a escala no fim do grafo
        cmd = [x for x in cmd]
        i = cmd.index("-vf")
        del cmd[i:i + 2]
        fc = cmd.index("-filter_complex") + 1
        cmd[fc] = cmd[fc].replace("[vo][ao]", "[vo0][ao]") + ";[vo0]scale=720:1280[vo]"
    subprocess.run(cmd, check=True)
    return saida


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cfg = json.load(open(sys.argv[1]))
    print(montar(cfg, previa="--previa" in sys.argv))

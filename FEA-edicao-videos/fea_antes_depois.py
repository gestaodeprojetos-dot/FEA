#!/usr/bin/env python3
"""FEA: Reels de antes e depois com "cascata" de comentários no gancho.

Abertura padrão ("abertura": "lado_a_lado", desde 10/12/2026, pedido do Dr. João):
  antes e retorno JUNTOS desde o 1º quadro (antes em cima, retorno embaixo),
  comentários entrando um por vez numa faixa roxa no alto, depois clarão e o
  vídeo do retorno com o Dr. Duração da abertura: 0,2 + 0,5 s por comentário + 0,9 s.

Abertura antiga ("abertura": "cascata"), modelo enviado pela Keila em 03/12/2026 (15h17):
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
  "abertura": "lado_a_lado",  # ou "cascata" (antes sozinho e o resultado só depois do clarão)
  "intervalo": 0.5,           # s entre um comentário e o próximo (0.35 na cascata)
  "anonimizar": true,
  "titulo_depois": "Retorno, 15 dias depois",  # opcional, cartela nos 2 s iniciais do depois
  "trilha": true,             # trilha e efeitos sintetizados (fea_trilha.py), sem direito autoral
  "volume_trilha": 0.9,
  "comparativo": {"duracao": 3.0, "antes_t": 0.0, "depois_t": 3.5}   # false para tirar o quadro final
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
    lado = cfg.get("abertura", "lado_a_lado") == "lado_a_lado"
    if lado:
        passo = cfg.get("intervalo", 0.5)
    # posições em cascata, alternando levemente a margem, como no modelo;
    # se não couberem todos na tela, reduz a escala dos cartões (nunca sobrepõe)
    topo, base, gap = 150, H - 120, 30
    if lado:
        return montar_lado(cfg, previa, tmpd, anon, passo)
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
    dur_antes = max(dur_antes, passo * len(coms) + 1.8)   # cascata + riser
    dur_depois = dps["fim"] - dps["inicio"]
    comp = cfg.get("comparativo", {})
    dur_comp = comp.get("duracao", 3.0) if comp is not False else 0
    scale = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps=30"
    fa = int(dur_antes * 30)
    ins, filt = [], []
    if "imagem" in a:
        ins += ["-loop", "1", "-t", f"{dur_antes}", "-i", a["imagem"]]
        filt.append(f"[0:v]{scale},trim=0:{dur_antes},setpts=PTS-STARTPTS[a00]")
    else:
        # congela o último quadro se o trecho for mais curto que a cascata
        ins += ["-ss", str(a["inicio"]), "-t", str(a["fim"] - a["inicio"]), "-i", a["arquivo"]]
        filt.append(f"[0:v]{scale},tpad=stop_mode=clone:stop_duration={dur_antes},trim=0:{dur_antes},setpts=PTS-STARTPTS[a00]")
    # aproximação lenta (8%) durante a tensão; sem mexer em cor nem luz (CFM 2.336, art. 14, II, f)
    filt.append(f"[a00]zoompan=z='1+0.08*on/{fa}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps=30[a0]")
    ins += ["-ss", str(dps["inicio"]), "-t", str(dur_depois), "-i", dps["arquivo"]]
    base_png = 2
    for p in pngs:
        ins += ["-loop", "1", "-t", f"{dur_antes}", "-i", p]
    ultimo = "a0"
    tempos_pop = []
    for i, (x, yy) in enumerate(pos):
        t0 = 0.25 + i * passo
        tempos_pop.append(t0)
        k = base_png + i
        # cartão entra subindo 40 px e aparecendo em 0,15 s
        filt.append(f"[{k}:v]format=rgba,fade=t=in:st={t0:.2f}:d=0.15:alpha=1[c{i}]")
        filt.append(f"[{ultimo}][c{i}]overlay=x={x}:y='{yy}+40*max(0,1-(t-{t0:.2f})/0.15)':"
                    f"enable='gte(t,{t0:.2f})'[a{i + 1}]")
        ultimo = f"a{i + 1}"
    # clarão: branco nos 0,25 s finais do antes e nos 0,35 s iniciais do depois
    filt.append(f"[{ultimo}]fade=t=out:st={dur_antes - 0.25:.2f}:d=0.25:color=white,setsar=1[av]")
    return _depois_e_audio(cfg, previa, tmpd, ins, filt, base_png + len(pngs), dur_antes, tempos_pop)


FAIXA = 340   # altura da faixa roxa dos comentários na abertura lado a lado


def montar_lado(cfg, previa, tmpd, anon, passo):
    """Abertura lado a lado: antes e retorno juntos desde o 1º quadro (pedido do Dr. João,
    10/12/2026: "já mostrar o antes e depois juntos", o resultado não pode demorar).
    Os comentários entram um por vez na faixa roxa do alto, sem cobrir o rosto."""
    ff = cfg.get("ffmpeg", "ffmpeg")
    a, dps = cfg["antes"], cfg["depois"]
    comp = cfg.get("comparativo") or {}
    coms = cfg["comentarios"]
    dur_depois = dps["fim"] - dps["inicio"]
    split = os.path.join(tmpd, "abertura.png")
    comparativo(ff, a, dps, comp, split, tmpd, topo=FAIXA)
    # cada cartão: largura cheia da faixa, escala reduzida até caber na altura
    pngs, pos = [], []
    for i, c in enumerate(coms):
        esc = 1.0
        while True:
            im = cartao(c, anon, largura=int(1000 * min(1, esc + 0.08)), escala=esc)
            if im.height <= FAIXA - 50 or esc < 0.55:
                break
            esc *= 0.93
        pth = os.path.join(tmpd, f"c{i}.png")
        im.save(pth)
        pngs.append(pth)
        pos.append(((W - im.width) // 2, (FAIXA - im.height) // 2))
    dur_antes = cfg.get("duracao_abertura") or (0.2 + passo * len(coms) + 0.9)
    fa = int(dur_antes * 30)
    ins = ["-loop", "1", "-t", f"{dur_antes}", "-i", split,
           "-ss", str(dps["inicio"]), "-t", str(dur_depois), "-i", dps["arquivo"]]
    # aproximação leve (4%) para não parecer foto parada; sem mexer em cor nem luz
    filt = [f"[0:v]scale={W}:{H},setsar=1,fps=30,zoompan=z='1+0.04*on/{fa}':x='iw/2-(iw/zoom/2)':"
            f"y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps=30[a0]"]
    ultimo, tempos_pop = "a0", []
    for i, (x, yy) in enumerate(pos):
        t0 = 0.2 + i * passo
        t1 = t0 + passo if i < len(pos) - 1 else dur_antes
        tempos_pop.append(t0)
        ins += ["-loop", "1", "-t", f"{dur_antes}", "-i", pngs[i]]
        # cartão salta (escala 0,85 para 1 em 0,12 s) e fica até o próximo entrar
        filt.append(f"[{2 + i}:v]format=rgba,fade=t=in:st={t0:.2f}:d=0.08:alpha=1[c{i}]")
        filt.append(f"[{ultimo}][c{i}]overlay=x={x}:y='{yy}+24*max(0,1-(t-{t0:.2f})/0.12)':"
                    f"enable='between(t,{t0:.2f},{t1:.2f})'[a{i + 1}]")
        ultimo = f"a{i + 1}"
    filt.append(f"[{ultimo}]fade=t=out:st={dur_antes - 0.2:.2f}:d=0.2:color=white,setsar=1[av]")
    return _depois_e_audio(cfg, previa, tmpd, ins, filt, 2 + len(pngs), dur_antes, tempos_pop)


def _depois_e_audio(cfg, previa, tmpd, ins, filt, prox, dur_antes, tempos_pop):
    """Parte comum: retorno com soco e tremor, cartela, comparativo final, trilha e codificação.
    Espera o antes pronto em [av] e o vídeo do retorno como entrada 1."""
    ff = cfg.get("ffmpeg", "ffmpeg")
    a, dps = cfg["antes"], cfg["depois"]
    dur_depois = dps["fim"] - dps["inicio"]
    comp = cfg.get("comparativo", {})
    dur_comp = comp.get("duracao", 3.0) if comp is not False else 0
    scale = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps=30"
    # depois: "soco" de aproximação (15% para 0% em 0,4 s) e tremor junto com o boom
    filt.append(f"[1:v]{scale},zoompan=z='if(lt(on,12),1.15-0.0125*on,1)':x='iw/2-(iw/zoom/2)':"
                f"y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps=30,scale={W + 48}:{H + 84},"
                f"crop={W}:{H}:x='24+if(lt(t,0.45),18*sin(t*75)*(1-t/0.45),0)':"
                f"y='42+if(lt(t,0.45),14*cos(t*90)*(1-t/0.45),0)',"
                f"fade=t=in:st=0:d=0.35:color=white,setsar=1[dv0]")
    dv = "dv0"
    if cfg.get("titulo_depois"):
        cp = os.path.join(tmpd, "cartela.png")
        cartela(cfg["titulo_depois"]).save(cp)
        ins += ["-loop", "1", "-t", f"{dur_depois}", "-i", cp]
        filt.append(f"[{prox}:v]format=rgba,fade=t=in:st=0.4:d=0.3:alpha=1,fade=t=out:st=2.4:d=0.4:alpha=1[ct]")
        filt.append(f"[dv0][ct]overlay=0:0:enable='between(t,0.4,2.8)',setsar=1[dv1]")
        dv = "dv1"
        prox += 1
    # comparativo final: antes em cima, retorno embaixo, quadros sem tratamento
    segs_v = ["[av]", f"[{dv}]"]
    if dur_comp:
        cpng = os.path.join(tmpd, "comparativo.png")
        comparativo(ff, a, dps, comp, cpng, tmpd)
        ins += ["-loop", "1", "-t", f"{dur_comp}", "-i", cpng]
        filt.append(f"[{prox}:v]scale={W}:{H},setsar=1,fps=30,fade=t=in:st=0:d=0.3[cv]")
        segs_v.append("[cv]")
        prox += 1
    total = dur_antes + dur_depois + dur_comp
    # áudio: voz original só no depois; trilha sintetizada por baixo, abaixando quando o Dr. fala
    filt.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{dur_antes}[sa]")
    filt.append(f"[1:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={dur_depois + dur_comp}[da]")
    filt.append("[sa][da]concat=n=2:v=0:a=1,asplit=2[voz][vozsc]")
    if cfg.get("trilha", True):
        from fea_trilha import gerar
        wav = os.path.join(tmpd, "trilha.wav")
        gerar(wav, dur_antes, dur_depois + dur_comp, tempos_pop)
        ins += ["-i", wav]
        filt.append(f"[{prox}:a]volume={cfg.get('volume_trilha', 0.9)}[mus]")
        filt.append("[mus][vozsc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=350[musd]")
        filt.append(f"[voz][musd]amix=inputs=2:normalize=0,alimiter=limit=0.95,atrim=0:{total}[ao]")
    else:
        filt.append("[vozsc]anullsink;[voz]anull[ao]")
    filt.append(f"{''.join(segs_v)}concat=n={len(segs_v)}:v=1:a=0[vo0]")
    filt.append("[vo0]scale=720:1280[vo]" if previa else "[vo0]null[vo]")
    saida = cfg["saida"]
    if previa:
        saida = saida.replace(".mp4", "-previa.mp4")
    os.makedirs(os.path.dirname(saida) or ".", exist_ok=True)
    vq = ["-crf", "28", "-preset", "veryfast"] if previa else ["-crf", "18", "-preset", "medium"]
    cmd = [ff, "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(filt), "-map", "[vo]", "-map", "[ao]",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", *vq, "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", saida]
    subprocess.run(cmd, check=True)
    return saida


def quadro(ff, arquivo, t, destino):
    subprocess.run([ff, "-y", "-loglevel", "error", "-ss", str(t), "-i", arquivo, "-frames:v", "1", destino], check=True)
    return Image.open(destino).convert("RGB")


def comparativo(ff, a, dps, comp, destino, tmpd, topo=0):
    """Antes em cima, retorno embaixo, mesmo recorte e sem nenhum ajuste de imagem.
    topo > 0 reserva uma faixa roxa no alto (abertura lado a lado, onde entram os comentários)."""
    if "imagem" in a:
        im_a = Image.open(a["imagem"]).convert("RGB")
    else:
        im_a = quadro(ff, a["arquivo"], comp.get("antes_t", a["inicio"]), os.path.join(tmpd, "qa.png"))
    im_d = quadro(ff, dps["arquivo"], comp.get("depois_t", dps["inicio"] + 1.0), os.path.join(tmpd, "qd.png"))
    tela = Image.new("RGB", (W, H), (91, 69, 153) if topo else (10, 10, 14))
    meia = (H - topo) // 2
    for i, im in enumerate((im_a, im_d)):
        r = max(W / im.width, meia / im.height)
        im = im.resize((int(im.width * r + 0.5), int(im.height * r + 0.5)))
        cx, cy = (im.width - W) // 2, int((im.height - meia) * comp.get("foco_y", 0.35))
        tela.paste(im.crop((cx, cy, cx + W, cy + meia)), (0, topo + i * meia))
    d = ImageDraw.Draw(tela)
    f = ImageFont.truetype(FONTE_TIT, 64)
    rotulos = (comp.get("rotulo_antes", "Antes"), comp.get("rotulo_depois", "Retorno"))
    for i, txt in enumerate(rotulos):
        d.text((48, topo + i * meia + 40), txt, font=f, fill=(255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
    d.rectangle([0, topo + meia - 3, W, topo + meia + 3], fill=(255, 255, 255))
    tela.save(destino)
    return destino

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cfg = json.load(open(sys.argv[1]))
    print(montar(cfg, previa="--previa" in sys.argv))

#!/usr/bin/env python3
"""FEA: tela dividida "Antes" (em cima) x "Depois" (embaixo) sobre um vídeo já editado.

Pedido da Keila (21/12/2026): o "antes" pequeno no canto não dá para ver; mostrar grande, em tela
dividida. Fluxo:
  1. renderizar o vídeo com fea_editar_video.py SEM legenda (remover_legenda [[0,999]]) -> limpo.mp4
  2. gerar o .ass com --so-legenda no projeto com legenda -> leg.ass
  3. python3 fea_tela_dividida.py config.json

config.json:
{
  "limpo": "limpo.mp4", "ass": "leg.ass", "saida": "final.mp4", "fontsdir": ".../fonts",
  "ffmpeg": "...",
  "rotulo_baixo": "15 dias depois",
  "janelas": [
    {"ini": 3.0, "fim": 5.3, "antes": "foto.jpg", "antes_y": 0.15,
     "depois": "video", "video_y": 500},                      # embaixo: o próprio vídeo, recorte y
    {"ini": 26.7, "fim": 28.7, "antes": "a.jpg", "antes_y": 0.1,
     "depois": "d.jpg", "depois_y": 0.1}                      # embaixo: outra foto
  ]
}
antes_y / depois_y: posição do recorte (0 = topo, 1 = base) da foto redimensionada para 1080 de largura.
Painéis 1080x954 em cima e embaixo (faixa branca de 12 px no meio). Durante as janelas, as legendas
sobem para a linha da divisão (y 970/1015) para não tapar o rosto.
"""
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps

try:
    import pillow_heif
    pillow_heif.register_heif_opener()
except ImportError:
    pass

ROXO = (0, 0, 0, 235)  # rótulo preto (Keila, 21/12/2026: "não quero roxo")
PH = 1020  # altura de cada painel (sobrepostos 120 px, transição esfumaçada)
FADE = 160  # degradê na base do painel de cima (Keila, 21/12/2026: sem linha branca no meio)
Y_BAIXO = 1920 - PH


def pill(txt, fonte):
    font = ImageFont.truetype(fonte, 46)
    w = int(font.getlength(txt)) + 56
    h = 78
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=39, fill=ROXO)
    d.text((w / 2, h / 2), txt, font=font, fill="white", anchor="mm")
    return im


def painel_foto(caminho, frac_y, rotulo, fonte, pos_rotulo, saida, zoom=1.0):
    im = ImageOps.exif_transpose(Image.open(caminho)).convert("RGBA")
    esc = 1080 / im.width
    im = im.resize((1080, round(im.height * esc)), Image.LANCZOS)
    y = round((im.height - PH) * frac_y) if im.height > PH else 0
    if zoom < 1:
        # rosto grande demais para o painel: afasta a foto e preenche as laterais com ela desfocada
        from PIL import ImageFilter
        fundo = im.crop((0, y, 1080, y + PH)).filter(ImageFilter.GaussianBlur(40))
        pq = im.resize((round(1080 * zoom), round(im.height * zoom)), Image.LANCZOS)
        yz = max(0, min(round(y * zoom), pq.height - PH)) if pq.height > PH else 0
        pq = pq.crop((0, yz, pq.width, yz + PH))
        fundo.alpha_composite(pq, ((1080 - pq.width) // 2, 0))
        im = fundo
    else:
        im = im.crop((0, y, 1080, y + PH))
    if pos_rotulo == "topo":
        a = im.getchannel("A")
        for yy in range(PH - FADE, PH):
            v = int(255 * (PH - yy) / FADE)
            a.paste(v, (0, yy, 1080, yy + 1))
        im.putalpha(a)
    if rotulo:
        p = pill(rotulo, fonte)
        im.alpha_composite(p, (40, 40) if pos_rotulo == "topo" else (40, PH - 40 - p.height))
    im.save(saida)


def ts(s):
    h, m, x = s.split(":")
    return int(h) * 3600 + int(m) * 60 + float(x)


def main():
    cfg = json.load(open(sys.argv[1]))
    base = os.path.dirname(os.path.abspath(sys.argv[1]))
    tmp = os.path.join(base, "_tela")
    os.makedirs(tmp, exist_ok=True)
    fonte = os.path.join(cfg["fontsdir"], "Montserrat-ExtraBold.ttf")
    rot_cima = cfg.get("rotulo_cima", "Antes")
    rot_baixo = cfg.get("rotulo_baixo", "Depois")
    jan = cfg["janelas"]

    # legendas na linha da divisão durante as janelas
    linhas = open(cfg["ass"]).read().split("\n")
    out = []
    for l in linhas:
        if l.startswith("Dialogue: 0,"):
            st = ts(l.split(",")[1])
            if any(j["ini"] - 0.01 <= st < j["fim"] for j in jan):
                l = re.sub(r"\\pos\(540,(\d+)\)", lambda m: "\\pos(540,%d)" % (int(m.group(1)) - 545), l)
        out.append(l)
    ass2 = os.path.join(tmp, "leg_split.ass")
    open(ass2, "w").write("\n".join(out))

    entradas = ["-i", cfg["limpo"]]
    filtros = []
    n_in = 1
    # rótulo do painel de baixo quando ele é vídeo
    lab = os.path.join(tmp, "lab_baixo.png")
    pill(rot_baixo, fonte).save(lab)
    entradas += ["-loop", "1", "-i", lab]
    i_lab = n_in
    n_in += 1
    nv = sum(1 for j in jan if j["depois"] == "video")
    filtros.append(f"[0:v]split={nv + 1}[base]" + "".join(f"[v{k}]" for k in range(nv)))
    filtros.append("color=c=black:s=1080x1920:r=30[cv0]")
    mask = os.path.join(tmp, "mascara.png")
    m = Image.new("L", (1080, PH), 255)
    for yy in range(PH - FADE, PH):
        m.paste(int(255 * (PH - yy) / FADE), (0, yy, 1080, yy + 1))
    m.save(mask)
    atual = "cv0"
    k_v = 0
    for idx, j in enumerate(jan):
        en = f"between(t,{j['ini']},{j['fim']})"
        if j["antes"].lower().endswith((".mov", ".mp4")):
            # vídeo no painel de cima (Keila, 21/12/2026: "se tiver vídeo é melhor"); sem áudio
            dur = j["fim"] - j["ini"]
            entradas += ["-ss", str(j.get("antes_ss", 0)), "-t", f"{dur:.3f}", "-i", j["antes"]]
            iv = n_in
            n_in += 1
            labc = os.path.join(tmp, "lab_cima.png")
            pill(rot_cima, fonte).save(labc)
            entradas += ["-loop", "1", "-i", labc]
            filtros.append(f"[{iv}:v]scale=1080:1920,setsar=1,fps=30,crop=1080:{PH}:0:{j.get('antes_vy', 480)},"
                           f"setpts=PTS-STARTPTS+{j['ini']}/TB[tv{idx}]")
            filtros.append(f"[tv{idx}][{n_in}:v]overlay=40:40:shortest=1,format=rgba[tvo{idx}]")
            n_in += 1
            entradas += ["-loop", "1", "-i", mask]
            filtros.append(f"[{n_in}:v]format=gray[mk{idx}];[tvo{idx}][mk{idx}]alphamerge=shortest=1[tvl{idx}]")
            n_in += 1
            top_ref = f"[tvl{idx}]"
        else:
            top = os.path.join(tmp, f"cima{idx}.png")
            painel_foto(j["antes"], j.get("antes_y", 0.15), rot_cima, fonte, "topo", top, j.get("antes_zoom", 1.0))
            entradas += ["-loop", "1", "-i", top]
            top_ref = f"[{n_in}:v]"
            n_in += 1
        if j["depois"] == "video":
            z = j.get("video_zoom", 1.0)
            if z < 1:
                # afasta o vídeo (rosto inteiro no painel), laterais com o próprio vídeo desfocado
                vy = j.get("video_y", 480)
                filtros.append(f"[v{k_v}]split[za{idx}][zb{idx}];"
                               f"[za{idx}]crop=1080:{PH}:0:{min(vy, 1920 - PH)},boxblur=30:2[zf{idx}];"
                               f"[zb{idx}]scale={round(1080 * z / 2) * 2}:-2,crop=iw:{PH}:0:{round(vy * z)}[zp{idx}];"
                               f"[zf{idx}][zp{idx}]overlay=(W-w)/2:0[b{idx}]")
            else:
                filtros.append(f"[v{k_v}]crop=1080:{PH}:0:{j.get('video_y', 480)}[b{idx}]")
            filtros.append(f"[b{idx}][{i_lab}:v]overlay=40:{PH - 40 - 78}[bl{idx}]")
            filtros.append(f"[{atual}][bl{idx}]overlay=0:{Y_BAIXO}:enable='{en}'[c{idx}a]")
            k_v += 1
        else:
            bot = os.path.join(tmp, f"baixo{idx}.png")
            painel_foto(j["depois"], j.get("depois_y", 0.15), rot_baixo, fonte, "base", bot)
            entradas += ["-loop", "1", "-i", bot]
            filtros.append(f"[{atual}][{n_in}:v]overlay=0:{Y_BAIXO}:enable='{en}'[c{idx}a]")
            n_in += 1
        filtros.append(f"[c{idx}a]{top_ref}overlay=0:0:eof_action=pass:enable='{en}'[c{idx}]")
        atual = f"c{idx}"
    tudo = "+".join(f"between(t,{j['ini']},{j['fim']})" for j in jan)
    filtros.append(f"[base][{atual}]overlay=0:0:shortest=1:enable='{tudo}',"
                   f"subtitles={ass2}:fontsdir={cfg['fontsdir']}[v]")
    cmd = [cfg.get("ffmpeg", "ffmpeg"), "-loglevel", "error", "-y"] + entradas + [
        "-filter_complex", ";".join(filtros), "-map", "[v]", "-map", "0:a",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "copy", "-movflags", "+faststart", "-t", str(cfg.get("duracao", 9999)), cfg["saida"]]
    subprocess.run(cmd, check=True)
    print("OK:", cfg["saida"])


if __name__ == "__main__":
    main()

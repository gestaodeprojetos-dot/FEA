"""Imagens de API de bônus (1080x1080) com a capa real do produto como protagonista, em mockup desenhado
(notebook ou card com sombra). Nunca IA generativa: só capas e slides reais do Drive.
Uso: PYTHONPATH=scripts/criativos python3 fea_api_bonus_mockup.py capa.png tipo(notebook|card) "frase do bônus" "nome do produto" saida.png [crop x0,y0,x1,y1 ou -] [logo_oficial.png largura]
Logo oficial do curso (Keila 03/12/2026): pegar na planilha [FEA] Identidade Visuais, pasta "3. ID Produto"; entra abaixo do mockup. Só quando o bônus é um curso com marca própria: trilha ou módulo (ex.: Anatomia em Cadáveres, trilha da IFF/FEP/Combo, não é a FEAnatomy) fica sem logo."""
import sys, os
import fea_est_base as EB
from PIL import Image, ImageDraw, ImageFilter
EB.LOGO = Image.open(os.path.join(EB.D, '..', 'fd', 'ref', 'logo_feb.png')).convert('RGBA')
from fea_est_base import F, G, WH, base, corner, logo, draw_rich, rich_h

def sombra(img, box, r, blur=38, alpha=170, dy=24):
    s = Image.new('L', img.size, 0); ImageDraw.Draw(s).rounded_rectangle((box[0], box[1] + dy, box[2], box[3] + dy), r, fill=alpha)
    s = s.filter(ImageFilter.GaussianBlur(blur)); img.paste(Image.new('RGB', img.size, (0, 0, 0)), (0, 0), s)

def brilho(img, box, cor=G, blur=70, alpha=90):
    s = Image.new('L', img.size, 0); ImageDraw.Draw(s).rounded_rectangle(box, 30, fill=alpha)
    s = s.filter(ImageFilter.GaussianBlur(blur)); img.paste(Image.new('RGB', img.size, cor), (0, 0), s)

def arredondar(im, r):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.size[0] - 1, im.size[1] - 1), r, fill=255); return m

def notebook(img, capa, cx, top, w):
    d = ImageDraw.Draw(img); bz = int(w * 0.03); sw = w - 2 * bz; sh = int(sw * 9 / 16)
    h = sh + 2 * bz; x0 = cx - w // 2
    brilho(img, (x0 + 40, top + 40, x0 + w - 40, top + h)); sombra(img, (x0, top, x0 + w, top + h + 30), 22)
    d.rounded_rectangle((x0, top, x0 + w, top + h), 22, fill=(24, 26, 28), outline=(70, 74, 78), width=3)
    c = capa.convert('RGB').resize((sw, sh), Image.LANCZOS); img.paste(c, (x0 + bz, top + bz))
    d.ellipse((cx - 5, top + bz // 2 - 5, cx + 5, top + bz // 2 + 5), fill=(50, 54, 58))
    bw = int(w * 1.16); by = top + h; bh = int(w * 0.045)  # base do notebook
    d.polygon([(cx - w // 2, by), (cx + w // 2, by), (cx + bw // 2, by + bh), (cx - bw // 2, by + bh)], fill=(150, 154, 158))
    d.rounded_rectangle((cx - bw // 2, by + bh - 4, cx + bw // 2, by + bh + 10), 6, fill=(110, 114, 118))
    d.rounded_rectangle((cx - w // 10, by, cx + w // 10, by + bh // 2), 6, fill=(120, 124, 128))
    return by + bh + 10

def card(img, capa, cx, top, h, r=22):
    c = capa.convert('RGB'); w = int(h * c.size[0] / c.size[1]); c = c.resize((w, h), Image.LANCZOS)
    x0 = cx - w // 2; brilho(img, (x0 + 30, top + 30, x0 + w - 30, top + h - 10)); sombra(img, (x0, top, x0 + w, top + h), r)
    img.paste(c, (x0, top), arredondar(c, r))
    ImageDraw.Draw(img).rounded_rectangle((x0, top, x0 + w, top + h), r, outline=(255, 255, 255, 60), width=2)
    return top + h

if __name__ == '__main__':
    capa, tipo, frase, nome, out = sys.argv[1:6]
    cap = Image.open(capa)
    if len(sys.argv) > 6 and sys.argv[6] != '-': cap = cap.crop(tuple(map(int, sys.argv[6].split(','))))
    lg = None
    if len(sys.argv) > 8:
        lg = Image.open(sys.argv[7]).convert('RGBA'); lg = lg.crop(lg.getbbox()); lw = int(sys.argv[8]); lg = lg.resize((lw, int(lw * lg.size[1] / lg.size[0])), Image.LANCZOS)
    W = H = 1080; img = base(W, H); corner(img); logo(img, 210, W // 2, 48, anchor='c')
    y = 168
    seg = [(frase, G, 'ExtraBold')]; draw_rich(img, seg, W // 2, y, 27, 1000, align='c', lh=1.2); y += rich_h(seg, 27, 1000, 1.2) + 26
    ch = 560 - (lg.size[1] + 30 if lg else 0)
    fim = notebook(img, cap, W // 2, int(y), 760) if tipo == 'notebook' else card(img, cap, W // 2, int(y), ch)
    y = fim + 34
    if lg: img.paste(lg, (W // 2 - lg.size[0] // 2, int(y)), lg); y += lg.size[1] + 30
    for ln in nome.split('|'):  # '|' quebra a linha do nome onde fica mais equilibrado
        seg = [(ln, WH, 'ExtraBold')]; y = draw_rich(img, seg, W // 2, y, 44, 1000, align='c', lh=1.15)
    y += 14
    seg = [('Na sua inscrição na ', WH, 'Regular'), ('Formação Especialista em Botox,', G, 'SemiBold')]
    y = draw_rich(img, seg, W // 2, y, 26, 1000, align='c', lh=1.3)
    seg = [('com 1 ano de acesso.', WH, 'Regular')]
    draw_rich(img, seg, W // 2, y, 26, 1000, align='c', lh=1.3)
    img.save(out); print(out, 'fim do texto em', int(y + rich_h(seg, 26, 900, 1.3)))

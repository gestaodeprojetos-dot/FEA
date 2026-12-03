"""QR code do checkout para o slide da Masterclass em Toxina (layout da arte 'QR - Pesquisa da Live - MTB').
Uso: python3 fea_qr_checkout_mtb.py URL logo_mtb.png fonte_Montserrat.ttf saida.png"""
import sys, qrcode
from PIL import Image, ImageDraw, ImageFont
url, logo, fonte, out = sys.argv[1:5]
W, H = 1806, 886
im = Image.new('RGB', (W, H))
px = im.load()
for x in range(W):  # degradê verde escuro para preto, como a arte de referência
    for y in range(0, H, 1):
        t = min(1, (x / W) * 0.8 + (y / H) * 0.3)
        px[x, y] = (int(8 * (1 - t) + 12 * t), int(57 * (1 - t) + 14 * t), int(43 * (1 - t) + 16 * t))
d = ImageDraw.Draw(im)
d.rounded_rectangle((114, 99, 821, 806), radius=40, fill='white')
q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0, box_size=20)
q.add_data(url); q.make(fit=True)
qi = q.make_image(fill_color='black', back_color='white').convert('RGB').resize((608, 608), Image.NEAREST)
im.paste(qi, (163, 148))
lg = Image.open(logo).convert('RGBA'); lw = 560; lg = lg.resize((lw, int(lg.size[1] * lw / lg.size[0])), Image.LANCZOS)
im.paste(lg, (950, 120), lg)
def f(s, w):
    ft = ImageFont.truetype(fonte, s); ft.set_variation_by_axes([w]); return ft
d.text((950, 392), 'APONTE A CÂMERA DO CELULAR', font=f(34, 600), fill=(0, 211, 96), anchor='lm')
y = 455
for ln in ('GARANTA SUA', 'VAGA NA FEB'):
    d.text((950, y), ln, font=f(92, 800), fill='white'); y += 112
d.text((950, y + 20), '12x de R$ 99,50 ou R$ 997 à vista', font=f(38, 500), fill=(220, 220, 220))
im.save(out)

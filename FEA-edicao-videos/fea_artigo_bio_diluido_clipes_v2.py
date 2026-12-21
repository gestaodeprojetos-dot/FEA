#!/usr/bin/env python3
"""FEA: clipes v2 do "Bioestimulador puro ou diluído" (figuras do artigo em cartão). Uso: PASTA FFMPEG FONTES"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "FEA-skill-edicao-noticia", "fea-edicao-noticia", "scripts"))
import fea_artigo_lib as A
from PIL import Image
P, F, FT = sys.argv[1], sys.argv[2], sys.argv[3]
A.configurar(ffmpeg=F, saida=f"{P}/prod2")
fb = f"{FT}/Sora-700.ttf"
i = Image.open(f"{P}/f6a.png")
A.cartao("k_f6a", i.crop((0, 0, i.width, int(i.height * 0.82))), 8, "Diluição x volumização x colágeno", fb)
i = Image.open(f"{P}/f6b.png")
A.cartao("k_f6b", i.crop((0, 30, i.width, int(i.height * 0.85))), 8, "Mais diluição, mais colágeno", fb)
i = Image.open(f"{P}/f7.png")
A.cartao("k_f7", i.crop((0, 45, i.width, i.height - 50)), 8, "Oclusão vascular: o risco", fb)
A.cheia("k_oclusao", f"{P}/g_oclusao.png", 8)        # FEA_X0=560 fea_grafico_reologia.py (Fig. 8, valores aprox.)

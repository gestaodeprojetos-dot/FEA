#!/usr/bin/env python3
"""FEA: clipes v2 do vídeo "Nódulos de bioestimulador" (Gabi, 09/12/2026: "as imagens ficaram feias, dá uma
caprichada"): figuras do artigo em cartão (fea_artigo_lib.cartao) e ilustração das partículas.
Uso: python3 fea_artigo_nodulos_caha_clipes_v2.py PASTA FFMPEG FONTES"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "FEA-skill-edicao-noticia", "fea-edicao-noticia", "scripts"))
import fea_artigo_lib as A
from PIL import Image
P, F, FT = sys.argv[1], sys.argv[2], sys.argv[3]
A.configurar(ffmpeg=F, saida=f"{P}/prod2")
fb = f"{FT}/Sora-700.ttf"
pg = lambda n: A.pagina(f"{P}/hi/p-{n:02d}.png")
p2, p3, p4 = pg(2), pg(3), pg(4)
ref = "McCarthy et al., 2024"
A.cartao("k_fig2", p3.crop((972, 222, 1650, 452)), 8, "Acúmulo x dispersão", fb)
A.cartao("k_capsula", p3.crop((972, 222, 1285, 452)), 6, "Acúmulo: cápsula = nódulo", fb)
A.cartao("k_dispersao", p3.crop((1290, 222, 1650, 452)), 6, "Dispersão: rede de colágeno", fb)
A.cartao("k_fig3", p4.crop((925, 140, 1660, 1130)), 8, "Massagem reduz o nódulo", fb)
A.cheia("k_part", f"{P}/part.png", 8)
A.cheia("k_part_plla", f"{P}/part_plla.png", 8)
A.cheia("k_massagem", f"{P}/g_massagem.png", 8)

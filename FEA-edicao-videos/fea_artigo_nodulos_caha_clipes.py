#!/usr/bin/env python3
"""FEA: clipes do artigo "A Structured Approach for Treating CaHA Focal Accumulations"
(McCarthy et al., Aesthet Surg J 2024, CC BY). Uso: python3 fea_artigo_nodulos_caha_clipes.py PASTA FFMPEG"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "FEA-skill-edicao-noticia", "fea-edicao-noticia", "scripts"))
import fea_artigo_lib as A
P, F = sys.argv[1], sys.argv[2]
A.configurar(ffmpeg=F, saida=f"{P}/prod")
pg = lambda n: A.pagina(f"{P}/hi/p-{n:02d}.png")
p1, p2, p3, p4, p5 = pg(1), pg(2), pg(3), pg(4), pg(5)
A.cheia("v_pescoco", f"{P}/fig4a.png", 5)                    # nódulos no pescoço (Fig. 4A)
A.inteira("v_fig1", p2.crop((945, 120, 1700, 1015)), 6)                     # exemplos de acúmulo focal (Fig. 1)
A.inteira("v_capsula", p3.crop((950, 140, 1700, 460)), 8)                    # nódulo encapsulado x dispersão (Fig. 2)
A.cheia("v_capsula_zoom", f"{P}/fig2z.png", 5)
A.cheia("v_dispersao_zoom", f"{P}/fig2d.png", 6)
A.inteira("v_fig3", p4.crop((945, 120, 1690, 1155)), 8)                     # massagem e diluição reduzem o nódulo
A.scroll("s_titulo", p1.crop((60, 0, 1760, 1700)), 150, 330, 6)
r = A.realce(p1, [(150, 1368, 1370, 1412)]).crop((100, 200, 1720, 2000))
A.scroll("s_conclusao", r, 120, 360, 7)

#!/usr/bin/env python3
"""FEA: clipes do vídeo de artigo da hialuronidase (Yin et al., J Cosmet Dermatol 2026, CC BY).
Uso: python3 fea_artigo_hialuronidase_clipes.py PASTA_HIAL FFMPEG"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "FEA-skill-edicao-noticia", "fea-edicao-noticia", "scripts"))
import fea_artigo_lib as A
P, F = sys.argv[1], sys.argv[2]
A.configurar(ffmpeg=F, saida=f"{P}/prod")
pg = lambda n: A.pagina(f"{P}/hi/p-{n}.png")
p1, p2, p4, p6, p7 = pg(1), pg(2), pg(4), pg(6), pg(7)
# título e resumo: resultado e conclusão em destaque
A.scroll("s_titulo", p1.crop((60, 0, 1760, 1700)), 120, 330, 6)
r = A.realce(p1, [(155, 1220, 1665, 1308), (155, 1340, 1665, 1466)]).crop((100, 400, 1720, 1900))
A.scroll("s_resumo", r, 300, 520, 6)
# figuras: desenho do estudo (Fig. 1), histologia (Fig. 3 e 4), colágeno "ns" (Fig. 7)
A.inteira("v_fig1", p2.crop((330, 1270, 1430, 2140)), 6)
A.inteira("v_fig3", p4.crop((110, 930, 940, 1680)), 6)
A.faixa("v_fig4", p4.crop((110, 1760, 1750, 2180)), 6)
A.inteira("v_fig7", p6.crop((120, 90, 900, 1170)), 6)
# conclusão do artigo
c = A.realce(p7, [(130, 160, 895, 420)]).crop((100, 60, 940, 1300))
A.scroll("s_conclusao", c, 0, 120, 6)

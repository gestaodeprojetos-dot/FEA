#!/usr/bin/env python3
"""FEA: clipes do Pithon avalia Revanesse Kiss (telas do app Reology Map). Uso: python3 ... PASTA FFMPEG"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "FEA-skill-edicao-noticia", "fea-edicao-noticia", "scripts"))
import fea_artigo_lib as A
P, F = sys.argv[1], sys.argv[2]
A.configurar(ffmpeg=F, saida=f"{P}/prod")
k, c, r = A.pagina(f"{P}/T20.png"), A.pagina(f"{P}/T80.png"), A.pagina(f"{P}/T150.png")
A.inteira("v_app", k.crop((390, 360, 2880, 1700)), 8)                                  # página do Kiss Lido
A.faixa("v_numeros", A.realce(k, [(420, 1340, 1460, 1620)]).crop((400, 1320, 2500, 1650)), 8)   # G', G'', tan delta
A.faixa("v_tabela", c.crop((360, 830, 2860, 1650)), 8)
A.faixa("v_tabela_g", A.realce(c, [(370, 980, 2850, 1140)]).crop((360, 830, 2860, 1650)), 10)     # linha do G'
A.faixa("v_tabela_tan", A.realce(c, [(370, 1325, 2850, 1475)]).crop((360, 830, 2860, 1650)), 12) # linha do tan delta
A.inteira("v_radar", r.crop((1700, 420, 2760, 1290)), 12)

#!/usr/bin/env python3
"""FEA: clipes do Pithon avalia Art Filler Universal e Lips (tabela do estudo reológico, 0,7 Hz, e gráficos em português).
Uso: python3 fea_pithon_avalia_artfiller_clipes.py PASTA FFMPEG FONTES
PASTA tem T20.png (quadro da gravação de tela com a tabela) e caixa_univ.png / caixa_lips.png (recortes do bruto,
o Dr. segura a caixa: não há foto oficial usada)."""
import sys, os, json, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "FEA-skill-edicao-noticia", "fea-edicao-noticia", "scripts"))
import fea_artigo_lib as A
from PIL import Image
P, F, FT = sys.argv[1], sys.argv[2], sys.argv[3]
A.configurar(ffmpeg=F, saida=f"{P}/prod")
AQUI = os.path.dirname(os.path.abspath(__file__))
os.environ.setdefault("FEA_MD", "240")

def barras(nome, tit, sub, dados, casas=2, h=150):
    env = dict(os.environ, FEA_H=str(h))
    if h < 150: env.update(FEA_Y0="235", FEA_GAP="18")
    subprocess.run(["python3", f"{AQUI}/fea_grafico_reologia.py", FT, f"{P}/{nome}.png", tit, sub, json.dumps(dados), str(casas)], check=True, env=env)
    A.cheia(nome, f"{P}/{nome}.png", 8)

# tabela: linhas da tabela T20 (y em px do quadro 2940x1912)
t = A.pagina(f"{P}/T20.png")
LIN = {"fine": 880, "lips": 964, "soft": 1048, "univ": 1132, "vol": 1216}
def caixa(k): return (70, LIN[k] - 44, 2900, LIN[k] + 44)
A.faixa("u_tabela", A.realce(t, [caixa("univ")]).crop((60, 250, 2920, 1300)), 10)
A.faixa("l_tabela", A.realce(t, [caixa("lips"), caixa("soft")]).crop((60, 250, 2920, 1300)), 10)

# Universal
barras("u_linha", "G' da linha Art Filler", "Medido a 0,7 Hz, em Pa", [["Universal", 155.06], ["Fine Lines", 66.12], ["Lips Soft", 144.10], ["Lips", 197.98], ["Volume", 433.04]], 2, 105)
barras("u_tan", "Tan delta", "Maior tan delta: espalha mais no tecido", [["Universal", 0.31], ["Lips", 0.18], ["Volume", 0.14]])
A.cartao("u_caixa", Image.open(f"{P}/caixa_univ.png"), 6, "Art Filler Universal", f"{FT}/Sora-700.ttf")

# Lips x Lips Soft
barras("l_g", "G' (volumização)", "Medido a 0,7 Hz, em Pa", [["Lips", 197.98], ["Lips Soft", 144.10]])
barras("l_tan", "Tan delta", "Maior tan delta: espalha mais no tecido", [["Lips", 0.18], ["Lips Soft", 0.30]])
barras("l_eta", "Viscosidade complexa", "Quanto o gel fica no ponto, em Pa·s", [["Lips", 43.50], ["Lips Soft", 32.52]])
barras("l_linha", "G' da linha Art Filler", "Medido a 0,7 Hz, em Pa", [["Lips", 197.98], ["Fine Lines", 66.12], ["Lips Soft", 144.10], ["Universal", 155.06], ["Volume", 433.04]], 2, 105)
A.cartao("l_caixa", Image.open(f"{P}/caixa_lips.png"), 6, "Art Filler Lips", f"{FT}/Sora-700.ttf")

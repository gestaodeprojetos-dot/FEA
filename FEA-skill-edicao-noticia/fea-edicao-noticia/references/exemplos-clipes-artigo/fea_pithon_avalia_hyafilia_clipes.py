#!/usr/bin/env python3
"""FEA: clipes do Pithon avalia Hyafilia S (valores da tela do Reology Map filmada no bruto, linha S/M/V Plus Lido).
Uso: python3 fea_pithon_avalia_hyafilia_clipes.py PASTA FFMPEG FONTES   (PASTA tem a foto oficial do produto)"""
import sys, os, json, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "FEA-skill-edicao-noticia", "fea-edicao-noticia", "scripts"))
import fea_artigo_lib as A
from PIL import Image
P, F, FT = sys.argv[1], sys.argv[2], sys.argv[3]
A.configurar(ffmpeg=F, saida=f"{P}/prod")
AQUI = os.path.dirname(os.path.abspath(__file__))
os.environ.setdefault("FEA_MD", "240")

def barras(nome, tit, sub, dados, casas=2):
    subprocess.run(["python3", f"{AQUI}/fea_grafico_reologia.py", FT, f"{P}/{nome}.png", tit, sub, json.dumps(dados), str(casas)], check=True)
    A.cheia(nome, f"{P}/{nome}.png", 8)

barras("g_g3", "G' (volumização)", "Linha Hyafilia Plus Lido, 0,7 Hz, em Pa", [["Hyafilia S", 283.77], ["Hyafilia M", 526.31], ["Hyafilia V", 840.54]])
barras("g_tan3", "Tan delta", "Maior tan delta: espalha mais no tecido", [["Hyafilia S", 0.21], ["Hyafilia M", 0.16], ["Hyafilia V", 0.15]])
barras("g_eta3", "Viscosidade complexa", "Quanto o gel fica no ponto, em Pa·s", [["Hyafilia S", 62.71], ["Hyafilia M", 115.29], ["Hyafilia V", 183.78]])
A.cartao("k_caixa", Image.open(f"{P}/hyafilia-soft-3-81nm4zo9s1.jpg"), 6, "Hyafilia S Plus Lido", f"{FT}/Sora-700.ttf")

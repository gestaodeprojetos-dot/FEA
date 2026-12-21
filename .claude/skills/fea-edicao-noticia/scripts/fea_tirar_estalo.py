"""Tira o chiado de microfone estourado (FEA, 10/12/2026).

Quando o microfone sem fio do Dr. satura, a fala ganha um chiado de banda larga que vai até 19 kHz
(Keila, tratamentos IMG_7928 e IMG_7929: "começa a chiar o microfone do doutor"). O RNNoise não tira
isso porque está colado na voz. Aqui o chiado é detectado quadro a quadro pela energia de 11 a 18 kHz
(onde a voz quase não tem nada) e, só nesses quadros, o agudo acima de ~3,5 kHz é rebaixado com
ataque e soltura suaves. A fala continua inteligível; o resto do áudio não muda.

Uso: python3 fea_tirar_estalo.py entrada.wav saida.wav [limiar_db]
"""
import subprocess
import sys

import numpy as np

SR = 48000
N, HOP = 2048, 512


def ler(p):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).astype(np.float64)


def gravar(p, x):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-ac", "2", p], input=x.astype(np.float32).tobytes(), check=True)


def tirar_estalo(x, limiar=None, atenua_db=-26.0):
    jan = np.hanning(N)
    pad = np.concatenate([np.zeros(N), x, np.zeros(N)])
    nq = (len(pad) - N) // HOP + 1
    fr = np.fft.rfftfreq(N, 1 / SR)
    alto = (fr >= 11000) & (fr <= 18000)
    X = np.stack([np.fft.rfft(pad[i * HOP:i * HOP + N] * jan) for i in range(nq)])
    e = 10 * np.log10((np.abs(X[:, alto]) ** 2).mean(1) + 1e-14)
    if limiar is None:
        # piso da faixa alta na fala limpa + 22 dB
        limiar = np.percentile(e, 50) + 22
    g_alvo = np.clip((e - limiar) / 8.0, 0, 1)
    # ataque rápido (~10 ms), soltura lenta (~150 ms)
    g = np.zeros_like(g_alvo)
    a_at, a_sol = 0.3, 1 - np.exp(-HOP / SR / 0.15)
    for i, v in enumerate(g_alvo):
        p = g[i - 1] if i else 0.0
        g[i] = p + (v - p) * (a_at if v > p else a_sol)
    # curva de atenuação por frequência: nada até 3 kHz, total a partir de 5 kHz
    curva = np.clip((fr - 3000) / 2000.0, 0, 1)
    ganho = 10 ** ((atenua_db * g[:, None] * curva[None, :]) / 20)
    Y = X * ganho
    saida = np.zeros(len(pad))
    soma = np.zeros(len(pad))
    for i in range(nq):
        saida[i * HOP:i * HOP + N] += np.fft.irfft(Y[i], N) * jan
        soma[i * HOP:i * HOP + N] += jan ** 2
    saida = saida / np.maximum(soma, 1e-8)
    return saida[N:N + len(x)], g, limiar


if __name__ == "__main__":
    x = ler(sys.argv[1])
    lim = float(sys.argv[3]) if len(sys.argv) > 3 else None
    y, g, lim = tirar_estalo(x, lim)
    gravar(sys.argv[2], y)
    t = np.arange(len(g)) * HOP / SR - N / SR
    trechos, ini = [], None
    for ti, gi in zip(t, g):
        if gi > 0.3 and ini is None:
            ini = ti
        elif gi <= 0.3 and ini is not None:
            trechos.append((round(ini, 1), round(ti, 1)))
            ini = None
    print(f"limiar {lim:.1f} dB, trechos com chiado: {[tr for tr in trechos if tr[1] - tr[0] > 0.05]}")

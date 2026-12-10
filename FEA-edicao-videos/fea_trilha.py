#!/usr/bin/env python3
"""FEA: trilha sonora e efeitos sintetizados para o Reels de antes e depois.

Tudo é gerado por código (síntese com numpy), então não há direito autoral de
terceiros: pode ir para o Instagram, anúncio e YouTube sem risco de bloqueio.

Desenho sonoro, acompanhando o vídeo:
  ANTES (tensão):  drone grave que cresce, batida de coração que acelera,
                   um "pop" a cada comentário (cada um um pouco mais agudo) e
                   um riser (som subindo) nos 1,6 s finais, com um respiro de
                   silêncio logo antes da virada.
  VIRADA (impacto): boom grave com cauda longa, junto com o clarão branco.
  DEPOIS (emoção): progressão Lá menor, Fá, Dó, Sol (a mais usada em trilha
                   emocional), com pad suave e arpejo de piano, entrando em
                   fade. No render, a trilha abaixa sozinha quando o Dr. fala.

Uso isolado (teste):
    python3 fea_trilha.py saida.wav DURACAO_ANTES DURACAO_DEPOIS t1 t2 t3 ...
"""
import sys
import wave

import numpy as np

SR = 48000


def _t(n):
    return np.arange(n) / SR


def _env(n, ataque, queda):
    e = np.ones(n)
    a = max(1, int(ataque * SR))
    r = max(1, int(queda * SR))
    e[:a] = np.linspace(0, 1, a)
    e[-r:] *= np.linspace(1, 0, r)
    return e


def _reverb(x, seg=2.2, mix=0.35, seed=7):
    rng = np.random.default_rng(seed)
    n = int(seg * SR)
    ir = rng.standard_normal(n) * np.exp(-np.linspace(0, 7, n))
    ir /= np.sqrt(np.sum(ir ** 2))
    m = len(x) + n
    tam = 1 << (m - 1).bit_length()
    w = np.fft.irfft(np.fft.rfft(x, tam) * np.fft.rfft(ir, tam), tam)[:len(x)]
    return (1 - mix) * x + mix * w * 0.6


def _lowpass(x, corte):
    # passa-baixa de 1 polo, suficiente para escurecer ruído
    a = np.exp(-2 * np.pi * corte / SR)
    y = np.empty_like(x)
    acc = 0.0
    for i, v in enumerate(x):
        acc = (1 - a) * v + a * acc
        y[i] = acc
    return y


def _nota(freq, dur, timbre="piano"):
    n = int(dur * SR)
    t = _t(n)
    if timbre == "piano":
        s = (np.sin(2 * np.pi * freq * t) + 0.45 * np.sin(4 * np.pi * freq * t)
             + 0.18 * np.sin(6 * np.pi * freq * t) + 0.08 * np.sin(8 * np.pi * freq * t))
        s *= np.exp(-t * 3.2) * _env(n, 0.004, 0.05)
    else:  # pad
        s = sum(np.sin(2 * np.pi * freq * d * t) for d in (0.997, 1.0, 1.003))
        s += 0.3 * np.sin(4 * np.pi * freq * t)
        s *= _env(n, min(0.8, dur / 3), min(1.0, dur / 3))
    return s


def _mtof(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def _soma(buf, sinal, inicio):
    i = int(inicio * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(sinal))
    buf[i:j] += sinal[:j - i]


def gerar(caminho, dur_antes, dur_depois, tempos_pop):
    total = dur_antes + dur_depois
    n = int(total * SR)
    buf = np.zeros(n)
    rng = np.random.default_rng(3)

    # 1. Drone de tensão (Lá grave + Mi), crescendo até a virada
    na = int(dur_antes * SR)
    t = _t(na)
    drone = (np.sin(2 * np.pi * 55 * t) + 0.6 * np.sin(2 * np.pi * 82.41 * t)
             + 0.25 * np.sin(2 * np.pi * 110 * t + 0.3 * np.sin(2 * np.pi * 0.5 * t)))
    drone *= np.linspace(0.15, 0.55, na) * _env(na, 0.3, 0.05)
    buf[:na] += 0.35 * drone

    # 2. Batida de coração acelerando (tum-tum)
    batida = _t(int(0.18 * SR))
    tum = np.sin(2 * np.pi * (60 - 80 * batida) * batida) * np.exp(-batida * 28)
    pos, intervalo = 0.15, 0.78
    while pos < dur_antes - 0.35:
        _soma(buf, 0.55 * tum, pos)
        _soma(buf, 0.35 * tum, pos + 0.16)
        pos += intervalo
        intervalo = max(0.42, intervalo * 0.9)

    # 3. Pop de cada comentário, subindo de tom
    for k, tp in enumerate(tempos_pop):
        d = _t(int(0.09 * SR))
        f = 700 * 2 ** (k / 12 * 2)
        pop = np.sin(2 * np.pi * f * d) * np.exp(-d * 55)
        pop += 0.4 * rng.standard_normal(len(d)) * np.exp(-d * 180)
        _soma(buf, 0.28 * pop, tp)

    # 4. Riser nos 1,6 s finais, com respiro de 0,1 s antes do impacto
    rd = 1.6
    nr = int(rd * SR)
    tr = _t(nr)
    varre = np.sin(2 * np.pi * np.cumsum(220 + 1400 * (tr / rd) ** 2) / SR)
    ruido = _lowpass(rng.standard_normal(nr), 2500)
    riser = (0.5 * varre + 0.8 * ruido) * (tr / rd) ** 2.2
    riser[-int(0.1 * SR):] = 0
    _soma(buf, 0.32 * riser, max(0, dur_antes - rd))

    # 5. Impacto: boom grave + estouro de ruído, com cauda
    nb = int(2.4 * SR)
    tb = _t(nb)
    freq = 30 + 45 * np.exp(-tb * 6)
    boom = np.sin(2 * np.pi * np.cumsum(freq) / SR) * np.exp(-tb * 1.6)
    estouro = _lowpass(rng.standard_normal(nb), 1800) * np.exp(-tb * 9)
    impacto = _reverb(0.95 * boom + 0.6 * estouro, seg=2.5, mix=0.4)
    _soma(buf, 0.9 * impacto, dur_antes)

    # 6. Trilha emocional do depois: Am F C G, 2,4 s por acorde
    acordes = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]
    baixos = [45, 41, 48, 43]
    passo, colcheia = 2.4, 0.3
    mus = np.zeros(int((dur_depois + 3) * SR))
    c, tc = 0, 0.0
    while tc < dur_depois:
        ac = acordes[c % 4]
        for m in ac:
            _soma(mus, 0.10 * _nota(_mtof(m), passo + 0.6, "pad"), tc)
        _soma(mus, 0.16 * _nota(_mtof(baixos[c % 4]), passo, "pad"), tc)
        arpejo = [ac[0] + 12, ac[1] + 12, ac[2] + 12, ac[1] + 24, ac[2] + 12, ac[1] + 12, ac[0] + 12, ac[2]]
        for i, m in enumerate(arpejo):
            _soma(mus, 0.11 * _nota(_mtof(m), 1.4, "piano"), tc + i * colcheia)
        c += 1
        tc += passo
    mus = _reverb(mus, seg=2.8, mix=0.45, seed=11)[:int(dur_depois * SR)]
    nm = len(mus)
    mus *= _env(nm, 1.6, 2.2)
    _soma(buf, mus, dur_antes + 0.25)

    # normaliza com folga e grava em estéreo (leve abertura entre canais)
    buf /= max(1e-9, np.max(np.abs(buf))) / 0.85
    atraso = int(0.012 * SR)
    esq = buf
    dir_ = np.concatenate([np.zeros(atraso), buf[:-atraso]]) * 0.6 + buf * 0.4
    est = np.stack([esq, dir_], axis=1)
    pcm = (np.clip(est, -1, 1) * 32767).astype(np.int16)
    with wave.open(caminho, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    return caminho


if __name__ == "__main__":
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    gerar(sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), [float(x) for x in sys.argv[4:]])

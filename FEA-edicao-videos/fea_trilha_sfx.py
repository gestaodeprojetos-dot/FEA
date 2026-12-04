#!/usr/bin/env python3
"""FEA: trilha sonora original e efeitos sonoros sintetizados (sem direitos de terceiros).

Uso: python3 fea_trilha_sfx.py PASTA_SAIDA
Gera trilha.wav (75 s, clima médico-premium, 96 BPM, Am-F-C-G), whoosh.wav, pop.wav,
tecla.wav e impacto.wav, todos 48 kHz estéreo.
"""
import os, sys, wave
import numpy as np

SR = 48000
rng = np.random.default_rng(7)


def salvar(nome, x):
    x = np.asarray(x, dtype=np.float64)
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    x = x / max(1e-9, np.abs(x).max()) * 0.89
    with wave.open(nome, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def passa_baixa(x, fc):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / np.sqrt(1 + (f / fc) ** 4), len(x))


def passa_alta(x, fc):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X * (f / fc) ** 2 / np.sqrt(1 + (f / fc) ** 4), len(x))


def hz(n):  # n = semitons a partir de A4
    return 440 * 2 ** (n / 12)


def trilha(dur=75.0, bpm=96):
    n = int(dur * SR); t = np.arange(n) / SR
    beat = 60 / bpm; bar = 4 * beat
    acordes = [[-12, -9, -5, 0], [-16, -12, -9, -4], [-9, -5, -2, 3], [-14, -10, -7, -2]]  # Am F C G
    graves = [-24, -28, -21, -26]
    L = np.zeros(n); R = np.zeros(n)
    # pad: serras desafinadas, filtradas, entrada lenta
    for k in range(int(dur / (2 * bar)) + 1):
        a0 = k * 2 * bar; ac = acordes[k % 4]
        i0, i1 = int(a0 * SR), min(n, int((a0 + 2 * bar + 0.4) * SR))
        if i0 >= n: break
        tt = t[i0:i1] - a0
        env = np.minimum(1, tt / 0.9) * np.minimum(1, (2 * bar + 0.4 - tt) / 0.6)
        for j, nota in enumerate(ac):
            for d, ch in ((-0.08, L), (0.08, R)):
                f = hz(nota + d)
                saw = 2 * ((f * tt + j * 0.13) % 1) - 1
                ch[i0:i1] += saw * env * 0.12
        g = hz(graves[k % 4]); s = np.sin(2 * np.pi * g * tt) * env * 0.35
        L[i0:i1] += s; R[i0:i1] += s
    L, R = passa_baixa(L, 1100), passa_baixa(R, 1100)
    # bombeamento suave (sidechain) no tempo
    fase = (t % beat) / beat
    bomba = 0.55 + 0.45 * np.minimum(1, fase / 0.35)
    L *= bomba; R *= bomba
    # arpejo em colcheias (pluck), alternando lados
    arp = np.zeros(n); arpR = np.zeros(n)
    passo = beat / 2
    for i in range(int(dur / passo)):
        t0 = i * passo; ac = acordes[int(t0 // (2 * bar)) % 4]
        nota = (ac + [ac[1] + 12])[[0, 2, 3, 4, 3, 2, 1, 2][i % 8]] + 12
        i0 = int(t0 * SR); m = min(n - i0, int(0.6 * SR))
        if m <= 0: break
        tt = np.arange(m) / SR; f = hz(nota)
        s = (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 7) * 0.22
        (arp if i % 2 else arpR)[i0:i0 + m] += s
        (arpR if i % 2 else arp)[i0:i0 + m] += s * 0.5
    # entra o arpejo depois de 4 compassos
    entra = np.clip((t - 4 * bar) / bar, 0, 1)
    L += arp * entra; R += arpR * entra
    # bumbo macio nos tempos 1 e 3, chimbal leve nas colcheias
    for i in range(int(dur / beat)):
        i0 = int(i * beat * SR)
        if i % 2 == 0 and i0 < n:
            m = min(n - i0, int(0.35 * SR)); tt = np.arange(m) / SR
            k = np.sin(2 * np.pi * (50 * tt + 60 * (1 - np.exp(-tt * 30)) / 30)) * np.exp(-tt * 9) * 0.55
            L[i0:i0 + m] += k * entra[i0]; R[i0:i0 + m] += k * entra[i0]
    hat = passa_alta(rng.standard_normal(int(0.05 * SR)), 7000) * np.exp(-np.arange(int(0.05 * SR)) / SR * 90)
    for i in range(int(dur / passo)):
        i0 = int((i * passo + passo / 2 * 0) * SR)
        if i % 2 == 1 and i0 + len(hat) < n:
            amp = 0.05 * entra[i0]
            L[i0:i0 + len(hat)] += hat * amp; R[i0:i0 + len(hat)] += hat * amp * 0.8
    fade = np.minimum(1, t / 1.5) * np.minimum(1, (dur - t) / 3)
    return np.stack([L * fade, R * fade], 1)


def whoosh(d=0.55):
    m = int(d * SR); tt = np.arange(m) / SR
    x = rng.standard_normal(m)
    # varredura: filtro passa-faixa que sobe e desce
    saida = np.zeros(m); bloco = 1024
    for i in range(0, m, bloco):
        p = i / m; fc = 400 + 5000 * np.sin(np.pi * p) ** 2
        seg = x[i:i + bloco]
        saida[i:i + bloco] = passa_baixa(passa_alta(np.r_[seg, np.zeros(bloco)], fc * 0.4), fc)[:len(seg)]
    env = np.sin(np.pi * tt / d) ** 2
    pan = np.sin(np.pi * tt / d)
    s = saida * env
    return np.stack([s * (1 - 0.5 * pan), s * (0.5 + 0.5 * pan)], 1)


def pop():
    m = int(0.12 * SR); tt = np.arange(m) / SR
    return np.sin(2 * np.pi * (900 * tt - 2500 * tt ** 2)) * np.exp(-tt * 45)


def tecla():
    m = int(0.04 * SR); tt = np.arange(m) / SR
    return passa_alta(rng.standard_normal(m), 2500) * np.exp(-tt * 160) + np.sin(2 * np.pi * 1800 * tt) * np.exp(-tt * 200) * 0.6


def impacto():
    m = int(1.8 * SR); tt = np.arange(m) / SR
    sub = np.sin(2 * np.pi * (45 * tt + 80 * (1 - np.exp(-tt * 18)) / 18)) * np.exp(-tt * 2.5)
    ar = passa_baixa(rng.standard_normal(m), 2500) * np.exp(-tt * 6) * 0.25
    brilho = sum(np.sin(2 * np.pi * hz(n) * tt) for n in (3, 7, 10, 15)) * np.exp(-tt * 1.8) * 0.06
    return sub + ar + brilho


if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    salvar(os.path.join(out, "trilha.wav"), trilha())
    salvar(os.path.join(out, "whoosh.wav"), whoosh())
    salvar(os.path.join(out, "pop.wav"), pop())
    salvar(os.path.join(out, "tecla.wav"), tecla())
    salvar(os.path.join(out, "impacto.wav"), impacto())
    print("ok", out)

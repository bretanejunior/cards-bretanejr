# -*- coding: utf-8 -*-
"""Gera uma trilha de fundo original (sem direitos de terceiros), estilo lo-fi/corporativo leve.

Uso: python3 trilha.py saida.wav [segundos] [bpm] [semente]
Acordes Am–F–C–G, pad suave, piano em arpejo, bumbo e chimbal discretos.
"""
import sys, wave
import numpy as np

SR = 44100


def nota(n):  # n = número MIDI
    return 440.0 * 2 ** ((n - 69) / 12)


def env(n, a=0.01, r=0.3):
    t = np.arange(n) / SR
    e = np.minimum(1, t / a) * np.exp(-t / r)
    return e


def piano(f, dur, vel=0.3):
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * k * t) / k ** 1.6 for k in range(1, 6))
    return vel * s * env(n, 0.005, 0.55)


def pad(fs, dur, vel=0.08):
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * t + 0.3 * np.sin(2 * np.pi * 0.2 * t)) for f in fs)
    a = np.minimum(1, t / 0.6) * np.minimum(1, (dur - t) / 0.6)
    return vel * s * np.clip(a, 0, 1) / len(fs) * 3


def kick(vel=0.5):
    n = int(0.35 * SR); t = np.arange(n) / SR
    f = 50 + 70 * np.exp(-t * 30)
    return vel * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)


def hat(rng, vel=0.05):
    n = int(0.06 * SR)
    return vel * rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 70)


def gerar(seg=40, bpm=88, semente=7):
    rng = np.random.default_rng(semente)
    beat = 60 / bpm; bar = 4 * beat
    total = int((seg + 2) * SR); L = np.zeros(total); R = np.zeros(total)
    prog = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]  # Am F C G
    def put(buf, x, start):
        i = int(start * SR); j = min(total, i + len(x))
        if j > i: buf[i:j] += x[: j - i]
    t, k = 0.0, 0
    while t < seg + 1:
        ac = prog[k % 4]
        p = pad([nota(n - 12) for n in ac] + [nota(ac[0] - 24)], bar + 0.6)
        put(L, p, t); put(R, p, t)
        arp = [ac[0], ac[1], ac[2], ac[1] + 12, ac[2], ac[1], ac[0] + 12, ac[2]]
        for i, n in enumerate(arp):
            x = piano(nota(n), beat * 1.6, 0.11 + 0.03 * rng.random())
            pan = 0.35 + 0.3 * (i % 2)
            put(L, x * (1 - pan), t + i * beat / 2); put(R, x * pan, t + i * beat / 2)
        if k >= 1:
            for b in range(4):
                if b in (0, 2) or (b == 3 and k % 2):
                    kk = kick(0.45 if b != 3 else 0.25); put(L, kk, t + b * beat); put(R, kk, t + b * beat)
                for h in (0.5,):
                    hh = hat(rng); put(L, hh * 0.8, t + (b + h) * beat); put(R, hh, t + (b + h) * beat)
        t += bar; k += 1
    st = np.stack([L, R], 1)[: int(seg * SR)]
    fade = int(1.5 * SR); st[-fade:] *= np.linspace(1, 0, fade)[:, None]; st[: int(0.3 * SR)] *= np.linspace(0, 1, int(0.3 * SR))[:, None]
    st = st / np.max(np.abs(st)) * 0.8
    return st


def salvar(st, caminho):
    with wave.open(caminho, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype("<i2").tobytes())


def pluck(f, dur, vel=0.2):
    n = int(dur * SR); t = np.arange(n) / SR
    saw = 2 * ((f * t) % 1) - 1
    sq = np.sign(np.sin(2 * np.pi * f * 2 * t)) * 0.3
    return vel * (0.6 * saw + sq + 0.5 * np.sin(2 * np.pi * f * t)) * env(n, 0.003, 0.12)


def baixo(f, dur, vel=0.35):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t)
    return vel * s * env(n, 0.005, 0.22)


def clap(rng, vel=0.22):
    n = int(0.18 * SR); t = np.arange(n) / SR
    x = rng.standard_normal(n)
    x = np.convolve(x, np.ones(6) / 6, "same")  # um pouco mais grave que o chimbal
    e = np.exp(-t * 22) + 0.6 * np.exp(-np.maximum(0, t - 0.012) * 30) * (t > 0.012)
    return vel * x * e


def gerar_animada(seg=40, bpm=120, semente=7):
    """Pop/house leve e animado: bumbo 4x4, palmas no 2 e 4, chimbal no contratempo,
    baixo pulsante, arpejo em semicolcheias e acordes maiores (C–G–Am–F)."""
    rng = np.random.default_rng(semente)
    beat = 60 / bpm; bar = 4 * beat
    total = int((seg + 2) * SR); L = np.zeros(total); R = np.zeros(total)
    prog = [[60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60]]  # C G Am F
    def put(buf, x, start):
        i = int(start * SR); j = min(total, i + len(x))
        if j > i: buf[i:j] += x[: j - i]
    t, k = 0.0, 0
    while t < seg + 1:
        ac = prog[k % 4]; intro = k == 0
        p = pad([nota(n) for n in ac], bar + 0.4, 0.06)
        put(L, p, t); put(R, p, t)
        seq = [ac[0], ac[1], ac[2], ac[1] + 12, ac[2] + 12, ac[1] + 12, ac[2], ac[1]]
        for i in range(16):
            n = seq[i % 8] + (12 if (k % 2 and i in (6, 14)) else 0)
            x = pluck(nota(n), beat / 2, 0.07 + 0.02 * rng.random())
            pan = 0.3 + 0.4 * (i % 2)
            put(L, x * (1 - pan), t + i * beat / 4); put(R, x * pan, t + i * beat / 4)
        if not intro:
            for b in range(4):
                kk = kick(0.55); put(L, kk, t + b * beat); put(R, kk, t + b * beat)
                hh = hat(rng, 0.07); put(L, hh * 0.8, t + (b + .5) * beat); put(R, hh, t + (b + .5) * beat)
                for q in (0.25, 0.75):
                    h2 = hat(rng, 0.025); put(L, h2, t + (b + q) * beat); put(R, h2 * 0.8, t + (b + q) * beat)
                if b in (1, 3):
                    c = clap(rng); put(L, c, t + b * beat); put(R, c, t + b * beat)
                for q in (0.5,):  # baixo no contratempo, estilo pulsante
                    bb = baixo(nota(ac[0] - 24), beat / 2); put(L, bb, t + (b + q) * beat); put(R, bb, t + (b + q) * beat)
        t += bar; k += 1
    st = np.stack([L, R], 1)[: int(seg * SR)]
    st = np.tanh(st / np.max(np.abs(st)) * 1.6)  # leve saturação para mais "punch"
    fade = int(1.5 * SR); st[-fade:] *= np.linspace(1, 0, fade)[:, None]
    st = st / np.max(np.abs(st)) * 0.85
    return st


if __name__ == "__main__":
    a = sys.argv
    estilo = a[5] if len(a) > 5 else "animada"
    f = gerar_animada if estilo == "animada" else gerar
    salvar(f(float(a[2]) if len(a) > 2 else 40, float(a[3]) if len(a) > 3 else (120 if estilo == "animada" else 88),
             int(a[4]) if len(a) > 4 else 7), a[1])

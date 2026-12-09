#!/usr/bin/env python3
"""Kryje: muzikë e lehtë sfondi, e sintetizuar këtu (pa të drejta autori të të tjerëve).

  python3 music.py seconds out.wav [--seed N] [--mood ngrohte|nostalgji]

Piano e butë (arpezh) mbi një "pad" të ulët, ~72 bpm, me fade në fillim dhe në fund.
Seed-i ndryshon renditjen e notave, që çdo ditë të mos tingëllojë njësoj.
Pastaj:  ffmpeg -i reel.mp4 -i out.wav -c:v copy -c:a aac -b:a 160k -shortest reel_me_ze.mp4
"""
import sys, wave, argparse
import numpy as np

SR = 44100
PROGS = {
    # akorde (gjysmëtone nga A3 = 220 Hz)
    "ngrohte": [[3, 7, 10], [-2, 2, 5], [5, 8, 12], [-4, 0, 3]],      # C  G/B  F  Am-ish → e ngrohtë
    "nostalgji": [[0, 3, 7], [-4, 0, 3], [3, 7, 10], [-2, 2, 5]],     # Am  F  C  G
}


def hz(semi):
    return 220.0 * 2 ** (semi / 12)


def piano(f, dur):
    t = np.arange(int(SR * dur)) / SR
    env = np.exp(-t * 2.8) * (1 - np.exp(-t * 300))
    w = sum(a * np.sin(2 * np.pi * f * k * t) for k, a in [(1, 1.0), (2, 0.35), (3, 0.12), (4, 0.05)])
    return w * env


def pad(freqs, dur):
    t = np.arange(int(SR * dur)) / SR
    att = np.minimum(1, t / 0.8) * np.minimum(1, (dur - t) / 0.8)
    w = sum(np.sin(2 * np.pi * f / 2 * t) + 0.5 * np.sin(2 * np.pi * f / 2 * 1.003 * t) for f in freqs)
    return w * att / len(freqs)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("seconds", type=float)
    ap.add_argument("out")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--mood", default="nostalgji", choices=PROGS)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    beat = 60 / 72
    bar = beat * 4
    n = int(SR * (a.seconds + 3))
    mix = np.zeros(n)
    prog = PROGS[a.mood]
    t0, i = 0.0, 0
    while t0 < a.seconds + 1:
        chord = prog[i % len(prog)]
        freqs = [hz(s) for s in chord]
        p = pad(freqs, bar + 0.4)
        s = int(t0 * SR); mix[s:s + len(p)] += 0.22 * p[: n - s]
        # arpezh 8 nota/bar, oktava sipër, me pak variacion nga seed-i
        notes = [chord[0] + 12, chord[1] + 12, chord[2] + 12, chord[1] + 12] * 2
        if rng.random() < 0.5:
            notes[6] = chord[0] + 24
        for j, semi in enumerate(notes):
            if j % 2 and rng.random() < 0.25:
                continue  # pak frymë
            nt = piano(hz(semi), 2.2)
            s = int((t0 + j * beat / 2) * SR)
            if s < n:
                mix[s:s + len(nt)] += 0.16 * nt[: n - s]
        t0 += bar; i += 1
    mix = mix[: int(SR * a.seconds)]
    # jehonë e thjeshtë
    d = int(SR * 0.23)
    echo = np.zeros_like(mix); echo[d:] = mix[:-d] * 0.28
    mix = mix + echo
    fade = int(SR * 1.5)
    mix[:fade] *= np.linspace(0, 1, fade)
    mix[-fade * 2:] *= np.linspace(1, 0, fade * 2)
    mix = mix / (np.abs(mix).max() + 1e-9) * 0.5   # e lehtë: -6 dB maksimumi
    pcm = (mix * 32767).astype(np.int16)
    with wave.open(a.out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())


if __name__ == "__main__":
    main()

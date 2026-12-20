# -*- coding: utf-8 -*-
"""2026-12-20 ハーレムの教会のあとの歌(gospel1220_data.py)の音を、コードだけで作る。録音・サンプル・他人の編曲は使わない。
使い方: python3 -I tour-src/gospel1220_gen.py   出力: tour/assets/song/gospel/<曲>.mp3(ffmpeg の libmp3lame)
楽器: 足踏みオルガン風(サイン波の足し算・ゆっくりしたゆれ)／聖歌隊の「アー」(倍音を母音の形にしぼる・4人ぶん少しずらす)／
      低い声の「ウー」の和音／手びょうし(When the Saints だけ。2拍目と4拍目)。教会の響き(残響1.8秒)。高い音は約4kHzで切る。"""
import os, sys, json, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import gospel1220_data as GD
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, 'tour', 'assets', 'song', 'gospel')
SR = 44100
RNG = np.random.default_rng(1220)
CH = {'C': [60, 64, 67], 'C7': [60, 64, 67, 70], 'F': [65, 69, 72], 'G': [67, 71, 74], 'G7': [67, 71, 74, 77], 'D': [62, 66, 69], 'Em': [64, 67, 71]}


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


def env(n, a, r):
    e = np.ones(n)
    na, nr = max(1, int(a * SR)), max(1, min(n, int(r * SR)))
    e[:na] = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, na))
    e[-nr:] *= 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, nr))
    return e


def formant(f, peaks):
    g = np.zeros_like(f)
    for (c, bw, amp) in peaks:
        g += amp * np.exp(-0.5 * ((f - c) / bw) ** 2)
    return g + 0.02


AH = [(750, 140, 1.0), (1150, 160, 0.55), (2500, 260, 0.18)]
OO = [(320, 90, 1.0), (850, 140, 0.35), (2300, 260, 0.06)]


def voice(f0, dur, vowel, vel=1.0, voices=4, vib=0.004, att=0.07, rel=0.18):
    """母音の形の声(倍音の足し算)。voices 人ぶん、少しずつ音程と揺れをずらす"""
    n = int((dur + rel) * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for v in range(voices):
        det = 2 ** (RNG.uniform(-7, 7) / 1200.0)
        rate = 5.2 + RNG.uniform(-0.4, 0.4)
        ph0 = RNG.uniform(0, 2 * np.pi)
        fc = f0 * det * (1 + vib * np.sin(2 * np.pi * rate * t + ph0) * np.clip(t / 0.35, 0, 1))
        ph = 2 * np.pi * np.cumsum(fc) / SR
        k = 1
        while f0 * k < 3800:
            g = formant(np.array([f0 * k]), vowel)[0] / k ** 0.6
            out += g * np.sin(k * ph + RNG.uniform(0, 2 * np.pi))
            k += 1
    out *= env(n, att, rel) * vel / voices
    return out


def organ(f0, dur, vel=1.0, att=0.03, rel=0.12):
    n = int((dur + rel) * SR)
    t = np.arange(n) / SR
    trem = 1 + 0.08 * np.sin(2 * np.pi * 5.8 * t)
    x = np.zeros(n)
    for r, a in [(0.5, 0.55), (1, 1.0), (1.5, 0.35), (2, 0.5), (3, 0.18), (4, 0.12)]:
        if f0 * r < 3800:
            x += a * np.sin(2 * np.pi * f0 * r * t)
    return x * trem * env(n, att, rel) * vel


def clap(vel=1.0):
    n = int(0.18 * SR)
    x = np.zeros(n)
    for d in (0, 0.009, 0.017):
        k = int(d * SR)
        m = n - k
        e = np.exp(-np.arange(m) / SR / 0.035)
        x[k:] += RNG.standard_normal(m) * e
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1.0 / SR)
    X *= np.exp(-0.5 * ((np.log2(np.maximum(f, 1)) - np.log2(1300)) / 0.7) ** 2)
    return np.fft.irfft(X, n) * vel


def add(buf, x, t0):
    i = int(t0 * SR)
    j = min(len(buf), i + len(x))
    if j > i:
        buf[i:j] += x[:j - i]


def reverb(x, sec=1.8):
    n = int(sec * SR)
    ir = RNG.standard_normal(n) * np.exp(-np.arange(n) / SR / (sec / 6.9))
    ir[: int(0.025 * SR)] = 0
    IR = np.fft.rfft(ir, len(x) + n)
    y = np.fft.irfft(np.fft.rfft(x, len(x) + n) * IR, len(x) + n)[:len(x)]
    return y / (np.max(np.abs(y)) + 1e-9)


def lowpass(x, fc=4000):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1.0 / SR)
    X *= 1.0 / np.sqrt(1.0 + (f / fc) ** 8)
    return np.fft.irfft(X, len(x))


def render(s):
    spb = 60.0 / s['bpm']
    tl, dur = GD.timeline(s)
    total = dur + 2.5
    mel = np.zeros(int(total * SR) + SR)
    pad = np.zeros_like(mel)
    org = np.zeros_like(mel)
    perc = np.zeros_like(mel)
    # 旋律(聖歌隊の「アー」)
    t = s['intro'] * spb
    for ln in s['lines']:
        for (m, b, w) in ln:
            if m:
                add(mel, voice(hz(m), b * spb * 0.97, AH, vel=1.0), t)
                add(mel, voice(hz(m - 12), b * spb * 0.97, AH, vel=0.35, voices=3), t)   # 男声が1オクターブ下でなぞる
            t += b * spb
    # 和音: 小節の頭から。弱起があれば、その分だけ後ろへ
    first = s['lines'][0][0]
    pick = first[1] if first[0] else 0
    bar = s['meter'] * spb
    t0 = s['intro'] * spb + pick * spb
    # 前奏: 最初の和音をオルガンで2小節(intro の長さ)
    intro_ch = CH[s['chords'][0]]
    for q in range(int(round(s['intro'] / s['meter']))):
        for m in intro_ch:
            add(org, organ(hz(m - 12), bar * 0.98, 0.5), q * bar)
        add(org, organ(hz(intro_ch[0] - 24), bar * 0.98, 0.55), q * bar)
    if pick:
        for m in intro_ch:
            add(org, organ(hz(m - 12), pick * spb, 0.4), s['intro'] * spb)
    for i, c in enumerate(s['chords'] + [s['chords'][-1]]):   # 最後の和音はのばす
        tb = t0 + i * bar
        L = bar * (0.98 if i < len(s['chords']) else 1.6)
        for m in CH[c][:3]:
            add(org, organ(hz(m - 12), L, 0.45), tb)
            add(pad, voice(hz(m - 12), L, OO, vel=0.5, voices=3, att=0.15, rel=0.3), tb)
        if len(CH[c]) > 3:
            add(org, organ(hz(CH[c][3] - 12), L, 0.3), tb)
        add(org, organ(hz(CH[c][0] - 24), L, 0.6), tb)
        if s['claps'] and i < len(s['chords']):
            for b in (1, 3):
                add(perc, clap(0.55 + RNG.uniform(-0.05, 0.05)), tb + b * spb + RNG.uniform(-0.006, 0.006))
    if s['claps']:   # 前奏の手びょうし
        for q in range(int(round(s['intro'] / s['meter']))):
            for b in (1, 3):
                add(perc, clap(0.45), q * bar + b * spb)
    dry = 0.9 * mel / (np.max(np.abs(mel)) + 1e-9) + 0.38 * pad / (np.max(np.abs(pad)) + 1e-9) + 0.42 * org / (np.max(np.abs(org)) + 1e-9)
    if s['claps']:
        dry += 0.30 * perc / (np.max(np.abs(perc)) + 1e-9)
    wet = reverb(dry)
    y = lowpass(0.72 * dry / np.max(np.abs(dry)) + 0.42 * wet)
    n = int(total * SR)
    y = y[:n] * env(n, 0.01, 1.2)
    y = 0.7 * y / np.max(np.abs(y))
    # 左右に少し広げる(残響だけ左右でずらす)
    d = int(0.011 * SR)
    L = y
    R = np.concatenate([y[:d], y[:-d]]) * 0.15 + y * 0.85
    return np.stack([L, R], 1).astype(np.float32), round(n / SR, 3)


def main():
    os.makedirs(OUT, exist_ok=True)
    GD.check()
    info = {}
    for s in GD.SONGS:
        st, sec = render(s)
        path = os.path.join(OUT, s['file'])
        p = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', 'pipe:0',
                            '-c:a', 'libmp3lame', '-b:a', '128k', '-map_metadata', '-1', '-id3v2_version', '0', '-write_xing', '0', path],
                           input=st.tobytes(), capture_output=True)
        if p.returncode:
            raise SystemExit(p.stderr.decode())
        info[s['k']] = dict(file=s['file'], sec=sec, bytes=os.path.getsize(path))
        print(s['k'], info[s['k']])
    return info


if __name__ == '__main__':
    main()

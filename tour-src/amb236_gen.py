# -*- coding: utf-8 -*-
"""タスク236: 場面ごとの環境音を、コードだけで作る(録音・外部の音源は使わない)。

使い方: python3 tour-src/amb236_gen.py [名前 ...]
  - numpy と ffmpeg(libmp3lame)が要る。乱数の種は名前から決めるので、何度作っても同じ音になる。
  - 出力: tour/assets/amb/<名前>.mp3 と tour-src/amb236_metrics.json(音の大きさ・高い音の割合・つなぎ目の記録)
しくみ:
  - 1周ぶん(30秒か60秒)を「くり返しても切れ目がない」形で作る(フィルタは円の形で計算し、できごとは端をまたいで置く)。
  - ファイルは「最後の0.3秒 + 1周 + 最初の0.3秒」。再生側は 0.3秒〜0.3秒+1周 をくり返すので、MP3 の頭の余白がずれても切れ目が出ない。
  - 全体を 3.5kHz より上で切る(シャカシャカした高い音を入れない、rules.md)。
  - 空港・駅の音(terminal 系・station 系)には、現地語＋英語の場内放送が入る(pa_ann_data.py の台本・pa_tts.py の合成。要 pip install espeakng-loader)。
    放送の時刻・大きさの記録は tour-src/pa_ann_metrics.json。
"""
import hashlib
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import amb236_data as D  # noqa: E402
import pa_ann_data as PA  # noqa: E402

SR = D.SR
OUT = os.path.join(HERE, '..', 'tour', 'assets', 'amb')
METRICS = os.path.join(HERE, 'amb236_metrics.json')
ANN_METRICS_PATH = os.path.join(HERE, 'pa_ann_metrics.json')
ANN_METRICS = {}
TOP = 3500.0


class Ctx:
    def __init__(self, key):
        self.key = key
        self.P = D.period_of(key)
        self.N = int(round(self.P * SR))
        self.rng = np.random.default_rng(int(hashlib.sha1(('amb236:' + key).encode()).hexdigest()[:8], 16))
        self.f = np.fft.rfftfreq(self.N, 1.0 / SR)

    def z(self):
        return np.zeros(self.N)

    def white(self):
        return self.rng.standard_normal(self.N)

    # ---- 円の形のフィルタ(1周の端どうしがつながる) ----
    def shape(self, x, g):
        return np.fft.irfft(np.fft.rfft(x) * g, self.N)

    def lp(self, x, fc, order=4):
        return self.shape(x, 1.0 / np.sqrt(1 + (self.f / fc) ** (2 * order)))

    def hp(self, x, fc, order=2):
        f = np.maximum(self.f, 1e-3)
        return self.shape(x, 1.0 / np.sqrt(1 + (fc / f) ** (2 * order)))

    def bp(self, x, lo, hi, order=2):
        return self.lp(self.hp(x, lo, order), hi, order)

    def pink(self):
        return norm(self.shape(self.white(), 1.0 / np.sqrt(np.maximum(self.f, 20.0))))

    def brown(self):
        return norm(self.shape(self.white(), 1.0 / np.maximum(self.f, 20.0)))

    def lfo(self, rate, depth=1.0):
        """ゆっくりゆれる 0〜1 の線(1周でつながる)"""
        g = np.exp(-0.5 * (self.f / rate) ** 2)
        g[0] = 0
        y = norm(self.shape(self.white(), g))
        return np.clip(0.5 + 0.25 * y * depth, 0.0, 1.0)

    def reverb(self, x, rt, wet=0.5, damp=2500.0):
        """円の形のたたみこみ(長さ rt 秒の残響)"""
        L = min(int(rt * SR * 1.2), self.N - 1)
        t = np.arange(L) / SR
        ir = self.rng.standard_normal(L) * np.exp(-6.9 * t / rt)
        ir[: int(0.005 * SR)] *= np.linspace(0, 1, int(0.005 * SR))
        irf = np.zeros(self.N)
        irf[:L] = ir
        irf = self.lp(irf, damp, 2)
        irf /= np.sqrt(np.sum(irf ** 2)) + 1e-12
        w = np.fft.irfft(np.fft.rfft(x) * np.fft.rfft(irf), self.N)
        return (1 - wet) * x + wet * w

    def put(self, buf, sig, t0):
        """sig を時刻 t0(秒)から置く。1周の端をまたいだら先頭へ回す"""
        sig = np.asarray(sig)[: self.N]
        s = int(t0 * SR) % self.N
        e = s + len(sig)
        if e <= self.N:
            buf[s:e] += sig
        else:
            k = self.N - s
            buf[s:] += sig[:k]
            buf[: e - self.N] += sig[k:]

    def times(self, n, gap=0.0):
        """1周の中に n 個、すこしずつずらして散らした時刻"""
        if n <= 0:
            return np.zeros(0)
        base = (np.arange(n) + self.rng.uniform(0.15, 0.85, n)) * (self.P / n)
        return base


def norm(x):
    r = np.sqrt(np.mean(x ** 2)) + 1e-12
    return x / r


def rms(x):
    return float(np.sqrt(np.mean(np.asarray(x) ** 2)) + 1e-12)


def db(x):
    return float(20 * np.log10(max(float(x), 1e-12)))


def fade(n, a=0.01, b=0.05):
    e = np.ones(n)
    na, nb = max(1, int(a * SR)), max(1, int(b * SR))
    na, nb = min(na, n), min(nb, n)
    e[:na] *= np.linspace(0, 1, na)
    e[n - nb:] *= np.linspace(1, 0, nb)
    return e


def sfilt(sig, g_fn):
    """短い音に周波数の形をかける"""
    n = len(sig)
    f = np.fft.rfftfreq(n, 1.0 / SR)
    return np.fft.irfft(np.fft.rfft(sig) * g_fn(f), n)


def s_lp(sig, fc):
    return sfilt(sig, lambda f: 1.0 / np.sqrt(1 + (f / fc) ** 8))


# ---------------- 部品: 人の声のざわめき ----------------
VOW = [(730, 1090, 2440), (270, 2290, 3010), (300, 870, 2240), (530, 1840, 2480), (570, 840, 2410)]


def syllable(rng, f0, dur, fem):
    n = int(dur * SR)
    t = np.arange(n) / SR
    glide = f0 * (1 + rng.uniform(-0.08, 0.08) + rng.uniform(-0.12, 0.05) * t / dur)
    ph = np.cumsum(2 * np.pi * glide / SR) + rng.uniform(0, 6.28)
    src = 2 * ((ph / (2 * np.pi)) % 1.0) - 1
    src += 0.15 * rng.standard_normal(n)
    F = VOW[rng.integers(len(VOW))]
    k = 1.15 if fem else 1.0

    def g(f):
        out = np.zeros_like(f)
        for i, (fr, bw, a) in enumerate(zip(F, (90, 110, 170), (1.0, 0.6, 0.25))):
            out += a / (1 + ((f - fr * k) / bw) ** 2)
        return out
    v = sfilt(src, g)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.7
    v *= env
    # 子音のかすかな息(1kHz〜3kHz)
    if rng.random() < 0.6:
        m = int(0.04 * SR)
        c = rng.standard_normal(m) * np.exp(-np.arange(m) / (0.012 * SR))
        c = sfilt(c, lambda f: np.exp(-0.5 * ((f - 2000) / 700) ** 2))
        v[:m] += 0.4 * c * (np.std(v) / (np.std(c) + 1e-9))
    return v


def talker(c, length=None, f0=None, fem=None, rate=4.2, pause=(0.4, 1.6), phrase=(4, 12)):
    """1人ぶんの、意味のない話し声(長さ length 秒。None なら1周ずっと)"""
    rng = c.rng
    fem = (rng.random() < 0.5) if fem is None else fem
    f0 = f0 or ((rng.uniform(170, 240)) if fem else rng.uniform(95, 140))
    total = c.P if length is None else length
    n = int(total * SR)
    buf = np.zeros(n)
    t = rng.uniform(0, 1.0)
    while t < total - 0.3:
        k = rng.integers(phrase[0], phrase[1])
        p0 = f0 * rng.uniform(0.92, 1.12)
        for j in range(k):
            d = rng.uniform(0.13, 0.28) * 4.2 / rate
            s = syllable(rng, p0 * (1 - 0.15 * j / k), d, fem) * rng.uniform(0.5, 1.0)
            a = int(t * SR)
            if a >= n:
                break
            if length is None:
                c.put(buf, s, t)
            else:
                seg = s[: n - a]
                buf[a:a + len(seg)] += seg
            t += d + rng.uniform(0.0, 0.05)
        t += rng.uniform(*pause)
    return buf


def crowd(c, talkers=10, rt=1.2, wet=0.6, bed=0.6):
    """ざわめき: 何人かの話し声 + 声の帯域の小さな雑音、残響つき"""
    x = c.z()
    for i in range(talkers):
        x += norm(talker(c)) * c.rng.uniform(0.3, 1.0)
    x = norm(x)
    b = norm(c.bp(c.pink(), 180, 2200)) * (0.6 + 0.4 * c.lfo(0.3))
    x = norm(x + bed * b)
    return norm(c.reverb(x, rt, wet))


# ---------------- 部品: できごと ----------------
def bell(freq, dur=2.5, partials=((1, 1.0), (2.0, 0.35), (3.0, 0.12)), decay=1.2):
    n = int(dur * SR)
    t = np.arange(n) / SR
    y = np.zeros(n)
    for m, a in partials:
        y += a * np.sin(2 * np.pi * freq * m * t) * np.exp(-t * m / decay)
    y *= fade(n, 0.004, 0.2)
    return y


def church_bell(freq, dur=6.0):
    return bell(freq, dur, ((0.5, 0.5), (1, 1.0), (1.19, 0.4), (1.5, 0.3), (2.0, 0.25), (2.51, 0.12)), 3.5)


def chime(notes, step=0.55, base=1.0):
    """空港・駅の案内チャイム(このゲームのために作った2〜4音)"""
    total = step * len(notes) + 2.2
    y = np.zeros(int(total * SR))
    for i, f in enumerate(notes):
        b = bell(f * base, 2.0, ((1, 1.0), (2.0, 0.2), (3.0, 0.05)), 0.9)
        a = int(i * step * SR)
        y[a:a + len(b)] += b
    return y


def thump(rng, f=120, dur=0.12, noise=0.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    y = np.sin(2 * np.pi * f * t) * np.exp(-t / (dur / 4))
    y += noise * s_lp(rng.standard_normal(n), 900) * np.exp(-t / (dur / 6))
    return y


def step(rng, snow=False):
    n = int((0.28 if snow else 0.09) * SR)
    t = np.arange(n) / SR
    x = rng.standard_normal(n)
    if snow:
        grains = (rng.random(n) < 0.02) * rng.standard_normal(n) * 3
        x = s_lp(x * 0.3 + grains, 2600) * np.exp(-((t - 0.1) / 0.08) ** 2)
    else:
        x = sfilt(x, lambda f: np.exp(-0.5 * ((f - 700) / 500) ** 2)) * np.exp(-t / 0.02)
    return x


def walker(c, buf, t0, steps=10, gap=0.55, snow=False, gain=1.0):
    for i in range(steps):
        a = 0.4 + 0.6 * np.sin(np.pi * (i + 0.5) / steps)
        c.put(buf, step(c.rng, snow) * gain * a * c.rng.uniform(0.7, 1.0), t0 + i * gap * c.rng.uniform(0.92, 1.08))


def wheels(rng, dur=5.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = s_lp(rng.standard_normal(n), 700)
    clicks = np.zeros(n)
    k = 0.0
    while k < dur:
        i = int(k * SR)
        m = min(int(0.02 * SR), n - i)
        clicks[i:i + m] += np.exp(-np.arange(m) / (0.004 * SR)) * rng.standard_normal(m)
        k += 0.14
    y = x + 0.8 * s_lp(clicks, 1500)
    return y * np.sin(np.pi * t / dur) ** 1.5


def car(rng, dur=4.5, f0=45):
    n = int(dur * SR)
    t = np.arange(n) / SR
    env = np.exp(-((t - dur / 2) / (dur / 5)) ** 2)
    x = s_lp(rng.standard_normal(n), 500) * 1.0
    f = f0 * (1.05 - 0.1 * t / dur)
    hum = np.sin(np.cumsum(2 * np.pi * f / SR)) + 0.5 * np.sin(np.cumsum(4 * np.pi * f / SR))
    tyre = sfilt(rng.standard_normal(n), lambda ff: np.exp(-0.5 * ((ff - 900) / 500) ** 2))
    return (x + 0.4 * hum + 0.25 * tyre) * env


def horn(rng, dur=0.35, f=(370, 466)):
    n = int(dur * SR)
    t = np.arange(n) / SR
    y = sum(2 * ((fr * t) % 1) - 1 for fr in f)
    return s_lp(y, 1400) * fade(n, 0.02, 0.06)


def buzz_engine(rng, dur, f0, putter=0.0, cutoff=1300):
    """スクーター(putter=0)・トゥクトゥク(putter>0)・船(低い f0)"""
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f0 * (1 + 0.04 * np.sin(2 * np.pi * 0.7 * t))
    ph = np.cumsum(2 * np.pi * f / SR)
    y = 2 * ((ph / (2 * np.pi)) % 1) - 1
    if putter:
        y *= 0.5 + 0.5 * (np.sin(np.cumsum(2 * np.pi * putter / SR)) > 0.3)
    y = s_lp(y + 0.2 * rng.standard_normal(n), cutoff)
    return y


def pass_env(n, peak=0.5, width=0.22):
    t = np.linspace(0, 1, n)
    return np.exp(-((t - peak) / width) ** 2)


def coo(rng, f=420):
    """ハトの『クッ・クー・クー』"""
    out = []
    for d, a, fr in ((0.18, 0.6, f), (0.45, 1.0, f * 1.08), (0.3, 0.7, f * 0.95)):
        n = int(d * SR)
        t = np.arange(n) / SR
        y = np.sin(2 * np.pi * fr * t + 3 * np.sin(2 * np.pi * 18 * t)) * np.sin(np.pi * t / d) * a
        out += [y, np.zeros(int(0.08 * SR))]
    return s_lp(np.concatenate(out), 1500)


def gull(rng):
    out = []
    for i in range(rng.integers(2, 4)):
        d = rng.uniform(0.18, 0.3)
        n = int(d * SR)
        t = np.arange(n) / SR
        f = np.linspace(1150, 800, n) * rng.uniform(0.9, 1.1)
        ph = np.cumsum(2 * np.pi * f / SR)
        y = np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)
        out += [y * np.sin(np.pi * t / d), np.zeros(int(0.12 * SR))]
    return s_lp(np.concatenate(out), 2600)


def wave(c, dur=7.0, size=1.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = c.rng
    x = rng.standard_normal(n)
    build = np.clip(t / (dur * 0.45), 0, 1) ** 2
    crash = np.exp(-np.maximum(t - dur * 0.45, 0) / (dur * 0.22)) * (t >= dur * 0.45)
    env = build * 0.5 + crash
    env *= fade(n, 0.5, 1.5)
    # 波が崩れると明るく、引くと暗く
    lo = s_lp(x, 450)
    mid = s_lp(x, 1800)
    y = lo * env + 0.55 * mid * crash * fade(n, 0.5, 1.5)
    return y * size


def lapping(rng):
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    return sfilt(rng.standard_normal(n), lambda f: np.exp(-0.5 * ((f - 350) / 220) ** 2)) * np.exp(-t / 0.05)


def clink(rng, f=1300):
    return bell(f * rng.uniform(0.9, 1.1), 0.35, ((1, 1.0), (1.7, 0.3)), 0.12)


def clank(rng):
    return bell(rng.uniform(500, 800), 0.4, ((1, 1.0), (1.41, 0.5), (2.3, 0.2)), 0.1)


def wood(rng):
    return thump(rng, rng.uniform(220, 380), 0.1, 0.3)


def crackle(c, density=6):
    x = c.z()
    for t in c.rng.uniform(0, c.P, int(density * c.P)):
        n = int(0.006 * SR)
        c.put(x, c.rng.standard_normal(n) * np.exp(-np.arange(n) / 25.0) * c.rng.uniform(0.2, 1.0), t)
    return c.lp(x, 2000)


def pa_voice(c, dur=5.0):
    v = talker(c, length=dur, fem=True, rate=4.6, pause=(0.25, 0.5), phrase=(8, 14))
    v = s_bp_band(v, 350, 2800)
    return v * fade(len(v), 0.05, 0.3)


def s_bp_band(sig, lo, hi):
    return sfilt(sig, lambda f: 1.0 / np.sqrt((1 + (lo / np.maximum(f, 1e-3)) ** 4) * (1 + (f / hi) ** 4)))


def pa_clip(voice, text):
    """合成した放送の1文(現地語か英語)を、場内スピーカーの帯域にして、頭と終わりをなめらかにする(RMS=1)"""
    import pa_tts
    x = pa_tts.synth(voice, text)
    x = s_bp_band(x, 330, 3000)
    x = x * fade(len(x), 0.03, 0.12)
    return x / (rms(x) + 1e-12)


def announce_layer(c, notes, step=0.55, key=None):
    """空港・駅の場内放送(タスク: 空港アナウンス)。1周に2回、チャイム → 現地語 → 英語(英語圏は英語だけ)。
    台本と声は pa_ann_data.ANN[音の名前]。置いた時刻は c.ann_spans に残す(測定とテストが使う)。
    声は espeak-ng で合成(pa_tts.py。録音・外部の音は使わない)。便名は実在しない数字だけの架空の便。"""
    spec = PA.ANN[key or c.key]   # key: 到着場面の音(arrival_*)は、その空港の音の台本をそのまま使う
    ann = c.z()
    ch = chime(notes, step)
    ch = ch / (rms(ch) + 1e-12)
    spans = []
    end_prev = 0.0
    for ev in spec['events']:
        t0 = ev['at']
        t_voice = t0 + len(ch) / SR - 1.0
        sp = {'t': ev['t'], 'chime': [t0, t0 + len(ch) / SR]}
        t = t_voice
        if ev['loc']:
            v = pa_clip(*ev['loc'])
            sp['loc'] = [t, t + len(v) / SR]
            c.put(ann, v * 0.8, t)
            t += len(v) / SR + PA.GAP_LOC_EN
        v = pa_clip(*ev['en'])
        sp['en'] = [t, t + len(v) / SR]
        c.put(ann, v * 0.8, t)
        t += len(v) / SR
        assert t0 >= end_prev, 'amb236: 放送が重なる %s %s' % (c.key, ev['t'])
        assert t <= c.P - 0.5, 'amb236: 放送が1周に収まらない %s %s %.1f秒' % (c.key, ev['t'], t)
        c.put(ann, ch, t0)
        end_prev = t + 0.5
        sp['end'] = t
        spans.append(sp)
    c.ann_spans = spans
    return ann


# ---------------- 場面の音のレシピ ----------------
def mixdown(c, layers):
    """layers: [(信号, 相対dB)]。それぞれ RMS=1 にそろえてから dB で混ぜる"""
    x = c.z()
    for sig, g in layers:
        x += norm(sig) * 10 ** (g / 20)
    return x


def ev_layer(c, fn, n, gain_range=(0.6, 1.0)):
    x = c.z()
    for t in c.times(n):
        c.put(x, fn() * c.rng.uniform(*gain_range), t)
    return x


TERMINAL_CHIME = {
    # 空港ごとに音の高さと並びを変えた、このゲームのための短いチャイム(実在の空港のチャイムをまねたものではない)
    'hnd': (523.3, 659.3, 784.0, 659.3), 'nbo': (587.3, 440.0), 'doh': (440.0, 554.4, 659.3), 'rvn': (698.5, 523.3),
    'ath': (493.9, 392.0, 493.9), 'rom': (523.3, 392.0, 440.0), 'hnl': (392.0, 493.9, 587.3), 'syd': (659.3, 523.3, 440.0),
    'sin': (523.3, 587.3, 659.3, 784.0), 'nyc': (587.3, 493.9), 'lis': (440.0, 523.3, 440.0), 'lon': (659.3, 587.3, 523.3),
    'bkk': (587.3, 659.3, 880.0, 784.0),
}


def r_terminal(c, city, talkers=12, rt=1.8, extra=None):
    x = [(crowd(c, talkers, rt, 0.65), 0), (c.bp(c.pink(), 60, 400), -12)]
    w = c.z()
    for t in c.times(4):
        c.put(w, wheels(c.rng, c.rng.uniform(3.5, 6.0)), t)
    x.append((c.reverb(w, rt * 0.6, 0.4), -9))
    s = c.z()
    for t in c.times(5):
        walker(c, s, t, steps=c.rng.integers(6, 12), gap=0.52)
    x.append((c.reverb(s, rt * 0.5, 0.5), -14))
    x.append((c.reverb(announce_layer(c, TERMINAL_CHIME[city]), rt * 1.3, 0.55), PA.LAYER_DB))
    if extra:
        x += extra
    return mixdown(c, x)


def r_arrival(c):
    """到着場面の音(2026-12-22 キング決定): 人の密度に合ったざわめき＋現地語と英語の放送。数字は amb236_data.ARRIVAL"""
    A = D.ARRIVAL[c.key]
    rt = A['rt']
    x = [(crowd(c, A['talkers'], rt, 0.65), A['crowd_db']), (c.bp(c.pink(), 60, 400), -12)]
    if A['wheels']:
        w = c.z()
        for t in c.times(A['wheels']):
            c.put(w, wheels(c.rng, c.rng.uniform(3.5, 6.0)), t)
        x.append((c.reverb(w, rt * 0.6, 0.4), -10))
    s = c.z()
    for t in c.times(A['steps']):
        walker(c, s, t, steps=c.rng.integers(8, 13), gap=A['gap'])
    x.append((c.reverb(s, rt * 0.5, 0.5), -11))
    x.append((c.reverb(announce_layer(c, TERMINAL_CHIME[A['city']], key=A['ann']), rt * 1.3, 0.55), A['ann_db']))
    return mixdown(c, x)


def r_station(c, city, rt=2.6):
    x = [(crowd(c, 9, rt, 0.7), 0), (c.lp(c.brown(), 250), -6)]
    tr = c.z()
    t0 = c.rng.uniform(10, 30)
    n = int(16 * SR)
    rumble = s_lp(c.rng.standard_normal(n), 300) * pass_env(n, 0.5, 0.3)
    clack = np.zeros(n)
    for k in np.arange(2, 14, 0.55):
        c_ = thump(c.rng, 90, 0.1, 0.6)
        a = int(k * SR)
        clack[a:a + len(c_)] += c_ * pass_env(n, 0.5, 0.3)[a]
    c.put(tr, rumble + 0.6 * clack, t0)
    x.append((c.reverb(tr, rt, 0.6), -4))
    notes = {'rom': (523.3, 659.3, 784.0), 'zur': (587.3, 740.0, 880.0), 'fra': (440.0, 554.4), 'lon': (659.3, 523.3, 587.3)}[city]
    x.append((c.reverb(announce_layer(c, notes, 0.45), rt, 0.6), PA.LAYER_DB))
    s = c.z()
    for t in c.times(6):
        walker(c, s, t, steps=c.rng.integers(6, 12), gap=0.5)
    x.append((c.reverb(s, rt * 0.5, 0.5), -12))
    return mixdown(c, x)


def r_metro(c):
    x = [(c.bp(c.pink(), 60, 700) * (0.5 + 0.5 * c.lfo(0.15)), 0), (crowd(c, 4, 1.6, 0.6), -6)]
    tr = c.z()
    t0 = 12.0
    n = int(30 * SR)
    t = np.arange(n) / SR
    env = np.interp(t, [0, 7, 9, 21, 23, 30], [0, 1, 0.25, 0.25, 1, 0])
    rumble = s_lp(c.rng.standard_normal(n), 350) * env
    c.put(tr, rumble, t0)
    c.put(tr, chime((659.3, 523.3), 0.35) * 0.3, t0 + 18.5)   # ドアが閉まる合図
    x.append((c.reverb(tr, 1.5, 0.5), 2))
    return mixdown(c, x)


def r_cabin(c):
    base = c.shape(c.white(), 1.0 / np.maximum(c.f, 30.0) ** 0.7 * np.exp(-0.5 * ((c.f - 220) / 300) ** 2) + 0.15 / np.sqrt(np.maximum(c.f, 30.0)))
    x = [(base * (0.85 + 0.15 * c.lfo(0.05)), 0), (c.bp(c.pink(), 300, 1500), -12)]
    e = c.z()
    c.put(e, bell(880.0, 2.5, ((1, 1.0), (2.0, 0.1)), 1.0), c.rng.uniform(15, 45))   # 座席のサインの『ポーン』
    x.append((c.reverb(e, 0.4, 0.3), -14))
    x.append((c.lp(c.reverb(norm(talker(c)) + norm(talker(c)), 0.5, 0.3), 1200), -16))
    return mixdown(c, x)


def r_room(c):
    x = [(c.lp(c.brown(), 400), 0), (c.bp(c.pink(), 150, 900) * c.lfo(0.1), -8)]
    e = c.z()
    for t in c.times(2):
        c.put(e, s_lp(car(c.rng, 6.0, 40), 300), t)
    x.append((e, -8))
    return mixdown(c, x)


def r_classroom(c):
    x = [(c.lp(c.brown(), 300), 0), (c.bp(c.pink(), 120, 700), -10)]
    v = c.z()
    for t in c.times(2):
        seg = talker(c, length=6.0, rate=3.5)
        c.put(v, s_lp(seg, 500) * fade(len(seg), 0.5, 0.8), t)
    x.append((c.reverb(v, 0.8, 0.5), -6))
    return mixdown(c, x)


def r_lounge(c):
    x = [(crowd(c, 5, 0.9, 0.5, 0.4), 0), (c.lp(c.brown(), 350), -4)]
    x.append((ev_layer(c, lambda: clink(c.rng, 1100), 5, (0.3, 0.7)), -14))
    return mixdown(c, x)


def r_cafe(c, talkers=7, out=None):
    x = [(crowd(c, talkers, 0.7, 0.45, 0.4), 0), (c.lp(c.brown(), 300), -8)]
    x.append((ev_layer(c, lambda: clink(c.rng, 1200), 8, (0.3, 0.8)), -12))
    x.append((ev_layer(c, lambda: clank(c.rng) * 0.6, 4), -16))
    if out:
        x += out
    return mixdown(c, x)


def r_sage(c):
    drone = sum(np.sin(2 * np.pi * f * np.arange(c.N) / SR) * a for f, a in ((55.0, 1.0), (82.5, 0.5), (110.0, 0.3), (165.0, 0.12)))
    air = c.bp(c.pink(), 80, 900)
    x = [(c.reverb(air, 3.5, 0.8), 0), (drone * (0.7 + 0.3 * c.lfo(0.05)), -6)]
    return mixdown(c, x)


def r_train(c):
    x = [(c.lp(c.brown(), 260), 0), (c.bp(c.pink(), 200, 900), -8)]
    cl = c.z()
    t = 0.7
    while t < c.P - 0.1:     # 1周に 30/1.5=20 回、ちょうどそろう
        c.put(cl, thump(c.rng, 80, 0.1), t)
        c.put(cl, thump(c.rng, 85, 0.1), t + 0.12)
        t += 1.5
    x.append((cl, -6))
    return mixdown(c, x)


def traffic(c, n=8, f0=45):
    x = c.z()
    for t in c.times(n):
        c.put(x, car(c.rng, c.rng.uniform(3.5, 6.5), f0 * c.rng.uniform(0.8, 1.3)), t)
    return x + 0.3 * norm(c.lp(c.brown(), 200))


def wind(c, lo=80, hi=700, rate=0.08):
    return c.bp(c.pink(), lo, hi) * (0.4 + 0.6 * c.lfo(rate))


def birds(c, n, fn):
    x = c.z()
    for t in c.times(n):
        c.put(x, fn(), t)
    return x


def scooter(c, dur=4.0):
    n = int(dur * SR)
    return buzz_engine(c.rng, dur, c.rng.uniform(80, 110), 0, 1200) * pass_env(n, 0.5, 0.25)


def r_street_generic(c, crowd_n=6, cars=6, layers=()):
    x = [(crowd(c, crowd_n, 0.5, 0.3, 0.3), 0), (traffic(c, cars), -5)]
    s = c.z()
    for t in c.times(4):
        walker(c, s, t, steps=8, gap=0.55)
    x.append((s, -15))
    x += list(layers)
    return mixdown(c, x)


def bells_at(c, freq, times, strikes=1, gap=1.6):
    x = c.z()
    for t in times:
        for k in range(strikes):
            c.put(x, church_bell(freq), t + k * gap)
    return c.reverb(c.lp(x, 1800), 2.5, 0.6)


def waves_layer(c, every=9.0, size=1.0):
    x = c.z()
    n = int(round(c.P / every))
    for t in c.times(n):
        c.put(x, wave(c, c.rng.uniform(6, 9), size * c.rng.uniform(0.7, 1.0)), t)
    return x + 0.25 * norm(c.lp(c.pink(), 500))


def lap_layer(c, n=40):
    return ev_layer(c, lambda: lapping(c.rng), n, (0.3, 1.0))


RECIPES = {
    'cabin': r_cabin,
    'classroom': r_classroom,
    'lounge': r_lounge,
    'room': r_room,
    'train': r_train,
    'metro': r_metro,
    'cafe': r_cafe,
    'sage': r_sage,
    'terminal_hnd': lambda c: r_terminal(c, 'hnd', 12, 2.0),
    'terminal_nbo': lambda c: r_terminal(c, 'nbo', 10, 1.5),
    'terminal_doh': lambda c: r_terminal(c, 'doh', 12, 3.0),
    'arrival_doh': r_arrival,
    'terminal_rvn': lambda c: r_terminal(c, 'rvn', 4, 1.0),
    'terminal_ath': lambda c: r_terminal(c, 'ath', 10, 1.6),
    'terminal_rom': lambda c: r_terminal(c, 'rom', 11, 1.8),
    'terminal_hnl': lambda c: r_terminal(c, 'hnl', 8, 0.9, [(wind(c, 100, 600, 0.06), -10)]),
    'terminal_syd': lambda c: r_terminal(c, 'syd', 10, 1.6),
    'terminal_sin': lambda c: r_terminal(c, 'sin', 7, 2.4),
    'terminal_nyc': lambda c: r_terminal(c, 'nyc', 12, 1.7),
    'terminal_lis': lambda c: r_terminal(c, 'lis', 9, 1.5),
    'terminal_lon': lambda c: r_terminal(c, 'lon', 12, 1.8),
    'terminal_bkk': lambda c: r_terminal(c, 'bkk', 12, 2.4),
    'station_rom': lambda c: r_station(c, 'rom', 2.4),
    'station_zur': lambda c: r_station(c, 'zur', 2.6),
    'station_fra': lambda c: r_station(c, 'fra', 2.8),
    'station_lon': lambda c: r_station(c, 'lon', 3.2),
    'nbo_outside': lambda c: mixdown(c, [(wind(c, 100, 800), 0), (traffic(c, 4, 40), -6), (birds(c, 3, lambda: coo(c.rng, 400)), -12), (crowd(c, 3, 0.3, 0.2), -10)]),
    'nbo_market': lambda c: mixdown(c, [(crowd(c, 14, 0.4, 0.25, 0.3), 0), (ev_layer(c, lambda: wood(c.rng), 14), -12), (birds(c, 1, lambda: horn(c.rng)), -18), (traffic(c, 3, 40), -12)]),
    'nbo_savanna': lambda c: mixdown(c, [(wind(c, 60, 600, 0.05), 0), (birds(c, 3, lambda: coo(c.rng, 380)), -10), (c.lp(c.brown(), 120), -10)]),
    'nbo_cafe': lambda c: r_cafe(c, 6, [(traffic(c, 3, 40), -14)]),
    'doh_street': lambda c: mixdown(c, [(traffic(c, 9, 50), 0), (wind(c, 100, 600), -8), (crowd(c, 3, 0.3, 0.2), -12)]),
    'doh_souq': lambda c: r_street_generic(c, 10, 0, [(ev_layer(c, lambda: wheels(c.rng, 3.0), 3), -12)]),
    'doh_corniche': lambda c: mixdown(c, [(waves_layer(c, 7.5, 0.5), 0), (wind(c, 80, 700), -6), (traffic(c, 3, 45), -14)]),
    'rvn_snow': lambda c: mixdown(c, [(wind(c, 60, 500, 0.05), 0), (snow_steps(c), -4)]),
    'rvn_indoor': lambda c: mixdown(c, [(c.lp(c.brown(), 300), 0), (crackle(c, 5), -6), (c.lp(c.brown(), 150) * c.lfo(0.3), -10), (crowd(c, 2, 0.5, 0.3), -12)]),
    'ath_street': lambda c: r_street_generic(c, 6, 4, [(birds(c, 2, lambda: scooter(c)), -6), (birds(c, 3, lambda: coo(c.rng, 360)), -12)]),
    'ath_taverna': lambda c: r_cafe(c, 8, [(ev_layer(c, lambda: clank(c.rng), 6), -12), (birds(c, 1, lambda: scooter(c)), -14)]),
    'rom_street': lambda c: r_street_generic(c, 8, 2, [(c.bp(c.pink(), 250, 2200) * (0.8 + 0.2 * c.lfo(0.5)), -6), (birds(c, 2, lambda: scooter(c)), -8), (bells_at(c, 300, [c.rng.uniform(10, 50)], 3), -8)]),
    'zur_street': lambda c: r_street_generic(c, 6, 3, [(tram_pass(c), -4), (bells_at(c, 330, [c.rng.uniform(10, 50)], 2), -10)]),
    'fra_street': lambda c: r_street_generic(c, 6, 8, [(bells_at(c, 270, [c.rng.uniform(10, 50)], 3), -10)]),
    'hnl_street': lambda c: mixdown(c, [(waves_layer(c, 10, 0.5), -4), (wind(c, 100, 800), -8), (crowd(c, 5, 0.3, 0.2), -2), (traffic(c, 3, 45), -12)]),
    'hnl_hotel': lambda c: mixdown(c, [(c.lp(waves_layer(c, 10, 0.6), 900), 0), (c.lp(c.brown(), 300), -8)]),
    'hnl_sea': lambda c: mixdown(c, [(waves_layer(c, 7.5, 1.0), 0), (wind(c, 100, 900), -8)]),
    'syd_harbour': lambda c: mixdown(c, [(lap_layer(c, 60), -2), (crowd(c, 6, 0.3, 0.2), -2), (birds(c, 4, lambda: gull(c.rng)), -12), (horn_far(c), -10), (wind(c), -10)]),
    'sin_hawker': lambda c: mixdown(c, [(crowd(c, 14, 0.8, 0.45, 0.4), 0), (ev_layer(c, lambda: clank(c.rng), 18), -10), (c.lp(c.brown(), 250), -8)]),
    'sin_bay': lambda c: mixdown(c, [(lap_layer(c, 40), 0), (c.lp(c.brown(), 200), -4), (crowd(c, 4, 0.3, 0.2), -6), (traffic(c, 3, 45), -14)]),
    'nyc_street': lambda c: mixdown(c, [(traffic(c, 12, 50), 0), (crowd(c, 6, 0.4, 0.3), -4), (birds(c, 2, lambda: horn(c.rng)), -14)]),
    'nyc_hotel': lambda c: mixdown(c, [(c.lp(traffic(c, 8, 45), 350), 0), (c.lp(c.brown(), 300), -6)]),
    'lis_street': lambda c: r_street_generic(c, 6, 2, [(tram_pass(c), -4), (birds(c, 3, lambda: gull(c.rng)), -14)]),
    'lon_street': lambda c: r_street_generic(c, 7, 6, [(bus_pass(c), -6), (bells_at(c, 165, [c.rng.uniform(10, 50)], 1), -8)]),
    'bkk_street': lambda c: mixdown(c, [(traffic(c, 9, 50), 0), (birds(c, 3, lambda: tuktuk(c)), -3), (crowd(c, 5, 0.3, 0.2), -8)]),
    'bkk_river': lambda c: mixdown(c, [(lap_layer(c, 60), 0), (birds(c, 1, lambda: boat(c)), -2), (crowd(c, 4, 0.3, 0.2), -8)]),
    'bkk_market': lambda c: mixdown(c, [(crowd(c, 12, 0.5, 0.3, 0.3), 0), (ev_layer(c, lambda: clank(c.rng), 14), -10), (birds(c, 1, lambda: tuktuk(c)), -10)]),
}


def snow_steps(c):
    x = c.z()
    t = c.rng.uniform(2, 6)
    walker(c, x, t, steps=14, gap=0.6, snow=True)
    walker(c, x, t + c.P / 2, steps=10, gap=0.65, snow=True, gain=0.6)
    return x


def tram_pass(c):
    x = c.z()
    t0 = c.rng.uniform(5, 30)
    n = int(14 * SR)
    r = s_lp(c.rng.standard_normal(n), 260) * pass_env(n, 0.5, 0.25)
    c.put(x, r, t0)
    for k in range(2):   # 『チンチン』
        c.put(x, bell(740.0, 1.2, ((1, 1.0), (2.76, 0.3)), 0.35) * 2.5, t0 + 2.0 + k * 0.35)
    return x


def bus_pass(c):
    x = c.z()
    n = int(9 * SR)
    eng = buzz_engine(c.rng, 9, 38, 0, 400) * pass_env(n, 0.5, 0.25)
    c.put(x, eng, c.rng.uniform(5, 40))
    return x


def tuktuk(c, dur=5.0):
    n = int(dur * SR)
    return buzz_engine(c.rng, dur, c.rng.uniform(60, 75), 22, 900) * pass_env(n, 0.5, 0.25)


def boat(c):
    dur = 24.0
    n = int(dur * SR)
    return buzz_engine(c.rng, dur, 32, 9, 300) * pass_env(n, 0.5, 0.3)


def horn_far(c):
    x = c.z()
    n = int(2.6 * SR)
    t = np.arange(n) / SR
    y = (2 * ((140 * t) % 1) - 1 + 2 * ((210 * t) % 1) - 1) * fade(n, 0.2, 0.6)
    c.put(x, s_lp(y, 700), c.rng.uniform(10, 50))
    return c.reverb(x, 2.0, 0.6)


# ---------------- 仕上げ ----------------
def finish(c, x):
    x = c.hp(x, 45, 2)
    x = c.lp(x, TOP, 8)
    target = D.LEVEL.get(c.key, D.LEVEL.get(D.SOUNDS[c.key][1], D.LEVEL['default']))
    x = norm(x) * 10 ** (target / 20)
    # 大きすぎる瞬間だけ、なめらかに下げる(円の形で)
    thr = 10 ** (D.PEAK_MAX / 20) * 0.85
    a = np.abs(x)
    need = np.minimum(1.0, thr / np.maximum(a, 1e-9))
    w = int(0.05 * SR)
    # 前後 w の最小値 → なめらかに
    from numpy.lib.stride_tricks import sliding_window_view
    pad = np.concatenate([need[-w:], need, need[:w]])
    mn = sliding_window_view(pad, 2 * w + 1).min(axis=1)
    k = np.hanning(2 * w + 1)
    k /= k.sum()
    g = np.convolve(np.concatenate([mn[-w:], mn, mn[:w]]), k, mode='valid')
    x = x * np.minimum(g, 1.0)
    return x


def encode(key, x, pad_s):
    pad = int(pad_s * SR)
    y = np.concatenate([x[-pad:], x, x[:pad]]).astype(np.float32)
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, key + '.mp3')
    p = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', 'pipe:0',
                        '-c:a', 'libmp3lame', '-b:a', D.BITRATE, '-map_metadata', '-1', '-id3v2_version', '0', '-write_xing', '1', path],
                       input=y.tobytes(), capture_output=True)
    if p.returncode:
        raise SystemExit(p.stderr.decode())
    return path


def decode(path):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(SR), 'pipe:1'], capture_output=True)
    return np.frombuffer(p.stdout, dtype=np.float32).astype(np.float64)


def measure(key, path):
    P = D.period_of(key)
    N = int(round(P * SR))
    y = decode(path)
    pad = int(D.PAD * SR)
    body = y[pad:pad + N]
    spec = np.abs(np.fft.rfft(body)) ** 2
    f = np.fft.rfftfreq(len(body), 1.0 / SR)
    hi = float(spec[f > 4000].sum() / spec.sum())
    # つなぎ目: y[i] と y[i+N] が同じ形か(のりしろの中で比べる)
    a = y[int(0.05 * SR):int(0.25 * SR)]
    b = y[int(0.05 * SR) + N:int(0.25 * SR) + N]
    corr = float(np.dot(a, b) / (np.sqrt(np.dot(a, a) * np.dot(b, b)) + 1e-12))
    return {
        'period': P, 'seconds': round(len(y) / SR, 3), 'rms_db': round(db(rms(body)), 2),
        'peak_db': round(db(float(np.max(np.abs(y)))), 2), 'above4k': round(hi, 5), 'seam_corr': round(corr, 4),
        'bytes': os.path.getsize(path),
    }


def ann_measure(key, path, spans):
    """放送の窓(現地語・英語が鳴っている間)と、放送もチャイムもない窓のあいだの大きさの差(声の帯域 300〜3000Hz、dB)を、書き出した mp3 を読み直して測る"""
    P = D.period_of(key)
    N = int(round(P * SR))
    pad = int(D.PAD * SR)
    y = decode(path)[pad:pad + N]
    f = np.fft.rfftfreq(len(y), 1.0 / SR)
    spec = np.fft.rfft(y)
    spec[(f < 300) | (f > 3000)] = 0
    yb = np.fft.irfft(spec, len(y))
    hop = int(0.25 * SR)
    fr = np.array([rms(yb[i:i + hop]) for i in range(0, len(yb) - hop + 1, hop)])
    tt = np.arange(len(fr)) * 0.25 + 0.125
    sp = np.zeros(len(fr), bool)
    quiet = np.ones(len(fr), bool)
    for s_ in spans:
        for nm in ('loc', 'en'):
            if nm in s_:
                sp |= (tt > s_[nm][0] + 0.3) & (tt < s_[nm][1] - 0.3)
        quiet &= ~((tt > s_['chime'][0] - 0.5) & (tt < s_['end'] + 1.0))
    return {
        'events': spans,
        'speech_db': round(db(float(np.sqrt(np.mean(fr[sp] ** 2)))), 2),
        'bed_db': round(db(float(np.sqrt(np.mean(fr[quiet] ** 2)))), 2) if quiet.any() else None,
        'speech_frames': int(sp.sum()), 'bed_frames': int(quiet.sum()),
    }


def build(key):
    c = Ctx(key)
    x = RECIPES[D.SOUNDS[key][1]](c)
    x = finish(c, x)
    path = encode(key, x, D.PAD)
    m = measure(key, path)
    if key in D.ARRIVAL:   # 到着場面の音: 放送とざわめきの差も測って、音の記録(amb236_metrics.json)に残す
        a = ann_measure(key, path, [{k: ([round(v, 2) for v in vv] if isinstance(vv, list) else (round(vv, 2) if isinstance(vv, float) else vv)) for k, vv in sp.items()} for sp in c.ann_spans])
        m['ann_speech_db'] = a['speech_db']; m['ann_bed_db'] = a['bed_db']; m['ann_gain_db'] = None if a['bed_db'] is None else round(a['speech_db'] - a['bed_db'], 2)
    if key in PA.ANN:
        a = ann_measure(key, path, [{k: ([round(v, 2) for v in vv] if isinstance(vv, list) else (round(vv, 2) if isinstance(vv, float) else vv)) for k, vv in sp.items()} for sp in c.ann_spans])
        a['gain_db'] = None if a['bed_db'] is None else round(a['speech_db'] - a['bed_db'], 2)
        ANN_METRICS[key] = a
    return m


def main(argv):
    D.check()
    keys = argv or list(D.SOUNDS)
    met = {}
    if os.path.exists(METRICS):
        met = json.load(open(METRICS))
    for k in keys:
        m = build(k)
        met[k] = m
        print('%-14s %s' % (k, m), flush=True)
    met = {k: met[k] for k in D.SOUNDS if k in met}
    with open(METRICS, 'w') as fh:
        json.dump(met, fh, ensure_ascii=False, indent=1, sort_keys=True)
        fh.write('\n')
    am = json.load(open(ANN_METRICS_PATH)) if os.path.exists(ANN_METRICS_PATH) else {}
    am.update(ANN_METRICS)
    am = {k: am[k] for k in PA.ANN if k in am}
    with open(ANN_METRICS_PATH, 'w') as fh:
        json.dump(am, fh, ensure_ascii=False, indent=1, sort_keys=True)
        fh.write('\n')


if __name__ == '__main__':
    main(sys.argv[1:])

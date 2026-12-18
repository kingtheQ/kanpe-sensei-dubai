# -*- coding: utf-8 -*-
"""マップ音楽 1218: 楽器の音をコードで作る部品(numpy だけ)。

ぜんぶ自作の合成音。録音素材やサンプルは使っていない。
曲はループ1周ぶんの長さの「輪っか」の配列に書き込み、はみ出した音の尾は先頭へ回す。
だから最後から最初へ戻るところで音が切れない(つなぎ目なし)。
"""
import numpy as np

SR = 44100
RNG = np.random.default_rng(1218)


def t_axis(n):
    return np.arange(n) / SR


def env_ar(n, a, rel_s, total_s=None):
    """立ち上がり a 秒、最後の rel_s 秒でなめらかに0へ"""
    e = np.ones(n)
    na = max(1, int(a * SR))
    e[:na] = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, na))
    nr = max(1, min(n, int(rel_s * SR)))
    e[-nr:] *= 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, nr))
    return e


def phase_of(fcurve):
    return 2 * np.pi * np.cumsum(fcurve) / SR


def lp_fft(x, fc, order=4):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1.0 / SR)
    X *= 1.0 / np.sqrt(1.0 + (f / fc) ** (2 * order))
    return np.fft.irfft(X, len(x))


def bp_noise(n, lo, hi, seed=None):
    r = RNG if seed is None else np.random.default_rng(seed)
    x = r.standard_normal(n)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1.0 / SR)
    g = np.exp(-0.5 * ((np.log2(np.maximum(f, 1)) - np.log2(np.sqrt(lo * hi))) / (0.5 * np.log2(hi / lo))) ** 2)
    return np.fft.irfft(X * g, n)


# ---------- はじく楽器(ギター・琴・ウクレレなど) ----------
def pluck(f, dur, vel=1.0, bright=1.0, decay=1.2, nh=14, inharm=0.0, hdecay=1.6, body=0.0,
          pick=0.0, bend=None, ring=1.0, double=0.0, octave_course=0.0):
    """倍音を足して作るはじく音。decay は基音が -60dB になるまでの秒(だいたい)。
    hdecay: 高い倍音ほど速く消える度合い。bend: (半音, 秒) で最初に音程が戻る。"""
    tail = min(decay * ring, 6.0)
    n = int((dur + tail) * SR)
    t = t_axis(n)
    fc = np.full(n, f)
    if bend:
        st, bs = bend
        k = np.clip(t / bs, 0, 1)
        fc = f * 2 ** ((st * (1 - k) ** 2) / 12)
    ph = phase_of(fc)
    y = np.zeros(n)
    for h in range(1, nh + 1):
        fh = f * h * np.sqrt(1 + inharm * h * h)
        if fh > 9000:
            break
        a = (1.0 / h ** (1.15 / bright)) * (1 + 0.15 * RNG.standard_normal())
        tau = decay / 6.9 / (1 + (h - 1) * 0.35 * hdecay)
        y += a * np.exp(-t / tau) * np.sin(ph * fh / f + RNG.uniform(0, 6.28))
    if double:
        y += double * np.roll(y, int(0.004 * SR)) * 0.9
    if octave_course:
        y += octave_course * np.sin(2 * ph) * np.exp(-t / (decay / 9))
    if pick:
        m = int(0.012 * SR)
        y[:m] += pick * bp_noise(m, 1500, 5000) * np.exp(-np.arange(m) / (0.002 * SR))
    if body:
        y += body * np.sin(2 * np.pi * 110 * t) * np.exp(-t / 0.05)
    # 指を離したら(dur のあと)早めに減る
    nd = int(dur * SR)
    if ring < 1.0 and nd < n:
        y[nd:] *= np.exp(-np.arange(n - nd) / (0.12 * SR))
    y *= env_ar(n, 0.002, 0.03)
    return vel * y / 4.0


def tremolo(fn, f, dur, rate, vel=1.0, **kw):
    """マンドリン・ブズーキ・ギターラの「トレモロ」: 同じ音を細かく何度もはじく"""
    step = 1.0 / rate
    m = max(1, int(round(dur / step)))
    parts = []
    for i in range(m):
        v = vel * (0.78 + 0.22 * (i % 2 == 0)) * (1 + 0.08 * RNG.standard_normal())
        last = i == m - 1
        parts.append((i * step, fn(f, step * (1.0 if not last else 1.5), vel=v, **kw)))
    n = max(int(o * SR) + len(p) for o, p in parts)
    y = np.zeros(n)
    for o, p in parts:
        s = int(o * SR)
        y[s:s + len(p)] += p
    return y


# ---------- 吹く楽器・弓の楽器 ----------
def sustained(f, dur, vel=1.0, harm=(1, .5, .3, .2, .12, .08), attack=0.08, release=0.15,
              vib=0.0, vib_rate=5.2, vib_delay=0.25, breath=0.0, breath_band=(600, 3000),
              scoop=0.0, scoop_t=0.1, slide_from=None, slide_t=0.08, bow=0.0, glide_to=None):
    """吹く・こする楽器。harm は倍音の大きさ。scoop: 半音で下から入る。vib: ビブラートの深さ(半音)"""
    n = int((dur + release) * SR)
    t = t_axis(n)
    cents = np.zeros(n)
    if vib:
        ve = np.clip((t - vib_delay) / 0.3, 0, 1)
        cents += vib * 100 * ve * np.sin(2 * np.pi * vib_rate * t + RNG.uniform(0, 6))
    if scoop:
        cents -= scoop * 100 * np.clip(1 - t / scoop_t, 0, 1) ** 2
    if slide_from is not None:
        k = np.clip(t / slide_t, 0, 1)
        cents += (slide_from * 100) * (1 - (3 * k * k - 2 * k ** 3))
    if glide_to is not None:
        gs, gt = glide_to  # 最後の gt 秒で gs 半音へ
        k = np.clip((t - (dur - gt)) / gt, 0, 1)
        cents += gs * 100 * (3 * k * k - 2 * k ** 3)
    fc = f * 2 ** (cents / 1200)
    ph = phase_of(fc)
    y = np.zeros(n)
    for i, a in enumerate(harm):
        h = i + 1
        if f * h > 8500:
            break
        y += a * np.sin(h * ph + RNG.uniform(0, 6.28))
    if bow:
        y *= 1 + bow * 0.08 * np.sin(2 * np.pi * 9.3 * t)
    e = env_ar(n, attack, release)
    y *= e
    if breath:
        lo, hi = breath_band
        y += breath * bp_noise(n, lo, hi) * e * 0.6
    return vel * y / (2.0 * sum(harm))


# ---------- 打楽器・鐘 ----------
def bell(f, dur, vel=1.0, ratios=(1, 2.76, 5.4), amps=(1, .4, .2), decays=(2.0, 1.0, .5), attack=0.002):
    tail = max(decays) * 1.1
    n = int((dur + tail) * SR)
    t = t_axis(n)
    y = np.zeros(n)
    for r, a, d in zip(ratios, amps, decays):
        if f * r > 9000:
            continue
        y += a * np.exp(-t * 6.9 / d) * np.sin(2 * np.pi * f * r * t + RNG.uniform(0, 6.28))
    y *= env_ar(n, attack, 0.02)
    return vel * y / 2.0


def drum(f0=80, f1=55, dur=0.6, vel=1.0, sweep=0.05, noise=0.15, noise_band=(150, 900), click=0.0):
    n = int(dur * SR)
    t = t_axis(n)
    fc = f1 + (f0 - f1) * np.exp(-t / sweep)
    y = np.sin(phase_of(fc)) * np.exp(-t * 6.9 / dur)
    if noise:
        y += noise * bp_noise(n, *noise_band) * np.exp(-t / 0.03)
    if click:
        m = min(n, int(0.004 * SR))
        y[:m] += click * np.hanning(2 * m)[m:]
    y *= env_ar(n, 0.001, 0.01)
    return vel * y / 1.5


def tap(dur=0.12, vel=1.0, band=(600, 2200), res=None, res_decay=0.04):
    """拍子木・クラップスティック・指で打つ音"""
    n = int(dur * SR)
    t = t_axis(n)
    y = bp_noise(n, *band) * np.exp(-t / 0.008)
    if res:
        for r in res:
            y += 0.8 * np.sin(2 * np.pi * r * t) * np.exp(-t / res_decay)
    y *= env_ar(n, 0.0005, 0.01)
    return vel * y / 2.0


def brush(dur=0.18, vel=1.0):
    n = int(dur * SR)
    t = t_axis(n)
    y = bp_noise(n, 400, 2200) * (np.exp(-t / 0.06) * (1 - np.exp(-t / 0.01)))
    return vel * y / 3.0


# ---------- ピアノ ----------
def piano(f, dur, vel=1.0):
    tail = 2.8 if f < 600 else 1.8
    n = int((dur + tail) * SR)
    t = t_axis(n)
    y = np.zeros(n)
    B = 0.0004
    for h in range(1, 12):
        fh = f * h * np.sqrt(1 + B * h * h)
        if fh > 8000:
            break
        a = (0.9 ** h) / h ** 0.7 * (0.6 + 0.4 * vel)
        # 二段の減衰(最初は速く、あとはゆっくり)
        d1 = 0.35 / (1 + 0.25 * h)
        d2 = (3.5 if f < 300 else 2.2) / (1 + 0.18 * h) * (440 / max(f, 120)) ** 0.3
        e = 0.6 * np.exp(-t / d1) + 0.4 * np.exp(-t / d2)
        det = 1 + 0.0007 * RNG.standard_normal()
        y += a * e * (np.sin(2 * np.pi * fh * t) + 0.6 * np.sin(2 * np.pi * fh * det * t + 1.0))
    nd = int(dur * SR)
    if nd < n:
        y[nd:] *= np.exp(-np.arange(n - nd) / (0.18 * SR))
    y *= env_ar(n, 0.003, 0.03)
    return vel * y / 4.5


# ---------- ディジュリドゥ ----------
def didgeridoo(f, dur, vel=1.0, pattern=None, beat=0.65, seamless=False):
    """口の形で倍音の山(フォルマント)を動かして「ドゥ・ディ・ドゥ」とうねらせる低い持続音。
    seamless=True: dur をループ1周とみなし、音程やゆれを1周でぴったり戻る値に合わせる(つなぎ目なし)"""
    n = int(round(dur * SR)) if seamless else int(dur * SR)
    t = t_axis(n)
    vr = 0.7
    if seamless:
        f = round(f * n / SR) * SR / n
        vr = max(1, round(0.7 * n / SR)) * SR / n
    fc = f * (1 + 0.004 * np.sin(2 * np.pi * vr * t))
    ph = phase_of(fc)
    # フォルマントの中心: 400Hz〜1400Hz を拍ごとに動かす
    if pattern is None:
        pattern = [0.2, 0.8, 0.4, 0.9]
    k = (t / beat)
    idx = np.floor(k).astype(int) % len(pattern)
    frac = k - np.floor(k)
    nxt = (idx + 1) % len(pattern)
    pv = np.array(pattern)
    sm = 3 * frac ** 2 - 2 * frac ** 3
    pos = pv[idx] * (1 - sm) + pv[nxt] * sm
    center = 420 + 950 * pos
    acc = 1 + 0.35 * np.exp(-frac / 0.08)  # 拍の頭に息のアクセント
    y = np.zeros(n)
    for h in range(1, 28):
        fh = f * h
        if fh > 3500:
            break
        g = 1.0 / h ** 0.6 * (0.25 + np.exp(-0.5 * ((fh - center) / 260) ** 2))
        y += g * np.sin(h * ph)
    y *= acc
    if not seamless:
        y *= env_ar(n, 0.05, 0.05)
    return vel * y / 10.0


# ---------- 輪っか(ループ)への書きこみ ----------
class Loop:
    def __init__(self, seconds):
        self.N = int(round(seconds * SR))
        self.L = np.zeros(self.N)
        self.R = np.zeros(self.N)
        self.wetL = np.zeros(self.N)
        self.wetR = np.zeros(self.N)

    def add(self, x, t0, pan=0.0, gain=1.0, wet=0.25):
        if x is None or len(x) == 0:
            return
        s = int(round(t0 * SR)) % self.N
        p = (pan + 1) * np.pi / 4
        gl, gr = np.cos(p) * gain, np.sin(p) * gain
        idx = (np.arange(len(x)) + s) % self.N
        np.add.at(self.L, idx, x * gl)
        np.add.at(self.R, idx, x * gr)
        if wet:
            np.add.at(self.wetL, idx, x * gl * wet)
            np.add.at(self.wetR, idx, x * gr * wet)


def reverb_ir(seconds=2.0, predelay=0.02, damp=4500, seed=0):
    r = np.random.default_rng(seed)
    n = int(seconds * SR)
    t = t_axis(n)
    x = r.standard_normal(n) * np.exp(-t * 6.9 / seconds)
    x = lp_fft(x, damp, 2)
    # 後ろほど高音を落とす: 2本を混ぜる
    x2 = lp_fft(x, damp * 0.4, 2)
    w = np.clip(t / seconds, 0, 1)
    x = x * (1 - w) + x2 * w
    x[:int(0.003 * SR)] *= np.linspace(0, 1, int(0.003 * SR))
    pd = np.zeros(int(predelay * SR))
    ir = np.concatenate([pd, x])
    return ir / np.sqrt(np.sum(ir ** 2))


def circ_conv(x, ir):
    N = len(x)
    h = np.zeros(N)
    m = min(N, len(ir))
    h[:m] += ir[:m]
    if len(ir) > N:  # 輪っかより長い残響は回して足す
        extra = ir[N:]
        for i in range(0, len(extra), N):
            seg = extra[i:i + N]
            h[:len(seg)] += seg
    return np.fft.irfft(np.fft.rfft(x) * np.fft.rfft(h), N)


def master(loop, rev_s=2.0, damp=4500, lp=7200, hp=45):
    irL = reverb_ir(rev_s, 0.022, damp, 11)
    irR = reverb_ir(rev_s, 0.027, damp, 12)
    L = loop.L + circ_conv(loop.wetL, irL)
    R = loop.R + circ_conv(loop.wetR, irR)
    out = []
    for ch in (L, R):
        X = np.fft.rfft(ch)
        f = np.fft.rfftfreq(len(ch), 1.0 / SR)
        g = 1.0 / np.sqrt(1.0 + (f / lp) ** 8)  # 高い音(シャカシャカ)を落とす
        g *= 1.0 / np.sqrt(1.0 + (hp / np.maximum(f, 1e-3)) ** 4)
        out.append(np.fft.irfft(X * g, len(ch)))
    return np.stack(out, 1)


# ---------- 2回目(キングの「直し」7都市): 本物の弦に近いはじく音 ----------
# カープラス・ストロング法: 雑音を1周ぶんの長さの輪に入れ、少しずつならしながら回すと、弦をはじいた音になる。
# 倍音を足すだけの音(pluck)より、立ち上がりと消え方が自然で「安っぽく」聞こえにくい。
def ks(f, dur, vel=1.0, t60=2.0, damp=0.5, bright=0.6, pick_pos=0.18, ring=1.0, tail=None, seed=None, glide=None,
       noise=0.35):
    """f: 高さ、t60: 基音が -60dB になるまでの秒、damp: 0.5=高い音が早く消える(やわらかい) ~ 0.95=明るい、
    bright: はじく強さの明るさ(0..1)、pick_pos: はじく位置(駒からの割合)、ring<1: dur のあと早く止める"""
    r = RNG if seed is None else np.random.default_rng(seed)
    tail = min(t60 * ring, 5.0) if tail is None else tail
    n = int((dur + tail) * SR) + 2
    N = max(8, int(SR / f))
    a = float(np.clip(damp, 0.5, 0.99))
    f_eff = SR / (N + (1 - a))
    g = 10 ** (-3.0 / (t60 * f_eff))
    # はじく前の弦の形(はじく位置がとがった三角)に、少しだけ雑音(指・つめの当たり)をまぜる
    xx = np.arange(N) / N
    pp = float(np.clip(pick_pos, 0.05, 0.5))
    tri = np.where(xx < pp, xx / pp, (1 - xx) / (1 - pp))
    nz = r.uniform(-1, 1, N)
    nz = nz - np.roll(nz, max(1, int(pp * N)))
    exc = 2 * (tri - tri.mean()) + noise * nz
    w = max(1, int(1 + (1 - bright) * N / 6))
    if w > 1:
        exc = np.convolve(np.concatenate([exc, exc, exc]), np.ones(w) / w, 'same')[N:2 * N]
    exc -= exc.mean()
    exc *= (0.6 + 0.4 * vel)
    m = int(n * (f / f_eff)) + N + 4      # あとで高さを合わせて縮めるので少し長めに作る
    z = np.zeros(m + 1)
    z[1:N + 1] = exc
    s = N + 1
    while s < m + 1:
        e = min(s + N, m + 1)
        k = e - s
        z[s:e] = g * (a * z[s - N:s - N + k] + (1 - a) * z[s - N - 1:s - N - 1 + k])
        s = e
    y = z[1:]
    ratio = f / f_eff
    if glide:
        st, gt = glide          # (半音, 秒): 最初は st 半音ずれて、gt 秒で正しい高さへすべる
        tt = np.arange(n) / SR
        k2 = np.clip(tt / gt, 0, 1)
        rr = ratio * 2 ** (st * (1 - k2) ** 2 / 12)
        pos = np.cumsum(rr) - rr[0]
    else:
        pos = np.arange(n) * ratio
    y = np.interp(pos, np.arange(len(y)), y)
    nd = int(dur * SR)
    if ring < 1.0 and nd < n:
        y[nd:] *= np.exp(-np.arange(n - nd) / (0.10 * SR))
    y *= env_ar(n, 0.0015, 0.03)
    return vel * y * 0.5


def body_ir(modes, seconds=0.25, direct=1.0):
    """木の胴の響き: (Hz, 大きさ, 残る秒) の組で作る短い響き"""
    n = int(seconds * SR)
    t = t_axis(n)
    h = np.zeros(n)
    h[0] = direct
    for fr, amp, dec in modes:
        tau = dec / 6.9
        h += amp * np.exp(-t / tau) * np.sin(2 * np.pi * fr * t) * (2.0 / (tau * SR))   # 響きの山の高さ ≒ amp 倍
    return h


GUITAR_BODY = [(98, .5, .18), (196, .45, .12), (390, .4, .08), (560, .3, .06)]
SMALL_BODY = [(260, .45, .1), (520, .4, .07), (900, .3, .05)]           # ウクレレ・マンドリン
BOX_BODY = [(140, .45, .2), (300, .4, .14), (610, .3, .08)]            # カンテレ(木の箱)
BOUZ_BODY = [(150, .45, .14), (310, .4, .1), (700, .3, .06)]


def wood(f, dur, vel=1.0, ratios=(1, 3.98, 9.1), amps=(1, .18, .05), t60=None, mallet=0.25, resonator=1.0):
    """木琴・マリンバ: 木の板をやわらかいばちで打つ音。低い音ほど長く響く。resonator: 共鳴管で基音を長く"""
    if t60 is None:
        t60 = float(np.clip(2.2 * (220 / f) ** 0.6, 0.35, 2.4))
    n = int((t60 * 1.1 + 0.05) * SR)
    t = t_axis(n)
    y = np.zeros(n)
    for i, (rt, am) in enumerate(zip(ratios, amps)):
        fr = f * rt
        if fr > 8000:
            continue
        d = t60 * (resonator if i == 0 else 0.35 / (i + 0.5))
        y += am * np.exp(-t * 6.9 / d) * np.sin(2 * np.pi * fr * t + RNG.uniform(0, 6.28))
    if mallet:
        k = int(0.02 * SR)
        y[:k] += mallet * lp_fft(RNG.standard_normal(k), 900, 2) * np.exp(-np.arange(k) / (0.003 * SR))
    y *= env_ar(n, 0.002, 0.03)
    return vel * y / 2.2


def epiano(f, dur, vel=1.0):
    """エレクトリック・ピアノ(ローズ風): 丸い基音、打った瞬間の小さな金属の響き"""
    tail = 1.6
    n = int((dur + tail) * SR)
    t = t_axis(n)
    d1 = float(np.clip(3.2 * (220 / f) ** 0.5, 0.9, 4.5))
    y = np.sin(2 * np.pi * f * t) * np.exp(-t * 6.9 / d1)
    y += 0.22 * (0.5 + vel) * np.sin(2 * np.pi * 2 * f * t + 0.3) * np.exp(-t * 6.9 / (d1 * 0.4))
    y += 0.10 * vel * np.sin(2 * np.pi * 7.03 * f * t) * np.exp(-t / 0.025) if f * 7 < 8000 else 0
    nd = int(dur * SR)
    if nd < n:
        y[nd:] *= np.exp(-np.arange(n - nd) / (0.12 * SR))
    y *= env_ar(n, 0.002, 0.03)
    return vel * y / 3.0


def shaker(dur=0.1, vel=1.0):
    n = int(dur * SR)
    t = t_axis(n)
    y = bp_noise(n, 2500, 6000) * np.minimum(t / 0.012, 1) * np.exp(-t / 0.03)
    return vel * y / 5.0

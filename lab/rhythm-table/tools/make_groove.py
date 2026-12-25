#!/usr/bin/env python3
"""リズムのテーブル 型ごとの音(mp3)と時刻表(groove-data.js)を作る。使い方: python3 make_groove.py <声のしくみのフォルダ> <clap.mp3> <出力先> [作り直す型の名前…]
 - 声: Kokoro v1.0(Apache-2.0。k2-fsa/sherpa-onnx の GitHub リリース kokoro-multi-lang-v1_0)。音の記号(IPA)を手で書き、母音の頭を拍に合わせる。
 - 曲・太鼓・ベース・木琴・弦: この中で計算して作る(外の音源・既存の曲は使わない)。高いシャカシャカした音は入れない。手拍子だけゲームの clap.mp3。
 - 声と曲を1本にまとめるので、スマホが違っても、声と拍はずれない。"""
import sys, os, json, subprocess, tempfile
import numpy as np, onnxruntime as ort
D, CLAP, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
R = 48000; rng = np.random.default_rng(7)
TOK = {}
for l in open(os.path.join(D, 'tokens.txt'), encoding='utf-8'):
    k = l.rstrip('\n').rsplit(' ', 1); TOK[k[0] if k[0] else ' '] = int(k[1])
VO = np.fromfile(os.path.join(D, 'voices.bin'), dtype=np.float32).reshape(54, 510, 1, 256)
NAME = 'af_alloy,af_aoede,af_bella,af_heart,af_jessica,af_kore,af_nicole,af_nova,af_river,af_sarah,af_sky,am_adam,am_echo,am_eric,am_fenrir,am_liam,am_michael,am_onyx,am_puck'.split(',')
S = ort.InferenceSession(os.path.join(D, 'model.onnx'))
VOW = set('æɛɑɔəɚɜɪiuʊʌAIOWYᵊᵻ')

# ---------- 声 ----------
def raw(ph, voice, speed):
    ids = [TOK[c] for c in ph]
    a, d = S.run(None, {'tokens': np.array([[0] + ids + [0]], np.int64), 'style': VO[NAME.index(voice)][len(ids)], 'speed': np.array([speed], np.float32)})[:2]
    a, d = a.reshape(-1).astype(np.float64), np.asarray(d).reshape(-1); st = np.maximum(0, (np.cumsum(d) - d - 3) * 600 / 24000.)   # 実際の音は、表の長さより3こま(75ミリ秒)早い(波形と比べて確かめた)
    return a, [(c, st[i + 1]) for i, c in enumerate(ph)], st[-1]
def rs(x, k):   # k倍速で読む(高さも k 倍)
    n = int(len(x) / k); return np.interp(np.arange(n) * k, np.arange(len(x)), x)
def wsola(x, sr, src, dst, total):
    """src[i](元の秒) が dst[i](出力の秒) に来るように、高さを変えずに伸び縮みさせる"""
    N = int(.032 * sr) // 2 * 2; H = N // 2; tol = int(.009 * sr); w = np.hanning(N + 1)[:N]; n = int(total * sr); y = np.zeros(n + 2 * N); g = np.zeros(n + 2 * N); xp = np.concatenate([np.zeros(N + tol), x, np.zeros(2 * N + 2 * tol)]); last = None
    for o in range(0, n, H):
        p = int(np.interp(o / sr, dst, src) * sr) + N + tol; p = min(max(p, tol), len(xp) - N - tol - 1)
        if last is not None and last + H + N < len(xp):
            ref = xp[last + H:last + H + N]; seg = xp[p - tol:p + tol + N]; c = np.correlate(seg, ref, 'valid'); e = np.sqrt(np.convolve(seg ** 2, np.ones(N), 'valid') + 1e-6); p = p - tol + int(np.argmax(c / e))
        y[o:o + N] += xp[p:p + N] * w; g[o:o + N] += w; last = p
    return y[:n] / np.maximum(g[:n], .3)
worst = []
def phrase(ph, voice, beats, spb, pitch=1.0, speed=1.0, tail=.34, most=1.8):
    """beats=語ごとの拍(None=自然のまま)。空白で分けた語の、強い母音(なければ最初の母音)の頭を拍に合わせる。のばすのは母音だけ(most 倍まで)。
    それでも余る所は、次の語の前を無音にする(歯切れよく)。戻り値=(音 48k, 最初の拍までの長さ, 最初の拍)"""
    a, t, end = raw(ph, voice, speed); a = rs(a, pitch); t = [(c, x / pitch) for c, x in t] + [('', end / pitch)]; end /= pitch; words, cur, sr = [], [], 24000
    for i, (c, x) in enumerate(t[:-1]):
        if c == ' ': words.append(cur); cur = []
        else: cur.append((c, x, t[i + 1][1]))
    words.append(cur); anc = []; assert len(words) == len(beats), (ph, len(words), len(beats))
    for w, b in zip(words, beats):
        if b is None: continue
        i = next((i for i, q in enumerate(w) if q[0] == 'ˈ'), 0); j = next((j for j in range(i, len(w)) if w[j][0] in VOW), i); h = j - 1 if j and w[j - 1][0] in 'ˈˌ' else j; anc.append((w[h][1], w[j][2], w[0][1], b))   # 母音の頭・母音の終わり・語の頭・拍
    b0 = anc[0][3]; lead = anc[0][0]; src, dst, mute = [0., lead], [0., lead], []
    for (v0, v1, _, b), (n0, _, nw, nb) in zip(anc, anc[1:]):
        G = (nb - b) * spb; Lv, Lr = v1 - v0, n0 - v1; at = lead + (b - b0) * spb
        if G >= Lv + Lr:
            k = min(most, (G - Lr) / Lv); e1 = at + Lv * k; left = G - Lr - Lv * k; src += [v1]; dst += [e1]
            if left > .004: src += [nw - 1e-4, nw]; dst += [e1 + nw - v1, e1 + nw - v1 + left]; mute.append((e1 + nw - v1, e1 + nw - v1 + left))
            worst.append((round(k, 2), ph, voice))
        else: worst.append((round(G / (Lv + Lr), 2), ph, voice))
        src += [n0]; dst += [at + G]
    src.append(src[-1] + 9); dst.append(dst[-1] + 9); total = min(dst[-2] + tail + .05, dst[-2] + end - anc[-1][0] + .06); y = wsola(a, sr, src, dst, total); g = np.ones(len(y)); f = int(.012 * sr)
    for m0, m1 in mute:
        i, j = int(m0 * sr), min(len(y), int(m1 * sr))
        if j - i > 2 * f: g[i:i + f] = np.linspace(1, 0, f); g[i + f:j - f] = 0; g[j - f:j] = np.linspace(0, 1, f)
    y *= g; f = int(.05 * sr); y[-f:] *= np.linspace(1, 0, f); y /= max(1e-6, np.sqrt(np.mean(y[np.abs(y) > .02 * np.abs(y).max()] ** 2))) / .13
    n = len(y) * 2; Y = np.fft.rfft(y); Z = np.zeros(n // 2 + 1, complex); Z[:len(Y)] = Y; return np.fft.irfft(Z, n) * 2, lead, b0

# ---------- 楽器 ----------
def env(n, d): return np.exp(-np.arange(n) / R / d)
def tone(f0, f1, d, n=.3, k=.03):
    m = int(n * R); f = f1 + (f0 - f1) * np.exp(-np.arange(m) / R / k); return np.sin(2 * np.pi * np.cumsum(f) / R) * env(m, d) * np.minimum(1, np.arange(m) / 60)
def lp(x, fc):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / R); return np.fft.irfft(X / (1 + (f / fc) ** 4), len(x))
def mp3(p):
    b = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-ar', str(R), '-ac', '1', '-f', 'f32le', '-'], capture_output=True, check=True).stdout; return np.frombuffer(b, np.float32).astype(np.float64)
clap = mp3(CLAP); clap = clap[np.argmax(np.abs(clap) > .1 * np.abs(clap).max()):][:int(.3 * R)]; clap = lp(clap, 5200); clap *= .5 / np.abs(clap).max()
kick = tone(120, 50, .11, .35) * .8; knee = tone(210, 95, .05, .2) * .5 + lp(rng.standard_normal(int(.2 * R)), 900) * env(int(.2 * R), .018) * .5
hi, lo = tone(360, 300, .06, .25, .01) * .33, tone(235, 190, .09, .3, .012) * .4
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def bass(m, d):
    n = int(d * R); t = np.arange(n) / R; f = hz(m); return (np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t) + .12 * np.sin(6 * np.pi * f * t)) * np.exp(-t / .45) * np.minimum(1, t / .006) * np.minimum(1, (d - t) / .02) * .34
def mar(m, v=1.):
    n = int(.55 * R); t = np.arange(n) / R; f = hz(m); return (np.sin(2 * np.pi * f * t) * np.exp(-t / .17) + .22 * np.sin(2 * np.pi * 3.93 * f * t) * np.exp(-t / .04)) * np.minimum(1, t / .002) * .2 * v
def uke(m, v=1., d=.7):   # 弦(はじいた弦の計算)
    n = int(d * R); p = R / hz(m); L = int(p); b = lp(rng.standard_normal(L * 4), 3200)[:L]; b -= b.mean(); y = np.zeros(n); y[:L] = b
    for i in range(L, n, L - 1):
        k = min(L - 1, n - i); a = y[i - L:i - L + k]; c = y[i - L + 1:i - L + 1 + k]; y[i:i + k] = .497 * (a + c)
    y = rs(y, L / p * 1.0 if L else 1); y = np.pad(y, (0, max(0, n - len(y))))[:n]; return y / (np.abs(y).max() + 1e-9) * .17 * v * np.minimum(1, (n - np.arange(n)) / 900)
def vocoder(v, notes, n):
    """声の口の動きを、のこぎり波の音程に乗せる(ルルが歌う)。notes=[(頭, 長さ, MIDI)]"""
    car = np.zeros(n); t = np.arange(n) / R
    for a, d, m in notes:
        i, j = int(a * R), min(n, int((a + d) * R)); q = t[i:j] - a
        for mm, g in ((m, 1.), (m - 12, .5)):
            f = hz(mm) * (1 + .004 * np.sin(2 * np.pi * 5.5 * q) * np.minimum(1, q / .2)); ph = np.cumsum(f) / R; car[i:j] += g * (2 * (ph % 1) - 1) * np.minimum(1, q / .01) * np.minimum(1, (d - q) / .02)
    car += rng.standard_normal(n) * .12; N, H = 1024, 256; w = np.hanning(N + 1)[:N]; e = np.geomspace(120, 9000, 27); f = np.fft.rfftfreq(N, 1 / R); W = np.array([np.clip(1 - np.abs(np.log(np.maximum(f, 1) / c)) / np.log(e[1] / e[0]), 0, 1) for c in e]); y = np.zeros(n + N); v = np.pad(v, (0, N)); car = np.pad(car, (0, N))
    for i in range(0, n, H):
        A, C = np.fft.rfft(v[i:i + N] * w), np.fft.rfft(car[i:i + N] * w); ea, ec = np.sqrt(W @ np.abs(A) ** 2), np.sqrt(W @ np.abs(C) ** 2 + 1e-9); y[i:i + N] += np.fft.irfft(C * ((ea / ec) @ W), N) * w
    y = y[:n]; r = np.sqrt(np.mean(y[np.abs(y) > .02 * np.abs(y).max()] ** 2)); return y / r * .13

class Song:
    def __init__(s, bars):   # bars=[1拍の秒]×小節
        s.sp = bars; s.o = 0; s.st = [.25]   # o=小節の番号のずらし(つなげた形で、歌を後ろに置く)
        for b in bars: s.st.append(s.st[-1] + 4 * b)
        s.n = int((s.st[-1] + 1.6) * R); s.mu = np.zeros(s.n); s.vo = np.zeros(s.n); s.lines = []; s.beats = []; s.sec = []
    def b1(s, bar): return s.sp[bar + s.o]   # その小節の1拍の秒
    def t(s, bar, b=0.):
        bar += s.o
        while b < 0 and bar > 0: bar -= 1; b = 4 + b * s.sp[bar + 1] / s.sp[bar]
        while b >= 4 and bar < len(s.sp) - 1: bar += 1; b -= 4
        return s.st[bar] + b * s.sp[bar]
    def add(s, x, at, g=1., v=0):
        i = int(at * R); x = x[max(0, -i):]; i = max(0, i); k = min(len(x), s.n - i); (s.vo if v else s.mu)[i:i + k] += x[:k] * g
    def say(s, bar, b, ph, voice, beats, g=1., pitch=1., speed=1., tail=.34, mute=0, most=1.8):
        y, lead, b0 = phrase(ph, voice, beats, s.b1(bar), pitch, speed, tail, most); at = s.t(bar, b + b0) - lead
        if mute: return y, at
        s.add(y, at, g, 1); return y, at
    def line(s, who, bar, b, ws, end=None):
        """画面の1行: ws=[(字, 1=強い 0=弱い, 拍)]"""
        s.lines.append({'w': who, 'a': round(s.t(bar, b), 3), 'z': round(s.t(bar, b + (end or 2)), 3), 's': [[x[0], x[1], round(s.t(bar, b + x[2]), 3)] for x in ws]})
    def groove(s, bar, lv=1, fill=0):
        """ひざ(1・3拍)と手(2・4拍)。lv で太鼓がふえる"""
        for q in range(4):
            t = s.t(bar, q); hand = q % 2; s.add(clap if hand else knee, t, 1. if hand else .9); s.add(kick, t, .0 if hand else .75); s.beats.append([round(t, 3), hand])
        if lv >= 1: s.add(kick, s.t(bar, 2.5), .45)
        if lv >= 2:
            for q, x, g in ((.5, hi, .7), (1.5, lo, .8), (1.75, lo, .5), (2.5, hi, .7), (3.5, lo, .9)): s.add(x, s.t(bar, q), g)
        if fill:
            for i in range(4): s.add((hi, hi, lo, lo)[i], s.t(bar, 3 + i / 4), .9)
    def save(s, name):
        e = np.sqrt(np.convolve(s.vo ** 2, np.ones(2400) / 2400, 'same')); duck = 1 - .38 * np.clip(e / .07, 0, 1); x = s.mu * duck * .85 + s.vo * 1.18; x = np.tanh(x * 1.05); x *= .89 / np.abs(x).max()
        f = tempfile.mktemp('.f32'); x.astype(np.float32).tofile(f); p = os.path.join(OUT, name + '.mp3')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(R), '-ac', '1', '-i', f, '-map_metadata', '-1', '-c:a', 'libmp3lame', '-b:a', '80k', p], check=True); os.remove(f)
        if os.environ.get('VOICE_DIR'): s.vo.astype(np.float32).tofile(os.path.join(os.environ['VOICE_DIR'], name + '-voice.f32'))   # 声だけ(聞き取りの確かめ用)
        print(name, 'sec', round(s.n / R, 1), 'KB', os.path.getsize(p) // 1000); s.lines.sort(key=lambda l: l['a']); return {'file': name + '.mp3', 'len': round(s.st[-1], 3), 'lines': s.lines, 'beats': s.beats, 'sec': s.sec}
LU = dict(voice='af_heart', pitch=1.17, speed=1.0); GUY = dict(voice='am_michael', pitch=1.04, speed=.95)
def crowd(s, bar, b, ph, beats, g=.5, tail=.34):   # みんなの声(3人)
    for v, p, d in (('af_bella', 1.0, .012), ('am_michael', 1.0, -.01), ('af_nova', 1.06, .02)):
        y, at = s.say(bar, b, ph, v, beats, pitch=p, mute=1, tail=tail); s.add(y, at + d, g, 1)

# ---------- 1 止まらない型 ----------
NT = [60 / 90] * 5 + [60 / 97] * 3 + [60 / 104] * 3 + [60 / 111] * 5   # 16小節
def nonstop(s=None):
    whole = s is None; s = s or Song(NT + [60 / 111]); V = [(41, 65, 69, 72), (41, 65, 69, 74), (46, 65, 70, 74), (48, 64, 67, 72)]
    for b in range(16):
        s.groove(b, 0 if b < 1 else 1 if b < 5 else 2, fill=b in (1, 4, 7, 10, 13, 15)); c = V[b % 4]
        if b >= 1:
            for q in (0, 1.5, 2.5): s.add(bass(c[0], .45 * s.sp[b] * 1.6), s.t(b, q), .9)
        if b >= 2:
            for i, q in enumerate((.5, 1, 1.5, 2.5, 3, 3.5)): s.add(mar(c[1 + (i * 2 + b) % 3], .62 if q >= 2 else .8), s.t(b, q))
    s.say(0, 0, 'hˈA kˈɪŋ!', beats=[0, 1], **LU); s.say(0, 0, 'klˈæp wɪð mˌi!', beats=[2, None, 3], **LU); s.line('L', 0, 0, [('Hey,', 1, 0), ('King!', 1, 1), ('Clap', 1, 2), ('with', 0, 2.5), ('me!', 1, 3)], 4)
    s.say(1, 0, 'wˈʌn, tˈu, θɹˈi, fˈɔɹ!', beats=[0, 1, 2, 3], **LU); s.line('L', 1, 0, [('One,', 1, 0), ('two,', 1, 1), ('three,', 1, 2), ('four!', 1, 3)], 3.4)
    W = [('that', 'ðˈæt', 'ɪz ðˈæt ˈɔl?', [-.5, 0, 1], [('Is', 0, -.5), ('that', 1, 0), ('all?', 1, 1)]), ('then', 'ðˈɛn', 'ænd ðˈɛn? ænd ðˈɛn?', [-.5, 0, .5, 1], [('And', 0, -.5), ('then?', 1, 0), ('And', 0, .5), ('then?', 1, 1)]),
         ('thank', 'θˈæŋk', 'θˈæŋk ju sˌO mˈʌʧ!', [0, .5, None, 1], [('Thank', 1, 0), ('you', 0, .4), ('so', 0, .7), ('much!', 1, 1)]), ('flight', 'flˈIt', 'ɪz ðˈæt ˌWəɹ flˈIt?', [-.5, 0, .5, 1], [('Is', 0, -.5), ('that', 1, 0), ('our', 0, .5), ('flight?', 1, 1)])]
    for i, (w, p, sp, sb, sl) in enumerate(W):
        b = 2 + 3 * i; s.sec.append([round(s.t(b), 3), w])
        for q in (0, 1): s.say(b, q, p + '!', beats=[0], tail=.26, **LU)
        for q in (0, .5, 1): s.say(b + 1, q, p + '!', beats=[0], tail=.2 if q < 1 else .26, **LU)
        s.say(b + 2, 0, sp, beats=sb, tail=.42, **LU)
        for who, o in (('L', 0), ('K', 2)):
            s.line(who, b, o, [(w, 1, 0), (w, 1, 1)]); s.line(who, b + 1, o, [(w, 1, 0), (w, 0, .5), (w, 1, 1)]); s.line(who, b + 2, o, sl)
    s.sec.append([round(s.t(14), 3), ''])
    for b in (14, 15):
        for q, (w, p) in enumerate((x[0], x[1]) for x in W): s.say(b, q, p + '!', beats=[0], tail=.26, g=.8, **LU); crowd(s, b, q, p + '!', [0], .42, .26)
        s.line('A', b, 0, [(x[0], 1, q) for q, x in enumerate(W)], 4)
    if not whole: return s
    s.add(clap, s.t(16)); s.add(kick, s.t(16)); s.add(bass(41, 1.2), s.t(16)); [s.add(mar(m), s.t(16)) for m in (65, 69, 72, 77)]; s.say(16, 0, 'jˈæ!', beats=[0], tail=.5, **LU); crowd(s, 16, 0, 'hˈA!', [0], .5, .5); return s

# ---------- 2 会話の型(空港を走って、飛行機に間に合う) ----------
def talk():
    A, B = 60 / 100, 60 / 114; T = [A] * 9 + [B] * 9 + [B]; s = Song(T); C = [(45, 57, 60, 64), (45, 57, 60, 64), (41, 57, 60, 65), (43, 59, 62, 67)]
    Q = [('wˌɛɹ dˌu wˌi ɡˈO?', [0, None, .5, 1], [('Where', 1, 0), ('do', 0, .33), ('we', 0, .66), ('go?', 1, 1)], 'stɹˈAt, ðˈɛn lˈɛft!', [0, 1, 2], [('Straight,', 1, 0), ('then', 1, 1), ('left!', 1, 2)]),
         ('ænd ðˈɛn?', [.5, 1], [('And', 0, .5), ('then?', 1, 1)], 'ðˈɛn, ðˈæt ɡˈAt!', [0, 1, 2], [('Then', 1, 0), ('that', 1, 1), ('gate!', 1, 2)]),
         ('ɪz ðˈæt ˌWəɹ flˈIt?', [-.5, 0, .5, 1], [('Is', 0, -.5), ('that', 1, 0), ('our', 0, .5), ('flight?', 1, 1)], "jˈɛs, ðˈæts ˌWəɹ flˈIt!", [0, 1, 1.5, 2], [('Yes,', 1, 0), ("that's", 1, 1), ('our', 0, 1.5), ('flight!', 1, 2)]),
         ('wˌi mˈAd ɪt, kˈɪŋ!', [-.5, 0, .5, 1], [('We', 0, -.5), ('made', 1, 0), ('it,', 0, .5), ('King!', 1, 1)], 'θˈæŋk ju sˌO mˈʌʧ!', [0, .5, 1, 2], [('Thank', 1, 0), ('you', 0, .5), ('so', 0, 1), ('much!', 1, 2)])]
    for b in range(18):
        s.groove(b, 1 if b < 9 else 2, fill=b in (0, 8, 9, 17)); k = b - (1 if b < 9 else 2); c = C[(max(0, k) // 2) % 4]
        for q, m in ((0, 0), (1, 0), (1.5, 7), (2, 0), (3, 7), (3.5, 5)): s.add(bass(c[0] + (m if m != 5 else 5), .5 * s.sp[b]), s.t(b, q), .85)
        me = k % 2 == 1
        for i, q in enumerate((.5, 1.5, 2.5, 3.5)): s.add(uke(c[1 + (i + b) % 3] + 12, .55 if me else .75), s.t(b, q)); s.add(uke(c[1 + (i + b + 1) % 3] + 12, .4 if me else .6), s.t(b, q) + .012)
        if not me:
            for q, m in ((3, 2), (3.5, 3)): s.add(mar(c[m] + 12, .6), s.t(b, q))
    s.say(0, 0, 'wˌɪɹ lˈAt! ɹˈʌn, kˈɪŋ!', beats=[-.0, 1, 2, 3], **LU); s.line('L', 0, 0, [("We're", 0, 0), ('late!', 1, 1), ('Run,', 1, 2), ('King!', 1, 3)], 3.4)
    s.say(9, 0, 'fˈæstəɹ! fˈæstəɹ! ɡˈO!', beats=[0, 1, 2.5], **LU); s.line('L', 9, 0, [('Faster!', 1, 0), ('Faster!', 1, 1), ('Go!', 1, 2.5)], 3.4)
    for r in (0, 1):
        for i, (lp_, lb, lw, kp, kb, kw) in enumerate(Q):
            b = (1 if r == 0 else 10) + 2 * i; s.sec.append([round(s.t(b), 3), str(r * 4 + i)]); s.say(b, 0, lp_, beats=lb, tail=.42, **LU); s.line('L', b, 0, lw, 3.2)
            if r == 0: s.say(b + 1, 0, kp, beats=kb, g=.8, tail=.42, **GUY)
            s.line('K', b + 1, 0, kw, 3.4)
    s.add(clap, s.t(18)); s.add(kick, s.t(18)); s.add(bass(36, 1.4), s.t(18)); [s.add(uke(m, .8, 1.3), s.t(18) + .015 * i) for i, m in enumerate((60, 64, 67, 72))]; s.say(18, 0, 'jˈæ!', beats=[0], tail=.5, **LU); return s

# ---------- 3 歌の型 ----------
def song(s=None):
    whole = s is None; s = s or Song([60 / 106] * 18); CH = [(48, 60, 64, 67), (45, 57, 60, 64), (41, 57, 60, 65), (43, 59, 62, 67)]
    LY = [('ðˈæt wˈA, ðˈæt wˈA!', [0, 1, 2, 3], [('That', 1, 0), ('way,', 0, 1), ('that', 1, 2), ('way!', 0, 3)], [(0, 1, 67), (1, 1, 64), (2, 1, 67), (3, .9, 64)]),
          ('ðˈɛn wˌi flˈI!', [0, 1, 2], [('Then', 1, 0), ('we', 0, 1), ('fly!', 1, 2)], [(0, 1, 69), (1, 1, 71), (2, 1.8, 72)]),
          ('θˈæŋk ju, θˈæŋk ju, sˌO mˈʌʧ!', [0, .5, 1, 1.5, 2, 3], [('Thank', 1, 0), ('you,', 0, .5), ('thank', 1, 1), ('you,', 0, 1.5), ('so', 0, 2), ('much!', 1, 3)], [(0, .5, 69), (.5, .5, 69), (1, .5, 72), (1.5, .5, 69), (2, 1, 67), (3, .9, 65)]),
          ('flˈIt tə ðə skˈI!', [0, 1, 1.5, 2], [('Flight', 1, 0), ('to', 0, 1), ('the', 0, 1.5), ('sky!', 1, 2)], [(0, 1, 67), (1, .5, 65), (1.5, .5, 62), (2, 1.8, 60)])]
    for b in range(17):
        r = (b - 1) // 4 if b else -1; up = 2 if r == 3 else 0; s.groove(b, (0 if whole else 2) if b < 1 else 1 if r < 1 else 2, fill=b in (0, 4, 8, 12, 16)); c = [m + up for m in CH[(b - 1) % 4 if b else 3]]
        for q, m in ((0, 0), (1.5, 0), (2, 7), (3.5, 0)): s.add(bass(c[0] - (12 if c[0] > 47 else 0) + (m if c[0] < 46 else m - 0), .55 * s.b1(b)), s.t(b, q), .9 if b or not whole else .0)
        for q, g in ((0, .7), (1, .55), (1.5, .75), (2.5, .75), (3, .55), (3.5, .7)):
            for i, m in enumerate(c[1:]): s.add(uke(m + 12, g * .62), s.t(b, q) + .011 * i)
        if r >= 0:
            for q, d, m in LY[(b - 1) % 4][3]: s.add(mar(m + up + (12 if r == 3 else 0), .9 if r in (0, 2) else .7), s.t(b, q))
    if not whole:
        for i, m in enumerate((62, 64, 65)): s.add(mar(m, .8), s.t(0, 3 + i / 3))   # 歌の最初の音へ上がる
    s.say(0, 0, 'lˈɛts sˈɪŋ, kˈɪŋ!', beats=[0, 1, 2], **LU); s.line('L', 0, 0, [("Let's", 1, 0), ('sing,', 1, 1), ('King!', 1, 2)], 3.2)
    for r in range(4):
        up = 2 if r == 3 else 0; s.sec.append([round(s.t(1 + 4 * r), 3), 'LAKA'[r]])
        for i, (ph, bt, ws, no) in enumerate(LY):
            b = 1 + 4 * r + i; s.line('LAKA'[r], b, 0, ws, 4)
            if r != 2:
                y, at = s.say(b, 0, ph, beats=bt, mute=1, tail=.8, most=3, **LU); buf = np.zeros(s.n); k = int(at * R); m = min(len(y), s.n - k); buf[k:k + m] = y[:m]; k0 = max(0, k - 2000); k1 = min(s.n, k + m + 2000); sp = s.b1(b)
                nt = [(max(0, s.t(b, q) - k0 / R - (.12 if j == 0 else 0)), d * sp + (.12 if j == 0 else 0), mm + up) for j, (q, d, mm) in enumerate(no)]; vv = vocoder(buf[k0:k1], nt, k1 - k0); s.vo[k0:k1] += vv * .62 + buf[k0:k1] * .5
                if r: crowd(s, b, 0, ph, bt, .3 if r == 1 else .36, .5)
            else: crowd(s, b, 0, 'hˈA!', [3.5 if i % 2 == 0 else 3], .4, .3)
    s.add(clap, s.t(17)); s.add(kick, s.t(17)); s.add(bass(38, 1.4), s.t(17)); [s.add(uke(m, .8, 1.3), s.t(17) + .015 * i) for i, m in enumerate((62, 66, 69, 74))]; crowd(s, 17, 0, 'jˈæ!', [0], .55, .5); s.say(17, 0, 'jˈæ!', beats=[0], tail=.5, **LU); return s

# ---------- 4 つなげた形(止まらない型 → 歌の型。2026-12-26 キング「つなげる」) ----------
def mix():   # 速さは 90→111 のまま歌へ入る(拍は1つも途切れない)。調は F → C(つなぎの小節の G が橋)
    s = Song(NT + [60 / 111] * 18); nonstop(s); k = len(s.lines); s.o = len(NT); song(s); s.o = 0; s.cut = k; return s

os.makedirs(OUT, exist_ok=True); JS = os.path.join(OUT, '..', 'groove-data.js'); data = {}; ALL = (('mix', mix), ('nonstop', nonstop), ('talk', talk), ('song', song)); only = sys.argv[4:]   # 型の名前を足すと、その型だけ作り直す
if only: data = json.loads(open(JS, encoding='utf-8').read().split('GROOVE_DATA=')[1].rstrip().rstrip(';'))
for k, f in ALL:
    if not only or k in only: x = f(); data[k] = x.save(k); data[k].update({'cut': x.cut} if k == 'mix' else {})   # cut=歌が始まる行の番号
data = {k: data[k] for k, _ in ALL}
open(JS, 'w', encoding='utf-8').write('/* tools/make_groove.py が作る時刻表(手で直さない)。w=だれの番(L=ルル K=キング A=みんな) a・z=始まりと終わり s=[字, 1=強い 0=弱い, 時刻] beats=[時刻, 1=手 0=ひざ] */\nvar GROOVE_DATA=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
worst.sort(); print('伸び縮み 最小', worst[:4], '最大', worst[-6:])

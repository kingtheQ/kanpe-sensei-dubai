#!/usr/bin/env python3
"""試作の声(mp3)を作る。使い方: python3 make_voice.py <Kokoroのフォルダ> <出力先>
 - 声: Kokoro v1.0(Apache-2.0。k2-fsa/sherpa-onnx の GitHub リリース kokoro-multi-lang-v1_0)。賢者=bm_george、お手本=af_heart。どちらも仮の声で、だれかの声の録音・コピーは使わない。
 - ゲームの賢者の本番の声(Azure の Alfie)ではない。Azure・有料の声は使っていない。
 - お手本(them など)は、音ひとつずつの始まりと終わりを times.json に書く(口の動きと文字の色を合わせるため)。"""
import sys, os, re, json, subprocess
import numpy as np, onnxruntime as ort
D, OUT = sys.argv[1], sys.argv[2]; ONLY = sys.argv[3:]; os.makedirs(OUT, exist_ok=True); HERE = os.path.dirname(os.path.abspath(__file__))
TOK = {}
for l in open(os.path.join(D, 'tokens.txt'), encoding='utf-8'):
    k = l.rstrip('\n').rsplit(' ', 1); TOK[k[0] if k[0] else ' '] = int(k[1])
VO = np.fromfile(os.path.join(D, 'voices.bin'), dtype=np.float32).reshape(-1, 510, 1, 256); VI = dict(af_heart=3, bm_george=26)
S = ort.InferenceSession(os.path.join(D, 'model.onnx')); R = 24000
def lex(f):
    d = {}
    for l in open(os.path.join(D, f), encoding='utf-8'):
        a = l.rstrip('\n').split(' '); d.setdefault(a[0], ''.join(a[1:]))
    return d
LX = dict(b=lex('lexicon-gb-en.txt'), a=lex('lexicon-us-en.txt'))
def ph(t, k, over={}):
    o = []
    for w in re.findall(r"[A-Za-z']+|[.,!?]", t):
        if w in '.,!?': o[-1] += w; continue
        lw = w.lower(); p = over.get(lw) or {'a': 'ɐ', 'the': 'ðə', 'to': 'tə', 'd': 'dˈiː', 'listened': 'lˈɪsənd', 'z': 'zˈɛd' if k == 'b' else 'zˈiː'}.get(lw) or LX[k].get(lw); assert p, 'no word: ' + w; o.append(p)
    r = ' '.join(o); assert all(c in TOK for c in r), r; return r
def say(p, v, speed, dur=False):
    ids = [TOK[c] for c in p]
    a, du = S.run(None, {'tokens': np.array([[0] + ids + [0]], np.int64), 'style': VO[VI[v]][len(ids)], 'speed': np.array([speed], np.float32)}); a = a.reshape(-1).astype(np.float64); du = np.asarray(du).reshape(-1)   # du = 声を作る部品が決めた、記号1つずつの長さ(600サンプル=25ミリ秒が1)
    e = np.where(np.abs(a) > .012 * np.abs(a).max())[0]; cut = max(0, e[0] - 700); assert len(du) == len(ids) + 2 and abs(int(du.sum()) * 600 - len(a)) <= 600, (len(du), len(ids), int(du.sum()) * 600, len(a))
    a = a[cut:e[-1] + 1600]; a[-900:] *= np.linspace(1, 0, 900)
    if not dur: return a
    t = np.cumsum(np.concatenate([[0], du])) * 600 - cut - int(.075 * R);   # 部品の長さは音より3つぶん(75ミリ秒)うしろにずれている。Kokoro の公式の時刻の出し方も3を引く。声の模様(スペクトル)と並べて合うのを見た
    o, st = [], None   # 音ひとつずつの始まり(秒)。強さの印(ˈ ˌ)は、次の音に含める
    for i, c in enumerate(p):
        if c in 'ˈˌ': st = t[i + 1] if st is None else st; continue
        if c in ' .': st = None; continue
        o.append([c, round(max(0, float(t[i + 1] if st is None else st)) / R, 3), round(float(t[i + 2]) / R, 3)]); st = None
    return a, tidy(a, o)
def tidy(a, o):   # th(ð)は、声が小さくなる所〜また大きくなる所に合わせる。はじめの音は声の頭から、終わりの音は声の消える所まで
    n, h = 480, 120; w = np.hanning(n); z = np.fft.rfftfreq(n, 1 / R); b = (z > 300) & (z < 3500)
    e = np.array([10 * np.log10((np.abs(np.fft.rfft(a[i:i + n] * w)) ** 2)[b].sum() + 1e-6) for i in range(0, len(a) - n, h)]); d = e[4:] - e[:-4]; at = lambda i: (i + 2) * h / R + n / 2 / R
    def near(t, k):
        c = [i for i in range(len(d)) if abs(at(i) - t) <= .05]; j = max(c, key=lambda i: k * d[i]); return round(at(j), 3) if k * d[j] > 3 else t
    for i, x in enumerate(o):
        if x[0] == 'ð':
            if i: x[1] = o[i - 1][2] = near(x[1], -1)
            if i + 1 < len(o): x[2] = o[i + 1][1] = near(x[2], 1)
    o[0][1] = 0; o[-1][2] = round((np.where(e > e.max() - 38)[0][-1] * h + n) / R, 3); assert all(x[2] > x[1] for x in o), o; return o
def stretch(a, o, slow, th):   # 高さを変えずに のばす。th だけは 文の中でも th 秒より短くしない(短すぎて、口の形も色も目で追えないため)
    x, y = [0.0], [0.0]
    for c, t0, t1 in o:
        if t0 > x[-1]: y.append(y[-1] + (t0 - x[-1]) / slow); x.append(t0)
        d = (t1 - t0) / (.85 if c in 'ts' else slow);   # 息だけの音は、のばすと ざらつくので少しだけ
        y.append(y[-1] + (max(d, th) if c == 'ð' else d)); x.append(t1)
    y.append(y[-1] + (len(a) / R - x[-1]) / slow); x.append(len(a) / R); W, H, Q = 1200, 600, 260; w = np.hanning(W + 1)[:W]; n = int(y[-1] * R); z = np.concatenate([np.zeros(W), a, np.zeros(2 * W)]); out = np.zeros(n + 2 * W); last = None
    for k in range(0, n + W, H):   # WSOLA: 前の続きに いちばん似た所を、近くから選んで重ねる
        q = int(np.interp(min(k, n) / R, y, x) * R) + W - W // 2
        if last is not None:
            ref = z[last + H:last + H + W]; lo = max(0, q - Q); seg = z[lo:q + Q + W]
            if len(ref) == W and len(seg) > W and np.abs(ref).max() > 1e-4: c = np.correlate(seg, ref, 'valid'); e = np.sqrt(np.convolve(seg ** 2, np.ones(W), 'valid') + 1e-6); q = lo + int(np.argmax(c / e))
        g = z[q:q + W]; out[k:k + len(g)] += g * w[:len(g)]; last = q
    f = lambda t: round(float(np.interp(t, x, y)), 3); return out[W // 2:W // 2 + n], [[c, f(t0), f(t1)] for c, t0, t1 in o]
def hall(x, mix, sec):
    rng = np.random.default_rng(5); n = int(sec * R); ir = rng.normal(size=n) * np.exp(-np.arange(n) / R * 5.2 / sec); ir = np.convolve(ir, np.ones(9) / 9, 'same'); ir[:int(.018 * R)] = 0; ir /= np.sqrt((ir ** 2).sum())
    N = len(x) + n; return np.concatenate([x, np.zeros(n)]) + mix * np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)
def save(name, x, kb=48):
    x = x / np.abs(x).max() * .84
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 's16le', '-ar', str(R), '-ac', '1', '-i', '-', '-b:a', '%dk' % kb, os.path.join(OUT, name + '.mp3')], input=(x * 32767).astype(np.int16).tobytes(), check=True); return round(len(x) / R, 2)
T = json.load(open(os.path.join(OUT, 'times.json'))) if ONLY else {}   # 3つめから words と書くと お手本だけ、end のように行の名前を書くと その行だけ作り直す
for k, (en, _) in json.load(open(os.path.join(HERE, '..', 'lines.json'), encoding='utf-8')).items():
    if ONLY and k not in ONLY: continue
    assert len(re.findall(r'[.!?]', en)) == 1 and en[-1] in '.!?', '1つの行は1つの文にする: ' + en   # キングの実機の声(2026-12-27): 文を区切らず、1回で言い切る
    a = say(ph(en, 'b'), 'bm_george', .95); T['s_' + k] = [save('s_' + k, hall(a, .22, .5)), round(len(a) / R, 2)]
for w, p, s, sp in (('them', 'ðˈɛm.', 'Tell them.', 'tˈɛl ðˌɛm.'), ('there', 'ðˈɛɹ.', "It's over there.", 'ɪts ˈOvɚ ðˈɛɹ.'), ('then', 'ðˈɛn.', 'See you then.', 'sˈi ju ðˈɛn.')):
    if ONLY and 'words' not in ONLY: break
    for tag, v, slow in (('n', .9, 1), ('s', .8, .6)):   # ゆっくり = .8 で作った声を、高さを変えずに引きのばす(.5 で作ると、頭に余分な音が入って them が「It's them」に聞こえた)
        for name, q in (('w', p), ('l', sp)):
            assert all(c in TOK for c in q), q
            a, o = say(q, 'af_heart', v, True)
            if slow < 1: a, o = stretch(a, o, slow, .26)
            T['%s_%s_%s' % (name, w, tag)] = [save('%s_%s_%s' % (name, w, tag), a, 64)] + [o]
json.dump(T, open(os.path.join(OUT, 'times.json'), 'w')); print(json.dumps(T, indent=0))

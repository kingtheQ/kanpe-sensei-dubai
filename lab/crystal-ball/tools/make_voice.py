#!/usr/bin/env python3
"""水晶玉の試作の声(mp3)を作る。使い方: python3 make_voice.py <声のしくみのフォルダ> <出力先>
 - 声: Kokoro v1.0(Apache-2.0。k2-fsa/sherpa-onnx の GitHub リリース kokoro-multi-lang-v1_0)。発音は同梱の辞書(lexicon-gb-en / lexicon-us-en)。
 - 賢者の仮の声。だれかの声の録音・声のコピーは使わない。ゲームの賢者の本番の声(Azure の Alfie)でもない。"""
import sys, os, re, json, subprocess
import numpy as np, onnxruntime as ort
D, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
TOK = {}
for l in open(os.path.join(D, 'tokens.txt'), encoding='utf-8'):
    k = l.rstrip('\n').rsplit(' ', 1); TOK[k[0] if k[0] else ' '] = int(k[1])
VO = np.fromfile(os.path.join(D, 'voices.bin'), dtype=np.float32).reshape(-1, 510, 1, 256)
VI = dict(am_michael=16, bm_daniel=24, bm_fable=25, bm_george=26, bm_lewis=27)
S = ort.InferenceSession(os.path.join(D, 'model.onnx'))
def lex(f):
    d = {}
    for l in open(os.path.join(D, f), encoding='utf-8'):
        a = l.rstrip('\n').split(' '); d.setdefault(a[0], ''.join(a[1:]))
    return d
LX = dict(b=lex('lexicon-gb-en.txt'), a=lex('lexicon-us-en.txt'))
WEAK = dict(a='ɐ', the='ðə', to='tə', my='mI', i='I')
def ph(t, k):
    o = []
    for w in re.findall(r"[A-Za-z']+|[.,!?…]", t):
        lw = w.lower()
        if w in '.,!?…': o[-1] += w; continue
        p = WEAK.get(lw) if lw in WEAK and k == 'a' or lw in ('a', 'the', 'to') else LX[k].get(lw)
        assert p, 'no word: ' + w
        o.append(p)
    r = ' '.join(o); assert all(c in TOK for c in r), [c for c in r if c not in TOK]; return r
def say(t, v, speed):
    p = ph(t, v[0]); ids = [TOK[c] for c in p]
    a = S.run(None, {'tokens': np.array([[0] + ids + [0]], np.int64), 'style': VO[VI[v]][len(ids)], 'speed': np.array([speed], np.float32)})[0].reshape(-1).astype(np.float64)
    e = np.where(np.abs(a) > .012 * np.abs(a).max())[0]; a = a[max(0, e[0] - 700):e[-1] + 1600]; a[-900:] *= np.linspace(1, 0, 900); return a
R = 24000
def hall(x, mix, sec):   # 広間のひびき(計算で作る)
    rng = np.random.default_rng(5); n = int(sec * R); ir = rng.normal(size=n) * np.exp(-np.arange(n) / R * 5.2 / sec); ir = np.convolve(ir, np.ones(9) / 9, 'same'); ir[:int(.018 * R)] = 0; ir /= np.sqrt((ir ** 2).sum())
    N = len(x) + n; return np.concatenate([x, np.zeros(n)]) + mix * np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)
def save(name, x, kb):
    x = x / np.abs(x).max() * .84; p = os.path.join(OUT, name + '.mp3')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 's16le', '-ar', str(R), '-ac', '1', '-i', '-', '-b:a', '%dk' % kb, p], input=(x * 32767).astype(np.int16).tobytes(), check=True); return round(len(x) / R, 2), os.path.getsize(p)
SAGE = dict(three="My magic works three times. No more.", tell="Tell the crystal three feelings.", born="Your voice is born.", stroke="Now, stroke the crystal, gently.", last="Listen well. This is the last time.", weave="Keep stroking. Your voice is taking shape.", hear="I could not hear you. Speak once more.")
ASK = dict(joy="What made you happy?", wow="What surprised you?", hope="What are you looking forward to?")
rep = {}
for k, t in [('s_' + a, b) for a, b in SAGE.items()] + [('q_' + a, b) for a, b in ASK.items()]:
    ps = [say(q.strip(), 'bm_george', .80) for q in re.findall(r'[^.!?]+[.!?]', t)]; x = np.concatenate(sum([[p, np.zeros(int(.34 * R))] for p in ps], [])); x = np.interp(np.arange(int(len(x) / .94)) * .94, np.arange(len(x)), x)   # すこし低く
    rep[k] = save(k, hall(x, .34, 1.5), 48)
print(json.dumps(rep, indent=0))

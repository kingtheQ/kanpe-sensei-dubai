#!/usr/bin/env python3
"""試作の声(mp3)を作る。使い方: python3 make_voice.py <Kokoroのフォルダ> <出力先>
 - 声: Kokoro v1.0(Apache-2.0。k2-fsa/sherpa-onnx の GitHub リリース kokoro-multi-lang-v1_0)。賢者=bm_george、お手本=af_heart。どちらも仮の声で、だれかの声の録音・コピーは使わない。
 - ゲームの賢者の本番の声(Azure の Alfie)ではない。Azure・有料の声は使っていない。
 - お手本(them など)は、はじめの音(th)がどこで終わるかを測って times.json に書く(口の動きを合わせるため)。"""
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
def say(p, v, speed):
    ids = [TOK[c] for c in p]
    a = S.run(None, {'tokens': np.array([[0] + ids + [0]], np.int64), 'style': VO[VI[v]][len(ids)], 'speed': np.array([speed], np.float32)})[0].reshape(-1).astype(np.float64)
    e = np.where(np.abs(a) > .012 * np.abs(a).max())[0]; a = a[max(0, e[0] - 700):e[-1] + 1600]; a[-900:] *= np.linspace(1, 0, 900); return a
def hall(x, mix, sec):
    rng = np.random.default_rng(5); n = int(sec * R); ir = rng.normal(size=n) * np.exp(-np.arange(n) / R * 5.2 / sec); ir = np.convolve(ir, np.ones(9) / 9, 'same'); ir[:int(.018 * R)] = 0; ir /= np.sqrt((ir ** 2).sum())
    N = len(x) + n; return np.concatenate([x, np.zeros(n)]) + mix * np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)
def save(name, x, kb=48):
    x = x / np.abs(x).max() * .84
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 's16le', '-ar', str(R), '-ac', '1', '-i', '-', '-b:a', '%dk' % kb, os.path.join(OUT, name + '.mp3')], input=(x * 32767).astype(np.int16).tobytes(), check=True); return round(len(x) / R, 2)
T = json.load(open(os.path.join(OUT, 'times.json'))) if ONLY else {}   # 3つめに words と書くと、お手本だけ作り直す
for k, (en, _) in json.load(open(os.path.join(HERE, '..', 'lines.json'), encoding='utf-8')).items():
    if ONLY: break
    assert len(re.findall(r'[.!?]', en)) == 1 and en[-1] in '.!?', '1つの行は1つの文にする: ' + en   # キングの実機の声(2026-12-27): 文を区切らず、1回で言い切る
    a = say(ph(en, 'b'), 'bm_george', .95); T['s_' + k] = [save('s_' + k, hall(a, .22, .5)), round(len(a) / R, 2)]
def onset(a):   # はじめの音の終わり: 音の大きさ(10ミリ秒ごと)が、最大の55%を こえる所
    n = 240; e = np.array([np.sqrt((a[i:i + n] ** 2).mean()) for i in range(0, len(a) - n, n)]); return round(float(np.argmax(e > .55 * e.max()) * n / R), 2)
for w, p, s, sp in (('them', 'ðˈɛm.', 'Tell them.', 'tˈɛl ðˌɛm.'), ('there', 'ðˈɛɹ.', "It's over there.", 'ɪts ˈOvɚ ðˈɛɹ.'), ('then', 'ðˈɛn.', 'See you then.', 'sˈi ju ðˈɛn.')):
    for tag, v, slow in (('n', .9, 1), ('s', .8, .6)):   # ゆっくり = .8 で作った声を、高さを変えずに引きのばす(.5 で作ると、頭に余分な音が入って them が「It's them」に聞こえた)
        for name, q in (('w', p), ('l', sp)):
            assert all(c in TOK for c in q), q
            a = say(q, 'af_heart', v); o = onset(a)
            if slow < 1:
                a = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-f', 'f32le', '-ar', str(R), '-ac', '1', '-i', '-', '-af', 'atempo=%s' % slow, '-f', 'f32le', '-'], input=a.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).astype(np.float64)
            T['%s_%s_%s' % (name, w, tag)] = [save('%s_%s_%s' % (name, w, tag), a, 64)] + ([round(o / slow, 2)] if name == 'w' else [])
json.dump(T, open(os.path.join(OUT, 'times.json'), 'w')); print(json.dumps(T, indent=0))

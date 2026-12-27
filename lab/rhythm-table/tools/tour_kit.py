"""リズムのテーブル 都市の曲(1都市3曲)の部品。声・拍・曲づくりの土台は make_groove.py。
 - 楽器は全部この中で計算して作る(外の音源・既存の曲は使わない)。高いシャカシャカした音は入れない。
 - 曲の中身(言葉・メロディ・拍・場面)は tour_songs.py に書く。"""
import re, functools, os, json
import numpy as np
import make_groove as G
from make_groove import R, Song, hz, lp, tone, env, uke, mar, kal, ep, bass, clap, knee, kick, hi, lo, vocoder, rng
G.phrase.loose = True; C = functools.lru_cache(None)

# ---------- 楽器(音の高さ, 長さ秒) ----------
def T(d): return np.arange(int(d * R)) / R
def out(x, a=.004, r=.03):
    n = len(x); i, j = max(1, int(a * R)), max(1, int(r * R)); x = x.copy(); x[:i] *= np.linspace(0, 1, i); x[-j:] *= np.linspace(1, 0, j); return x
def nz(d, fc, dec, hp=0):
    x = lp(rng.standard_normal(int(d * R)), fc) * env(int(d * R), dec)
    if hp: x = x - lp(x, hp)
    return x / (np.abs(x).max() + 1e-9)
def ks(m, d, fc=3200, damp=.497, det=1.):   # はじいた弦
    f = hz(m) * det; n = int(d * R); p = R / f; L = max(2, int(p)); b = lp(np.random.default_rng(int(m * 7)).standard_normal(L * 4), fc)[:L]; b -= b.mean(); y = np.zeros(n); y[:L] = b
    for i in range(L, n, L - 1):
        k = min(L - 1, n - i); a = y[i - L:i - L + k]; c = y[i - L + 1:i - L + 1 + k]; y[i:i + k] = damp * (a + c)
    y = G.rs(y, L / p); y = np.pad(y, (0, max(0, n - len(y))))[:n]; return out(y / (np.abs(y).max() + 1e-9), .001, .04)
def reed(m, d, hs, det=(1.,), vib=0., fc=3000):
    t = T(d); x = np.zeros(len(t)); f = hz(m) * (1 + vib * np.sin(2 * np.pi * 5.2 * t) * np.minimum(1, t / .3)); p = np.cumsum(f) / R
    for e in det:
        for i, h in enumerate(hs, 1):
            if h: x += h * np.sin(2 * np.pi * i * p * e + i * e * 9)
    x = lp(x, fc); return x / (np.abs(x).max() + 1e-9)
SAW = [1 / i for i in range(1, 13)]; SQ = [1, 0, .33, 0, .2, 0, .14, 0, .11]
I = {}
def ins(f): I[f.__name__] = C(f); return f
@ins
def koto(m, d): return ks(m, 1.3, 4200, .4985) * .24
@ins
def shami(m, d): x = ks(m, .34, 4600, .492); k = nz(.03, 2500, .008); x[:len(k)] += k * .5; return x * .2
@ins
def bouz(m, d): return (ks(m, .8, 4600, .4975) + ks(m, .8, 4600, .4975, 1.006) + .6 * ks(m + 12, .8, 4600, .496)) * .1
@ins
def mando(m, d):   # つづけてはじく(トレモロ)
    y = np.zeros(int((max(d, .3) + .4) * R)); a = ks(m, .35, 4600, .495); b = ks(m, .35, 4600, .495, 1.005)
    for i in range(max(1, int(d / .085))): k = int(i * .085 * R); y[k:k + len(a)] += (a if i % 2 else b) * (.75 + .25 * (i % 2 == 0))
    return y * .12
@ins
def oud(m, d): x = ks(m, .9, 2100, .4965); k = nz(.02, 1500, .006); x[:len(k)] += k * .3; return (x + .5 * np.pad(ks(m - 12, .9, 1600, .496), (0, 0))[:len(x)]) * .2
@ins
def fado(m, d): return (ks(m, .95, 5000, .498) + .7 * ks(m + 12, .95, 5000, .4975, 1.003)) * .13
@ins
def banjo(m, d): x = ks(m, .3, 5200, .4915); return x * .21
@ins
def slack(m, d): return ks(m, 1.6, 2600, .4988) * .23
@ins
def surf(m, d): x = ks(m, .7, 4000, .4975); t = np.arange(len(x)) / R; return x * (1 - .45 * (1 + np.sin(2 * np.pi * 7.5 * t)) / 2) * .24
@ins
def phin(m, d): x = np.tanh(3 * ks(m, .4, 3600, .4965)); return lp(x, 2600) * .13
@ins
def steel(m, d):   # すべる弦
    d = max(d, .5) + .25; t = T(d); f = hz(m) * 2 ** (-2.2 / 12 * np.exp(-t / .07)) * (1 + .006 * np.sin(2 * np.pi * 5.4 * t) * np.minimum(1, t / .35)); p = np.cumsum(f) / R; return out((np.sin(2 * np.pi * p) + .4 * np.sin(4 * np.pi * p) + .2 * np.sin(6 * np.pi * p)) * np.exp(-t / .9), .012, .15) * .13
@ins
def piano(m, d):
    t = T(min(1.5, max(.35, d + .3))); f = hz(m); return out(sum(np.sin(2 * np.pi * f * h * (1 + .0004 * h * h) * t) * a * np.exp(-t * (1.6 + .9 * h)) for h, a in enumerate((1, .55, .32, .2, .12, .07), 1)), .002, .09) * .13
@ins
def honky(m, d): a = piano(m, d); b = G.rs(a, 1.006); a = a.copy(); a[:len(b)] += b[:len(a)]; return a * .62
@ins
def acc(m, d): return out(reed(m, max(.09, d), [1, .7, .5, .35, .25, .18, .12, .08], (1., 1.006, .995), 0, 2800), .018, .045) * .075
@ins
def organ(m, d): return out(reed(m, max(.09, d), [1, .8, .5, .55, 0, .25, 0, .2], (1., 1.002), .004, 3200), .008, .03) * .075
@ins
def brass(m, d): t = T(max(.1, d)); x = reed(m, max(.1, d), SAW, (1., 1.004), .003, 2300); return out(x * (.55 + .45 * np.minimum(1, t / .07)), .015, .04) * .1
@ins
def flute(m, d): t = T(max(.12, d)); return out(reed(m, max(.12, d), [1, .22, .1], (1.,), .006, 3600) + lp(rng.standard_normal(len(t)), 2200) * .02, .03, .06) * .12
@ins
def horn(m, d): return out(reed(m, max(.2, d), [1, .6, .35, .2, .1], (1., 1.002), .003, 1500), .06, .12) * .13
@ins
def pad(m, d): return out(reed(m, max(.3, d + .2), SAW[:8], (1., 1.007, .993), 0, 1300), .15, .25) * .055
@ins
def strs(m, d): return out(reed(m, max(.2, d + .05), SAW, (1., 1.005, .995), .004, 2400), .05, .08) * .06
@ins
def pizz(m, d): return ks(m, .28, 1800, .488) * .24
@ins
def syn(m, d):
    t = T(.32); a = reed(m, .32, SAW, (1., 1.008), 0, 3200); b = reed(m, .32, SAW[:4], (1., 1.008), 0, 900); e = np.exp(-t / .05); return out((a * e + b * (1 - e)) * np.exp(-t / .16), .003, .04) * .15
@ins
def box(m, d): t = T(1.1); f = hz(m); return out(np.sin(2 * np.pi * f * t) * np.exp(-t / .4) + .3 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t / .2) + (.12 * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-t / .03) if 5.4 * f < 4600 else 0), .001, .1) * .15
@ins
def vibes(m, d): t = T(1.3); f = hz(m); return out((np.sin(2 * np.pi * f * t) + .15 * np.sin(8 * np.pi * f * t) * np.exp(-t / .06)) * np.exp(-t / .55) * (1 - .25 * np.sin(2 * np.pi * 5 * t)), .002, .1) * .14
@ins
def ranat(m, d): t = T(.4); f = hz(m); return out(sum(np.sin(2 * np.pi * f * h * t) * a * np.exp(-t / q) for h, a, q in ((1, 1, .13), (2, .5, .09), (2.76, .3, .03))), .001, .05) * .15
@ins
def khim(m, d): return (ks(m, .9, 5000, .4982) + ks(m, .9, 5000, .4982, 1.004)) * .11
@ins
def marimba(m, d): return mar(m) * 1.
@ins
def kalimba(m, d): return kal(m)
@ins
def ukul(m, d): return uke(m)
@ins
def epi(m, d): t = T(max(.16, d)); f = hz(m); return out(np.sin(2 * np.pi * f * t + 1.3 * np.exp(-t / .12) * np.sin(2 * np.pi * f * t)) * np.exp(-t / .5), .004, .03) * .08
# ベース
@ins
def ubass(m, d): return bass(m, max(.12, d))
@ins
def tuba(m, d): return out(reed(m, max(.12, d), [1, .6, .35, .2, .1], (1.,), 0, 900), .02, .05) * .3
@ins
def walk(m, d): t = T(max(.15, d)); f = hz(m); x = (np.sin(2 * np.pi * f * t) + .5 * np.sin(4 * np.pi * f * t) + .2 * np.sin(6 * np.pi * f * t)) * np.exp(-t / .3); k = nz(.02, 900, .008); x[:len(k)] += k * .25; return out(x, .004, .03) * .32
@ins
def synb(m, d): return out(np.tanh(1.6 * reed(m, max(.1, d), SQ[:5], (1.,), 0, 700)), .004, .02) * .26
# 打楽器
def dr(): return {
    'clap': clap, 'knee': knee * .9, 'kick': kick * .75, 'hi': hi, 'lo': lo, 'taiko': tone(96, 52, .22, .6, .05) * .85 + np.pad(nz(.06, 700, .02) * .25, (0, int(.6 * R) - int(.06 * R))), 'shime': tone(520, 440, .045, .16, .01) * .3 + nz(.16, 2600, .018) * .12,
    'dum': tone(118, 78, .13, .4, .04) * .7, 'tek': tone(430, 390, .03, .12, .01) * .2 + nz(.12, 2800, .02) * .22, 'ipu': tone(150, 88, .09, .3, .03) * .6, 'brush': nz(.12, 3000, .045, 500) * .13, 'block': tone(820, 800, .028, .1, .01) * .24, 'tock': tone(560, 540, .035, .12, .01) * .27,
    'cow': (tone(540, 540, .06, .22) + .7 * tone(810, 810, .045, .22)) * .13, 'tom1': tone(210, 150, .11, .3, .03) * .42, 'tom2': tone(150, 98, .15, .4, .04) * .5, 'snare': tone(200, 170, .05, .18, .01) * .3 + nz(.18, 3600, .05) * .24, 'sub': tone(95, 46, .28, .7, .04) * .75,
    'gong': (tone(110, 108, .9, 1.6) + .6 * tone(164, 163, .7, 1.6) + .4 * tone(247, 246, .4, 1.6)) * .3, 'ching': (tone(1180, 1178, .16, .5) + .6 * tone(1770, 1768, .09, .5)) * .06, 'chup': tone(1180, 1100, .025, .1) * .07, 'tbell': (tone(784, 783, .22, .6) + .5 * tone(1568, 1566, .1, .6)) * .1, 'stomp': tone(105, 55, .1, .3, .03) * .7 + nz(.3, 500, .04) * .3, 'crick': tone(1050, 1050, .02, .08) * .1, 'hum': tone(72, 72, .5, 1.) * .3,
    'rim': tone(620, 600, .018, .08, .01) * .3 + nz(.08, 2400, .01) * .15}
DR = dr()

# ---------- 和音・音階 ----------
SC = dict(major=(0, 2, 4, 5, 7, 9, 11), minor=(0, 2, 3, 5, 7, 8, 10), harm=(0, 2, 3, 5, 7, 8, 11), dor=(0, 2, 3, 5, 7, 9, 10), mix=(0, 2, 4, 5, 7, 9, 10), lyd=(0, 2, 4, 6, 7, 9, 11), hij=(0, 1, 4, 5, 7, 8, 10), yo=(0, 2, 5, 7, 9), ins=(0, 1, 5, 7, 8), pen=(0, 2, 4, 7, 9), blu=(0, 3, 5, 6, 7, 10))
Q = {'': (0, 4, 7), 'm': (0, 3, 7), '7': (0, 4, 7, 10), 'm7': (0, 3, 7, 10), 'M7': (0, 4, 7, 11), '6': (0, 4, 7, 9), 'm6': (0, 3, 7, 9), 'sus': (0, 5, 7), 'd': (0, 3, 6), '5': (0, 7, 12), '9': (0, 4, 10, 14), 'm9': (0, 3, 10, 14)}
PC = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
@C
def chord(n, key):
    m = re.match(r'([A-G])([#b]?)(.*)$', n); r = (PC[m[1]] + (m[2] == '#') - (m[2] == 'b') + key) % 12; q = Q[m[3]]; lo_ = 57; v = sorted(lo_ + (r + i - lo_) % 12 for i in q); b = 36 + (r - 4) % 12 + 4 - (12 if (r - 4) % 12 + 40 > 50 else 0); return b, v, q   # b=低い根音 v=57〜68 の和音
def deg(s, sc, key):   # '5' '8' '3b' '-6'(低い) → MIDI
    a = {'#': 1, 'b': -1}.get(s[-1], 0) if not (s == '7b' and SC[sc][-1] == 10) else 0; n = int(s.rstrip('#b')); sc = SC[sc]; k = len(sc); i = n - 1 if n > 0 else n; return 60 + key + 12 * (i // k) + sc[i % k] + a

# ---------- 言葉 → 音の記号 ----------
LEX = {}
for l in open(os.path.join(G.D, 'lexicon-us-en.txt'), encoding='utf-8'):
    q = l.split(); LEX.setdefault(q[0], ''.join(q[1:]).replace('ɾ', 'T'))
WEAK = dict(a='ɐ', an='ən', the='ðə', to='tə', of='əv', at='æt', on='ɔn', **{'in': 'ɪn', 'and': 'ænd', 'for': 'fɔɹ', 'is': 'ɪz', 'as': 'æz', 'or': 'ɔɹ'}, it='ɪt', you='ju', your='jʊɹ', me='mi', my='mI', we='wi', us='ʌs', can='kæn', do='dʊ', are='ɑɹ', i='I', he='hi', she='ʃi', his='hɪz', her='hɜɹ', they='ðA', them='ðɛm', our='Wəɹ', so='sO', but='bʌt', was='wʌz', were='wɜɹ', be='bi', am='æm', that='ðæt', some='sʌm', have='hæv', has='hæz', will='wɪl', **{'with': 'wɪð', 'from': 'fɹʌm'}, by='bI', up='ʌp', there='ðɛɹ')
XL = {'king': 'kˈɪŋ', 'yeah': 'jˈæ', 'hey': 'hˈA', 'ha': 'hˈɑ', 'opa': 'ˈOpə', 'ciao': 'ʧˈW', 'aloha': 'əlˈOhˌɑ', 'ho': 'hˈO', 'whee': 'wˈi', 'wow': 'wˈW', 'ooh': 'ˈu', 'la': 'lˈɑ', 'mmm': 'ˈʌm', 'nata': 'nˈɑTə', 'laksa': 'lˈɑksə', "let's": 'lˈɛts', "it's": 'ɪts', "that's": 'ðæts', "i'm": 'Im', "don't": 'dˈOnt', "here's": 'hɪɹz', "what's": 'wʌts', "there's": 'ðɛɹz', "i'll": 'Il', "we're": 'wɪɹ', "you're": 'jʊɹ', "we'll": 'wil', "they're": 'ðɛɹ', "isn't": 'ˈɪzᵊnt', "can't": 'kˈænt', "where's": 'wˈɛɹz', "who's": 'hˈuz', "i've": 'Iv', 'choo': 'ʧˈu', 'ding': 'dˈɪŋ', 'dong': 'dˈɔŋ', 'olives': 'ˈɑləvz', 'ahoy': 'əhˈY', 'tock': 'tˈɑk', 'zoom': 'zˈum', 'yum': 'jˈʌm', 'woo': 'wˈu', 'harbour': 'hˈɑɹbəɹ', 'whoa': 'wˈO', 'santa': 'sˈæntə', 'souq': 'sˈuk', 'yalla': 'jˈælə', 'buono': 'bwˈOnO'}
def say_ph(w, strong):
    k = re.sub(r"[^a-z_']", '', w.lower()).strip("'"); p = w.rstrip()[-1]; p = p if p in ',.!?' else ''
    if not k or k.strip('_') == '': return None
    if k in LINK: return LINK[k] + p
    if not strong and k in WEAK: return WEAK[k] + p
    x = XL.get(k) or LEX.get(k); assert x, 'IPA: ' + k
    if strong and 'ˈ' not in x:
        x = x.replace('ˌ', ''); i = next(i for i, c in enumerate(x) if c in G.VOW); x = x[:i] + 'ˈ' + x[i:]
    if not strong and sum(c in G.VOW for c in x) == 1: x = x.replace('ˈ', 'ˌ')
    return x + p
LINK = {}
SYL = dict(tomato='to-ma-to', tomatoes='to-ma-toes', potato='po-ta-to', potatoes='po-ta-toes', banana='ba-na-na', zucchini='zuc-chi-ni', elephant='el-e-phant', wonderful='won-der-ful', animal='an-i-mal', family='fam-i-ly', beautiful='beau-ti-ful')

# ---------- 1行の書き方:  "0 1 2 3| *Look,/5 at/3 *that!/8"   *=強い  /=音程(音節ごとに - でつなぐ)  @=拍  |の前=強い所の拍 ----------
def steps(n, g, feel):
    for s in {'s': (.5, .25), 't': (1 / 3, 1 / 6), 'w': (1, .5, .25), '7': (1, .5)}[feel]:
        if s * n < g - .01: return s
    return g / (n + 1)
GRID = {('s', 'h'): {1: [0], 2: [0, 1], 3: [0, .5, 1], 4: [0, .5, 1, 1.5]}, ('t', 'h'): {1: [0], 2: [0, 1], 3: [0, 2 / 3, 4 / 3]}, ('w', 'h'): {1: [0], 2: [0, 1], 3: [0, 1, 2]}, ('7', 'h'): {1: [0], 2: [0, 3], 3: [0, 3, 5]},
        ('s', 'f'): {1: [0], 2: [0, 2], 3: [0, 1, 2], 4: [0, 1, 2, 3]}, ('t', 'f'): {1: [0], 2: [0, 2], 3: [0, 1, 2], 4: [0, 1, 2, 3]}, ('w', 'f'): {1: [0], 2: [0, 3], 3: [0, 2, 3], 4: [0, 2, 3, 5], 5: [0, 1, 2, 3, 5], 6: [0, 1, 2, 3, 4, 5]}, ('7', 'f'): {1: [0], 2: [0, 7], 3: [0, 3, 7], 4: [0, 3, 7, 10], 5: [0, 3, 5, 7, 10], 6: [0, 3, 5, 7, 10, 12]}}
def num(x): x = float(x); r = round(x * 3) / 3; return r if abs(x - r) < .008 else x   # .67 は 2/3
def parse(tx, feel, full):
    gr = None
    if '|' in tx: a, tx = tx.split('|', 1); gr = [num(x) for x in a.split()]
    W = []
    for q in tx.split():
        m = re.match(r'(\*?)([^@/]+)(?:@(-?[\d.]+))?(?:/([-\d#b,]+))?$', q); assert m, q
        W.append(dict(s=1 if m[1] else 0, w=m[2].replace('_', ' ') if m[2].strip('_!?.,') else m[2], raw=m[2], b=num(m[3]) if m[3] else None, n=m[4].split(',') if m[4] else []))
    st = [w for w in W if w['s']]; fr = [w for w in st if w['b'] is None]; gr = gr or GRID[(feel, 'f' if full else 'h')][len(st)]
    for w, g in zip(st, gr): w['b'] = g if w['b'] is None else w['b']
    assert all(w['b'] is not None for w in st), tx
    i = 0
    while i < len(W):
        if W[i]['b'] is not None: i += 1; continue
        j = i
        while j < len(W) and W[j]['b'] is None: j += 1
        sy = [max(1, sum(c in G.VOW for c in (say_ph(w['raw'], 0) or ''))) for w in W[i:j]]; n = sum(sy); a = W[i - 1]['b'] if i else None; z = W[j]['b'] if j < len(W) else None
        s = steps(n, z - a if a is not None and z is not None else 99, feel); s = min(s, .5 if feel == 's' else 1 / 3 if feel == 't' else 1)
        if a is None: s = min(s, {'s': .5, 't': 1 / 3, 'w': 1, '7': 1}[feel] / n)   # 頭の弱い言葉は、前の番の終わりにかぶらないように短く
        for k in range(j - i): W[i + k]['b'] = (z - s * sum(sy[k:])) if z is not None else a + s * (sum(sy[:k]) + 1)   # 音節の数だけ場所をとる
        i = j
    assert '#' not in ''.join(w['raw'] for w in W), tx
    assert all(a['b'] < b['b'] for a, b in zip(W, W[1:])), (tx, [w['b'] for w in W]); return W
VOICE = dict(L=dict(voice='af_heart', pitch=1.17, speed=1.0))

# ---------- 曲を組み立てる ----------
FEEL = {'s': (4, 16), 't': (4, 12), 'w': (6, 12), '7': (14, 14)}   # 1ます(cell)の拍の数と、型の細かさ
class Tour(Song):
    """x=曲の中身(tour_songs.py)。1ます=ルルが半分・キングが半分。言葉の部 → 呼びかけ → 歌の部 → おしまい"""
    def __init__(s, k, x, crowd):
        s.k, s.x, s.f = k, x, x['feel']; s.H = FEEL[s.f][0] / 2; s.NS = FEEL[s.f][1]; LINK.clear(); LINK.update(x.get('link', {})); s.key = x.get('key', 0); s.sc = x.get('scale', 'major'); s.cw = crowd
        s.warm = [c for c in x['warm']]; s.form = [g.split() for g in x['form'].split(' / ')]; nf = sum(len(g) for g in s.form); s.nw = len(s.warm); s.N = s.nw + 1 + nf
        tp = x['bpm'] if isinstance(x['bpm'], (list, tuple)) else [x['bpm']]; seg = [60 / t for t in tp]; B = [seg[min(len(seg) - 1, i * len(seg) // s.N)] for i in range(s.N)] + [seg[-1]]   # 速さ(だんだん速く)
        super().__init__(B, FEEL[s.f][0]); s.pc = np.zeros(s.n); s.VO = dict(L=dict(voice='af_heart', pitch=1.17, speed=1.0), G=x.get('g', {}).get('v')); s.LY = [parse(l, s.f, True) for l in x['lines']]; s.tight = []; [s.fit(W, seg[-1], 3, 'LAG' if 'G' in x['form'] else 'LA') for W in s.LY]
    def ph(s, W): return [(say_ph(w['raw'], w['s']), None if w.get('free') else w['b']) for w in W if say_ph(w['raw'], w['s'])]
    def fit(s, W, spb, most=1.8, who='L'):
        """弱い言葉を細かい拍に置くと早口になりすぎる行は、強い言葉だけを拍に合わせ、間の弱い言葉は自然な長さのままにする(画面の印も、その時刻に合わせる)"""
        V = [w for w in W if say_ph(w['raw'], w['s'])]
        if len(V) < 2: return W
        vs = [(q['voice'], q['pitch'], q['speed']) for q in [s.VO['G' if who == 'G' else 'L']]] + ([(v, p, 1.0) for v, p, _ in s.cw] if 'A' in who else []) + ([(s.VO['G']['voice'], s.VO['G']['pitch'], s.VO['G']['speed'])] if who == 'LAG' else [])
        def run(): i = len(G.worst); p = s.ph(W); [G.phrase(' '.join(a for a, _ in p), v, [b for _, b in p], spb, pt, sp, .5, most) for v, pt, sp in vs[::-1]]; q = min([a for a, *_ in G.worst[i:]] or [1]); del G.worst[i:]; return q
        if run() < .66:
            for w in V[1:]: w['free'] = not w['s']
            if not V[0]['s'] and any(w['s'] for w in V): V[0]['free'] = True
            s.tight.append((round(float(run()), 2), ' '.join(w['w'] for w in W))); k = 0; v = G.phrase.vow; a0 = next(w for w in V if not w.get('free')); at = {}
            for w in V: n = sum(c in G.VOW for c in say_ph(w['raw'], w['s'])); ph_ = say_ph(w['raw'], w['s']); j = sum(c in G.VOW for c in ph_[:ph_.index('ˈ')]) if 'ˈ' in ph_ else 0; at[id(w)] = v[k + j]; k += n
            for w in V:
                if w.get('free'): w['b'] = a0['b'] + (at[id(w)] - at[id(a0)]) / spb
            for a, w in zip(V, V[1:]):
                if w.get('free'): w['b'] = max(w['b'], a['b'] + .085 / spb)   # 印がかたまって見えないように
        return W
    def who_say(s, who, b, o, W, tail=.34, g=1., most=1.8):
        p = s.ph(W)
        if not p: return
        ph, bt = ' '.join(a for a, _ in p), [q for _, q in p]
        if who == 'A':
            for v, pt, d in s.cw: y, at = s.say(b, o, ph, v, bt, pitch=pt, mute=1, tail=tail); s.add(y, at + d, .42 * g, 1)
            s.say(b, o, ph, beats=bt, g=.7 * g, tail=tail, **s.VO['L'])
        else: s.say(b, o, ph, beats=bt, tail=tail, g=g, most=most, **s.VO[who])
    def row(s, who, b, o, W, full):
        st = [w['b'] for w in W]; e = min(s.m, max(st) + (1.4 if s.f in 'st' else 2.2)) if full else s.H + .4 * (s.m / 8)
        l = s.line(who, b, o, [(w['w'], w['s'], w['b']) for w in W], max(e, st[-1] + .5))
        if s.x.get('syl'):   # 長い単語は、音節ごとに印を出す(強い音節だけ大きく)
            p = s.ph(W); G.phrase(' '.join(a for a, _ in p), 'af_heart', [q for _, q in p], s.b1(b), 1.17, 1.0, .5); v, k, out_, w0 = list(G.phrase.vow), 0, [], len(G.worst); f = next(w for w in W if not w.get('free')); j0 = 0
            for w in W:
                h = say_ph(w['raw'], w['s']); n = sum(c in G.VOW for c in h)
                if w is f: j0 = k + (sum(c in G.VOW for c in h[:h.index('ˈ')]) if 'ˈ' in h else 0)
                w['k'] = k; w['kn'] = n; k += n
            for w, q in zip(W, l['s']):
                y = SYL.get(re.sub(r'[^a-z]', '', w['raw'].lower()), '').split('-')
                if len(y) != w['kn'] or len(y) < 2: out_.append(q); continue
                h = say_ph(w['raw'], w['s']); sj = sum(c in G.VOW for c in h[:h.index('ˈ')]) if 'ˈ' in h else 0; i = 0; tx = w['w']
                for j, z in enumerate(y): t = s.t(b, o + f['b']) + v[w['k'] + j] - v[j0]; out_.append([tx[i:i + len(z)] if j < len(y) - 1 else tx[i:], 1 if j == sj and w['s'] else 0, round(t, 3)] + ([1] if j else [])); i += len(z)
            l['s'] = out_
        return l
    def cam(s, b, o, a):
        for e in a.split(';'):
            q = e.split('@'); s.go(b, o + (float(q[1]) if len(q) > 1 else 0), q[0])
    def cell(s, b, c):   # 言葉の部の1ます
        m = re.match(r'\{([^}]*)\}\s*', c)
        if m: s.cam(b, 0, m[1]); c = c[m.end():]
        if c.startswith('='):   # 1ますぜんぶ使う行  "=A: *one *two *three *four"  ふつうの行は "On the *left!"(ルル→キング) か "G: Is it *true? || K: It\'s *true!"
            who, tx = c[1], c[3:].strip(); W = s.fit(parse(tx, s.f, True), s.b1(b), who='LA' if who == 'A' else 'L')
            if who != 'K': s.who_say(who, b, 0, W)
            s.card(s.row(who, b, 0, W, True)); return who
        if '||' in c: a, z = [q.strip() for q in c.split('||')]
        else: a = c.strip(); z = None
        wa, a = (a[0], a[2:]) if a[1] == ':' else ('L', a); W = s.fit(parse(a, s.f, False), s.b1(b), who=wa)
        if z is None: wz, Z = 'K', W
        else: wz = z[0]; Z = s.fit(parse(z[2:], s.f, False), s.b1(b))
        s.who_say(wa, b, 0, W, tail=.34)
        if wz != 'K': s.who_say(wz, b, s.H, Z, tail=.34)
        s.card(s.row(wa, b, 0, W, False), s.row(wz, b, s.H, Z, False)); return wa
    def sing(s, who, b, i, up, soft=0):
        W = s.LY[i]; mode = s.x.get('voice', 'sing'); p = s.ph(W); ph, bt = ' '.join(a for a, _ in p), [q for _, q in p]; V = s.VO['G'] if who == 'G' else s.VO['L']; U = s.m / s.NS * (1 if s.f != 's' else 2)
        nn = [n for w in W for n in w['n']]; y, at = s.say(b, 0, ph, beats=bt, mute=1, tail=.8, most=3, **V); vw = [at + v for v in G.phrase.vow]; ns = []
        nv = [sum(c in G.VOW for c in (say_ph(w['raw'], w['s']) or '')) for w in W]; mi = []
        cs = s.x['ch'].split()[i].split('+')
        for w, k in zip(W, nv):
            a = w['n']; h = say_ph(w['raw'], w['s']) or ''; sj = sum(c in G.VOW for c in h[:h.index('ˈ')]) if 'ˈ' in h else 0; pc = {z % 12 for z in chord(cs[min(len(cs) - 1, int((w['b'] + .01) * len(cs) / s.m))], s.key)[1]}
            for j in range(k):
                m = deg(a[min(j, len(a) - 1)], s.sc, s.key)
                if w['s'] and j == sj and m % 12 not in pc and any((m - z) % 12 in (1, 11) for z in pc): m = min((m + d for d in (-1, 1, -2, 2) if (m + d) % 12 in pc), key=lambda z: abs(z - m), default=m)   # 強い所で和音と半音でぶつかる音は、となりの和音の音へ
                mi.append(m + up)
        t0 = s.t(b); sp = s.b1(b)
        for j, (v, m_) in enumerate(zip(vw, mi)):
            q = round((v - t0) / sp / U) * U; e = (vw[j + 1] if j + 1 < len(vw) else v + sp * (1.3 if s.f in 'st' else 2.2)); ns.append((q, max(.14, min(e - v, sp * s.m * .5)), m_, v, e))
        if mode != 'rap':
            mel, mg = s.x['mel']
            for q, d, m_, *_ in ns: s.add(I[mel](m_ + (12 if s.x.get('oct') else 0), round(d, 2)), s.t(b, q), mg * (1.15 if who == 'K' else .55 if not soft else .3))
        if who == 'K':
            h = s.x.get('hey')
            if h: s.who_say('A', b, 0, [dict(w=q, raw=q, s=1, b=h[1] + i * (.5 if s.f != 't' else 2 / 3)) for i, q in enumerate(h[0].split())], g=.75)
            return
        if mode == 'rap': s.add(y, at, 1.05, 1)
        else:
            buf = np.zeros(s.n); k = int(at * R); m = min(len(y), s.n - k); buf[k:k + m] = y[:m]; k0 = max(0, k - 2000); k1 = min(s.n, k + m + 2000); o = k0 / R; dn = 12 if who == 'G' and 'm_' in V['voice'] else 0
            nt = [(max(0, v - o - (.12 if j == 0 else .02)), e - v + (.12 if j == 0 else 0), m_ + (0 if not dn else -12)) for j, (_, _, m_, v, e) in enumerate(ns)]; vv = vocoder(buf[k0:k1], nt, k1 - k0); g = .6 if soft else 1.; s.vo[k0:k1] += (vv * .74 + buf[k0:k1] * .62) * g
        if who == 'A':
            for v, pt, d in s.cw: yy, aa = s.say(b, 0, ph, v, bt, pitch=pt, mute=1, tail=.5); s.add(yy, aa + d, .32, 1)
    def back(s, b, ch, lv, up=0, fill=0):   # 伴奏1ます
        x, n = s.x, s.NS; st = s.m / n; per = s.b1(b); P = lambda p: p if len(p) == n else p * (n // len(p)); hits = {}
        for nm, h in (('knee', 0), ('clap', 1)):
            for i, c in enumerate(P(x[nm])):
                if c != '.': t = s.t(b, i * st); s.add2(DR[nm], t, {'x': 1., 'o': .6, '-': .35}[c]); hits[round(t, 3)] = max(h, hits.get(round(t, 3), 0))
        s.beats += [[t, h] for t, h in hits.items()]
        for nm, p, g, l in x['dr']:
            if lv >= l:
                for i, c in enumerate(P(p)):
                    if c != '.': s.add2(DR[nm], s.t(b, i * st), g * {'x': 1., 'o': .6, '-': .35}[c])
        cs = [chord(c, s.key + up) for c in ch.split('+')]
        def at(i): return cs[min(len(cs) - 1, i * len(cs) // n)]
        if lv >= 1:
            nm, p, g = x['bass']; p = P(p); on = [i for i, c in enumerate(p) if c not in '.~']
            for j, i in enumerate(on):
                b0, v, q = at(i); d = (on[j + 1] if j + 1 < len(on) else n) - i; m = b0 + {'1': 0, '5': 7, '8': 12, '3': q[1] if q[1] < 5 else 4, '6': 9, '4': 5, '2': 2, '7': 10, 'b': -5, 'l': 11, 'n': -1, 'u': 1}[p[i]]; s.add(I[nm](m, round(min(d * st * per * .92, x.get('bd', .6)), 2)), s.t(b, i * st), g)
        for nm, p, g, l, *o in x['comp']:
            if lv < l: continue
            p = P(p); oc = o[0] if o else 0; on = [i for i, c in enumerate(p) if c not in '.~']
            for j, i in enumerate(on):
                _, v, q = at(i); c = p[i]; e = i + 1
                while e < n and p[e] == '~': e += 1
                d = round((e - i) * st * per * .95, 2)
                if c in 'xos':
                    for a, m in enumerate(v if c != 's' else v[::-1]): s.add(I[nm](m + oc, d), s.t(b, i * st) + .009 * a, g * {'x': 1., 'o': .6, 's': .5}[c] / len(v) ** .5)
                else: k = int(c) - 1; s.add(I[nm](v[k % len(v)] + 12 * (k // len(v)) + oc, d), s.t(b, i * st), g)
        if fill:
            F = x.get('fill', ('tom1', 'tom1', 'tom2', 'tom2')); q = 4 if s.f == 's' else 3 if s.f in 't' else 3 if s.f == 'w' else 4
            for i in range(q): s.add2(DR[F[i % len(F)]], s.t(b, (n - q + i) * st), .55)
    def add2(s, x, at, g=1.):
        i = int(at * R); k = min(len(x), s.n - i); s.pc[i:i + k] += x[:k] * g
    def make(s):
        x = s.x; W = x['chw'].split(); V = x['ch'].split(); br = set(); c0 = 0; plan = []
        for b, c in enumerate(s.warm):
            c = re.sub(r'^(\{[^}]*\})\s*(#\S+)\s+', r'\2 \1 ', c); sec = re.match(r'#(\S+)\s+', c)
            if sec: s.sec.append([round(s.t(b), 3), sec[1].replace('_', ' ')]); c = c[sec.end():]; br.add(b - 1)
            s.cell(b, c); lv = 0 if b < 1 else 1 if b < s.nw * .4 else 2; s.back(b, W[b % len(W)], lv, fill=(b in (s.nw - 1,)))
            if b == 0: s.go(0, s.m * .5, 'place')
        for b in br:
            if b > 0: [s.add2(DR[d], s.t(b, s.m - q * s.m / s.NS), .5) for d, q in ((x.get('fill', ('tom1', 'tom2'))[0], 2), (x.get('fill', ('tom1', 'tom2'))[-1], 1))]
        b = s.nw; HW = s.fit(parse(x['call'], s.f, True), s.b1(b)); s.who_say('L', b, 0, HW); hd = s.row('L', b, 0, HW, True); s.back(b, x.get('chc', 'G'), 1, fill=1); s.go(b, 0, 'sing')
        if x.get('callcam'): s.cam(b, 0, x['callcam'])
        b += 1; first = {}
        for gi, g in enumerate(s.form):
            up = 0; q = []; last = gi == len(s.form) - 1; s.sec.append([round(s.t(b), 3), g[0][0].strip('+')])
            for tk in g:
                m = re.match(r'(\+?)([LKAG])(\d)(?:~(\d))?$', tk); assert m, tk; up = 2 if m[1] else 0; who, i = m[2], int(m[3]) - 1
                if x.get('cams'): s.cam(b, 0, x['cams'][i])
                s.back(b, V[i], 3 if last else 1 if who == 'K' and x.get('drop') else 2, up, fill=tk == g[-1])
                s.sing(who, b, i, up)
                if m[4]: s.sing('L', b, int(m[4]) - 1, up, soft=1)
                l = s.row(who, b, 0, s.LY[i], True); q.append(l); first.setdefault(i, l); b += 1
            s.card(*q, pill=1)
        hi_ = [next(j for j, q in enumerate(first[i]['s']) if q[1]) for i in range(4)]; s.cd.append((tuple(first[i] for i in range(4)), 1, hd)); s.hi = hi_
        t = s.t(b); up = 2 if s.form[-1][0][0] == '+' else 0; b0, v, _ = chord(x.get('chend', V[0].split('+')[0]), s.key + up); s.add2(clap, t); s.add2(DR['kick'], t); s.add(I[x['bass'][0]](b0, 1.2), t, x['bass'][2])
        for a, m in enumerate(v + [v[0] + 12]): s.add(I[x.get('endi', x['comp'][0][0])](m, 1.2), t + .014 * a, .5)
        s.beats.append([round(t, 3), 1]); e = parse('*' + x.get('end', 'Yeah!'), s.f, False); s.who_say('A', b, 0, e, tail=.6, g=1.25); s.go(b, 0, 'end')
        return s
    def save(s, br='48k'):
        i, F = 0, lambda z: (lambda X, f: np.fft.irfft(X * ((f > 400) & (f < 4000)), len(z)))(np.fft.rfft(z), np.fft.rfftfreq(len(z), 1 / R)); vb, mb = F(s.vo), F(s.mu * .85 + s.pc * .85); q = lambda z: np.sqrt((z ** 2).mean() + 1e-12); r = []
        for l in s.lines:
            if l['w'] != 'K': a, z = int(l['a'] * R), int(min(l['z'], l['s'][-1][2] + .4) * R); r.append(20 * np.log10(q(vb[a:z]) / q(mb[a:z])))
        rr = float(np.median(r)); g = 10 ** ((rr - s.x.get('ratio', 4.)) / 20); g = min(1.9, max(.3, g)); s.mu = s.mu * g + s.pc * min(1.25, max(.6, g ** .5)); s.rep = dict(ratio=round(rr, 1), g=round(g, 2), low=round(float(min(r)), 1), at=' '.join(q[0] for q in [l for l in s.lines if l['w'] != 'K'][int(np.argmin(r))]['s']), tight=s.tight)
        d = Song.save(s, s.k, br); at = {id(l): i for i, l in enumerate(s.lines)}
        for c in d['cards']:
            if 'h' in c: c['hi'] = s.hi
        d['sc'] = s.x['scene']; d['en'] = s.x['title']; d['hd'] = [next(w['raw'].strip(',.!?').replace('_', ' ').lower() for w in l if w['s']) for l in s.LY]
        if s.x.get('g'): d['gn'] = s.x['g']['n']
        return d

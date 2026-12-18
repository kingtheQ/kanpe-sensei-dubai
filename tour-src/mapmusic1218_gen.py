# -*- coding: utf-8 -*-
"""マップ音楽 1218: 15都市それぞれ別の旋律・楽器・リズム・音階で作るオリジナル曲。

使い方: python3 tour-src/mapmusic1218_gen.py [都市キー ...]
出力  : lab/mapmusic-check/audio/<key>.mp3 と lab/mapmusic-check/tracks.json
       (キングの判定が終わるまで本編では使わない。聞き比べページ専用)

- 旋律はすべてこのファイルに書いた自作。既存曲の旋律は使っていない。
- ファイルは「ループの最後の PAD 秒 + ループ1周 + 最初の PAD 秒」。再生側は a〜b をくり返す。
- 大きさは全曲そろえる(TARGET_LUFS)。高い音は LP で落とす(シャカシャカなし)。
"""
import json
import os
import re
import subprocess
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
import mapmusic1218_synth as S  # noqa: E402

SR = S.SR
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'lab', 'mapmusic-check', 'audio')
PAD = 0.5
BITRATE = '112k'
TARGET_LUFS = -20.0
CEIL_DB = -3.0

# ---------------- 音名と記譜 ----------------
PC = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def midi(name):
    m = re.fullmatch(r'([A-G])([#b]?)(-?\d)', name)
    if not m:
        raise ValueError(name)
    p = PC[m.group(1)] + {'#': 1, 'b': -1, '': 0}[m.group(2)]
    return 12 * (int(m.group(3)) + 1) + p


def hz(name, tuning=None):
    if tuning == 'thai':  # タイの7平均律: 1オクターブを7等分
        m = re.fullmatch(r'([A-G])(-?\d)', name)
        i = 'CDEFGAB'.index(m.group(1))
        return 261.63 * 2 ** (int(m.group(2)) - 4 + i / 7)
    return 440.0 * 2 ** ((midi(name) - 69) / 12)


def parse(pat, tuning=None, start=0.0):
    """'E4/1 F4+A4/.5@.7 -/1' → [(拍, 長さ拍, [Hz], 強さ)]。| は見やすさのための区切り"""
    ev = []
    b = start
    for tok in pat.split():
        if tok == '|':
            continue
        vel = 1.0
        if '@' in tok:
            tok, v = tok.split('@')
            vel = float(v)
        notes, d = tok.split('/')
        d = float(d)
        if notes != '-':
            ev.append((b, d, [hz(n, tuning) for n in notes.split('+')], vel))
        b += d
    return ev, b


CH = {'': [0, 4, 7], 'm': [0, 3, 7], '7': [0, 4, 7, 10], 'm7': [0, 3, 7, 10], 'maj7': [0, 4, 7, 11],
      'sus4': [0, 5, 7], 'dim': [0, 3, 6]}


def chord(name):
    m = re.fullmatch(r'([A-G][#b]?)(.*)', name)
    r = PC[m.group(1)[0]] + {'#': 1, 'b': -1}.get(m.group(1)[1:], 0)
    return r % 12, CH[m.group(2)]


def chordpat(chords, tmpl):
    """コードごとに型をくり返す。型の記号: R=根音 T=3度 F=5度 S=7度(なければ根音の上) O=根音の1オクターブ上、
    あとの数字がオクターブ。例 'R2/1 F2/.5 O2/.5' """
    out = []
    for c in chords:
        r, iv = chord(c)
        for tok in tmpl.split():
            body, d = tok.split('/')
            vel = ''
            if '@' in d:
                d, v = d.split('@')
                vel = '@' + v
            ns = []
            for part in body.split('+'):
                if part == '-':
                    ns = None
                    break
                k, o = part[0], int(part[1:])
                off = {'R': 0, 'T': iv[1], 'F': iv[2], 'S': iv[3] if len(iv) > 3 else 12, 'O': 12}[k]
                mm = 12 * (o + 1) + r + off
                ns.append(mm)
            if ns is None:
                out.append('-/' + d)
            else:
                out.append('+'.join(name_of(x) for x in ns) + '/' + d + vel)
    return ' '.join(out)


NAMES = ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B']


def name_of(m):
    return NAMES[m % 12] + str(m // 12 - 1)


def diatonic_below(pat, scale_pcs, steps=2):
    """旋律を音階にそって steps 段下げる(3度下のハモり)"""
    out = []
    sc = sorted(scale_pcs)
    for tok in pat.split():
        if tok == '|':
            continue
        notes, rest = tok.split('/', 1)
        if notes == '-':
            out.append(tok)
            continue
        m = midi(notes.split('+')[0])
        # 音階の中で下へ steps 段
        cands = [x for x in range(m - 12, m) if x % 12 in sc]
        out.append(name_of(cands[-steps]) + '/' + rest)
    return ' '.join(out)


# ---------------- 曲の入れ物 ----------------
class Song:
    def __init__(self, key, bpm, beats, swing=0.5, tuning=None, seed=0):
        self.key, self.bpm, self.beats, self.swing, self.tuning = key, bpm, beats, swing, tuning
        self.sec = beats * 60.0 / bpm
        self.loop = S.Loop(self.sec)
        self.rng = np.random.default_rng(seed)
        self.buses = []   # (木の胴の響き, その楽器だけの輪っか): 2回目の7都市で使う

    def bus(self, body):
        if body is None:
            return self.loop
        for b, lp in self.buses:
            if b is body:
                return lp
        lp = S.Loop(self.sec)
        self.buses.append((body, lp))
        return lp

    def flush(self):
        """楽器ごとの輪っかに胴の響きをかけて、曲の輪っかへ足す"""
        for body, lp in self.buses:
            ir = S.body_ir(body)
            for nm in ('L', 'R', 'wetL', 'wetR'):
                getattr(self.loop, nm)[:] += S.circ_conv(getattr(lp, nm), ir)
        self.buses = []

    def bt(self, b):
        """拍 → 秒(スイングあり)"""
        whole = np.floor(b)
        fr = b - whole
        s = self.swing
        if s != 0.5:
            fr = fr * (s / 0.5) if fr < 0.5 else s + (fr - 0.5) * (1 - s) / 0.5
        return (whole + fr) * 60.0 / self.bpm

    def play(self, inst, pat, pan=0.0, gain=1.0, wet=0.25, start=0.0, human=0.006, vhuman=0.08, strum=0.0,
             each=None, lead=False, body=None):
        ev, end = parse(pat, self.tuning, start) if isinstance(pat, str) else (pat, None)
        if lead:
            self.lead = ev
        if end is not None and end > self.beats + 1e-6:
            print(f'  [注意] {self.key}: 譜の長さ {end} 拍 / 曲 {self.beats} 拍', file=sys.stderr)
        for i, (b, d, fs, v) in enumerate(ev):
            t0 = self.bt(b)
            dur = self.bt(b + d) - t0
            vv = v * (1 + vhuman * self.rng.standard_normal())
            for j, f in enumerate(fs):
                kw = each(i, f) if each else {}
                x = inst(f, dur, max(0.05, vv), **kw)
                jit = human * self.rng.standard_normal()
                self.bus(body).add(x, t0 + jit + j * strum, pan=pan, gain=gain, wet=wet)
        return end

    def hit(self, x_fn, beats_list, pan=0.0, gain=1.0, wet=0.2, human=0.004, body=None):
        for b, v in beats_list:
            self.bus(body).add(x_fn(v), self.bt(b) + human * self.rng.standard_normal(), pan=pan, gain=gain, wet=wet)


def every(bar_beats, bars, offsets_vels, skip=()):
    out = []
    for k in range(bars):
        if k in skip:
            continue
        for o, v in offsets_vels:
            out.append((k * bar_beats + o, v))
    return out


# ---------------- 楽器 ----------------
def mix(*xs):
    n = max(len(x) for x in xs)
    y = np.zeros(n)
    for x in xs:
        y[:len(x)] += x
    return y


def koto(f, d, v, bend=None):
    return S.pluck(f, d, v, bright=1.35, decay=2.4, nh=12, hdecay=1.2, pick=0.25, bend=bend)


def shakuhachi(f, d, v):
    return S.sustained(f, d, v, harm=(1, .32, .12, .05), attack=0.14, release=0.3, vib=0.16, vib_rate=4.6,
                       vib_delay=0.45, breath=0.55, breath_band=(700, 3200), scoop=0.7, scoop_t=0.16)


def kalimba(f, d, v):
    return mix(S.bell(f, d, v, ratios=(1, 5.9, 3.0), amps=(1, .14, .05), decays=(1.5, .25, .4)),
               S.tap(0.03, v * 0.25, band=(300, 1200)))


def eguitar_clean(f, d, v):
    return S.pluck(f, d, v, bright=1.25, decay=1.0, nh=12, hdecay=1.1, pick=0.35, ring=0.6)


def fbass(f, d, v):
    return S.pluck(f, d, v, bright=0.55, decay=1.6, nh=6, hdecay=1.5, ring=0.7)


def oud(f, d, v):
    return S.pluck(f, d, v, bright=0.95, decay=1.5, nh=12, hdecay=1.0, pick=0.25, double=0.6, ring=0.8)


def ney(f, d, v):
    return S.sustained(f, d, v, harm=(1, .22, .08, .03), attack=0.16, release=0.35, vib=0.12, vib_rate=5.0,
                       vib_delay=0.3, breath=0.95, breath_band=(450, 2400), scoop=0.35, scoop_t=0.12)


def kantele(f, d, v):
    return S.pluck(f, d, v, bright=1.15, decay=3.2, nh=10, hdecay=0.8, double=0.45)


def pad(f, d, v):
    a = S.sustained(f, d, v, harm=(1, .5, .3, .2, .14, .1), attack=1.4, release=1.6, vib=0.04, vib_rate=3.7)
    b = S.sustained(f * 1.004, d, v, harm=(1, .5, .3, .2, .14, .1), attack=1.6, release=1.6, vib=0.04, vib_rate=4.3)
    return mix(a, b) * 0.6


def smallbell(f, d, v):
    return S.bell(f, d, v, ratios=(1, 2.76, 5.4), amps=(1, .3, .1), decays=(2.6, 1.0, .35))


def bouzouki(f, d, v):
    kw = dict(bright=1.4, decay=1.1, nh=12, hdecay=0.9, pick=0.3, octave_course=0.35)
    if d >= 0.55:
        return S.tremolo(S.pluck, f, d, 11.0, vel=v * 0.85, **kw)
    return S.pluck(f, d, v, **kw)


def cguitar(f, d, v):
    return S.pluck(f, d, v, bright=0.9, decay=2.0, nh=12, hdecay=1.25, ring=0.9)


def mandolin(f, d, v):
    kw = dict(bright=1.3, decay=0.9, nh=12, hdecay=1.0, double=0.7, pick=0.25)
    if d >= 0.6:
        return S.tremolo(S.pluck, f, d, 12.0, vel=v * 0.8, **kw)
    return S.pluck(f, d, v, **kw)


def alphorn(f, d, v):
    return S.sustained(f, d, v, harm=(1, .75, .5, .35, .22, .14, .08), attack=0.22, release=0.45, vib=0.05,
                       vib_rate=4.4, vib_delay=0.6, scoop=0.3, scoop_t=0.18, breath=0.12, breath_band=(300, 1500))


def accordion(f, d, v):
    h = (1, .8, .62, .5, .4, .32, .25, .18, .12)
    a = S.sustained(f, d, v, harm=h, attack=0.035, release=0.07)
    b = S.sustained(f * 1.0045, d, v, harm=h, attack=0.035, release=0.07)
    return mix(a, 0.8 * b) * 0.6


piano = S.piano


def harpsichord(f, d, v):
    return S.pluck(f, d, v, bright=1.6, decay=1.5, nh=16, hdecay=0.55, ring=0.5, pick=0.15)


def recorder(f, d, v):
    return S.sustained(f, d, v, harm=(1, .16, .07, .03), attack=0.04, release=0.08, vib=0.045, vib_rate=5.2,
                       vib_delay=0.35, breath=0.25, breath_band=(900, 3500))


def cello(f, d, v):
    return S.sustained(f, d, v, harm=(1, .7, .5, .38, .28, .2, .14, .1), attack=0.09, release=0.18, vib=0.1,
                       vib_rate=5.4, vib_delay=0.2, bow=1.0)


def lute(f, d, v):
    return S.pluck(f, d, v, bright=0.85, decay=1.7, nh=10, hdecay=1.3, double=0.7, ring=0.85)


def viol(f, d, v):
    return S.sustained(f, d, v, harm=(1, .6, .52, .36, .26, .18, .12), attack=0.13, release=0.25, vib=0.035,
                       vib_rate=5.0, vib_delay=0.4, bow=1.2)


def guitarra(f, d, v):
    kw = dict(bright=1.5, decay=1.5, nh=14, hdecay=0.85, double=0.8, octave_course=0.2, pick=0.25)
    if d >= 0.9:
        return S.tremolo(S.pluck, f, d, 12.5, vel=v * 0.8, **kw)
    return S.pluck(f, d, v, **kw)


def ubass(f, d, v):
    return S.pluck(f, d, v, bright=0.5, decay=1.3, nh=6, hdecay=1.6, ring=0.65, body=0.25)


def ukulele(f, d, v):
    return S.pluck(f, d, v, bright=1.05, decay=1.0, nh=10, hdecay=1.2, ring=0.7)


def steel(f, d, v, slide=-1.0):
    x = S.sustained(f, d, v, harm=(1, .45, .28, .15, .08, .04), attack=0.02, release=0.45, vib=0.11,
                    vib_rate=5.6, vib_delay=0.25, slide_from=slide, slide_t=0.11)
    t = np.arange(len(x)) / SR
    return x * (0.45 + 0.55 * np.exp(-t / 1.6))


def slackkey(f, d, v):
    return S.pluck(f, d, v, bright=1.0, decay=2.3, nh=12, hdecay=1.1, ring=0.9)


def fiddle(f, d, v):
    return S.sustained(f, d, v, harm=(1, .55, .42, .3, .2, .13, .08), attack=0.05, release=0.12, vib=0.09,
                       vib_rate=5.8, vib_delay=0.25, bow=1.0)


def guzheng(f, d, v, bend=None):
    return S.pluck(f, d, v, bright=1.3, decay=2.6, nh=12, hdecay=1.0, pick=0.3, bend=bend)


def erhu(f, d, v, slide=None):
    return S.sustained(f, d, v, harm=(1, .78, .6, .44, .3, .2, .12), attack=0.08, release=0.22, vib=0.22,
                       vib_rate=6.0, vib_delay=0.18, bow=1.2, slide_from=slide, slide_t=0.12)


def ranat(f, d, v):
    return mix(S.bell(f, d, v, ratios=(1, 3.93, 9.2), amps=(1, .22, .06), decays=(.5, .18, .07)),
               S.tap(0.04, v * 0.3, band=(400, 1500)))


def khong(f, d, v):
    return S.bell(f, d, v, ratios=(1, 2.02, 2.95, 4.2), amps=(1, .3, .15, .07), decays=(1.9, 1.0, .6, .35))


# ---------------- 15都市 ----------------
def hnd():
    """羽田: 琴と尺八。都節(みやこぶし)音階 E F A B C。ゆったり 72"""
    s = Song('hnd', 72, 32, seed=1)
    sh = ("B4/3 A4/1 | F4/2 E4/1 F4/1 | A4/1.5 B4/.5 C5/2 | B4/3 -/1 | "
          "E5/2 C5/1 B4/1 | A4/1.5 F4/.5 E4/2 | F4/1 A4/1 B4/1 A4/1 | F4/2 E4/1 -/1")
    s.play(shakuhachi, sh, lead=True, pan=0.18, gain=0.95, wet=0.38)
    A = "E3/.5 B3/.5 E4/.5 F4/.5 E4/1 B3/1"
    B = "A3/.5 E4/.5 F4/.5 A4/.5 F4/1 E4/1"
    C = "C4/.5 E4/.5 F4/.5 B4/.5 A4/1 F4/1"
    D = "B3/1 E4/.5@.8 F4/.5@.8 E4/2"
    D2 = "B3/.5 F4/.5 E4/1 B3/2"
    kpat = ' '.join([A, B, C, D, B, A, C, D2])
    s.play(koto, kpat, pan=-0.25, gain=0.55, wet=0.3,
           each=lambda i, f: {'bend': (0.35, 0.07)} if i % 7 == 3 else {})
    s.play(koto, "E2+B2/4@.8 A2/4@.6 C3/4@.6 B2/4@.7 E2+B2/4@.8 A2/4@.6 F2/4@.6 B2/4@.7",
           pan=-0.1, gain=0.4, wet=0.3)
    s.hit(lambda v: S.drum(70, 52, 1.2, v, noise=0.12), [(0, .5), (16, .45)], gain=0.5, wet=0.3)
    return s, 2.6












def zur():
    """チューリッヒ: アルプホルンの呼び声、アコーディオンのレントラー(3拍子)、遠くのカウベル。F長調 112"""
    s = Song('zur', 112, 48, seed=7)
    chords = ['F', 'F', 'C', 'C', 'F', 'F', 'C', 'C', 'Bb', 'Bb', 'F', 'F', 'C', 'C', 'F', 'C']
    s.play(alphorn, "C4/3 | F4/1.5 A4/1.5 | C5/2 A4/1 | F4/3", pan=-0.3, gain=0.38, wet=0.5)
    s.play(alphorn, "-/12 F2/6@.6 C3/6@.5 Bb2/6@.5 F2/6@.55 C3/6@.5 F2/3@.5 C3/3@.5", pan=-0.3, gain=0.4, wet=0.4)
    mel = ("-/12 | A4/1 C5/1 A4/1 | F4/1 A4/1 C5/1 | Bb4/1 G4/1 E4/1 | G4/1 E4/1 C4/1 | D5/1 Bb4/1 F4/1 | "
           "D5/1.5 C5/.5 Bb4/1 | A4/1 C5/1 F5/1 | F5/1 E5/.5 D5/.5 C5/1 | G4/.5 A4/.5 Bb4/1 G4/1 | "
           "E4/1 G4/1 C5/1 | A4/1 F4/1 A4/1 | G4/1 E4/1 C4/1")
    s.play(accordion, mel, lead=True, pan=0.15, gain=0.42, wet=0.2)
    s.play(accordion, chordpat(chords, "R2/1@.6 T3+F3+O3/1@.32 T3+F3+O3/1@.28"), pan=0.05, gain=0.32, wet=0.18)
    cow = lambda v: S.bell(520, 0.1, v, ratios=(1, 1.48, 2.3), amps=(1, .6, .3), decays=(.9, .6, .4))
    s.hit(cow, [(0.4, .5), (1.6, .35), (24.3, .45), (25.5, .3)], pan=0.55, gain=0.16, wet=0.6)
    return s, 2.4


def fra():
    """フランクフルト: バロック(チェンバロ、リコーダー、チェロの通奏低音)。D長調 80"""
    s = Song('fra', 80, 40, seed=8)
    chords = ['D', 'Em', 'A', 'D', 'Bm', 'G', 'Em', 'D', 'G', 'A']
    bass = ("D3/1 C#3/1 B2/1 A2/1 | G2/1 E2/1 G2/1 B2/1 | A2/1 C#3/1 E3/1 A2/1 | D3/1 F#3/1 A2/1 D3/1 | "
            "B2/1 A2/1 G2/1 F#2/1 | G2/1 B2/1 D3/1 G2/1 | E2/1 G2/1 A2/1 C#3/1 | D3/1 F#2/1 G2/1 A2/1 | "
            "B2/1 G2/1 E2/1 G2/1 | A2/1 E2/1 A2/1 C#3/1")
    s.play(cello, bass, pan=-0.2, gain=0.42, wet=0.25)
    mel = ("F#5/1 E5/.5 D5/.5 A5/1 F#5/1 | G5/.5 F#5/.5 E5/.5 G5/.5 B4/1 E5/1 | "
           "C#5/.5 D5/.5 E5/.5 C#5/.5 A4/1 E5/1 | F#5/1.5 G5/.5 F#5/1 -/1 | "
           "D5/.5 E5/.5 F#5/.5 D5/.5 B4/1 F#5/1 | G5/1 F#5/.5 E5/.5 D5/1 B4/1 | "
           "E5/.5 F#5/.5 G5/.5 E5/.5 C#5/1 E5/1 | D5/2 A4/1 -/1 | "
           "B4/.5 D5/.5 G5/.5 F#5/.5 E5/.5 D5/.5 E5/1 | C#5/1 E5/1 A5/1 G5/1")
    s.play(recorder, mel, lead=True, pan=0.25, gain=0.55, wet=0.3)
    s.play(harpsichord, chordpat(chords, "R4/.5@.6 T4/.5@.45 F4/.5@.5 T4/.5@.45 O4/.5@.5 F4/.5@.45 T4/.5@.5 F4/.5@.45"),
           pan=-0.05, gain=0.28, wet=0.22)
    return s, 1.8


def lon():
    """ロンドン: リュートと古楽のヴィオール。6/8拍子、Aドリア風(F#を使う)。8分音符=150"""
    s = Song('lon', 150, 72, seed=9)
    chords = ['Am', 'G', 'Am', 'E', 'Am', 'C', 'G', 'E', 'F', 'C', 'D', 'E']
    mel = ("E5/2 A4/1 C5/2 E5/1 | D5/3 B4/2 G4/1 | A4/1 B4/1 C5/1 E5/2 D5/1 | B4/4 G#4/2 | "
           "C5/2 E5/1 A5/2 G5/1 | G5/2 E5/1 C5/3 | D5/2 B4/1 G4/2 B4/1 | G#4/2 B4/1 E5/3 | "
           "F5/2 E5/1 C5/2 A4/1 | G4/2 C5/1 E5/3 | F#5/2 E5/1 D5/2 A4/1 | B4/3 G#4/2 E4/1")
    s.play(viol, mel, lead=True, pan=0.2, gain=0.5, wet=0.32)
    s.play(lute, chordpat(chords, "R3/1@.7 T3/1@.45 F3/1@.5 O3/1@.55 T4/1@.45 F3/1@.45"), pan=-0.22,
           gain=0.5, wet=0.28)
    s.play(viol, chordpat(chords, "R2/3@.45 F2/3@.4"), pan=-0.05, gain=0.3, wet=0.3)
    s.hit(lambda v: S.drum(120, 95, 0.25, v, noise=0.3, noise_band=(200, 900)),
          every(6, 12, [(0, .5), (3, .35)]), pan=0.05, gain=0.22, wet=0.2)
    return s, 2.0


def lis():
    """リスボン: ファド風。ポルトガルギター(ギターラ)の哀愁ある旋律とトレモロ、ヴィオラ(ギター)の伴奏。A短調 72"""
    s = Song('lis', 72, 40, seed=10)
    chords = ['Am', 'Dm', 'E7', 'Am', 'Am', 'A7', 'Dm', 'Am', 'E7', 'E7']
    mel = ("E5/1 C5/.5 B4/.5 A4/1 C5/1 | D5/1.5 F5/.5 E5/1 D5/1 | B4/1 G#4/.5 A4/.5 B4/1 D5/1 | C5/2 A4/1 -/1 | "
           "A5/1 G5/.5 F5/.5 E5/1 C5/1 | C#5/1 E5/1 G5/1.5 F5/.5 | F5/1 E5/.5 D5/.5 A4/1 D5/1 | "
           "C5/1.5 B4/.5 A4/1 E5/1 | D5/1 C5/.5 B4/.5 G#4/1 B4/1 | D5/1 B4/1 G#4/2")
    s.play(guitarra, mel, lead=True, pan=0.18, gain=0.5, wet=0.3)
    s.play(cguitar, chordpat(chords, "R2/.5@.75 T3+F3/.5@.4 F2/.5@.6 T3+F3/.5@.4 R2/.5@.7 T3+F3/.5@.4 F2/.5@.6 T3+S3/.5@.4"),
           pan=-0.25, gain=0.45, wet=0.25, strum=0.01)
    s.play(ubass, chordpat(chords, "R2/2@.5 F1/2@.45"), gain=0.3, wet=0.05)
    return s, 2.2


def walking(chords, octave=2):
    """ジャズのウォーキングベース: 根音 → 3度/5度 → 次の根音へ半音で寄る"""
    out = []
    roots = [chord(c)[0] for c in chords]
    for i, c in enumerate(chords):
        r, iv = chord(c)
        nr = roots[(i + 1) % len(roots)]
        base = 12 * (octave + 1) + r
        if base < 40:
            base += 12
        nxt = 12 * (octave + 1) + nr
        if nxt < 40:
            nxt += 12
        approach = nxt - 1 if (i % 2 == 0) else nxt + 1
        seq = [base, base + iv[1], base + iv[2], approach]
        out += [name_of(m) + '/1' for m in seq]
    return ' '.join(out)


def nyc():
    """ニューヨーク: ジャズピアノ・トリオ。スイング、ウッドベースのウォーキング、ブラシ。F長調 120"""
    s = Song('nyc', 120, 64, swing=0.64, seed=11)
    chords = ['F', 'D7', 'Gm7', 'C7', 'Am7', 'D7', 'Gm7', 'C7', 'F7', 'Bb', 'Bbm7', 'Eb7', 'Am7', 'D7', 'Gm7', 'C7']
    mel = ("-/.5 A4/.5 C5/.5 D5/.5 F5/1 D5/1 | F#5/1.5 E5/.5 C5/1 A4/1 | Bb4/.5 D5/.5 F5/.5 A5/.5 G5/2 | "
           "E5/.5 F5/.5 E5/.5 C5/.5 Bb4/1 -/1 | -/.5 C5/.5 E5/.5 G5/.5 A5/1 G5/1 | F#5/1 E5/.5 D5/.5 C5/2 | "
           "D5/.5 F5/.5 Bb4/.5 D5/.5 A4/1 G4/1 | E4/.5 G4/.5 Bb4/.5 C5/.5 E5/2 | Eb5/1.5 C5/.5 A4/1 F4/1 | "
           "D5/.5 F5/.5 D5/.5 Bb4/.5 C5/2 | Db5/1 F5/1 Ab5/1 F5/1 | G5/1.5 F5/.5 Db5/1 Bb4/1 | "
           "C5/.5 E5/.5 G5/.5 E5/.5 C5/1 A4/1 | -/.5 F#4/.5 A4/.5 C5/.5 Eb5/1 D5/1 | Bb4/1 A4/.5 G4/.5 F4/1 D5/1 | "
           "C5/1.5 Bb4/.5 G4/1 E4/1")
    s.play(piano, mel, lead=True, pan=0.15, gain=0.5, wet=0.22)
    # 左手: 3度と7度だけの和音を「1拍目」と「2拍目のウラ」に
    comp = []
    for k, c in enumerate(chords):
        r, iv = chord(c)
        third = 12 * 4 + r + iv[1]
        sev = 12 * 4 + r + (iv[3] if len(iv) > 3 else 11 if c in ('F', 'Bb') else 10)
        if third > 64:
            third -= 12
        if sev > 70:
            sev -= 12
        nm = name_of(third) + '+' + name_of(sev)
        comp.append(f"{nm}/.5@.45 -/1 {nm}/.5@.38 -/2" if k % 2 == 0 else f"-/1.5 {nm}/.5@.4 -/1 {nm}/1@.32")
    s.play(piano, ' '.join(comp), pan=-0.15, gain=0.42, wet=0.22)
    s.play(ubass, walking(chords, 2), pan=-0.05, gain=0.62, wet=0.08)
    s.hit(lambda v: S.brush(0.2, v), every(4, 16, [(0, .35), (1, .6), (2, .35), (3, .6)]), pan=0.25, gain=0.16,
          wet=0.15)
    s.hit(lambda v: S.drum(65, 50, 0.3, v, noise=0.05), every(4, 16, [(0, .4), (2, .3)]), gain=0.25, wet=0.05)
    return s, 1.5






def sin():
    """シンガポール: 古箏(グージェン)の流れる分散音と二胡の歌う旋律。五音音階 G A B D E。70"""
    s = Song('sin', 70, 32, seed=14)
    mel = ("D5/1.5 E5/.5 D5/1 B4/1 | A4/1 B4/.5 A4/.5 G4/2 | E4/1 G4/1 A4/1.5 B4/.5 | D5/3 -/1 | "
           "E5/1 G5/1 E5/.5 D5/.5 B4/1 | D5/1.5 B4/.5 A4/2 | G4/1 A4/.5 B4/.5 D5/1 E5/.5 D5/.5 | B4/1 A4/1 E4/1 D4/1")
    s.play(erhu, mel, lead=True, pan=0.2, gain=0.42, wet=0.35,
           each=lambda i, f: {'slide': -1.5} if i % 4 == 0 else {})
    runs = {'G': "G2 D3 G3 A3 B3 D4 E4 D4", 'E': "E2 B2 E3 G3 A3 B3 D4 B3",
            'A': "A2 E3 A3 B3 D4 E4 G4 E4", 'D': "D2 A2 D3 E3 G3 A3 B3 A3"}
    gz = []
    for k, r in enumerate(['G', 'E', 'A', 'D', 'G', 'E', 'A', 'D']):
        ns = runs[r].split()
        gz += [f"{n}/.5@{0.65 if j == 0 else 0.42}" for j, n in enumerate(ns)]
    s.play(guzheng, ' '.join(gz), pan=-0.25, gain=0.5, wet=0.32,
           each=lambda i, f: {'bend': (-0.6, 0.15)} if i % 8 == 6 else {})
    s.hit(lambda v: S.bell(98, 0.1, v, ratios=(1, 1.5, 2.2, 2.9), amps=(1, .5, .3, .2), decays=(4.0, 2.5, 1.5, 1.0)),
          [(0, .45), (16, .35)], gain=0.3, wet=0.4)
    return s, 2.6


def bkk():
    """バンコク: タイの木琴ラナート・エーク、ゴングの輪コーン・ウォン、小さなシンバルのチン。タイの7平均律 80"""
    s = Song('bkk', 80, 40, tuning='thai', seed=15)
    main = ("E4/1 G4/1 A4/1 G4/1 | E4/1 D4/1 C4/2 | D4/1 E4/1 G4/1 A4/1 | C5/2 A4/1 G4/1 | "
            "A4/1 C5/1 D5/1 C5/1 | A4/1 G4/1 E4/2 | G4/1 A4/1 G4/1 E4/1 | D4/1 E4/1 D4/1 C4/1 | "
            "E4/1 D4/1 C4/1 D4/1 | E4/1 G4/.5 E4/.5 D4/2")
    s.play(khong, main, lead=True, pan=-0.2, gain=0.45, wet=0.3)
    # ラナート: 主旋律の音を8分音符でかざる(上のオクターブ+経過音、両手でオクターブ)
    ev, _ = parse(main, 'thai')
    scale = [hz(n + str(o), 'thai') for o in (4, 5, 6) for n in 'CDEGA']
    rn = []
    for i, (b, d, fs, v) in enumerate(ev):
        f = fs[0] * 2
        nf = ev[(i + 1) % len(ev)][2][0] * 2
        steps = int(round(d * 2))
        cur = scale.index(min(scale, key=lambda x: abs(x - f)))
        tgt = scale.index(min(scale, key=lambda x: abs(x - nf)))
        for k in range(steps):
            if k == 0:
                idx = cur
            else:
                idx = cur + (1 if tgt > cur else -1 if tgt < cur else (1 if k % 2 else 0)) * k
                idx = max(0, min(len(scale) - 1, idx))
            fr = scale[idx]
            rn.append((b + k * 0.5, 0.5, [fr, fr / 2], 0.7 if k == 0 else 0.5))
    s.play(ranat, rn, pan=0.25, gain=0.34, wet=0.25)
    ching = lambda v: S.bell(1250, 0.05, v, ratios=(1, 1.47, 2.09), amps=(1, .5, .25), decays=(1.1, .7, .4))
    chap = lambda v: S.bell(1250, 0.05, v, ratios=(1, 1.47, 2.09), amps=(1, .5, .25), decays=(.12, .09, .06))
    s.hit(ching, every(4, 10, [(1, .45), (3, .45)]), pan=0.35, gain=0.14, wet=0.3)
    s.hit(chap, every(4, 10, [(0, .5), (2, .5)]), pan=0.35, gain=0.14, wet=0.2)
    s.hit(lambda v: S.drum(105, 78, 0.45, v, noise=0.2, noise_band=(200, 1100)),
          every(4, 10, [(0, .7), (1.5, .4), (3, .55)]), pan=-0.05, gain=0.35, wet=0.15)
    return s, 1.8


# ---------------- 2回目の楽器(キングの「直し」7都市) ----------------
# 弦はカープラス・ストロング法(本物の弦に近い消え方)、木琴・マリンバは木の板の音。
# 高い音はやわらかく(うるさく・目立たないように)、胴の響きをつけて「安っぽく」ならないようにする。
LYRE_BODY = [(170, .45, .12), (380, .4, .08), (820, .3, .05)]


def nyatiti(f, d, v):
    """ケニアの竪琴ニャティティ風: 明るいが角のない弦"""
    return S.ks(f, d, v, t60=1.8, damp=0.9, bright=0.9, pick_pos=0.1, noise=0.7, ring=0.9)


def marimba(f, d, v):
    return S.wood(f, d, v, ratios=(1, 3.98, 9.1), amps=(1, .14, .04), mallet=0.2, resonator=1.0)


def xylo(f, d, v):
    """素朴な木琴: やわらかいばち"""
    return S.wood(f, d, v, ratios=(1, 3.0, 5.97), amps=(1, .1, .03),
                  t60=float(np.clip(1.1 * (440 / f) ** 0.5, .35, 1.4)), mallet=0.15, resonator=0.9)


def kantele2(f, d, v):
    return S.ks(f, d, v, t60=3.6, damp=0.9, bright=0.85, pick_pos=0.15, noise=0.5)


def nylon(f, d, v):
    """ナイロン弦のギター(やわらかい)"""
    return S.ks(f, d, v, t60=2.0, damp=0.75, bright=0.7, pick_pos=0.18, noise=0.4)


def kbass(f, d, v):
    return S.ks(f, d, v, t60=1.4, damp=0.5, bright=0.35, pick_pos=0.25, noise=0.1, ring=0.7)


def bouz2(f, d, v):
    """ブズーキ(2回目): 金属弦だが高い音を落とし、トレモロは長い音だけ、ゆっくり弱く"""
    kw = dict(t60=1.3, damp=0.88, bright=0.75, pick_pos=0.12, noise=0.5)
    x = S.tremolo(S.ks, f, d, 8.0, vel=v * 0.7, **kw) if d >= 1.5 else S.ks(f, d, v, **kw)
    return mix(x, 0.22 * S.ks(2 * f, d, v * 0.7, t60=1.0, damp=0.7, bright=0.4, noise=0.15))


def mand2(f, d, v):
    """マンドリン(2回目): やわらかく、トレモロは長い音だけ"""
    kw = dict(t60=1.0, damp=0.86, bright=0.7, pick_pos=0.12, noise=0.5)
    if d >= 1.5:
        return S.tremolo(S.ks, f, d, 9.0, vel=v * 0.65, **kw)
    return mix(S.ks(f, d, v, **kw), 0.6 * S.ks(f * 1.0025, d, v, **kw))


def uke2(f, d, v):
    return S.ks(f, d, v, t60=1.2, damp=0.8, bright=0.75, pick_pos=0.16, noise=0.45, ring=0.8)


def slack2(f, d, v):
    return S.ks(f, d, v, t60=2.5, damp=0.82, bright=0.7, pick_pos=0.18, noise=0.4)


def steel2(f, d, v, slide=-1.0):
    """ハワイのスチールギター: 下からすべりこみ、ゆったりゆれる"""
    x = S.sustained(f, d, v, harm=(1, .38, .18, .08, .03), attack=0.03, release=0.6, vib=0.13, vib_rate=5.2,
                    vib_delay=0.3, slide_from=slide, slide_t=0.16)
    t = np.arange(len(x)) / SR
    return x * (0.4 + 0.6 * np.exp(-t / 1.8))


def egtr(f, d, v):
    """きれいなエレキギター(都会的・ひずみなし)"""
    return S.ks(f, d, v, t60=2.2, damp=0.93, bright=0.85, pick_pos=0.18, noise=0.4)


def sixth_below(ev, scale_pcs, min_d=1.0):
    """長い音だけ、音階にそって6度下を重ねる(ハワイアンのスチールの2声)"""
    out = []
    for b, d, fs, v in ev:
        m = int(round(69 + 12 * np.log2(fs[0] / 440)))
        if d < min_d or m % 12 not in scale_pcs:
            continue
        cands = [x for x in range(m - 12, m) if x % 12 in scale_pcs]
        out.append((b, d, [440 * 2 ** ((cands[-5] - 69) / 12)], v * 0.8))
    return out


def nbo():
    """ナイロビ(2回目): 東アフリカの竪琴(ニャティティ風)の旋律、木のマリンバ2人のかけ合い、手太鼓、シェイカー。
    12/8拍子(1拍=8分音符、216/分)。G長調"""
    s = Song('nbo', 216, 96, seed=22)
    chords = ['G', 'D', 'C', 'G', 'Em', 'C', 'D', 'G']
    mel = ("G4/2 G4/1 B4/2 D5/1 E5/3 D5/3 | F#4/2 A4/1 D5/2 C5/1 A4/6 | "
           "E5/2 E5/1 G5/2 E5/1 C5/3 E5/3 | D5/2 B4/1 G4/3 B4/6 | "
           "E5/2 E5/1 B4/2 E5/1 G5/3 F#5/3 | E5/3 C5/3 G4/6 | "
           "A4/2 A4/1 F#4/2 A4/1 D5/3 C5/3 | B4/2 A4/1 G4/9")
    s.play(nyatiti, mel, lead=True, pan=0.18, gain=0.5, wet=0.2, body=LYRE_BODY)
    s.play(marimba, chordpat(chords, "R3/2@.6 F3/2@.45 T4/2@.5 F3/2@.45 R4/2@.5 F3/2@.45"), pan=-0.3, gain=0.42,
           wet=0.18)
    s.play(marimba, chordpat(chords, "-/1 T4/2@.35 F4/2@.3 O4/2@.35 T4/2@.3 F4/2@.3 R5/1@.3"), pan=0.35, gain=0.3,
           wet=0.2)
    s.play(kbass, chordpat(chords, "R2/6@.6 F2/3@.45 O2/3@.4"), gain=0.5, wet=0.05)
    low = lambda v: S.drum(88, 70, 0.45, v, sweep=0.03, noise=0.06, noise_band=(100, 500))
    slap = lambda v: S.drum(230, 200, 0.12, v * 0.6, sweep=0.01, noise=0.25, noise_band=(400, 1500))
    s.hit(low, every(12, 8, [(0, .6), (6, .45), (9, .35)]), pan=-0.1, gain=0.4, wet=0.1)
    s.hit(slap, every(12, 8, [(3, .35), (10, .3)]), pan=0.1, gain=0.3, wet=0.1)
    s.hit(lambda v: S.shaker(0.1, v), every(12, 8, [(i, .4 if i % 3 == 0 else .2) for i in range(12)]),
          pan=0.25, gain=0.25, wet=0.05)
    s.hit(lambda v: S.tap(0.08, v, band=(700, 1800), res=[1050], res_decay=0.04),
          every(12, 8, [(i, .28) for i in (0, 2, 4, 5, 7, 9, 11)]), pan=-0.3, gain=0.16, wet=0.1)
    return s, 1.4, {'lp': 6200}


def doh():
    """ドーハ: ウード2本(旋律と、後半のもう1本の旋律)と低いウード、ハリージの太鼓。ヒジャーズ旋法 D Eb F# G A Bb C。90
    2回目: キング「途中からのざーっという音はいらない、はじめの音色だけでいい」→ ネイ(笛の息の音)をやめ、その旋律もウードで"""
    s = Song('doh', 90, 48, seed=3)
    o1 = ("D4/.5 Eb4/.5 F#4/.5 G4/.5 A4/1 G4/.5 F#4/.5 | Eb4/.5 F#4/.5 Eb4/.5 D4/.5 D4/2 | "
          "A4/.5 Bb4/.5 A4/.5 G4/.5 F#4/1 G4/.5 A4/.5 | Bb4/.5 A4/.5 G4/.5 F#4/.5 Eb4/1 D4/1 | "
          "D3/1 -/1 A3/1 -/1 | G3/1 -/1 D3/1 -/1 | D3/1 -/1 F#3/1 -/1 | G3/1 -/1 A3/1 -/1 | "
          "D4/.5 A3/.5 C4/.5 Bb3/.5 A3/.5 D3/.5 G3/1 | F#3/.5 A3/.5 G3/.5 A3/.5 Bb3/1 A3/1 | "
          "A3/.5 F#3/.5 G3/.5 F#3/.5 Eb3/.5 D3/.5 F#3/1 | D3/1 A2/1 D3/2")
    s.play(oud, o1, lead=True, pan=-0.2, gain=1.0, wet=0.25)
    n1 = ("-/16 | A4/2 Bb4/1 A4/1 | G4/1.5 F#4/.5 Eb4/2 | F#4/1 G4/1 A4/1 C5/1 | Bb4/3 A4/1 | "
          "D5/1 C5/.5 Bb4/.5 A4/1 G4/1 | F#4/1 G4/.5 A4/.5 Bb4/2 | A4/1 G4/.5 F#4/.5 Eb4/1 F#4/1 | D4/3 -/1")
    s.play(oud, n1, pan=0.25, gain=0.62, wet=0.28)
    s.play(oud, "D2/4@.5 " * 4 + "D2/4@.4 G2/4@.4 D2/4@.4 G2/2@.4 A2/2@.4 " + "D2/4@.45 " * 4,
           pan=-0.05, gain=0.4, wet=0.2)
    dum = lambda v: S.drum(78, 55, 0.5, v, noise=0.25, noise_band=(120, 700))
    tak = lambda v: S.tap(0.09, v, band=(700, 2000), res=[430], res_decay=0.03)
    s.hit(dum, every(4, 12, [(0, .8), (2, .6), (2.5, .5)]), gain=0.42, wet=0.15)
    s.hit(tak, every(4, 12, [(1, .55), (3, .6), (3.5, .35)]), pan=0.1, gain=0.3, wet=0.15)
    return s, 2.0


def rvn():
    """ロヴァニエミ(2回目): カンテレ(フィンランドの木の箱の竪琴)の旋律と和音、素朴な木琴、小さな鈴。D短調 60
    キング「シンセサイザーが合わない、木琴か素朴な音」→ パッド(シンセ)とピアノをやめた。旋律は同じ"""
    s = Song('rvn', 60, 32, seed=24)
    chords = ['Dm', 'Bb', 'F', 'C', 'Dm', 'Gm', 'Bb', 'A']
    mel = ("A4/2 G4/1 F4/1 | F4/1.5 E4/.5 D4/2 | C4/1 F4/1 A4/1 C5/1 | G4/3 -/1 | "
           "A4/1 D5/1 C5/1 A4/1 | Bb4/1.5 A4/.5 G4/2 | F4/1 G4/1 A4/1 D5/1 | E4/2 C#4/1 E4/1")
    s.play(kantele2, mel, lead=True, pan=0.1, gain=0.62, wet=0.35, body=S.BOX_BODY)
    s.play(kantele2, chordpat(chords, "R3/1@.45 F3/1@.35 T4/1@.4 F3/1@.35"), pan=-0.3, gain=0.38, wet=0.4,
           body=S.BOX_BODY)
    s.play(kantele2, chordpat(chords, "R2/4@.5"), pan=-0.1, gain=0.34, wet=0.3, body=S.BOX_BODY)
    ev, _ = parse(mel)
    s.play(xylo, [(b, d, [f * 2 for f in fs], v * 0.6) for b, d, fs, v in ev if b >= 16], pan=0.35, gain=0.3,
           wet=0.4)
    s.play(xylo, chordpat(chords[:4], "-/2.5 F5/.5@.3 T5/1@.3"), pan=0.4, gain=0.22, wet=0.45)
    s.hit(lambda v: S.bell(1174.7, 0.1, v, ratios=(1, 2.76, 5.4), amps=(1, .3, .1), decays=(2.8, 1.0, .3)),
          [(0, .45), (16, .4)], pan=0.4, gain=0.18, wet=0.5)
    return s, 3.0, {'lp': 6000}


def ath():
    """アテネ(2回目): ブズーキ(やわらかくした金属弦、長い音だけ弱いトレモロ)、ギターの「ズン・チャ」。D短調 100
    キング「リズムはいいけど音がうるさい」→ 旋律とリズムは同じ、音をやわらかく・伴奏を小さく"""
    s = Song('ath', 100, 48, seed=25)
    chords = ['Dm', 'Dm', 'Gm', 'Gm', 'Dm', 'Dm', 'A', 'A', 'Gm', 'Dm', 'A', 'A']
    mel = ("A4/1 D5/.5 C#5/.5 D5/1 E5/1 | F5/1.5 E5/.5 D5/2 | G4/.5 A4/.5 Bb4/.5 C5/.5 D5/1 Bb4/1 | "
           "A4/1 G4/.5 F4/.5 G4/2 | F4/.5 A4/.5 D5/.5 F5/.5 E5/1 C5/1 | Bb4/1.5 G4/.5 A4/2 | "
           "E4/.5 F4/.5 G4/.5 A4/.5 Bb4/1 C#5/1 | D5/1 C#5/.5 Bb4/.5 A4/2 | Bb4/1 D5/1 G5/1 F5/.5 E5/.5 | "
           "F5/1 E5/.5 D5/.5 A4/2 | G4/.5 F4/.5 E4/.5 F4/.5 G4/1 A4/1 | C#5/1 Bb4/.5 G4/.5 E4/2")
    s.play(bouz2, mel, lead=True, pan=0.15, gain=0.5, wet=0.22, body=S.BOUZ_BODY)
    s.play(nylon, chordpat(chords, "R2/1@.7 T3+F3+O3/1@.4 F2/1@.6 T3+F3+O3/1@.4"), pan=-0.25, gain=0.34,
           wet=0.2, strum=0.014, body=S.GUITAR_BODY)
    s.play(kbass, chordpat(chords, "R2/2@.55 F2/2@.45"), gain=0.32, wet=0.05)
    return s, 1.6, {'lp': 5200}


def rom():
    """ローマ(2回目): マンドリン(やわらかく、長い音だけ弱いトレモロ)とナイロン弦ギターの分散和音。セレナータ風 G長調 76
    キング「メロディはいいが使ってる音がうるさい」→ 旋律と和音は同じ、音をやわらかく"""
    s = Song('rom', 76, 40, seed=26)
    chords = ['G', 'Em', 'C', 'D', 'G', 'B7', 'Em', 'A7', 'D', 'D7']
    mel = ("D5/1.5 B4/.5 G4/1 B4/1 | E5/2 D5/1 B4/1 | C5/1.5 E5/.5 G5/1 E5/1 | D5/3 -/1 | "
           "B4/1 D5/1 G5/1.5 F#5/.5 | F#5/1 E5/1 D#5/2 | E5/1.5 G5/.5 B4/1 E5/1 | C#5/2 A4/1 G4/1 | "
           "F#4/1 A4/1 D5/1 E5/1 | F#5/2 C5/1 A4/1")
    s.play(mand2, mel, lead=True, pan=0.2, gain=0.48, wet=0.3, body=S.SMALL_BODY)
    s.play(nylon, chordpat(chords, "R2/.5@.7 F2/.5@.45 O2/.5@.5 T3/.5@.45 O3/.5@.45 T3/.5@.4 O2/.5@.45 F2/.5@.4"),
           pan=-0.25, gain=0.46, wet=0.28, body=S.GUITAR_BODY)
    return s, 2.2, {'lp': 5200}


def hnl():
    """ホノルル(2回目): スチールギターが下からすべりこむ旋律(長い音は6度下も重ねる)、ウクレレのかき鳴らし、
    スラックキー・ギターの低音。のんびり 80。最後はハワイアンの決まりの終わり方(A7→D7→G)。旋律は新しく作り直した"""
    s = Song('hnl', 80, 48, seed=27)
    chords = ['G', 'G', 'C', 'C', 'G', 'E7', 'A7', 'D7', 'G', 'C']
    mel = ("D5/1 E5/.5 D5/.5 B4/2 | D5/1 E5/1 G5/1.5 E5/.5 | E5/3 D5/.5 C5/.5 | A4/2.5 C5/.5 D5/.5 E5/.5 | "
           "D5/1 B4/1 G4/1 B4/1 | G#4/1 B4/1 E5/1.5 D5/.5 | C#5/2 E5/1 A4/1 | F#4/2 A4/1 C5/1 | "
           "B4/1.5 D5/.5 G5/2 | E5/1 G5/1 E5/1 C5/1 | E5/1 C#5/1 D5/1 F#4/1 | G4/3 -/1")
    starts = {0, 4, 9, 14, 19, 26, 34}
    end = s.play(steel2, mel, lead=True, pan=0.2, gain=0.46, wet=0.32,
                 each=lambda i, f: {'slide': (-2.0 if i in starts else -0.6)})
    ev, _ = parse(mel)
    s.play(steel2, sixth_below(ev, [7, 9, 11, 0, 2, 4, 6], min_d=1.5), pan=0.3, gain=0.26, wet=0.32,
           each=lambda i, f: {'slide': -1.0})
    strum = "R4+T4+F4+O4/1@.5 R4+T4+F4+O4/.5@.35 R4+T4+F4+O4/1@.3 R4+T4+F4+O4/.5@.35 R4+T4+F4+O4/.5@.28 R4+T4+F4+O4/.5@.32"
    half = "R4+T4+F4+O4/1@.45 R4+T4+F4+O4/1@.32"
    s.play(uke2, chordpat(chords, strum) + ' ' + chordpat(['A7', 'D7'], half) + ' ' + chordpat(['G'], strum),
           pan=-0.28, gain=0.34, wet=0.2, strum=0.012, body=S.SMALL_BODY)
    s.play(slack2, chordpat(chords, "R2/1@.6 F2/1@.45 O2/1@.5 F2/1@.45") + ' ' +
           chordpat(['A7', 'D7'], "R2/1@.55 F2/1@.45") + ' ' + chordpat(['G'], "R2/2@.6 F2/1@.45 R2/1@.4"),
           pan=-0.08, gain=0.48, wet=0.22, body=S.GUITAR_BODY)
    return s, 2.0, {'lp': 6000}


def syd():
    """シドニー(2回目): 都会的。きれいなエレキギターの旋律、エレクトリック・ピアノの和音(メジャー7th)、
    やわらかいベース、小さな太鼓とシェイカー。D長調 92。キング「もっと都会的、ボワンボワンの音がうるさい」→ ディジュリドゥをやめた"""
    s = Song('syd', 92, 48, seed=28)
    chords = ['Dmaj7', 'F#m7', 'Gmaj7', 'Asus4', 'Dmaj7', 'F#m7', 'Gmaj7', 'A7', 'Bm7', 'F#m7', 'Gmaj7', 'Asus4']
    mel = ("-/.5 A4/.5 C#5/.5 E5/.5 F#5/1 E5/1 | C#5/1.5 A4/.5 -/2 | -/.5 B4/.5 D5/.5 F#5/.5 A5/1 F#5/1 | "
           "E5/2 D5/1 -/1 | F#5/.5 E5/.5 F#5/.5 A5/.5 -/1 E5/1 | C#5/1 E5/.5 C#5/.5 A4/2 | "
           "B4/.5 D5/.5 F#5/1 G5/.5 F#5/.5 D5/1 | E5/3 -/1 | D5/1 F#5/.5 A5/.5 B5/1 A5/1 | "
           "A5/1 E5/1 C#5/2 | D5/1 B4/.5 D5/.5 F#5/1 E5/1 | E5/1 D5/1 A4/2")
    s.play(egtr, mel, lead=True, pan=0.2, gain=0.46, wet=0.28)
    s.play(S.epiano, chordpat(chords, "R3+F3+S3+T4/1.5@.45 -/1 R3+F3+S3+T4/1.5@.35"), pan=-0.22, gain=0.36,
           wet=0.25, strum=0.006)
    s.play(kbass, chordpat(chords, "R2/1.5@.6 R2/.5@.4 -/1 F2/1@.45"), gain=0.55, wet=0.05)
    kick = lambda v: S.drum(62, 46, 0.35, v, sweep=0.03, noise=0.02)
    rim = lambda v: S.tap(0.07, v, band=(900, 2400), res=[1650], res_decay=0.02)
    s.hit(kick, every(4, 12, [(0, .55), (2.5, .4)]), gain=0.4, wet=0.05)
    s.hit(rim, every(4, 12, [(1, .4), (3, .42)]), pan=0.12, gain=0.2, wet=0.12)
    s.hit(lambda v: S.shaker(0.08, v), every(4, 12, [(i * 0.5, .3 if i % 2 else .18) for i in range(8)]),
          pan=0.3, gain=0.18, wet=0.05)
    return s, 1.6, {'lp': 6500}


SONGS = {k: globals()[k] for k in ['hnd', 'nbo', 'doh', 'rvn', 'ath', 'rom', 'zur', 'fra', 'lon', 'lis',
                                   'nyc', 'hnl', 'syd', 'sin', 'bkk']}

INFO = {
    'hnd': ('羽田', '琴と尺八', 'ゆったりした4拍子・72', '日本の箏曲。都節(みやこぶし)音階、尺八の息とゆれ'),
    'nbo': ('ナイロビ', '竪琴(ニャティティ風)・木のマリンバ2台・手太鼓・シェイカー', '12/8拍子のかけ合い・8分音符216', '東アフリカ(ケニア)の竪琴とマリンバ'),
    'doh': ('ドーハ', 'ウード2本・低いウード・枠太鼓', 'ハリージの太鼓のリズム・90', '湾岸アラブ音楽。ヒジャーズ旋法(笛はなし)'),
    'rvn': ('ロヴァニエミ', 'カンテレ(木の箱の竪琴)・素朴な木琴・小さな鈴', 'ゆっくり4拍子・60', 'フィンランドの民謡風(短調)。シンセなし'),
    'ath': ('アテネ', 'ブズーキ(やわらかめ)・ナイロン弦ギターの伴奏・低音', 'ハサピコ風の2拍子感・100', 'ギリシャのレベティコ・ライコ'),
    'rom': ('ローマ', 'マンドリン(やわらかめ)・ナイロン弦ギターの分散和音', 'セレナータ風・76', 'イタリアのカンツォーネ'),
    'zur': ('チューリッヒ', 'アルプホルン・アコーディオン・遠くのカウベル', 'レントラーの3拍子・112', 'スイスの民俗音楽'),
    'fra': ('フランクフルト', 'チェンバロ・リコーダー・チェロ', '歩くようなバロックの4拍子・80', 'ドイツ・バロック(通奏低音)'),
    'lon': ('ロンドン', 'リュート・ヴィオール(古楽の弦)・小太鼓', '6/8拍子', 'イギリスのルネサンス古楽'),
    'lis': ('リスボン', 'ポルトガルギター(ギターラ)・ギター・低音', 'ファドの2拍子の伴奏・72', 'ポルトガルのファド(哀愁)'),
    'nyc': ('ニューヨーク', 'ジャズピアノ・ウッドベース・ブラシ', 'スイング・120', 'ニューヨークのジャズ・トリオ'),
    'hnl': ('ホノルル', 'スチールギター(6度の2声)・ウクレレ・スラックキーギター', 'のんびり4拍子・80', 'ハワイアン(最後はA7→D7→Gの決まりの終わり方)'),
    'syd': ('シドニー', 'エレキギター(ひずみなし)・エレクトリックピアノ・ベース・小さな太鼓', '軽い4拍子・92', '港町シドニーの都会的なポップス(メジャー7th)'),
    'sin': ('シンガポール', '古箏(グージェン)・二胡', 'ゆったり4拍子・70', '中華系の伝統音楽(五音音階)'),
    'bkk': ('バンコク', 'ラナート・エーク(木琴)・コーン・ウォン(ゴング)・チン・太鼓', '4拍子・80', 'タイのピーパート(7平均律)'),
}

# 曲の版: 2 = キングの「直し」(2026-12-18)をうけて作り直した曲
VER = {k: 2 for k in ['nbo', 'doh', 'rvn', 'ath', 'rom', 'hnl', 'syd']}

# 1回目のチェックで出た直し(キングのことば)と、2回目で変えたこと
FIX1 = {
    'nbo': '音が安っぽい・国らしくない',
    'doh': '曲はいい感じだけど、途中からざーーっという音が入るのがいらない。はじめの音色だけでいい',
    'rvn': '音が安っぽい。シンセサイザーが合わない、もっと木琴か素朴な音がいい',
    'ath': 'うるさい・目立つ・音が安っぽい。リズムはいいけど音がうるさい',
    'rom': 'うるさい・目立つ・音が安っぽい。メロディはいいが使ってる音がうるさい',
    'hnl': '国らしくない。もう少しハワイアンっぽいメロディがいい、ゆったりしてる感じは合ってる',
    'syd': 'うるさい・目立つ・国らしくない。もっと都会的な感じ、ボワンボワン出てる音がうるさい',
}
CHANGE2 = {
    'nbo': '旋律を作り直し、ケニアの竪琴ニャティティ風の弦とマリンバ2台のかけ合いに。弦を本物に近い作り方(弦の振動を計算)に変えた',
    'doh': '曲はそのまま。ざーっという笛の息の音と笛をなくし、はじめのウードの音色だけにした',
    'rvn': 'シンセとパッドをやめ、カンテレ(木の箱の竪琴)と素朴な木琴と小さな鈴だけにした',
    'ath': '旋律とリズムはそのまま。ブズーキのトレモロを長い音だけにし、伴奏をやわらかいナイロン弦ギターに',
    'rom': '旋律はそのまま。マンドリンのトレモロを長い音だけにし、伴奏をやわらかいナイロン弦ギターの分散和音に',
    'hnl': '旋律を新しく作り直し。スチールギターのすべる音と6度下のハモり、ウクレレ、最後はハワイアンの決まりの終わり方',
    'syd': '全部作り直し。ボワンという低い笛(ディジュリドゥ)をやめ、エレキギターとエレピの都会的なポップスに',
}


# ---------------- 書き出し ----------------
def loudness(x):
    p = subprocess.run(['ffmpeg', '-v', 'info', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', 'pipe:0',
                        '-af', 'ebur128', '-f', 'null', '-'], input=x.astype(np.float32).tobytes(), capture_output=True)
    m = re.findall(r'I:\s+(-?[\d.]+) LUFS', p.stderr.decode())
    return float(m[-1])


def softclip(x, ceil):
    a = ceil * 0.7
    y = np.copy(x)
    m = np.abs(x) > a
    y[m] = np.sign(x[m]) * (a + (ceil - a) * np.tanh((np.abs(x[m]) - a) / (ceil - a)))
    return y


def render(key):
    r = SONGS[key]()
    s, rev = r[0], r[1]
    s.flush()
    x = S.master(s.loop, rev_s=rev, **(r[2] if len(r) > 2 else {}))
    # 大きさをそろえる(ループを2周つないで測る)
    lu = loudness(np.concatenate([x, x]))
    x *= 10 ** ((TARGET_LUFS - lu) / 20)
    ceil = 10 ** (CEIL_DB / 20)
    if np.max(np.abs(x)) > ceil * 0.7:
        x = softclip(x, ceil)
    N = len(x)
    pad = int(PAD * SR)
    y = np.concatenate([x[-pad:], x, x[:pad]])
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, key + '.mp3')
    p = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', 'pipe:0',
                        '-c:a', 'libmp3lame', '-b:a', BITRATE, '-map_metadata', '-1', '-id3v2_version', '0',
                        '-write_xing', '1', path], input=y.astype(np.float32).tobytes(), capture_output=True)
    if p.returncode:
        raise SystemExit(p.stderr.decode())
    return s, x, path


def decode(path):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), 'pipe:1'],
                       capture_output=True)
    return np.frombuffer(p.stdout, dtype=np.float32).reshape(-1, 2).astype(np.float64)


def measure(key, s, x, path):
    N = len(x)
    y = decode(path)
    off = 0  # ffmpeg はエンコーダの遅れを取りのぞく
    m = y[:, 0] + y[:, 1]
    a = m[int(0.1 * SR):int(0.4 * SR)]
    b = m[int(0.1 * SR) + N:int(0.4 * SR) + N]
    corr = float(np.dot(a, b) / (np.sqrt(np.dot(a, a) * np.dot(b, b)) + 1e-12))
    pad = int(PAD * SR)
    body = y[pad + off:pad + off + N]
    ref = x[:len(body)]
    err = body - ref
    snr = 10 * np.log10(np.sum(ref ** 2) / (np.sum(err ** 2) + 1e-12))
    mono = body[:, 0] + body[:, 1]
    spec = np.abs(np.fft.rfft(mono)) ** 2
    f = np.fft.rfftfreq(len(mono), 1.0 / SR)
    return {
        'key': key, 'name': INFO[key][0], 'inst': INFO[key][1], 'rhythm': INFO[key][2], 'image': INFO[key][3],
        'file': 'audio/' + key + '.mp3', 'a': PAD, 'b': round(PAD + N / SR, 6), 'loop_s': round(N / SR, 3),
        'ver': VER.get(key, 1), 'bpm': s.bpm, 'bytes': os.path.getsize(path), 'lufs': round(loudness(np.concatenate([body, body])), 1),
        'peak_db': round(20 * np.log10(np.max(np.abs(y)) + 1e-12), 1), 'seam_corr': round(corr, 4),
        'mp3_snr_db': round(float(snr), 1), 'above4k': round(float(spec[f > 4000].sum() / spec.sum()), 4),
    }


def main(keys):
    meta_path = os.path.join(ROOT, 'lab', 'mapmusic-check', 'tracks.json')
    old = {}
    if os.path.exists(meta_path):
        old = {t['key']: t for t in json.load(open(meta_path, encoding='utf-8'))['tracks']}
    for k in keys:
        s, x, path = render(k)
        old[k] = measure(k, s, x, path)
        print(json.dumps(old[k], ensure_ascii=False))
    try:
        import mapmusic1218_data as D
        inst = set(D.INSTALLED)
    except Exception:
        inst = set()
    for k, t in old.items():
        t['installed'] = k in inst
        if k in FIX1:
            t['fix1'], t['change2'] = FIX1[k], CHANGE2[k]
    tracks = [old[k] for k in SONGS if k in old]
    json.dump({'version': 1, 'pad': PAD, 'bitrate': BITRATE, 'target_lufs': TARGET_LUFS, 'tracks': tracks},
              open(meta_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main(sys.argv[1:] or list(SONGS))

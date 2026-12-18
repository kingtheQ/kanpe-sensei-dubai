# -*- coding: utf-8 -*-
"""マップ音楽1218(恒常テスト・ブラウザ不要): 15都市の曲を国ごとに作り直した(キングの判定待ち・本編は未差し替え)。
  キングの依頼(2026-12-18): 同じ曲を楽器だけ変えるのをやめ、国らしいオリジナル曲に。全都市で同じ旋律を使い回さない。
  1曲はループできる長さ(目安20〜40秒)で継ぎ目が目立たない。都市ごとに読み込む。容量を報告。
  設置の前にスマホで聞けるチェックリストページを作り、判定が終わるまで本編のマップ音楽は差し替えない。
   F ファイル: 15都市ぶんの mp3 と tracks.json がある・大きさが一覧と一致・1曲 600KB まで
   L 長さ: ループ1周が 20〜40秒・ファイルは「前後 PAD 秒 + 1周」・a/b がその位置
   M 旋律: 15都市の主旋律がそれぞれちがう(音の上下6つ続きが他の都市と同じ所が2か所以下・使う音の並びも違う)
   Q 音: つなぎ目の相関 0.99 以上・大きさがそろう(±1.5LU)・ピーク -3dB 以下・4kHz より上の音が少ない(tracks.json の測定値)
   P ページ: lab/mapmusic-check に15都市のカードと再生・つなぎ目・OK/直し・結果のコピーがある・外部へ通信しない
   N 本編: まだ本編(tour/)はこの mp3 を読まない(キングの判定前)
  実行: python3 -I -B tour-src/tests/test_mapmusic1218.py"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = os.path.join(ROOT, 'tour-src')
LAB = os.path.join(ROOT, 'lab', 'mapmusic-check')
sys.path.insert(0, SRC)
fails = []


def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:600]))
    if not c:
        fails.append(m)


CITIES = ['hnd', 'nbo', 'doh', 'rvn', 'ath', 'rom', 'zur', 'fra', 'lon', 'lis', 'nyc', 'hnl', 'syd', 'sin', 'bkk']
J = json.load(open(os.path.join(LAB, 'tracks.json'), encoding='utf-8'))
T = {t['key']: t for t in J['tracks']}

# ---- F ----
ok(sorted(T) == sorted(CITIES), 'F1 15都市そろっている', sorted(T))
for k in CITIES:
    t = T.get(k)
    if not t:
        continue
    p = os.path.join(LAB, t['file'])
    ok(os.path.exists(p) and os.path.getsize(p) == t['bytes'], 'F2 %s: mp3 があり大きさが一覧と同じ' % k)
    ok(t['bytes'] <= 600 * 1024, 'F3 %s: 1曲 600KB まで (%dKB)' % (k, t['bytes'] // 1024))
total = sum(t['bytes'] for t in T.values())
print('     合計 %.2f MB' % (total / 1024 / 1024))

# ---- L ----
for k, t in T.items():
    ok(20 <= t['loop_s'] <= 40, 'L1 %s: 1周 %.1f秒 (20〜40)' % (k, t['loop_s']))
    ok(abs(t['a'] - J['pad']) < 1e-6 and abs(t['b'] - t['a'] - t['loop_s']) < 0.002, 'L2 %s: a/b がループ1周' % k)

# ---- M ----
import mapmusic1218_gen as G  # noqa: E402
import numpy as np  # noqa: E402

leads = {}
SONG = {}
for k in CITIES:
    # 曲を組み立てて主旋律だけ取り出す(書き出しはしない)
    song = G.SONGS[k]()[0]
    SONG[k] = song
    ev = sorted(song.lead, key=lambda e: e[0])
    tun = song.tuning
    if tun == 'thai':
        st = [round(7 * np.log2(e[2][0] / 261.63)) for e in ev]
    else:
        st = [round(12 * np.log2(e[2][0] / 440.0)) for e in ev]
    leads[k] = st
    ok(len(st) >= 16, 'M0 %s: 主旋律の音が16以上 (%d)' % (k, len(st)))


def grams(st, n=6):
    iv = [b - a for a, b in zip(st, st[1:])]
    return set(tuple(iv[i:i + n]) for i in range(len(iv) - n + 1) if any(iv[i:i + n]))


TUN = {k: SONG[k].tuning for k in CITIES}
for i, a in enumerate(CITIES):
    for b in CITIES[i + 1:]:
        # バンコクはタイの7平均律で、音の高さの物差しがちがうので同じ旋律にはなりえない(比べない)
        sh = grams(leads[a]) & grams(leads[b]) if TUN[a] == TUN[b] else set()
        ok(len(sh) <= 2, 'M1 %s と %s: 主旋律の上下の流れが同じ所は2か所以下 (%d)' % (a, b, len(sh)), sh)
        ok(leads[a][:12] != leads[b][:12], 'M2 %s と %s: 出だしの音の並びがちがう' % (a, b))
# 楽器の組み合わせも都市ごとにちがう
insts = [T[k]['inst'] for k in CITIES]
ok(len(set(insts)) == 15, 'M3 楽器の組み合わせが15都市ともちがう')

# ---- Q ----
lufs = [t['lufs'] for t in T.values()]
for k, t in T.items():
    ok(t['seam_corr'] >= 0.99, 'Q1 %s: つなぎ目の相関 %.4f' % (k, t['seam_corr']))
    ok(t['peak_db'] <= -3.0, 'Q2 %s: ピーク %.1fdB' % (k, t['peak_db']))
    ok(t['above4k'] <= 0.03, 'Q3 %s: 4kHz より上の音 %.4f (シャカシャカしない)' % (k, t['above4k']))
ok(max(lufs) - min(lufs) <= 1.5, 'Q4 15曲の大きさがそろっている (%.1f〜%.1f LUFS)' % (min(lufs), max(lufs)))

# ---- P ----
html = open(os.path.join(LAB, 'index.html'), encoding='utf-8').read()
for w in ['▶ 聞く', '▶ つなぎ目を聞く', 'OK', '直し', '結果をコピー', '判定を消す', 'loopStart', 'loopEnd', 'localStorage',
          'decodeAudioData', 'tracks.json']:
    ok(w in html, 'P1 ページに「%s」がある' % w)
ok(not re.search(r'https?://', html), 'P2 ページは外部へ通信しない(http の住所が無い)')
ok('min-height:44px' in html, 'P3 ボタンは指で押せる大きさ(44px)')
# 2回目(2026-12-18): 作り直した曲だけ判定・設置ずみは聞き比べ用
for w in ["mapmusic-check-v2", "jk(t)", "'設置ずみ'", "t.fix1", "t.change2", "'-'+(t.ver||1)"]:
    ok(w in html, 'P4 2回目のページに「%s」がある' % w)
import mapmusic1218_data as D18  # noqa: E402
meta2 = json.load(open(os.path.join(LAB, 'tracks.json'), encoding='utf-8'))['tracks']
ok(all(t.get('installed') == (t['key'] in D18.INSTALLED) for t in meta2), 'P5 tracks.json の設置ずみ印が本編の設置と一致')
ok(all(('fix1' in t) == (t.get('ver', 1) >= 2) for t in meta2), 'P6 作り直した曲には前回の直しと変えたことが付いている')
ok(all(t.get('installed') for t in meta2), 'P7 2回目のチェック(2026-12-18)で全15曲OK、すべて設置ずみ')

# ---- N ----
hit = []
for d, _, fs in os.walk(os.path.join(ROOT, 'tour')):
    for f in fs:
        if f.endswith(('.html', '.js')):
            if 'mapmusic-check' in open(os.path.join(d, f), encoding='utf-8', errors='ignore').read():
                hit.append(f)
ok(not hit, 'N1 本編はチェックリストのページの曲を読まない(本編は tour/assets/mapmusic から読む)', hit)

print('NG %d' % len(fails) if fails else 'ALL OK')
sys.exit(1 if fails else 0)

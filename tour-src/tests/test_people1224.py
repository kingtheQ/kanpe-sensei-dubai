# -*- coding: utf-8 -*-
"""恒常テスト: 2026-12-24 人物117人の作り直し絵(10都市。キングの依頼書「人物117人の設置」)。ブラウザ不要・node と pillow。
使い方: python3 tour-src/tests/test_people1224.py
見ること:
  A 117枚とも、もらったファイルのまま(縮小・塗り直しなし)・四隅が透明・別の物が残っていない
  B 117人とも、登録(speaker_gender の SPEAKER_ART または art.js)にあり、どこかの場面で描かれる
  C 全場面で、作り直しの人がいる絵の場面には キング・ルル・相手の3人ともいる(消えた人がいない)
  D 全身(絵の上端〜足もと)がキングの全身の 0.94〜1.05 倍。カウンター・座席の向こうの人は、頭がキングの頭の 0.90〜1.10 倍
  E 縦横の倍率が同じ(縦だけ縮めない)
  F 影の幅 sw が、新しい絵の足もとの幅と同じ
  G 頭÷全身が 0.47〜0.50 から外れる人の一覧は固定(絵の頭身の話。コードで直さない。キングが実機で判定する)"""
import json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art')); sys.path.insert(0, os.path.join(HERE, 'audit172'))
import people1224 as Q, sizes172
NPC = os.path.join(ROOT, 'tour', 'assets', 'art', 'npc')
bad = []
def ok(n, c, v=''):
    print(('OK   ' if c else 'FAIL ') + n, '' if c else v, flush=True)
    if not c: bad.append(n)
art = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
path = lambda n: os.path.join(NPC, n + '.png')
CITY = {'athens': 10, 'rome': 12, 'zurich': 12, 'frankfurt': 11}
cnt = {}
for n, v in Q.P.items(): cnt[v[0]] = cnt.get(v[0], 0) + 1
print('都市ごとの人数', cnt)
ok('A0 10都市・117人', len(Q.P) == 117 and len(cnt) == 10 and all(cnt[c] == k for c, k in CITY.items()), cnt)
pr = [x for n in Q.P for x in Q.problems(path(n))]
ok('A 117枚とも、もらったファイルのまま・四隅が透明・ひとかたまり', not pr, pr[:6])

# ---- 全場面の描画を記録(size237 と同じ道具。node) ----
from PIL import Image
out = os.path.join(tempfile.mkdtemp(prefix='people1224_'), 'm.json')
subprocess.run(['node', os.path.join(HERE, 'size237_harness.js'), ROOT, out], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
raw = json.load(open(out, encoding='utf-8'))['M']
src = open(os.path.join(HERE, 'audit172', 'measure172.py'), encoding='utf-8').read(); ns = {'os': os, 'ROOT': ROOT, 'Image': Image}
exec(src[src.index('ART = os.path.join'):src.index('PAGES = [')], ns)
CUT = {'n1218h154-l_front', 'n1218h154-l_rain', 'n1218h118-n_cab', 'n1220h118-sg_counter'}   # カウンター・前の座席の向こう(足まで出ない)。2027-01-02 l_front: ロンドンの Check-in が客室からロビーになり、カウンターの向こうに立つ
used = {}; gone = []; size = []; aniso = []; n_king = n_lulu = 0
for k, v in raw.items():
    dr = [r for r in v['dr'] if None not in r]; fig = ns['figures'](dr)
    who = [f for f in fig if f['n'] in Q.P]
    if not who: continue
    kg = [f for f in fig if f['n'] in sizes172.KING]; lu = [f for f in fig if 'lulu' in f['n']]
    for f in who: used.setdefault(f['n'], set()).add(k)
    if not kg or not lu: gone.append((k, [f['n'] for f in fig])); continue
    for r in dr:
        b = r[0].split('/')[-1]
        if b in Q.P and r[8] + r[10] and r[6] and abs((r[9] / r[5]) / (r[10] / r[6]) - 1) > .06: aniso.append((k, b, round(r[9] / r[5], 3), round(r[10] / r[6], 3)))
    g = max(kg, key=lambda f: f['vis'])
    for f in who:
        if f['n'] in CUT: h = Q.head(f['n']) * f['kmin'] / (sizes172.KING[g['n']] * g['kmin']); size.append((k, f['n'], 'head', round(h, 3), .90 <= h <= 1.10))
        else: z = f['vis'] / g['vis']; size.append((k, f['n'], 'full', round(z, 3), .94 <= z <= 1.05))
ok('B 117人とも、どこかの場面で描かれる(%d場面)' % len(set().union(*used.values())), set(used) == set(Q.P) and len(set().union(*used.values())) >= 240, sorted(set(Q.P) - set(used)))
ok('C 作り直しの人がいる全場面に、キングとルルもいる(消えた人がいない)', not gone, gone[:4])
ng = [x[:4] for x in size if not x[4]]
ok('D 全身がキングの 0.94〜1.05 倍(カウンター・座席の向こうの4人は頭が 0.90〜1.10 倍)(%d組)' % len(size), len(size) >= 240 and not ng, ng[:8])
ok('E 縦と横の倍率が同じ(縦だけ縮めない)', not aniso, aniso[:5])
# ---- 影の幅 ----
sw = []
for n in Q.P:
    for m in re.finditer(r"n:'%s'[^{}]*?sw:(\d+)" % re.escape(n), art):
        if abs(int(m.group(1)) - Q.foot_w(path(n))) > 2: sw.append((n, int(m.group(1)), Q.foot_w(path(n))))
ok('F 影の幅 sw = 新しい絵の足もとの幅(±2px)', not sw, sw[:8])
# ---- 頭身の範囲外(キングの判定待ち) ----
WAIT = {'n254h123-a_acro': 0.469, 'n1217h116-z_alley': 0.51, 'n1217h116-z_lake': 0.435, 'n1217h131-z_zone': 0.503, 'n1217h193-z_fbill': 0.465, 'n1217h123-z_frau': 0.514,
        'n1218h116-l_castle': 0.505, 'n1218h116-l_tower': 0.57, 'n1218h154-l_luzia': 0.44, 'n1218h154-n_lib': 0.515, 'n1218h154-n_gct': 0.465, 'n1219h154-s_hat': 0.6, 'n1219h123-s_walker': 0.55,
        'n1219h154-s_astro': 0.505, 'n1219h154-s_stroll': 0.53, 'n1220h154-sg_tram': 0.516, 'n1220h170-sg_commuter': 0.502, 'n1220h154-sg_gguide': 0.503}
got = {n: v[2] for n, v in Q.P.items() if not (.47 <= v[2] <= .50)}
ok('G 頭÷全身が 0.47〜0.50 の外の人は、一覧の人だけ', got == WAIT, got)
print('\nNG %d件' % len(bad) if bad else '\n全部OK'); sys.exit(1 if bad else 0)

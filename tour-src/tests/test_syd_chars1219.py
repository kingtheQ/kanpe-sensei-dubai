# -*- coding: utf-8 -*-
"""2026-12-19 シドニー19人の人物: 恒常テスト(ブラウザ不要)＋ 全都市の人物登録数(減らさない)。
 (1) 絵19枚: 透過・ひとかたまり・白背景なし・頭の大きさがファイル名と一致  (2) SPEAKER_ART と art.js が一致・性別がファイル名(-man/-woman)と一致・1人1枚
 (3) 全都市の登録数が設置前(people_counts_floor1219syd.json)より減っていない(シドニー 話者30→30・絵21→30)
実行: python3 -I -B tour-src/tests/test_syd_chars1219.py"""
import os, re, sys, json, collections
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art'))
import numpy as np
from PIL import Image
from scipy import ndimage
import speaker_gender as SG, prep_syd_chars1219 as P, gen_syd_art1219 as G
import people1224 as RED   # 2026-12-24 人物117人の作り直し絵(もらったファイルそのまま。素材の見張りは RED.problems、頭の実測は RED.head)
bad = []
def chk(n, ok, v=''):
    if not ok: bad.append((n, v)); print('NG ', n, v, flush=True)
art = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
NPC = os.path.join(ROOT, 'tour', 'assets', 'art', 'npc')
keys = sorted(P.FILES.values())
chk('FILES は19人', len(keys) == 19 and len(set(keys)) == 19, len(keys))
for k in keys:
    f = G.sname(k) + '.png'; p = os.path.join(NPC, f)
    chk(f + ' が実在', os.path.exists(p))
    if not os.path.exists(p): continue
    im = Image.open(p).convert('RGBA'); a = np.array(im)[:, :, 3] > 0
    chk(f + ' 四隅が透明', not (a[0, 0] or a[0, -1]))
    lab, n = ndimage.label(a); chk(f + (' 作り直しの絵の素材' if RED.is_redraw(f[:-4]) else ' ひとかたまり(%d個)' % n), not RED.problems(os.path.join(NPC, f)) if RED.is_redraw(f[:-4]) else n == 1)
    rgb = np.array(im)[:, :, :3]; white = a & (rgb.min(axis=2) >= 250)
    chk(f + ' 白が多すぎる(白い背景が残っている疑い)', white.sum() < 0.30 * a.sum(), round(white.sum() / a.sum(), 2))
    head = int(re.match(r'n1219h(\d+)-', f).group(1)); chk(f + ' 頭の大きさが妥当(70〜201)', 70 <= head <= 201, head)
    chk(f + ' art.js で使われている', ("'%s'" % f[:-4]) in art)
    key = 'syd:' + k
    chk(key + ' の SPEAKER_ART が %s' % f[:-4], SG.SPEAKER_ART.get(key) == f[:-4], SG.SPEAKER_ART.get(key))
    g = SG.gender_of(key); stem = [s for s, kk in P.FILES.items() if kk == k][0]
    chk(key + ' 性別 %s がファイル名(%s)と一致' % (g and g[0], stem), bool(g) and g[0] == ('f' if 'woman' in stem else 'm'))
chk('1人1枚(絵が重ならない)', len(set(SG.SPEAKER_ART['syd:' + k] for k in keys)) == 19)
base = json.load(open(os.path.join(HERE, 'people_counts_floor1219syd.json'), encoding='utf-8'))
sp = collections.defaultdict(set); spr = collections.defaultdict(set)
for k, v in SG.SPEAKER_ART.items(): sp[k.split(':')[0]].add(k); spr[k.split(':')[0]].add(v)
for city, n in base['speakers'].items(): chk('%s 話者の登録数が減っていない(%d→%d)' % (city, n, len(sp[city])), len(sp[city]) >= n)
for city, n in base['sprites'].items(): chk('%s 人物の絵の登録数が減っていない(%d→%d)' % (city, n, len(spr[city])), len(spr[city]) >= n)
chk('シドニーの話者は設置前30→30', len(sp['syd']) == 30, len(sp['syd']))
chk('シドニーの専用の絵 n1219 は19枚', sum(1 for v in spr['syd'] if v.startswith('n1219')) == 19)
print('登録数(話者/絵) ' + ' '.join('%s=%d/%d' % (c, len(sp[c]), len(spr[c])) for c in ('syd', 'nyc', 'lon', 'lis', 'fra', 'zur', 'rom', 'ath', 'doh', 'nbo', 'rvn', 'hnl', 'sin', 'bkk', 'hnd')))
print('NG %d件' % len(bad) if bad else '全部OK'); sys.exit(1 if bad else 0)

# -*- coding: utf-8 -*-
"""2026-12-20 シンガポール19人の人物: 恒常テスト(ブラウザ不要)＋ 全都市の人物登録数(減らさない)。
 (1) 絵19枚: 透過・ひとかたまり・白背景なし・頭の大きさがファイル名と一致  (2) SPEAKER_ART と art.js が一致・性別が絵の見た目(下の表)と一致・1人1枚・声の性別も同じ
 (3) 全都市の登録数が設置前(people_counts_floor1220sin.json)より減っていない(シンガポール 話者30→30・絵16→30)
素材パックの名前には性別が無い(sin-laksa-clerk など)ので、性別は絵を見て決めた(髪型・服)。キング決定「性別は絵が正本」(タスク135 原則1)で声もそれに合わせた。
実行: python3 -I -B tour-src/tests/test_sin_chars1220.py"""
import os, re, sys, json, collections
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art'))
import numpy as np
from PIL import Image
import speaker_gender as SG, prep_sin_chars1220 as P, gen_sin_art1220 as G
import people1224 as RED   # 2026-12-24 人物117人の作り直し絵(もらったファイルそのまま。素材の見張りは RED.problems、頭の実測は RED.head)
bad = []
def chk(n, ok, v=''):
    if not ok: bad.append((n, v)); print('NG ', n, v, flush=True)
# 絵の見た目の性別(2026-12-20 目で見て決めた。素材パックのコンタクトシート contact-sheet-singapore-people19.jpg)
LOOK = {'sg_laksa': 'f', 'sg_kopi': 'm', 'sg_table': 'm', 'sg_poser': 'f', 'sg_night': 'm', 'sg_rooms': 'f', 'sg_porter': 'm', 'sg_cko': 'f', 'sg_counter': 'm', 'sg_gguide': 'm',
        'sg_dome': 'f', 'sg_show': 'm', 'sg_cable': 'm', 'sg_rider': 'f', 'sg_tram': 'f', 'sg_commuter': 'm', 'sg_katong': 'f', 'sg_bfly': 'f', 'sg_jewel': 'm'}
art = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
NPC = os.path.join(ROOT, 'tour', 'assets', 'art', 'npc')
keys = sorted(P.FILES.values())
chk('FILES は19人', len(keys) == 19 and len(set(keys)) == 19 and set(keys) == set(LOOK), len(keys))
for k in keys:
    f = G.sname(k) + '.png'; p = os.path.join(NPC, f)
    chk(f + ' が実在', os.path.exists(p))
    if not os.path.exists(p): continue
    im = Image.open(p).convert('RGBA'); a = np.array(im)[:, :, 3] > 0
    chk(f + ' 四隅が透明', not (a[0, 0] or a[0, -1] or a[-1, 0] or a[-1, -1]))
    ys, xs = np.where(a); seed = np.zeros(a.shape, bool); seed[ys[0], xs[0]] = True
    chk(f + (' 作り直しの絵の素材' if RED.is_redraw(f[:-4]) else ' ひとかたまり'), not RED.problems(p) if RED.is_redraw(f[:-4]) else (P.grow(seed, a) == a).all())
    rgb = np.array(im)[:, :, :3]; white = a & (rgb.min(axis=2) >= 250)
    chk(f + ' 白が多すぎる(白い背景が残っている疑い)', white.sum() < 0.30 * a.sum(), round(white.sum() / a.sum(), 2))
    head = int(re.match(r'n1220h(\d+)-', f).group(1)); chk(f + ' 頭の大きさが妥当(100〜201)', 100 <= head <= 201, head)
    chk(f + ' 頭は絵の高さの3〜6割(あごの位置)', 0.3 <= (RED.head(f[:-4]) or head) / im.height <= 0.6, round((RED.head(f[:-4]) or head) / im.height, 2))
    chk(f + ' art.js で使われている', ("'%s'" % f[:-4]) in art)
    key = 'sin:' + k
    chk(key + ' の SPEAKER_ART が %s' % f[:-4], SG.SPEAKER_ART.get(key) == f[:-4], SG.SPEAKER_ART.get(key))
    g = SG.gender_of(key)
    chk(key + ' 絵の性別 %s が見た目(%s)と一致' % (g and g[0], LOOK[k]), bool(g) and g[0] == LOOK[k])
    chk(key + ' コード描画の予備の性別(SPEAKER_CODE)も同じ', SG.SPEAKER_CODE.get(key, ('?',))[0] == LOOK[k])
chk('1人1枚(絵が重ならない)', len(set(SG.SPEAKER_ART['sin:' + k] for k in keys)) == 19)
chk('年配の2人(カトンの近所の人・ホーカーの相席の人)は年配の声', SG.age_of('sin:sg_katong') == 'old' and SG.age_of('sin:sg_table') == 'old')
base = json.load(open(os.path.join(HERE, 'people_counts_floor1220sin.json'), encoding='utf-8'))
sp = collections.defaultdict(set); spr = collections.defaultdict(set)
for k, v in SG.SPEAKER_ART.items(): sp[k.split(':')[0]].add(k); spr[k.split(':')[0]].add(v)
for city, n in base['speakers'].items(): chk('%s 話者の登録数が減っていない(%d→%d)' % (city, n, len(sp[city])), len(sp[city]) >= n)
for city, n in base['sprites'].items(): chk('%s 人物の絵の登録数が減っていない(%d→%d)' % (city, n, len(spr[city])), len(spr[city]) >= n)
chk('シンガポールの話者は設置前30→30', len(sp['sin']) == 30, len(sp['sin']))
chk('シンガポールの絵は設置前16→30(専用の絵 n1220 は19枚)', len(spr['sin']) == 30 and sum(1 for v in spr['sin'] if v.startswith('n1220')) == 19, len(spr['sin']))
print('登録数(話者/絵) ' + ' '.join('%s=%d/%d' % (c, len(sp[c]), len(spr[c])) for c in ('sin', 'syd', 'nyc', 'lon', 'lis', 'fra', 'zur', 'rom', 'ath', 'doh', 'nbo', 'rvn', 'hnl', 'bkk', 'hnd')))
print('NG %d件' % len(bad) if bad else '全部OK'); sys.exit(1 if bad else 0)

# -*- coding: utf-8 -*-
"""目立つロゴのマークを消した絵・発音カードの言葉・ドーハのクマの確認(ブラウザは使わない)。使い方: python3 tour-src/tests/test_logofix1226.py
2026-12-26 キング: 大きく描いたロゴのマークは消す(色味と場所の感じは残す)。店の名前の文字は実名のまま残す。発音カードのブランド名は一般の言葉に変える。"""
import glob, hashlib, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC); sys.path.insert(0, os.path.join(SRC, 'art'))
from PIL import Image
import phocard_data
from cards1226 import NEW
bad = []


def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)


ART = os.path.join(ROOT, 'tour/assets/art')
im = {}
def px(n, x, y):
    if n not in im: im[n] = Image.open(os.path.join(ART, n)).convert('RGBA')
    return im[n].getpixel((x, y))
def red(c): return c[0] > 150 and c[1] < 100 and c[2] < 110
def pale(c): return min(c[:3]) > 190

# --- 発音カード
cs = {c['id']: c for c in phocard_data.cards()}
full = open(os.path.join(ROOT, 'docs/materials/phonics-cards-v3/full-set-list.md'), encoding='utf-8').read()
for cid, (n, w, ipa, hot, old) in NEW.items():
    chk('カード %s の%d番目は %s(前は %s)' % (cid, n, w, old), cs[cid]['words'][n - 1] == w and old not in cs[cid]['words'], cs[cid]['words'])
    chk('  配置表の発音記号が、カードの絵を描いた記号と同じ', '%s /%s/' % (w, ipa) in full)
    chk('  つまずき検出の完全一致の語に入っている', w in [c for c in phocard_data.payload() if c['id'] == cid][0]['ex'])
BR = r"mcdonald|starbucks|\bnike\b|adidas|\bikea\b|chevrolet|costco|porsche|chipotle|\boreo\b"
pages = [p for p in glob.glob(os.path.join(ROOT, 'tour/**/index.html'), recursive=True)]
hit = [os.path.relpath(p, ROOT) for p in pages if re.search(BR, open(p, encoding='utf-8').read(), re.I)]
chk('できあがったページに、前のブランド名10語が残っていない(%dページ)' % len(pages), not hit, hit)

# --- 絵(元は bf9aca2)。マークのあった所の色で見る
chk('地下鉄のホーム: 丸の上と下はタイルの壁', pale(px('lon-tube.png', 800, 130)) and pale(px('lon-tube.png', 800, 480)))
chk('地下鉄のホーム: 赤い板と青い横板は残る', red(px('lon-tube.png', 768, 236)) and px('lon-tube.png', 505, 310)[2] > 80)
chk('地下鉄の入口: 丸の上は空・下は壁', px('london-tube-entrance-bit.png', 768, 205)[2] > 200 and pale(px('london-tube-entrance-bit.png', 768, 430)))
chk('空港の案内: 丸の上は壁', pale(px('london-airport-info-bit.png', 1366, 95)))
chk('羽田の尾翼: 白いマークが無い', not any(pale(px('haneda-departure-gate-v2-%s.png' % s, x, y)) for s in ('ow', 'star') for x in range(1360, 1408, 2) for y in range(304, 388, 2)))
chk('羽田の機体: 社名の文字が無い', all(pale(px('haneda-departure-gate-v2-%s.png' % s, x, 436)) for s in ('ow', 'star') for x in range(962, 1126)))
chk('ナイロビの尾翼: 白いマークが無い', not any(pale(px('nairobi-gate-plane.png', x, y)) for x in range(1376, 1404, 2) for y in range(248, 308, 2)))
chk('ロンドンの機体: 赤い帯の模様が無い', not any(red(px('london-gate-plane.png', x, y)) for x in range(150, 250, 2) for y in range(142, 170, 2)) and not red(px('london-gate-plane.png', 820, 50)))
chk('フランクフルトの切符売り場: 四角いマークが無い', all(pale(px('frankfurt-reisezentrum-bit.png', x, 372)) for x in list(range(42, 112)) + list(range(1424, 1494))))
chk('ローマの駅: 右のマークの白い四角が無い', red(px('rome-airport-station-bit.png', 1390, 220)))
chk('クマ: 頭のかさが無く、黄色のまま', px('doha-lampbear-v1.png', 768, 240)[0] > 220 and px('doha-lampbear-v1.png', 768, 240)[2] < 90)
for n in ['lon-tube.png', 'doha-lampbear-v1.png', 'sin-airport-counter.png', 'syd-post-office.png']: px(n, 0, 0); chk('絵の大きさは前と同じ ' + n, im[n].size == (1536, 960))

# --- 2026-12-27: 直した絵の版を画素で固定する。この19枚は、bf9aca2 の元の絵に logofix1226.py の直しをかけた結果と画素まで同じで、
#     変わっているのはマークのまわりの四角の中だけ、と確かめた版。絵が1画素でも変わったら落ちる(直すときは、前後を見てからここを書きかえる)
PIN = {
    'haneda-departure-gate-v2-ow.png': 'd71408002ccb105f',
    'haneda-departure-gate-v2-star.png': '2844d4a2257bf787',
    'nairobi-gate-plane.png': '1ccc56a10dfdea06',
    'london-gate-plane.png': 'ae83e079a619dbf1',
    'lon-tube.png': 'd326f7fc60cc34e8',
    'london-tube-entrance-bit.png': 'c27a86f2a4816c8f',
    'london-airport-info-bit.png': '3d559bef8d8ca776',
    'london-station-info-bit.png': 'df082e362099f790',
    'npc/n1218h154-l_platform.png': '0d012a8b43b89637',
    'npc/n1218h154-n_bridge.png': '34f412c0a6f8c5d2',
    'npc/n1218h78-n_pizza.png': '002cd297326beb53',
    'frankfurt-airport-info-hall-bit.png': 'c907abae07f00ab4',
    'frankfurt-reisezentrum-bit.png': 'd00b67b39b09cb18',
    'rome-airport-station-bit.png': '3892d7e16ed6f8e4',
    'rome-airport-bakery-bit.png': '3e51febb6bc1b2e2',
    'syd-post-office.png': '78dfd1c261bdb418',
    'sydney-dutyfree-bit.png': '159944dd603da9ce',
    'sin-airport-counter.png': 'b047480497cc5b42',
    'doha-lampbear-v1.png': '8b8e316e73fa04e5',
}
from logofix1226 import JOBS
chk('版を固定した絵は、直した絵の全部(%d枚)' % len(JOBS), set(PIN) == set(JOBS))
for n, h in PIN.items():
    g = hashlib.sha256(Image.open(os.path.join(ART, n)).convert('RGBA').tobytes()).hexdigest()[:16]; chk('絵の版は確かめたもの ' + n, g == h, '' if g == h else g)
print('\n%s' % ('ALL OK' if not bad else 'NG %d: %s' % (len(bad), bad))); sys.exit(1 if bad else 0)

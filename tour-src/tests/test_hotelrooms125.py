# -*- coding: utf-8 -*-
"""タスク125(ホテルの部屋まるごと差し替え)の確認。使い方: python3 -I tour-src/tests/test_hotelrooms125.py
(1)差し替えた7枚の背景が、同梱素材と1バイトも違わない(無加工)・1536×960
(2)art.js の対応: 都市の部屋 → v2 の背景(アテネ・ローマ・ズーリッヒ・フランクフルト・ホノルル・シドニー・リスボン・ナイロビ)
(3)ふたり(ルル左・キング右)と係員の位置: 足もとが「ベッドの上」でなく床にある(調整した2か所の位置も固定)
(4)ビルド結果(tour/ 各 index.html)にも同じ対応が入っている
実機(スマホ)の見え方は確認できない(未確認)。ロンドン・ニューヨーク・シンガポール・バンコクはリポジトリに場面がないため対象外。"""
import os, re, sys, hashlib
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ART = os.path.join(ROOT, 'tour/assets/art')
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
SHA = {
    'athens-hotel-v4.png': '8c90247a89e38fad59cfb4e216109159d2da0873aa08de92ca065f90f68cf0b3',   # 2026-12-16: アテネは v4(おちゃの完成素材・無加工)
    'rome-hotel-v2.png': 'fd57f12cd8aa19c79212f7e67b8d9ff0d7c4e9211148555255700c7c1f8d7b07',
    'zurich-hotel-v2.png': 'de3da8ab122c6abb6cc797db149eeebd5b8306f9bafe3c9ce538b6ca889495f8',
    'frankfurt-hotel-v2.png': 'da0708d01f99c5a2a965ff282501fc09bee1705be90fd186c38121d32200bdc7',
    'honolulu-hotel-v2.png': 'ed70c9ac448107492e5dcd4b773a66105613c7acd96d10d9778fba748b9e2a0c',
    'honolulu-hotel-v3.png': 'b181c9b7db51351f4ba3fc847157c166400583a3889a441f5537da17a41d03da',   # 2026-12-18: ホノルルは v3(キング承認の部屋。webp→png の可逆変換。test_hnl_hotel1218 が元絵と画素を比べる)
    'sydney-hotel-v2.png': 'c0e372152e8bde83644c5a0633432d6fefccb9d32189bdb801659db89bae12fc',
    'lisbon-hotel-v2.png': '9603bfb856d9cf6ee6e468a4b4f576a9a4dffde01d11ae24a041931725a5b2e7',
    'nairobi-hotel-room-v2.png': 'bec67f593000ea3d13d90447ad4b9788eca91b821bbf0401e7a377437dd6f812',
}
for f, h in SHA.items():
    p = os.path.join(ART, f)
    ok = os.path.exists(p) and hashlib.sha256(open(p, 'rb').read()).hexdigest() == h and Image.open(p).size == (1536, 960)
    chk('%s が同梱素材と同一(無加工)・1536×960' % f, ok)
src = open(os.path.join(ROOT, 'tour-src/art.js'), encoding='utf-8').read()
MAP = {'athhotel': 'athens-hotel-v4.png', 'romhotel': 'rome-hotel-v2.png', 'zurhotel': 'zurich-hotel-v2.png', 'frafhotel': 'frankfurt-hotel-v2.png',
       'honhotel': 'honolulu-hotel-v3.png', 'sydhotel': 'sydney-hotel-v2.png', 'lishotel': 'lisbon-hotel-v2.png', 'nroom': 'nairobi-hotel-room-v2.png'}
pos = {}
for k, f in MAP.items():
    m = re.search(r"(?:ART\.%s=|\b%s:)\{bg:'([^']+)'" % (k, k), src)
    chk('art %s の背景は %s' % (k, f), m is not None and m.group(1) == f, m.group(1) if m else None)
    blk = re.search(r"(?:ART\.%s=|\b%s:)\{[^\n]*" % (k, k), src).group(0)
    pos[k] = blk
# 調整した2か所(人物の x だけ動かす。by・素材・大きさは現行のまま)
chk('ズーリッヒ: ルル x960・キング x1096・係員 x1310(足もと y925のまま。ベッドの右の床)',
    all(s in pos['zurhotel'] for s in ["lulu:{n:'hall-lulu-back',x:960,by:925}", "king:{n:'hall-king-back',x:1096,by:925}", "x:1310,by:925,sw:70"]))
chk('フランクフルト: ルル x520・キング x656・係員 x860(足もと y884のまま。ベッドの左の床)',
    all(s in pos['frafhotel'] for s in ["lulu:{n:'hall-lulu-back',x:520,by:884}", "king:{n:'hall-king-back',x:656,by:884}", "x:860,by:884,sw:70"]))
# 調整なしの場面は現行の位置のまま
chk('ホノルル・シドニー・リスボンは人物の位置を変えていない・ナイロビはタスク140の左の床',
    all(s in pos['lishotel'] for s in ['x:760,by:936', 'x:896,by:936', 'x:1060,by:936']) and all(s in pos['honhotel'] for s in ['x:470,by:884', 'x:606,by:884', 'x:1010,by:925']) and all(s in pos['sydhotel'] for s in ['x:470,by:925', 'x:606,by:925', 'x:1010,by:925'])
    and all(s in pos['nroom'] for s in ['x:170,by:884,w:129,h:200', 'x:340,by:884,w:148,h:248']))
# (3) ズーリッヒ・フランクフルト: 足もとの位置が床の色(ベッドの白でない)
def px(f, x, y): return Image.open(os.path.join(ART, f)).convert('RGB').getpixel((x, y))
def bedlike(c): return min(c) >= 240 and max(c) - min(c) <= 10   # ベッドのリネン(ほぼ白)
for nm, f, pts in [('ズーリッヒ', 'zurich-hotel-v2.png', [(960, 925), (1096, 925), (1310, 925)]),
                   ('フランクフルト', 'frankfurt-hotel-v2.png', [(520, 884), (656, 884), (860, 884)])]:
    cs = [px(f, x, y) for x, y in pts]
    chk('%s: 3人の足もとの下の画素がベッドの白でない' % nm, not any(bedlike(c) for c in cs), cs)
# (4) ビルド結果
for city in ['', 'athens/', 'rome/', 'zurich/', 'frankfurt/', 'honolulu/', 'sydney/', 'lisbon/']:
    t = open(os.path.join(ROOT, 'tour/%sindex.html' % city), encoding='utf-8').read()
    chk('tour/%sindex.html: v2 の背景が入り、v1 の部屋を指さない' % city,
        all(f in t for f in ['zurich-hotel-v2.png', 'frankfurt-hotel-v2.png', 'honolulu-hotel-v3.png', 'sydney-hotel-v2.png', 'lisbon-hotel-v2.png', 'nairobi-hotel-room-v2.png'])
        and not re.search(r"bg:'(zurich|frankfurt|honolulu|sydney|lisbon)-hotel-v1\.png'|bg:'nairobi-hotel-room-v1\.png'", t))
print('\n不合格:', bad if bad else 'なし'); sys.exit(1 if bad else 0)

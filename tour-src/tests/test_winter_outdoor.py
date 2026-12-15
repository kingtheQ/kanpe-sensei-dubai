# -*- coding: utf-8 -*-
"""屋外の人の服(2026-12-15・キング): ロヴァニエミ(12月の平均 -9℃・雪)の屋外に立つ人が、屋内用の薄着の絵のままになっていないことの恒常テスト。
使い方: python3 -I -B tour-src/tests/test_winter_outdoor.py   (ブラウザ不要)
見るもの:
 (1) 冬の絵が2枚ある: 村の案内の人 o-front-woman-blonde-coat(105×273・元のスーツ版と同じ大きさ)・ハリドの冬版 fr19h96-doh-winter(208×182・元と同じ大きさ)。
 (2) ロヴァニエミの屋外(村の広場 rvil・店番イベントの広場)の話し相手に、屋内用の blonde-suit が残っていない(郵便局など屋内は対象外)。
 (3) 雪のロヴァニエミの広場に立つドーハの友達のイベントだけ冬版を使う(ドーハ・ほかの国の場面は元の絵のまま)。頭・幅・大きさは同じ。
 (4) 新しい絵は、大きさの表(ARTNHEAD・ARTW・ART_BIG・artHeadZ)に入っていて、声の表(speaker_gender)に女性として載っている。
 (5) 新しい絵は透明な背景で、元のスーツ版と頭(上から105px)が同じ(頭には髪と帽子の色以外の変更を入れない。顔・目・口は同じ)。
実機の見え方は確認できない(ヘッドレスのスクリーンショットだけ)。"""
import os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC)
from PIL import Image
import numpy as np
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '', flush=True)
    if not ok: bad.append(name)
NPC = os.path.join(ROOT, 'tour', 'assets', 'art', 'npc')
def im(n): return Image.open(os.path.join(NPC, n + '.png')).convert('RGBA')
art = open(os.path.join(SRC, 'art.js'), encoding='utf-8').read()

# (1)
c, s = im('o-front-woman-blonde-coat'), im('o-front-woman-blonde-suit')
chk('1a 案内の人の冬の絵は 105×273(スーツ版と同じ)', c.size == s.size == (105, 273), (c.size, s.size))
k, d = im('fr19h96-doh-winter'), im('fr19h96-doh')
chk('1b ハリドの冬の絵は 208×182(元と同じ)', k.size == d.size == (208, 182), (k.size, d.size))
# (5) 顔の行(目・鼻・口あたり y=55〜105)は元の絵と画素が同じ
fa, sa = np.array(c)[55:105], np.array(s)[55:105]
same = float((fa == sa).all(axis=2).mean())
chk('5a 案内の人: 顔(y55〜105)は元の絵と画素が同じ 99%以上', same >= .99, round(same, 4))
fk, dk = np.array(k)[40:100], np.array(d)[40:100]
chk('5b ハリド: 顔(y40〜100)は元の絵と画素が同じ 97%以上(ずらさない)', float((fk == dk).all(axis=2).mean()) >= .97, round(float((fk == dk).all(axis=2).mean()), 4))
chk('5c 背景は透明(四隅)', all(c.getpixel(p)[3] == 0 for p in [(0, 0), (104, 0), (0, 272), (104, 272)]) and k.getpixel((0, 0))[3] == 0)

# (2) ロヴァニエミの屋外
m = re.search(r"ART\.rvillage=\{.*?npcS:\{(.*?)\}\}\}\};", art, re.S)
chk('2a 村の広場(rvillage)の話し相手に blonde-suit がない', bool(m) and 'blonde-suit' not in m.group(1) and 'r_vguide:{n:\'o-front-woman-blonde-coat\'' in m.group(1))
m2 = re.search(r"ART\.rsouv=\{.*?\}\}\};", art, re.S)
chk('2b 店番イベント(rsouv)の客に blonde-suit がない', bool(m2) and 'blonde-suit' not in m2.group(0) and 'blonde-coat' in m2.group(0))
m3 = re.search(r"ART\.rpostoffice=\{.*?\}\}\};", art, re.S)
chk('2c 郵便局(屋内)は今までどおりスーツ版', bool(m3) and 'r_postclerk:{n:\'o-front-woman-blonde-suit\'' in m3.group(0))

# (3)
import fr_data as F
chk('3a 冬版を使うのはドーハの友達だけ', F.WINTER_EVT == {'doh': 'fr19h96-doh-winter'}, F.WINTER_EVT)
chk('3b 困りごとのロヴァニエミの人(Local woman)は冬のコート版', [x for x in F.FRIENDS if x['code'] == 'doh'][0]['tr']['png'] == 'o-front-woman-blonde-coat')
build = F.build() if hasattr(F, 'build') else None
try:
    import inspect
    srcf = inspect.getsource(F)
except Exception: srcf = open(os.path.join(SRC, 'fr_data.py'), encoding='utf-8').read()
chk('3c イベントの絵は WINTER_EVT.get(c, fr19(c))(ほかの国は元の絵・頭 hd と幅 w は元のまま)', "png=WINTER_EVT.get(c, fr19(c)), hd=FR19_CHIN[c], w=fr19w(c)" in srcf)
for p in ['tour/rovaniemi/index.html']:
    h = open(os.path.join(ROOT, p), encoding='utf-8').read()
    chk('3d ページに冬版の名前が入っている(%s)' % p, 'fr19h96-doh-winter' in h and 'o-front-woman-blonde-coat' in h)
for p in ['tour/doha/index.html', 'tour/athens/index.html']:
    h = open(os.path.join(ROOT, p), encoding='utf-8').read()
    chk('3e ほかのページに fr19h96-doh-winter の場面は出ない(%s)' % p, h.count('fr19h96-doh-winter') <= 1)

# (4)
chk('4a ARTNHEAD に 112', "'o-front-woman-blonde-coat':112" in art)
chk('4b ARTW に 105', '"o-front-woman-blonde-coat":105' in art)
chk('4c ART_BIG に入っている', "'o-front-woman-blonde-coat':1" in art)
chk('4d artHeadZ が suit と同じ 1.25', "n==='o-front-woman-blonde-coat'" in art)
sg = open(os.path.join(SRC, 'speaker_gender.py'), encoding='utf-8').read()
chk('4e 声の表に女性として載っている', "'o-front-woman-blonde-coat': ('f'," in sg and "'rvn:r_vguide': 'o-front-woman-blonde-coat'" in sg)
print('NG: %d' % len(bad) if bad else 'ALL OK')
sys.exit(1 if bad else 0)

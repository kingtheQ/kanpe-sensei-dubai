# -*- coding: utf-8 -*-
"""2026-12-21 バンコク15枚＋パタヤ11枚の完成背景と人物の設置: 恒常テスト(ブラウザ不要)。
 (1) gen_bkkpty_art1221.py を作り直しても art.js が変わらない(数値は gen の1か所)
 (2) 背景26枚は 1536×960 で、素材(tour-src/art/bkkpty1221-src/bg/*.webp)と画素が同じ(無加工)。象の重ね絵は素材とバイトが同じ
 (3) 設置しないもの: 旧 v8 のホテル背景3枚・ホテル人物3人は入っていない。バンコクのホテル(Avani の部屋 bangkok-hotel-v2)を使う場面は無い(ホテルはパタヤだけ)
 (4) 客室(ptroom)に係の人を置かない / フロント(ptfront・ptcko)と客室が別の絵
 (5) ガネーシャ: ふたりと話し相手は床の中央の空き(x520〜1020)で、手前のネズミ像(赤 x220〜450・ピンク x1040〜1300・クリーム x1400〜)に重ならない
 (6) 象: 重ね絵は合成見本の位置で、足もと(重ね絵の下端)が川の帯(y500〜815)の中。象と乗る人は同じ揺れ(上下 数px・ゆっくり)。ふたりは通常の大きさ(tk- の後ろ姿 177×298・f 1.0)
 (7) Grab: 1往復目=街の道・2往復目から=車内。車内のふたりは後部ベンチ座面の帯の中
 (8) パタヤの人物8人のうち設置した絵は、人物ごとの個別の拡大縮小なし(元絵→出力の倍率 ÷ 背景の倍率 f が全員同じ)
 (9) 話者と絵の性別が合う。全都市の人物登録数が設置前(people_counts_floor1221bkk.json)より減っていない
実行: python3 -I -B tour-src/tests/test_bkkpty_art1221.py"""
import os, re, sys, json, shutil, tempfile, subprocess, collections
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art'))
import numpy as np
from PIL import Image
import speaker_gender as SG
import gen_bkkpty_art1221 as G
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if (v != '' and not ok) else '', flush=True)
    if not ok: bad.append(n)
ARTJS = os.path.join(ROOT, 'tour-src', 'art.js'); art = open(ARTJS, encoding='utf-8').read()
A = os.path.join(ROOT, 'tour', 'assets', 'art'); SRC = os.path.join(ROOT, 'tour-src', 'art', 'bkkpty1221-src')
# (1)
with tempfile.TemporaryDirectory() as t:
    os.makedirs(os.path.join(t, 'tour-src', 'art')); os.makedirs(os.path.join(t, 'tour', 'assets', 'art', 'npc'))
    shutil.copy(os.path.join(ROOT, 'tour-src', 'art', 'gen_bkkpty_art1221.py'), os.path.join(t, 'tour-src', 'art'))
    shutil.copy(ARTJS, os.path.join(t, 'tour-src', 'art.js')); shutil.copy(os.path.join(ROOT, 'tour-src', 'speaker_gender.py'), os.path.join(t, 'tour-src'))
    for f in os.listdir(os.path.join(A, 'npc')):
        if f.startswith('n1221h') or f[:-4] in G.EXISTING.values(): shutil.copy(os.path.join(A, 'npc', f), os.path.join(t, 'tour', 'assets', 'art', 'npc'))
    r = subprocess.run([sys.executable, '-I', '-B', os.path.join(t, 'tour-src', 'art', 'gen_bkkpty_art1221.py')], capture_output=True, text=True)
    chk('1 gen_bkkpty_art1221.py が動く', r.returncode == 0, r.stderr[-400:])
    chk('1 作り直しても art.js が変わらない', open(os.path.join(t, 'tour-src', 'art.js'), encoding='utf-8').read() == art)
    chk('1 作り直しても speaker_gender.py が変わらない', open(os.path.join(t, 'tour-src', 'speaker_gender.py'), encoding='utf-8').read() == open(os.path.join(ROOT, 'tour-src', 'speaker_gender.py'), encoding='utf-8').read())
ARTS = {m.group(1): m.group(0) for m in re.finditer(r"^ART\.(\w+)=\{.*$", art, re.M)}
# (2)
chk('2 背景は26枚(バンコク15・パタヤ11)', len(G.BGNAMES) == 26 and sum(n.startswith('bkk-') for n in G.BGNAMES) == 15 and sum(n.startswith('pty-') for n in G.BGNAMES) == 11, len(G.BGNAMES))
diff = []
for n in G.BGNAMES:
    a = Image.open(os.path.join(A, n)).convert('RGB'); b = Image.open(os.path.join(SRC, 'bg', n.replace('.png', '.webp'))).convert('RGB')
    if a.size != (1536, 960) or not np.array_equal(np.array(a), np.array(b)): diff.append(n)
chk('2 背景26枚は 1536×960 で素材と画素が同じ(無加工)', not diff, diff)
chk('2 象の重ね絵は素材とバイトが同じ(無加工)', open(os.path.join(A, 'pty-elephant-overlay.png'), 'rb').read() == open(os.path.join(SRC, 'overlay', 'pty-elephant-overlay.png'), 'rb').read())
chk('2 象は背景に焼き込まれていない(川の絵と重ね絵が別の素材。場面 ptele は重ね絵 ovl ride を持つ)', "ovl:[{k:'ride',img:'pty-elephant-overlay.png'" in ARTS['ptele'])
# (3)
old8 = ['bkk-hotel-boat', 'bkk-hotel-pool', 'bkk-hotel-lobby', 'bkk-boat-staff', 'bkk-pool-staff', 'bkk-checkout-clerk']
chk('3 旧 v8 のホテル背景3枚・ホテル人物3人は入っていない', not [x for x in old8 if x in art or os.path.exists(os.path.join(A, x + '.png')) or any(x in f for f in os.listdir(os.path.join(SRC, 'bg')) + os.listdir(os.path.join(SRC, 'chars')))])
page = open(os.path.join(ROOT, 'tour', 'bangkok', 'index.html'), encoding='utf-8').read()
m = re.search(r'function artIdFor\(S\)\{var v=String\(S&&S\.vid\|\|\'\'\),m=(\{.*?\});', page)
amap = json.loads(m.group(1)) if m else {}
chk('3 バンコクのホテルの部屋の絵(bkkhotel = bangkok-hotel-v2)を使う場面は無い(ホテルはパタヤだけ)', amap and 'bkkhotel' not in amap.values(), [k for k, v in amap.items() if v == 'bkkhotel'])
chk('3 ホテルの4場面はパタヤの絵(フロント・客室・プール・フロント)', [amap.get(k) for k in ('bkk_hotel1', 'bkk_hotel_boat', 'bkk_hotel_pool', 'bkk_hotel_checkout')] == ['ptfront', 'ptroom', 'ptpool', 'ptcko'], [amap.get(k) for k in ('bkk_hotel1', 'bkk_hotel_boat', 'bkk_hotel_pool', 'bkk_hotel_checkout')])
chk('3 屋台の背景 bkk-stall は トムヤム・グリーンカレーの2場面共用', "bg:'bkk-stall.png'" in ARTS[amap['bkk_cafe_tomyum']] and "bg:'bkk-stall.png'" in ARTS[amap['bkk_cafe_curry']])
# (4)
chk('4 客室(ptroom)に係の人を置かない(npcS が空・clerk なし)', 'npcS:{}' in ARTS['ptroom'] and 'clerk:' not in ARTS['ptroom'])
chk('4 フロント(pty-hotel-lobby)と客室(pty-hotel-room)は別の絵', "bg:'pty-hotel-lobby.png'" in ARTS['ptfront'] and "bg:'pty-hotel-lobby.png'" in ARTS['ptcko'] and "bg:'pty-hotel-room.png'" in ARTS['ptroom'])
def pos(row):
    lu = re.search(r"lulu:\{n:'[\w-]+',x:(\d+),by:(\d+)", row); ki = re.search(r"king:\{n:'[\w-]+',x:(\d+),by:(\d+)", row)
    return int(lu.group(1)), int(ki.group(1)), int(ki.group(2))
# (5)
lx, kx, by = pos(ARTS['bkgan']); g = re.search(r"b_gtemple:\{n:'[\w-]+',x:(\d+),by:(\d+)", ARTS['bkgan']); gx = int(g.group(1))
gw = Image.open(os.path.join(A, 'npc', G.sname('b_gtemple') + '.png')).width
ext = (kx + 12 - 160 - 85, kx + 12 + 89, gx - gw // 2, gx + gw // 2)   # タスク142 の並べ直し(キング +12・ルル=キング−160)のあとの左右のはし(tk- の幅 170・177)
chk('5 ガネーシャ: ふたりと話し相手は床の中央の空き(x520〜1020)の中', min(ext) >= 500 and max(ext) <= 1030 and by >= 810, ext)
chk('5 ガネーシャ: 手前のネズミ像(赤 x220〜450・ピンク x1040〜1300・クリーム x1400〜)に重ならない', min(ext) > 450 and max(ext) < 1040, ext)
# (6)
q = re.search(r"\{k:'ride',img:'pty-elephant-overlay.png',x:(\d+),y:(\d+),dw:(\d+),dh:(\d+),per:([\d.]+),amp:(\d+),over:1\}", ARTS['ptele'])
chk('6 象の重ね絵の行がある', q is not None)
if q:
    x, y, dw, dh, per, amp = int(q.group(1)), int(q.group(2)), int(q.group(3)), int(q.group(4)), float(q.group(5)), int(q.group(6))
    bg = np.array(Image.open(os.path.join(A, 'pty-elephant-river.png')).convert('RGB')).astype(int)
    brown = (np.abs(bg[:, 100] - np.array([172, 130, 63])).max(axis=1) < 30); ys = np.where(brown)[0]
    chk('6 川の帯(茶色)は y約500〜815', 480 <= ys.min() <= 520 and 800 <= ys.max() <= 830, (int(ys.min()), int(ys.max())))
    chk('6 象の足もと(重ね絵の下端 %d ± 揺れ %d)は川の帯の中' % (y + dh, amp), ys.min() < y + dh - amp and y + dh + amp <= ys.max(), (y + dh, int(ys.min()), int(ys.max())))
    chk('6 重ね絵は元の縦横比のまま(715×549)', abs(dw / dh - 715 / 549) < 0.01, (dw, dh))
    chk('6 揺れはゆっくり・小さい(上下 2〜6px・ひと揺れ 2秒以上)', 2 <= amp <= 6 and per >= 2, (amp, per))
    chk('6 乗る人(ふたり・象使い)は象と同じ揺れ(dep.ride)', ('ride:{per:%s,amp:%d}' % (q.group(5), amp)) in ARTS['ptele'])
    chk('6 ふたりは通常の大きさ(tk- の後ろ姿 177×298・豆ちびにしない)', "king:{n:'tk-king-back'" in ARTS['ptele'] and 'w:177,h:298' in ARTS['ptele'] and 'w:170,h:267' in ARTS['ptele'] and re.search(r"'pty-elephant-river\.png':\{f:1,", art) is not None)
    lx, kx, by = pos(ARTS['ptele']); sl, sr, sy = x + 335 * dw / 715, x + 490 * dw / 715, y + 80 * dh / 549   # 座席の柱(重ね絵の x335〜490)と座面の上(y80)
    chk('6 ふたりは象の背の座席の中(柱 x%d〜%d のあいだに中心・腰が座面 y%d の高さ)' % (sl, sr, sy), sl <= lx < kx <= sr and sy + 40 <= by <= sy + 120, (lx, kx, by))
# (7)
chk("7 Grab: 1往復目=街の道 bkgrab0・2往復目から=車内 ptygrab", "return (S&&S.go1217&&i>=1)?'ptygrab':'bkgrab0'" in page)
lx, kx, by = pos(ARTS['ptygrab'])
chk('7 車内: ふたりの足もとは後部ベンチ座面の帯(y800〜960)の中・右中央の空き(x560〜1090)', 800 <= by <= 960 and lx - 70 >= 560 and kx + 70 <= 1090 and lx < kx, (lx, kx, by))
chk('7 車内: 通常の大きさ(f 1)', re.search(r"'pty-grab-car\.png':\{f:1,", art) is not None)
# (8)
import prep_bkkpty_chars1221 as P
ks = []
for stem, key in G.FILES.items():
    if not stem.startswith('pty-'): continue
    f = [e[6] for e in G.E if key in e[7]][0]; e0 = [e for e in G.E if key in e[7]][0]
    if e0[7][key][0] == 'c': continue   # カウンターの向こうの係員は頭118pxにそろえる(共通の決まり)
    ks.append(round(G.HEAD_PX[key] / P.PTY_CHIN / f, 3))
chk('8 パタヤの立つ人は、人物ごとの個別の拡大縮小なし(元絵→出力の倍率÷背景の倍率 f が全員同じ)', len(set(ks)) == 1 or max(ks) - min(ks) <= 0.004, ks)
# (9)
gm = [(k, G.sname(k)) for k in G.HEAD_PX if SG.SPRITE_GENDER[G.sname(k)][0] != (SG.SPEAKER_CODE.get('bkk:' + k) or SG.gender_of('bkk:' + k))[0]]
chk('9 設置した %d人: 絵の性別と声の性別が合っている' % len(G.HEAD_PX), not gm, gm)
chk('9 設置した絵のファイルがあり、SPEAKER_ART に登録されている', all(os.path.exists(os.path.join(A, 'npc', G.sname(k) + '.png')) and SG.SPEAKER_ART.get('bkk:' + k) == G.sname(k) for k in G.HEAD_PX))
base = json.load(open(os.path.join(HERE, 'people_counts_floor1221bkk.json'), encoding='utf-8'))
sp = collections.defaultdict(set); spr = collections.defaultdict(set)
for k, v in SG.SPEAKER_ART.items(): sp[k.split(':')[0]].add(k); spr[k.split(':')[0]].add(v)
less = [(c, n, len(sp[c])) for c, n in base['speakers'].items() if len(sp[c]) < n] + [(c, n, len(spr[c])) for c, n in base['sprites'].items() if len(spr[c]) < n]
chk('9 全都市の人物登録数(話者・絵)が設置前より減っていない', not less, less)
print('登録数(話者/絵) 設置前→後: バンコク %d/%d → %d/%d ・ 全体 %d/%d → %d/%d' % (base['speakers']['bkk'], base['sprites']['bkk'], len(sp['bkk']), len(spr['bkk']), sum(base['speakers'].values()), sum(base['sprites'].values()), sum(len(v) for v in sp.values()), sum(len(v) for v in spr.values())))
print('\nNG %d件' % len(bad) if bad else '\n全部OK'); sys.exit(1 if bad else 0)

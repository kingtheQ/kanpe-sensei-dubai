# -*- coding: utf-8 -*-
"""2026-12-18 ロンドン17枚・リスボン20枚の完成背景: 恒常テスト。背景が無加工か・対応表どおりか・倍率/足もと/向き/間隔・場面が実際に開いて絵が出る。
実行: python3 -I -B tour-src/tests/test_lonlis_bg1218.py"""
import os, re, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lonlis1218_lib as L
from PIL import Image
ROOT = L.ROOT; ok = 0; ng = []
def chk(c, m):
    global ok
    if c: ok += 1
    else: ng.append(m)
JS = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
PACK = os.path.join(ROOT, 'tour-src', 'art', 'lonlis1218-src')
# 1 背景は無加工(おちゃの webp と画素が同じ)・枚数
sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art'))
from logofix1226 import JOBS as LOGOFIX, outside_same
# 2026-12-27: 直してよいのはこの四角の中だけ(マークのあった所)。外は、これまで通り元の webp と画素まで同じでなければ落とす
LOGO_BOX = {'lon-tube.png': [(526, 108, 1018, 262), (526, 364, 1018, 530)]}
for d, n in (('london-bg', 17), ('lisbon-bg', 20)):
    webps = sorted(f for f in os.listdir(os.path.join(PACK, d)) if f.endswith('.webp')); chk(len(webps) == n, '%s は %d枚 (実際 %d)' % (d, n, len(webps)))
    for f in webps:
        a = Image.open(os.path.join(PACK, d, f)).convert('RGB'); p = os.path.join(L.ART, f[:-5] + '.png')
        chk(os.path.exists(p), f + ' png無し')
        if os.path.exists(p): chk(outside_same(a, Image.open(p).convert('RGB'), LOGO_BOX.get(f[:-5] + '.png', [])), f + ' 直した四角の外が元の webp と違う')
        if f[:-5] + '.png' in LOGOFIX: a = LOGOFIX[f[:-5] + '.png'](a).convert('RGB')   # 2026-12-26: ロゴのマークだけを消した絵は、元の webp に同じ直しをかけた結果と比べる
        if os.path.exists(p): chk(list(Image.open(p).convert('RGB').getdata()) == list(a.getdata()), f + ' 画素が違う')
# 2 対応表(README-指示書.md の表。背景→場面)
TABLE = {'lon-tube': ['lon_tube_lost'], 'lon-fish-chips': ['lon_fish_chips'], 'lon-pub': ['lon_pub_order'], 'lon-kebab': ['lon_kebab'], 'lon-borough-cheese': ['lon_borough_cheese'], 'lon-leadenhall': ['lon_leadenhall'],
 'lon-hotel-breakfast': ['lon_hotel_breakfast'], 'lon-hotel-lobby': ['lon_hotel_checkout'], 'lon-museum-entrance': ['lon_x_museum_ticket'], 'lon-museum-gallery': ['lon_x_museum_lost'], 'lon-big-ben': ['lon_x_big_ben'],
 'lon-park': ['lon_x_park_squirrel'], 'lon-tower': ['lon_x_tower_ravens'], 'lon-tower-bridge': ['lon_x_tower_bridge'], 'lon-taxi': ['lon_x_taxi'], 'lon-afternoon-tea': ['lon_x_afternoon_tea'], 'lon-bus': ['lon_x_ev_lulu_bus'],
 'lis-metro': ['lis_metro_card'], 'lis-nata': ['lis_nata'], 'lis-sardines': ['lis_sardines'], 'lis-market': ['lis_market'], 'lis-tinned-fish': ['lis_tinned_fish'], 'lis-hotel-breakfast': ['lis_hotel_breakfast'], 'lis-hotel-lobby': ['lis_hotel_checkout'],
 'lis-tram-stop': ['lis_x_tram_ticket'], 'lis-tram-inside': ['lis_x_tram_ride'], 'lis-view': ['lis_x_view_luzia'], 'lis-castle': ['lis_x_castle_peacock'], 'lis-fado-museum': ['lis_x_fado_museum'], 'lis-fado-house': ['lis_x_fado_house'],
 'lis-belem-nata': ['lis_x_belem_nata'], 'lis-belem-tower': ['lis_x_belem_tower'], 'lis-river-bridge': ['lis_x_river_bridge'], 'lis-ferry': ['lis_x_river_ferry'], 'lis-hill': ['lis_x_ev_lulu_hill'], 'lis-airport-info': ['lis_x_arr_info'], 'lis-airport-taxfree': ['lis_x_dep_taxfree']}
chk(len(TABLE) == 37, '表は37枚 %d' % len(TABLE))
have = dict(L.LON); have.update(L.LIS)
chk(len(L.LON) == 17 and len(L.LIS) == 20, '場面表 ロンドン%d・リスボン%d' % (len(L.LON), len(L.LIS)))
want = {v: b + '.png' for b, vs in TABLE.items() for v in vs}
chk(set(want) == set(have), '場面の集合 %s' % (set(want) ^ set(have)))
ARTS = {m.group(1): m.group(0) for m in re.finditer(r"^ART\.(\w+)=\{.*$", JS, re.M)}
bs = open(os.path.join(ROOT, 'tour-src', 'build.py'), encoding='utf-8').read().replace(' ', '')
for v, bg in want.items():
    if v not in have: continue
    aid, hbg = have[v]; chk(hbg == bg, '%s: 表=%s 実装=%s' % (v, bg, hbg))
    chk(("'%s':'%s'" % (v, aid)) in bs or ("%s:'%s'" % (v, aid)) in bs, '%s: build.py の割り当て(%s)無し' % (v, aid))
    chk(aid in ARTS and ("bg:'%s'" % bg) in ARTS[aid], '%s: ART.%s の bg が %s でない' % (v, aid, bg))
# 3 数値: 倍率・足もと・間隔・カウンター
for aid, line in ARTS.items():
    if "bg:'lon-" not in line and "bg:'lis-" not in line: continue
    bg = re.search(r"bg:'([^']+)'", line).group(1)
    m = re.search(r"'%s':\{f:([\d.]+),w:'([^']+)'" % re.escape(bg), JS)
    f = float(m.group(1)) if m else 1.0
    chk(0.75 <= f <= 1.3, '%s f=%s' % (aid, f)); chk(f == 1.0 or (m and len(m.group(2)) > 8), '%s 倍率の理由' % aid)
    lu = re.search(r"lulu:\{n:'hall-lulu-back',x:(\d+),by:(\d+)\}", line); ki = re.search(r"king:\{n:'hall-king-back',x:(\d+),by:(\d+)\}", line)
    chk(bool(lu and ki), '%s 後ろ向き' % aid)
    if not (lu and ki): continue
    kx, by = int(ki.group(1)), int(ki.group(2)); chk(int(lu.group(2)) == by, '%s ふたりの足もと' % aid)
    for p in re.finditer(r"(\w+):\{n:'([^']+)',x:(\d+),by:(\d+),sw:\d+\}", line.split('npcS:')[1]):
        px, pby = int(p.group(3)), int(p.group(4))
        chk(abs(px - kx) >= 150 and abs(px - int(lu.group(1))) >= 150, '%s %s: ふたりから150px未満 (x=%d)' % (aid, p.group(1), px))
        chk(pby <= by - 60, '%s %s: 60px奥でない' % (aid, p.group(1)))
    if 'clerk:' in line: chk(f <= 1.1, '%s カウンター場面は f<=1.1' % aid)
# 4 画面(ヘッドレス Chrome): 場面が開いて、専用の絵が出て、JSエラーが無い
from playwright.sync_api import sync_playwright
srv, base = L.serve()
SAMPLE = ['lon_tube_lost', 'lon_fish_chips', 'lon_x_museum_lost', 'lon_x_ev_lulu_bus', 'lis_metro_card', 'lis_nata', 'lis_x_river_bridge', 'lis_x_belem_tower']
have['lis_metro_card'] = ('ulisgates', 'lisbon-metro-gates-bit.png')   # 2027-01-02 画面で出るのは、場所ごとの背景(bguniq0102)の改札の絵
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for v in SAMPLE:
        city = 'london' if v.startswith('lon') else 'lisbon'
        ctx, pg, r = L.open_scene(br, base, city, v); chk(r is not None, v + ' 入れない')
        if r is None: ctx.close(); continue
        L.press_go(pg); pg.wait_for_timeout(2200)
        chk(pg.evaluate("()=>window.__T.artIdFor(window.__T.G.scene)") == have[v][0], '%s: art が違う' % v)
        used = pg.evaluate("window.__dr.map(function(d){return d[0]})")
        chk(any(u.startswith('n1218h') for u in used), '%s: 専用の人物の絵が描かれていない' % v)
        chk(any(u == have[v][1] for u in used), '%s: 背景 %s が描かれていない' % (v, have[v][1]))
        chk(pg.evaluate("window.__errs.length") == 0, v + ' JSエラー ' + str(pg.evaluate("window.__errs"))[:100])
        ctx.close()
    br.close()
print('OK %d  NG %d' % (ok, len(ng)))
for n in ng[:60]: print(' NG', n)
sys.exit(1 if ng else 0)

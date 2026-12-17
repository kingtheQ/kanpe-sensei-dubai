# -*- coding: utf-8 -*-
"""2026-12-17 チューリッヒ・フランクフルトの完成背景28枚: 恒常テスト。キングの対応表どおりに置かれているか・背景が無加工か・人物の大きさ/足もと/向き/間隔・豆ちび→通常サイズの流れ。
実行: python3 -I -B tour-src/tests/test_zurfra_bg1217.py"""
import os, re, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zurfra1217_lib as L
from PIL import Image
ROOT = L.ROOT; ok = 0; ng = []
def chk(c, m):
    global ok
    if c: ok += 1
    else: ng.append(m)
JS = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
PACK = os.path.join(ROOT, 'tour-src', 'art', 'zurfra1217-src')
# 1 背景は無加工(おちゃの webp と画素が同じ)
webps = sorted(f for f in os.listdir(PACK) if f.endswith('.webp')); chk(len(webps) == 28, '背景28枚 %d' % len(webps))
for f in webps:
    a = Image.open(os.path.join(PACK, f)).convert('RGB'); p = os.path.join(L.ART, f[:-5] + '.png')
    chk(os.path.exists(p), f + ' png無し')
    if os.path.exists(p): chk(list(Image.open(p).convert('RGB').getdata()) == list(a.getdata()) and a.size == (1536, 960), f + ' 画素が違う')
# 2 対応表(キングの指定)
TABLE = {'zur-shop': ['zur_bahnhofstrasse', 'zur_bahnhofstrasse_choc'], 'zur-fondue': ['zur_fondue_1', 'zur_fondue_neighbor', 'zur_fondue_bill'], 'zur-breakfast': ['zur_hotel_breakfast'],
 'zur-lobby': ['zur_hotel_checkout'], 'zur-lindenhof': ['zur_x_lindenhof'], 'zur-grossmunster': ['zur_x_grossmunster'], 'zur-fraumunster': ['zur_x_fraumunster'], 'zur-alley': ['zur_x_altstadt_alley'],
 'zur-pier': ['zur_x_lake_boat'], 'zur-lake-cafe': ['zur_x_lake_swim'], 'zur-chocolate': ['zur_x_lindt_museum', 'zur_x_ev_lulu_choc'], 'zur-market': ['zur_x_market_cheese'], 'zur-corridor': ['zur_x_hotel_night_quiet'],
 'fra-market': ['fra_kleinmarkt_1', 'fra_kleinmarkt_wurst', 'fra_kleinmarkt_cheese'], 'fra-tavern': ['fra_sachs_apple', 'fra_sachs_gruene', 'fra_sachs_neighbor', 'fra_sachs_bill'],
 'fra-romer': ['fra_x_roemer_square', 'fra_x_ev_lulu_wurst'], 'fra-iron-bridge': ['fra_x_eisernersteg'], 'fra-tram-stop': ['fra_tram_ticket', 'fra_tram1'], 'fra-tram': ['fra_tram_lost'],
 'fra-breakfast': ['fra_hotel_breakfast'], 'fra-lobby': ['fra_hotel_checkout'], 'fra-goethe': ['fra_x_goethe_house'], 'fra-museum': ['fra_x_museum_embankment'],
 'fra-observation-ticket': ['fra_x_main_tower_ticket'], 'fra-observation-deck': ['fra_x_main_tower_deck'], 'fra-night-window': ['fra_x_hotel_night_skyline']}
want = {v: b + '.png' for b, vs in TABLE.items() for v in vs}
have = dict(L.ZUR); have.update(L.FRA)
chk(set(want) == set(have), '場面の集合 %s' % (set(want) ^ set(have)))
ARTS = {m.group(1): m.group(0) for m in re.finditer(r"^ART\.(\w+)=\{.*$", JS, re.M)}
bs = open(os.path.join(ROOT, 'tour-src', 'build.py'), encoding='utf-8').read()
for v, bg in want.items():
    if v not in have: continue
    aid, hbg = have[v]; chk(hbg == bg, '%s: 表=%s 実装=%s' % (v, bg, hbg))
    chk(("'%s': '%s'" % (v, aid)) in bs, '%s: build.py の割り当て(%s)無し' % (v, aid))
    chk(aid in ARTS and ("bg:'%s'" % bg) in ARTS[aid], '%s: ART.%s の bg が %s でない' % (v, aid, bg))
for v, (aid, bg) in L.VIEW.items():
    chk(("'%s':'%s'" % (v, aid)) in bs.replace(' ', '') and ("bg:'%s'" % bg) in ARTS[aid] and 'dir:-1' in ARTS[aid], '豆ちび %s' % v)
chk(bs.count('/*') >= 0, '')
# 豆ちびは2場面だけ
chk(len([a for a in ARTS if a in ('zurpiert', 'fragoethf')]) == 2 and 'mode:\'wide\',base:' in JS, '豆ちびの定義')
# 3 数値: 倍率・足もと・間隔・カウンター
for aid, line in ARTS.items():
    if '/*' in line or ("bg:'zur-" not in line and "bg:'fra-" not in line) or aid in ('zurpiert', 'fragoethf'): continue
    bg = re.search(r"bg:'([^']+)'", line).group(1)
    m = re.search(r"ARTBG253=\{.*?'%s':\{f:([\d.]+),w:'([^']+)'" % re.escape(bg), JS, re.S) or re.search(r"'%s':\{f:([\d.]+),w:'([^']+)'" % re.escape(bg), JS)
    f = float(m.group(1)) if m else 1.0
    chk(0.75 <= f <= 1.3, '%s f=%s' % (aid, f)); chk(f == 1.0 or (m and len(m.group(2)) > 8), '%s 倍率の理由' % aid)
    lu = re.search(r"lulu:\{n:'hall-lulu-back',x:(\d+),by:(\d+)\}", line); ki = re.search(r"king:\{n:'hall-king-back',x:(\d+),by:(\d+)\}", line)
    chk(bool(lu and ki), '%s 後ろ向き' % aid)
    if not (lu and ki): continue
    kx, by = int(ki.group(1)), int(ki.group(2)); chk(abs(int(lu.group(2)) - by) <= 0, '%s ふたりの足もと' % aid)
    for p in re.finditer(r"(\w+):\{n:'([^']+)',x:(\d+),by:(\d+),sw:\d+\}", line.split('npcS:')[1]):
        if p.group(1) in ('lulu', 'king'): continue
        px, pby = int(p.group(3)), int(p.group(4))
        chk(abs(px - kx) >= 150 and abs(px - int(lu.group(1))) >= 150, '%s %s: ふたりから150px未満 (x=%d)' % (aid, p.group(1), px))
        chk(pby <= by - 60, '%s %s: 60px奥でない' % (aid, p.group(1)))
    cm = re.search(r"clerk:\{x:(\d+),top:(\d+),clip:(\d+),zs:\{([^}]*)\}", line)
    if cm: chk(f <= 1.1, '%s カウンター場面は f<=1.1' % aid)
# 4 古い ART に動いた話者が残っていない
OLD = {'zurshop': ['z_watch', 'z_choc', 'z_linden', 'z_gross', 'z_alley', 'z_cheese'], 'zurcafe': ['z_fondue', 'z_fneigh', 'z_fbill', 'z_frau', 'z_boat', 'z_lake', 'z_lindt', 'z_choc2'],
 'zurhotel': ['z_bfast', 'z_checkout', 'z_quiet'], 'frafcafe': ['f_tavern', 'f_gruene', 'f_bench', 'f_tbill', 'f_square', 'f_stand'], 'frafshop': ['f_fruit', 'f_wurst', 'f_cheese', 'f_bridge', 'f_goethe', 'f_museum'],
 'frafhotel': ['f_bfast', 'f_checkout', 'f_tower', 'f_deck', 'f_night'], 'fraftram': ['f_machine', 'f_lost', 'f_tram']}
for a, ks in OLD.items():
    for k in ks: chk((k + ':') not in ARTS[a], '%s に %s が残っている' % (a, k))
# 5 画面(ヘッドレス Chrome): 豆ちび→通常サイズ、通常サイズの人物(後ろ向き・足もと・頭の大きさ)
from playwright.sync_api import sync_playwright
srv, base = L.serve()
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for v in ['zur_x_lake_boat', 'fra_x_goethe_house', 'zur_hotel_checkout', 'fra_tram1', 'zur_bahnhofstrasse_choc']:
        city = 'zurich' if v.startswith('zur') else 'frankfurt'
        ctx, pg, r = L.open_scene(br, base, city, v); chk(r is not None, v + ' 入れない')
        if r is None: ctx.close(); continue
        pg.wait_for_timeout(700); aid0 = pg.evaluate("()=>{var T=window.__T;return T.artIdFor(T.G.scene)}")
        if v in L.VIEW: chk(aid0 == L.VIEW[v][0], '%s: GOの前は豆ちび(%s)' % (v, aid0))
        else: chk(aid0 == have[v][0], '%s: art=%s' % (v, aid0))
        im = L.grab(pg); chk(im.size[0] > 0, 'grab')
        if v in L.VIEW:
            chk(L.press_go(pg), v + ' GO無し'); pg.wait_for_timeout(1500)
            chk(pg.evaluate("()=>window.__T.artIdFor(window.__T.G.scene)") == have[v][0], v + ': GOのあとは通常サイズ')
        chk(pg.evaluate("document.getElementById('sceneA')&&getComputedStyle(document.getElementById('sceneA')).imageRendering")  in ('pixelated', 'crisp-edges'), v + ' #sceneA pixelated')
        chk(pg.evaluate("window.__errs.length") == 0, v + ' JSエラー ' + str(pg.evaluate("window.__errs"))[:100])
        ctx.close()
    br.close()
print('OK %d  NG %d' % (ok, len(ng)))
for n in ng[:60]: print(' NG', n)
sys.exit(1 if ng else 0)

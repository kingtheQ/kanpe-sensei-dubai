# -*- coding: utf-8 -*-
"""タスク159の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_task159.py
各対象場面を始めて最初の発話ターン(cue/選択肢)まで進め、その番の1コマで描いた人物を記録して確かめる(計測の部品 tests/t159/measure.py)。
A. 友達(meet/event 25場面): 友達の絵は fr19h<頭>-<国>(3ゾーン法)で、頭がキングの1.0〜1.1倍
B. ドーハの汎用の相手(13場面): 頭がキングの1.0〜1.1倍。ドット人形は頭6行×px(無加工)・全体は1.9頭身(3ゾーン)
C. ロヴァニエミ(25場面): キングとルルは今の絵(cd159-king / cd159-lulu)。旧いドット(HEROMAP・BUDDYMAP)は描かない。相手の頭はキングの1.0〜1.1倍
D. 配置(端で切れる・重なる場面): キング・ルル・相手が全員フレームの中。立つ相手はキング・ルルと重ならない
E. 素材: fr19 の頭(上端〜あご)は元の fr- の画素と一致・全体は約1.9頭身。cd159 は wide-*-idle を 24/70 倍(NEAREST)にした大きさ
F. JSエラーなし
頭px = 帽子・髪の上端〜あごの線(プロジェクトの基準。キング: room-king-idle 140・tk-king-back 108・hall-king-back 54・wide-king-idle 70・cd159-king 24)。
マイクと実機の見え方は確認できない。"""
import os, sys, json, threading
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 't159')); sys.path.insert(0, os.path.dirname(HERE))
import measure
from analyze import persons
from PIL import Image
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '', flush=True)
    if not ok: bad.append(name)
FR = 'fr_ath_event fr_ath_meet fr_bkk_meet fr_doh_event fr_doh_meet fr_fra_event fr_fra_meet fr_hon_event fr_hon_meet fr_lis_event fr_lis_meet fr_lon_event fr_lon_meet fr_nyc_event fr_nyc_meet fr_rom_event fr_rom_meet fr_rvn_event fr_rvn_meet fr_sin_event fr_sin_meet fr_syd_event fr_syd_meet fr_zur_event fr_zur_meet'.split()
DOH = 'doh_bag1 doh_bag2 doh_city_c1 doh_city_h3 doh_city_r2 doh_city_s3 doh_dep_bear doh_dep_checkin doh_dep_gate doh_dep_lounge doh_dep_plane doh_dep_train doh_metro'.split()
RVN = 'fr_doh_trouble rvn_ahkio1 rvn_ahkio2 rvn_bag1 rvn_bag2 rvn_bus1 rvn_bus2 rvn_checkin1 rvn_checkin2 rvn_gate1 rvn_gate2 rvn_hotel1 rvn_hotel2 rvn_immig1 rvn_immig2 rvn_reindeer1 rvn_reindeer2 rvn_santa1 rvn_santa2 rvn_sec1 rvn_sec2 rvn_shop1 rvn_shop2 rvn_wifi1 rvn_wifi2'.split()
PLC = 'doh_city_c2 doh_city_c3 doh_city_h4 doh_city_r3 doh_city_t1 doh_city_t2 doh_city_t3 doh_dep_orchard doh_dep_passport doh_immig1 doh_immig2 doh_sim1 doh_sim2 doh_taxi ath_cafe1 rom_cafe1 rom_shop1 nbo_sim1 nbo_sim2 nbo_taxi1 nbo_taxi2 doh_city_h2 lon_ltfront lon_hotel1'.split()
COUNTER = {'doh_city_h4', 'doh_dep_passport', 'doh_immig1', 'doh_immig2', 'doh_sim1', 'nbo_sim1', 'nbo_sim2', 'doh_dep_checkin'}   # 相手がカウンター・窓口の向こう(奥)にいる場面: 横の重なりは奥行きなので数えない
NOLULU = {'doh_city_t3'}   # ルルがいない始まりの場面(設計どおり)
OUT = '/tmp/t159test'

def partner(x, P):
    n = (x['state'].get('who') or {}).get('n')
    c = [p for p in P if p[0] == 'npc' and n and p[1] == n] or [p for p in P if p[0] == 'npc' and p[1].startswith(('dot:SPK', 'fr19', 'n1', 'cd'))]
    return c[0] if c else None

os.makedirs(OUT, exist_ok=True)
srv = measure.Q(('127.0.0.1', 0), measure.H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
ALL = FR + DOH + RVN + PLC
with measure.sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    mp = measure.page_of(br, base, ALL)
    R = {}
    for v in ALL:
        if v in R: continue
        chk('ページに場面がある %s' % v, v in mp)
        if v in mp: R[v] = measure.run(br, base, mp[v], v, OUT)
    br.close()
json.dump(R, open(os.path.join(OUT, 'measure.json'), 'w'), ensure_ascii=False, indent=1)

def ratio(v):
    x = R[v]; P = persons(x); k = [p for p in P if p[0] == 'king']; q = partner(x, P)
    return (q[2] / k[-1][2] if (q and k and q[2] and k[-1][2]) else None), P, q, (k[-1] if k else None)

print('---- A. 友達')
for v in FR:
    r, P, q, k = ratio(v)
    chk('A %s 友達は fr19 の絵' % v, bool(q) and q[1].startswith('fr19h'), q and q[1])
    chk('A %s 頭/キング 1.0〜1.2(タスク170: 全身でキング以上にそろえたので頭pxは1.16前後)' % v, r is not None and 1.0 <= r <= 1.20, round(r, 3) if r else r)
print('---- B. ドーハの汎用の相手')
for v in DOH:
    r, P, q, k = ratio(v)
    chk('B %s 頭/キング 1.0〜1.1(キングは立ち止まった絵)' % v, r is not None and 1.0 <= r <= 1.1 and k and 'walk' not in k[1], (round(r, 3) if r else r, k and k[1]))
    z = [f for f in R[v]['frame'] if f['k'] == 'spa' and f.get('z3')]
    if q and q[1] == 'dot:SPK' and v != 'doh_dep_checkin':
        chk('B %s ドット人形は3ゾーン(全体=頭×1.9)' % v, bool(z) and abs(z[-1]['z3'] - round(6 * z[-1]['px'] * 1.9)) <= 1, z and (z[-1]['px'], z[-1]['z3']))
print('---- C. ロヴァニエミ')
for v in RVN:
    r, P, q, k = ratio(v); names = [p[1] for p in P]
    NEWART_ = v in ('rvn_hotel1', 'rvn_hotel2', 'rvn_santa1', 'rvn_santa2', 'rvn_checkin1', 'rvn_checkin2')   # 2026-12-15: 平面ビット感の実画(rhotel/rsanta/rchk)。主役は部屋用の絵(room-*-idle)
    chk('C %s キング・ルルは今の絵(cd159。実画の6場面は room-*-idle)' % v, (('room-king-idle' in names and 'room-lulu-idle' in names) if NEWART_ else ('cd159-king' in names and 'cd159-lulu' in names)) and 'dot:HERO' not in names and 'dot:BUDDY' not in names, names)
    lo_ = .75 if v in ('rvn_checkin1', 'rvn_checkin2') else 1.0   # 2026-12-15: チェックインは実画(カウンターの向こう=奥150px以上)。タスク237の基準 0.75〜1.10
    if v in ('rvn_santa1', 'rvn_santa2'): continue   # サンタの頭比は tests/test_rovaniemi_bit1215.py(1.036)が見る
    chk('C %s 相手の頭/キング %.2f〜1.1' % (v, lo_), r is not None and lo_ <= r <= 1.1, round(r, 3) if r else r)
print('---- D. 配置')
for v in PLC + DOH + FR:
    x = R[v]; P = persons(x); A = x['state']['sceneA']; W = 1536 if A else 320
    q = partner(x, P); kinds = [p[0] for p in P]
    inside = all(p[3][0] >= -1 and p[3][2] <= W + 1 for p in P if p[0] in ('king', 'lulu') or p is q)
    chk('D %s キング・ルル・相手が全員フレームの中' % v, inside and 'king' in kinds and (v in NOLULU or 'lulu' in kinds) and q is not None, [(p[1], int(p[3][0]), int(p[3][2])) for p in P if p[0] in ('king', 'lulu') or p is q])
    if q and v not in COUNTER:
        ov = [o[0] for o in P if o[0] in ('king', 'lulu') and min(q[3][2], o[3][2]) - max(q[3][0], o[3][0]) > 2 and min(q[3][3], o[3][3]) - max(q[3][1], o[3][1]) > 2]
        chk('D %s 立つ相手がキング・ルルと重ならない' % v, not ov, ov)
print('---- E. 素材')
NPC = os.path.join(measure.ROOT, 'tour', 'assets', 'art', 'npc')
import fr_data
for c, ch in sorted(fr_data.FR19_CHIN.items()):
    a = Image.open(os.path.join(NPC, 'fr-%s.png' % c)).convert('RGBA'); b = Image.open(os.path.join(NPC, fr_data.fr19(c) + '.png')).convert('RGBA')
    chk('E %s 頭は無加工(上端〜あごが元絵と同じ画素)' % c, a.crop((0, 0, a.width, ch)).tobytes() == b.crop((0, 0, b.width, ch)).tobytes() and a.width == b.width)
    chk('E %s 約1.9頭身' % c, abs(b.height / ch - 1.9) < .02, round(b.height / ch, 3))
for n, src in (('cd159-king', 'wide-king-idle'), ('cd159-lulu', 'wide-lulu-idle')):
    s = Image.open(os.path.join(NPC, '..', src + '.png')); d = Image.open(os.path.join(NPC, n + '.png'))
    chk('E %s = %s ×24/70' % (n, src), d.size == (round(s.width * 24 / 70), round(s.height * 24 / 70)), d.size)
print('---- F. エラー')
errs = dict((v, x['state']['errs']) for v, x in R.items() if x['state']['errs'])
chk('F JSエラーなし(全%d場面)' % len(R), not errs, errs)
print('\n不合格 %d 件' % len(bad) if bad else '\n全部OK')
sys.exit(1 if bad else 0)

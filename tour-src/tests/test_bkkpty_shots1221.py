# -*- coding: utf-8 -*-
"""2026-12-21 バンコク15枚＋パタヤ11枚の完成素材: 実ブラウザ(ヘッドレス)で場面を動かして、絵(#sceneA)を写し、配線と描かれ方を確かめる恒常テスト。目視確認用のコンタクトシートも作る。
 - 場面ごと: artIdFor が決めた絵・絵の読み込み失敗なし・ページのエラーなし・話し相手の絵が描かれている
 - 客室(キッチン付きの部屋)には係の人を描かない / Grab: GO のあと1往復目=街の道・2往復目=車内
 - 象: 重ね絵が描かれ、時間で上下に動く(2つの時刻で象の位置がちがう)。乗っているふたりも同じだけ動く
写した絵: ci-results/bkkpty1221-shots/(GitHub Actions の成果物 ci-results-<分割> に入る)。手元: python3 -I -B tour-src/tests/test_bkkpty_shots1221.py [出力フォルダ]"""
import os, sys, json
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zurfra1217_lib import serve, open_scene, press_go, grab, box, ROOT
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art')); sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import gen_bkkpty_art1221 as G
import data
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'ci-results', 'bkkpty1221-shots')
os.makedirs(OUT, exist_ok=True)
from playwright.sync_api import sync_playwright
bad = []; rec = {}; shots = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if (v != '' and not ok) else '', flush=True)
    if not ok: bad.append(n)
SP = {x['id']: x['sp'] for x in data.D if x['id'].startswith('bkk_')}
CASES = [(e[2], e[0], 0) for e in G.E if e[0] != 'ptygrab'] + [('bkk_x_arr_grab', 'ptygrab', 1)]
def frame(pg):
    pg.evaluate("window.__dr=[]"); pg.wait_for_timeout(250); return pg.evaluate("window.__dr.slice(-400)")
srv, base = serve()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for v, aid, ti in CASES:
        ctx, pg, r = open_scene(br, base, 'bangkok', v)
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
        if not r: chk(v + ' に入れる', False); ctx.close(); continue
        pg.wait_for_timeout(1200)
        if aid == 'ptygrab': chk('Grab: GO の前は街の道 bkgrab0', pg.evaluate("__T.artIdFor(__T.G.scene)") == 'bkgrab0')
        press_go(pg); pg.wait_for_timeout(1500)
        if ti: pg.evaluate("__T.G.ti=%d" % ti); pg.wait_for_timeout(400)
        a1 = pg.evaluate("__T.artIdFor(__T.G.scene)")
        chk('%s(%s) の絵は %s' % (v, '%d往復目' % (ti + 1), aid), a1 == aid, a1)
        ds = frame(pg); im = grab(pg)
        fail = pg.evaluate("Object.keys(__T.ARTFAIL||{})")
        chk(aid + ' 絵の読み込み失敗なし', not fail, fail)
        chk(aid + ' ページのエラーなし', not errs and not pg.evaluate('window.__errs'), errs[:2])
        e = [x for x in G.E if x[0] == aid][0]; sp = SP.get(v); info = {'art': a1}
        names = [d[0] for d in ds]
        chk(aid + ' 背景 %s が描かれている' % e[1].replace('.webp', '.png'), e[1].replace('.webp', '.png') in names)
        if aid == 'ptroom':
            chk('ptroom 客室の絵に係の人を描かない', not any(n.startswith('n1221h') or n.startswith('n152h') or n.endswith('-back.png') and not n.startswith('tk-') and not n.startswith('hall-') for n in names), [n for n in names if 'back' in n or n.startswith('n1')])
        elif sp in e[7]:
            n = G.sname(sp); b = [box(d) for d in ds if d[0] == n + '.png']
            chk('%s 話し相手 %s が描かれている' % (aid, n), bool(b))
            if b: info['npc'] = [round(x) for x in b[-1]]
        k = [box(d) for d in ds if d[0].startswith('tk-king-back')]
        if k: info['king'] = [round(x) for x in k[-1]]
        if aid == 'ptele':
            ys = {}
            for tt in (0.65, 1.95):   # 揺れの山と谷(per 2.6 秒の 1/4 と 3/4)
                pg.evaluate("__T.sett(%s)" % tt); pg.wait_for_timeout(150); d2 = frame(pg)
                ov = [box(d) for d in d2 if d[0] == 'pty-elephant-overlay.png']; kg = [box(d) for d in d2 if d[0].startswith('tk-king-back')]
                ys[tt] = (round(ov[-1][1]) if ov else None, round(max(b[1] + b[3] for b in kg[-2:])) if kg else None)   # キングは足もと(下端)で比べる(上半身は話す番などで少しのびる)
            info['ride'] = ys
            chk('ptele 象の重ね絵が描かれ、時間で上下に動く(2つの時刻で %s)' % (ys,), None not in ys[0.65] and None not in ys[1.95] and 2 <= abs(ys[0.65][0] - ys[1.95][0]) <= 12, ys)
            chk('ptele 乗っているキングも象と同じだけ動く(同じコマで、象の上端−130 = キングの足もと−306)', None not in ys[0.65] and None not in ys[1.95] and all(a - 130 == b - 306 for a, b in ys.values()), ys)
        rec[aid] = info; shots.append((aid, im)); ctx.close()
    br.close()
json.dump(rec, open(os.path.join(OUT, 'draws.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
w, h, cols_ = 768, 480, 3
for k in range(0, len(shots), 12):
    part = shots[k:k + 12]; rows = (len(part) + cols_ - 1) // cols_
    S = Image.new('RGB', (cols_ * w, rows * (h + 18)), 'white'); dr = ImageDraw.Draw(S)
    for i, (lab, im) in enumerate(part):
        x = (i % cols_) * w; y = (i // cols_) * (h + 18); S.paste(im.resize((w, h), Image.NEAREST), (x, y + 18)); dr.text((x + 4, y + 3), lab, fill='black')
    S.save(os.path.join(OUT, 'contact-%02d.jpg' % (k // 12 + 1)), quality=88)
for lab, im in shots: im.save(os.path.join(OUT, lab + '.png'))
print(len(shots), 'shots ->', OUT)
print('\nNG %d件' % len(bad) if bad else '\n全部OK'); sys.exit(1 if bad else 0)

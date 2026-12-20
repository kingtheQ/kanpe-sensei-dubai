# -*- coding: utf-8 -*-
"""2026-12-20 シンガポールの完成素材: 実ブラウザ(ヘッドレス)で場面を動かして、絵(#sceneA)を写し、配線と描かれ方を確かめる恒常テスト。目視確認用のコンタクトシートも作る。
 - 場面ごと: artIdFor が決めた絵・絵の読み込み失敗なし・ページのエラーなし・話し相手の絵が描かれている(部屋の絵には係の人を描かない)
 - ホテルの部屋えらび: GO の前=吹き抜け(係の人)→番0〜2=部屋3枚→番3=選んだ部屋 / 冷蔵庫: GO の前=吹き抜け→GO のあと静かな部屋
 - マーライオン: 夜は夕景の絵 / ジュエルの滝: 重ね絵が描かれ、時間で色が変わる(2つの時刻で滝の色が違う)
写した絵: ci-results/sin1220-shots/(GitHub Actions の成果物 ci-results-<分割> に入る)。手元: python3 -I -B tour-src/tests/test_sin_shots1220.py [出力フォルダ]"""
import os, sys, json
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zurfra1217_lib import serve, hooked, open_scene, press_go, grab, box, ROOT, INIT
import re
from PIL import Image, ImageDraw
import numpy as np
sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art'))
import gen_sin_art1220 as G
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'ci-results', 'sin1220-shots')
os.makedirs(OUT, exist_ok=True)
from playwright.sync_api import sync_playwright
bad = []; rec = {}
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if (v != '' and not ok) else '', flush=True)
    if not ok: bad.append(n)
SP = {}   # 場面 → 話者
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import data
for x in data.D:
    if x['id'].startswith('sin_'): SP[x['id']] = x['sp']
# (場面, GO の前に期待する絵, GO のあとに期待する絵, 写真の名前)
CASES = [(e[2], None, e[0], e[0]) for e in G.SIN if e[0] not in ('gvrooms0', 'gvfridge0', 'gvroom1', 'gvroom2', 'gvroom3')]
CASES += [('sin_hotel_fridge', 'gvfridge0', 'gvroom3', 'fridge'), ('sin_bay_night', None, 'sinstreet', 'bay_night'), ('sin_x_apt_vortex', None, 'apt_sin_x_apt_vortex', 'apt_vortex')]
def drawn(pg):
    return pg.evaluate("window.__dr.slice(-400)")
def last_frame(pg):
    pg.evaluate("window.__dr=[]"); pg.wait_for_timeout(250); return drawn(pg)
def npc_box(ds, name):
    b = [box(d) for d in ds if d[0].startswith(name + '.png')]
    return b[-1] if b else None
srv, base = serve()
shots = []
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    def open2(v, tod=None):
        if not tod: return open_scene(br, base, 'singapore', v)
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT + "window.__TODFORCE='%s';" % tod)   # 時間帯をしぼる(チェックモードの TOD の force)
        pg = ctx.new_page(); pg.route(re.compile(r'/tour/singapore/index\.html(\?.*)?$'), hooked)
        pg.goto(base + '/tour/singapore/index.html?check=1'); pg.wait_for_timeout(900)
        r = pg.evaluate("(v)=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});if(!pl)return null;T.startVid(pl,v,'ev');return pl.id}", v)
        return ctx, pg, r
    def run(v, pre, post, lab, setup=None, extra=None, tod=None):
        ctx, pg, r = open2(v, tod)
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
        if not r: chk(v + ' に入れる', False); ctx.close(); return
        if setup: pg.evaluate(setup); pg.wait_for_timeout(300)
        pg.wait_for_timeout(1500)
        a0 = pg.evaluate("__T.artIdFor(__T.G.scene)")
        if pre: chk('%s GO の前は %s' % (v, pre), a0 == pre, a0)
        if pre:
            ds = last_frame(pg); shots.append((lab + '_intro', grab(pg)))
            sp = SP.get(v); n = G.sname(sp) if sp in G.HEAD_PX or sp in G.EXISTING else None
            if n: chk('%s GO の前(吹き抜け)に係の人 %s が描かれている' % (v, n), npc_box(ds, n) is not None)
        press_go(pg); pg.wait_for_timeout(1800)
        if extra: pg.evaluate(extra); pg.wait_for_timeout(400)
        a1 = pg.evaluate("__T.artIdFor(__T.G.scene)")
        chk('%s GO のあとは %s' % (lab, post), a1 == post, a1)
        ds = last_frame(pg); im = grab(pg)
        fail = pg.evaluate("Object.keys(__T.ARTFAIL||{})")
        chk(lab + ' 絵の読み込み失敗なし', not fail, fail)
        chk(lab + ' ページのエラーなし', not errs and not pg.evaluate('window.__errs'), errs[:2])
        sp = SP.get(v) or ('sg_cust' if 'vortex' in v else None)
        info = {'art': a1, 'draws': [[d[0]] + [round(x) for x in box(d)] for d in ds if not d[0].endswith('.png') or 'sin-' not in d[0][:4]][:30]}
        n = (G.sname(sp) if (sp in G.HEAD_PX or sp in G.EXISTING) else ('n153h56-cust' if sp == 'sg_cust' else None))
        if post.startswith('gvroom'):
            chk(lab + ' 部屋の絵に係の人を描かない', not any(d[0].startswith('n1220h') or d[0].startswith('n153h') for d in ds))
        elif n:
            b = npc_box(ds, n); chk('%s 話し相手 %s が描かれている' % (lab, n), b is not None)
            if b: info['npc'] = [round(x) for x in b]
        k = [box(d) for d in ds if d[0].startswith('tk-king-back')]
        if k: info['king'] = [round(x) for x in k[-1]]
        rec[lab] = info; shots.append((lab, im)); ctx.close()
    for v, pre, post, lab in CASES:
        pre2 = 'gvrooms0' if v == 'sin_hotel_rooms' else pre
        run(v, pre2, post, lab)
    # 部屋えらびの番(番を進めた状態にして絵を写す)
    for ti, pick, want in [(1, None, 'gvroom2'), (2, None, 'gvroom3'), (3, 'two', 'gvroom2'), (3, 'three', 'gvroom3')]:
        run('sin_hotel_rooms', None, want, 'rooms_t%d%s' % (ti, '_' + pick if pick else ''), extra="__T.G.ti=%d;%s" % (ti, ("__T.G.scene.pick='%s'" % pick) if pick else ''))
    # マーライオンの夜(夕景の絵)
    run('sin_street1', None, 'sinstreet', 'street1_night', tod='n')
    run('sin_bay_pose', None, 'sinstreet', 'pose_evening', tod='e')
    run('sin_street1', None, 'gvmerl1', 'street1_morning', tod='m')
    # ジュエルの滝: 2つの時刻で滝の色が違う(時間で色が変わる)
    ctx, pg, r = open_scene(br, base, 'singapore', 'sin_x_dep_jewel'); pg.wait_for_timeout(1500); press_go(pg); pg.wait_for_timeout(1500)
    cols = []
    for tt in (0.0, 6.0, 12.0):
        pg.evaluate("__T.sett(%s)" % tt); pg.wait_for_timeout(120)
        a = np.array(grab(pg)).astype(int)[300:700, 700:840]; cols.append(a.reshape(-1, 3).mean(axis=0))
    d = max(np.abs(cols[0] - cols[1]).max(), np.abs(cols[1] - cols[2]).max())
    chk('ジュエルの滝の色が時間で変わる(滝の平均色の差 %.1f)' % d, d > 8, [list(map(int, c)) for c in cols])
    rec['jewel_colors'] = [list(map(int, c)) for c in cols]
    ctx.close(); br.close()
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
# DEBUG-B64(作業用の枝だけ): 写した絵をログに出す
import base64, io
for lab, im in shots:
    bio = io.BytesIO(); im.resize((768, 480), Image.NEAREST).save(bio, 'JPEG', quality=80); b = base64.b64encode(bio.getvalue()).decode()
    for i in range(0, len(b), 60000): print('B64 %s %d %s' % (lab, i // 60000, b[i:i + 60000]))
print('B64END', json.dumps(rec, ensure_ascii=False)[:60000])
bad.append('DEBUG-B64')
print('\nNG %d件' % len(bad) if bad else '\n全部OK'); sys.exit(1 if bad else 0)

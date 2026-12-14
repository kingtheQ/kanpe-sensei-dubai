# -*- coding: utf-8 -*-
"""タスク145(スタッフ絵バッチ3。チューリッヒ11人・フランクフルト11人=22人)の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_npc145.py [--shots DIR]
A. 素材: 元絵(tour-src/art/npc145-src)→ 切り抜き + 3ゾーン整形 + NEAREST 縮小の結果が、出力の絵と画素まで一致(44点)
B. 頭身: 整形後が一人ずつ約1.9頭身(許容±0.03)。整形した絵のあごを再検出して頭の高さが変わっていないこと。出力の高さ÷頭px も実測。頭pxは25/56/114
C. 表示: 22人全員が対象の場面で PNG(n145h…)として描かれる・エラーなし・読み込み失敗なし
D. 性別: 指示書の表 = SPRITE_GENDER の登録(44点)= SPEAKER_ART の絵の性別 = 声の性別。SPEAKER_ART の22話者が n145h… に解決
E. 予備: 専用絵が読めない → コード描画+25pxの絵。どちらも読めない → ドット絵。どちらもエラーなし
マイク・実機の見え方は確認できない。"""
import os, sys, io, re, base64, threading, http.server, socketserver
sys.dont_write_bytecode = True
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NPC = os.path.join(ROOT, 'tour/assets/art/npc')
SHOTS = sys.argv[sys.argv.index('--shots') + 1] if '--shots' in sys.argv else None
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.path.insert(0, os.path.join(ROOT, 'tour-src/art'))
import prep_npc145 as P, data, voice_data as V, speaker_gender as SG
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
# 指示書145の表(正本)。キー=ファイル名=話者コード
TABLE = dict(x.split(':') for x in ('z_info:f z_locker:m z_tram:f z_info2:f z_waiter:m z_shop:f z_front:m z_board:f z_window:f z_pass:m z_conductor:m '
    'f_guide:f f_baker:f f_tram:m f_info:m f_waiter:m f_shop:f f_front:m f_board:f f_ticket:m f_pax:m f_conductor:m').split())
SCENE = {'z_info': 'zur_arr1', 'z_locker': 'zur_locker1', 'z_tram': 'zur_tram1', 'z_info2': 'zur_info1', 'z_waiter': 'zur_cafe1', 'z_shop': 'zur_shop1',
         'z_front': 'zur_hotel1', 'z_board': 'zur_dep_board1', 'z_window': 'zur_dep_ticket1', 'z_pass': 'zur_dep_train1', 'z_conductor': 'zur_dep_train1',
         'f_guide': 'fra_arr1', 'f_baker': 'fra_bakery1', 'f_tram': 'fra_tram1', 'f_info': 'fra_info1', 'f_waiter': 'fra_cafe1', 'f_shop': 'fra_shop1',
         'f_front': 'fra_hotel1', 'f_board': 'fra_dep_board1', 'f_ticket': 'fra_dep_ticket1', 'f_pax': 'fra_dep_train1', 'f_conductor': 'fra_dep_train1'}
chk('A0 対象は22人(チューリッヒ11・フランクフルト11)', len(TABLE) == 22 and sorted(P.KEYS) == sorted(TABLE) and sum(k[0] == 'z' for k in TABLE) == 11, len(TABLE))
# ---- A・B ----
jobs = list(P.jobs()); cut = {}
okA, okB, okC = [], [], []
rows = []
for key, target, name in jobs:
    if key not in cut:
        im, c = P.cutout(key); sh, par = P.shape(im, key, c); cut[key] = (im, c, sh, par)
    im, c, sh, par = cut[key]
    exp = P.scaled(sh, c, target)
    got = Image.open(os.path.join(NPC, name + '.png')).convert('RGBA')
    if not (got.size == exp.size and np.array_equal(np.array(got), np.array(exp))): okA.append(name)
    if abs(got.height / target - P.TARGET) > 0.03 + 1.0 / target: okB.append((name, round(got.height / target, 3)))
for key in P.KEYS:
    im, c, sh, par = cut[key]
    c2 = P.chin_line(sh)            # 整形した絵から、あごを測り直す(頭が変わっていなければ同じ)
    ratio = sh.height / c2
    if abs(ratio - P.TARGET) > 0.03 or abs(c2 - c) > 1: okC.append((key, c, c2, round(ratio, 3)))
    rows.append((key, round(im.height / c, 2), round(ratio, 3), par))
chk('A 出力%d点が、元絵の切り抜き+3ゾーン整形+NEAREST縮小と画素一致' % len(jobs), not okA, okA)
chk('B 22人とも整形後が1.9頭身±0.03(あごを測り直した実測)・頭の高さ不変', not okC, okC)
chk('B 出力%d点の 高さ÷頭px も約1.9' % len(jobs), not okB, okB)
chk('B 頭pxは 25(小)と 56/114(場面用)', P.SMALL == 25 and set(P.LARGE.values()) == {56, 114} and sorted(k for k, v in P.LARGE.items() if v == 114) == sorted(P.BIG))
print('    頭身の実測一覧(元→整形後。腰・胴の倍率T・足の倍率S):')
for key, r0, r1, (wz, t, s) in rows:
    print('    %-12s 元%.2f頭身 → %.3f頭身  腰%d 胴×%.2f 足×%.3f' % (key, r0, r1, wz, t, s))
# ---- D ----
payload, rep = V.azv_payload(data.D, V.load_order()); vg = V.voice_gender_map(V.parse_table())
R = dict((r['key'], r) for r in rep)
mis = []
for k, g in TABLE.items():
    sk = ('zur:' if k[0] == 'z' else 'fra:') + k
    r = R.get(sk)
    art = SG.SPEAKER_ART.get(sk, '')
    if not (re.match(r'n145h(56|114)-%s$' % k, art) and SG.gender_of(sk) and SG.gender_of(sk)[0] == g and r and r['voice'] and vg[r['voice']] == g):
        mis.append((sk, SG.gender_of(sk), r and r['voice'], art))
chk('D 22人: SPEAKER_ART が専用絵 / 指示書の表 = 絵の登録 = 声の性別', not mis, mis[:4])
mis2 = [n for k, t, n in jobs if SG.SPRITE_GENDER.get(n, ('', '', ''))[0] != TABLE[k] or SG.SPRITE_GENDER.get(n, ('', '', ''))[1:] != ('n', '指示書145の表')]
chk('D 絵%d点すべてが SPRITE_GENDER に表の性別・根拠n・メモ「指示書145の表」で登録' % len(jobs), not mis2, mis2)
# ---- C・E ----
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,startVid:startVid,ARTFAIL:ARTFAIL,SP:SP,setSp:function(k){speaker=SP[k]}};" + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "window.__drawn={};(function(){var o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(i){"
        "if(i&&i.src){var m=i.src.match(/npc\\/(n145[^\\/]*)\\.png/);if(m)window.__drawn[m[1]]=this.canvas.id}return o.apply(this,arguments)}})();"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
with sync_playwright() as pw:
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox'])
    def run(vid, block=None, shot=None, sp=None):
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.route(re.compile(r'.*/index\.html.*'), hooked)
        if block: pg.route(re.compile(block), lambda route: route.abort())
        page = 'tour/zurich' if vid.startswith('zur_') else 'tour/frankfurt'
        pg.goto('%s/%s/index.html?ev=all&fr=quiet&mr=0' % (base, page)); pg.wait_for_timeout(900); pg.mouse.click(4, 450); pg.wait_for_timeout(300)
        found = pg.evaluate("(v)=>{var T=window.__T,pl=null;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0)pl=k}"
                            "if(!pl)return false;T.startVid(T.PBY[pl],v,'ev');return true}", vid)
        pg.wait_for_timeout(3500)
        if sp:   # 同じ場面で後から話す人(車掌): 話者をその人に切り替えて描き直す
            pg.evaluate('(k)=>window.__T.setSp(k)', sp); pg.wait_for_timeout(1500)
        r = pg.evaluate("()=>{var a=document.getElementById('sceneA');return {drawn:window.__drawn,err:window.__errs,fail:Object.keys(__T.ARTFAIL),art:!!a&&!a.hidden,vid:__T.G.scene&&__T.G.scene.vid}}")
        r['found'] = found
        if shot and SHOTS:
            os.makedirs(SHOTS, exist_ok=True)
            d = pg.evaluate("(c)=>document.getElementById(c).toDataURL('image/png')", 'sceneA' if r['art'] else 'scene')
            open(os.path.join(SHOTS, shot + '.png'), 'wb').write(base64.b64decode(d.split(',')[1]))
        ctx.close(); return r
    cache = {}
    def scene(vid, **kw):
        return run(vid, **kw)
    # 車掌・乗客の場面は2人とも同じ場面。話者ごとに、その人が話す場面を開く(話者キーは場面の sp / cx.sp)
    shown = []
    for key in P.KEYS:
        vid = SCENE[key]
        r = run(vid, shot=key, sp=key if key.endswith('conductor') else None)
        names = [n for n in r['drawn'] if re.match(r'n145h\d+-%s$' % key, n)]
        ok = r['found'] and r['vid'] == vid and r['art'] and bool(names) and not r['err'] and not r['fail']
        if ok: shown.append(key)
        chk('C %s(%s): PNGで表示・エラー0・読み込み失敗0' % (key, vid), ok, names if ok else r)
    chk('C 22人中 %d人が表示' % len(shown), len(shown) == 22)
    for key in P.KEYS:
        vid = SCENE[key]
        r = run(vid, block=r'.*/npc/n145h\d+-.*', shot='fb1_' + key, sp=key if key.endswith('conductor') else None)
        ok = not r['art'] and r['drawn'].get('n145-' + key) == 'scene' and not r['err']
        chk('E1 %s: 専用絵(場面用)が読めない→コード描画+25pxの絵・エラー0' % key, ok, '' if ok else r)
        r = run(vid, block=r'.*/npc/n145.*', shot='fb2_' + key, sp=key if key.endswith('conductor') else None)
        ok = not r['art'] and not r['drawn'] and not r['err'] and r['vid'] == vid
        chk('E2 %s: どちらも読めない→ドット絵・エラー0' % key, ok, '' if ok else r)
    br.close()
print('NG: %d' % len(bad) if bad else 'ALL OK'); sys.exit(1 if bad else 0)

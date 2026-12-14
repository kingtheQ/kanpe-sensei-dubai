# -*- coding: utf-8 -*-
"""タスク151(スタッフ絵バッチ8=シドニー11人の正式な絵)の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_npc151.py [--shots DIR]
A. 素材: 元絵(tour-src/art/npc151-src)→ 切り抜き + 3ゾーン頭身整形 + NEAREST 縮小の結果が、出力の絵と画素まで一致
B. 頭px・頭身: 出力の絵の頭の高さを実測。小さい版は25px(キングの頭24pxの1.04倍・±1px)、大きい版は差し替え前の汎用の絵の頭の高さ。
   整形前は約2.0〜2.5頭身(1.95以上2.5以下) → 整形後は1.9頭身(±0.03)。頭のゾーンは無加工(画素一致)・胴は×0.9・足の縮率は一人ずつ(下限0.5)
C. 表示: 11人全員が対象の場面で PNG(n151h…)として描かれる・エラーなし・読み込み失敗なし
D. 性別: 絵の登録が指示書の表と一致し、声の性別とも一致
E. 予備: 大きい絵が読めない → コード描画+25pxの絵。両方読めない → ドット絵。どちらもエラーなし
F. 他の都市で同じ汎用PNGを使う場面は差し替えていない
マイク・実機の見え方は確認できない。"""
import os, sys, re, base64, threading, http.server, socketserver
sys.dont_write_bytecode = True
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NPC = os.path.join(ROOT, 'tour/assets/art/npc')
SHOTS = sys.argv[sys.argv.index('--shots') + 1] if '--shots' in sys.argv else None
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.path.insert(0, os.path.join(ROOT, 'tour-src/art'))
import prep_npc151 as P, data, voice_data as V, speaker_gender as SG
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
# 指示書§1の表: キー → (性別, 場面ID, 差し替え前の汎用PNG, 差し替え前の頭px)
TABLE = {'smart': ('m', 'syd_immig1', 'o-front-officer-green-1', 56), 'abf': ('f', 'syd_immig2', 'o-front-officer-blue', 56),
         'quar': ('f', 'syd_quarantine1', 'o2-front-officer-blue', 114), 'train': ('m', 'syd_train1', 't-man-dashiki-front', 56),
         'barista': ('m', 'syd_cafe1', 't-backpacker-front', 56), 'shop': ('f', 'syd_shop1', 't-woman-hijab-front', 56),
         'front': ('m', 'syd_hotel1', 'w-front-man-suit-1', 56), 'check': ('f', 'syd_dep_checkin1', 'o-front-woman-blonde-suit', 114),
         'sec': ('m', 'syd_dep_exit1', 'o-front-officer-green-1', 56), 'pcheck': ('f', 'syd_dep_exit1', 'o-front-officer-blue', 56),
         'board': ('f', 'syd_dep_gate1', 'o2-front-officer-blue', 114)}
CX = {'pcheck': 3}   # s_pcheck は syd_dep_exit1 の4番目の番(index 3)から cx で登場する
chk('A0 対象は11人', len(TABLE) == 11 and sorted(P.CHIN) == sorted(TABLE) and sorted(P.HIP) == sorted(TABLE))
# ---- A・B ----
jobs = list(P.jobs()); cut = {}; shp = {}
okA, okB = [], []
for key, target, name in jobs:
    if key not in cut:
        cut[key] = P.cutout(key); shp[key] = P.shape(cut[key], key)
    sh, head = shp[key]
    exp = P.scaled(sh, head, target)
    got = Image.open(os.path.join(NPC, name + '.png')).convert('RGBA')
    if not (got.size == exp.size and np.array_equal(np.array(got), np.array(exp))): okA.append(name)
    measured = head * got.height / sh.height   # 出力の高さ ÷ 整形後の高さ × 頭の高さ(整形後の絵の頭=無加工のあご)
    if abs(measured - target) > 1.0: okB.append((name, round(measured, 2), target))
chk('A 出力%d点が、元絵の切り抜き+3ゾーン整形+NEAREST縮小と画素一致' % len(jobs), not okA, okA)
chk('B 頭pxの実測が基準±1px(%d点)' % len(jobs), not okB, okB)
small = {k: round(head * Image.open(os.path.join(NPC, n + '.png')).height / shp[k][0].height, 2) for k, t, n in jobs if t == P.SMALL for head in [shp[k][1]]}
chk('B 小さい版は11人・頭25px(実測 %.2f〜%.2f)・キングの頭24pxの%.2f倍(±1px)' % (min(small.values()), max(small.values()), 25 / 24), len(small) == 11 and P.SMALL == 25 and all(abs(v - 25) <= 1 for v in small.values()))
big = {k: t for k, t, n in jobs if t != P.SMALL}
chk('B 大きい版の頭pxは差し替え前の汎用の絵の頭の高さ(56/114)', all(big[k] == TABLE[k][3] for k in TABLE), big)
before = {k: cut[k].height / shp[k][1] for k in TABLE}
after = {k: shp[k][0].height / shp[k][1] for k in TABLE}
chk('B 頭身: 整形前は約2.0〜2.5頭身(1.95以上2.5以下)(%.2f〜%.2f)' % (min(before.values()), max(before.values())), all(1.95 <= v <= 2.5 for v in before.values()), {k: round(v, 2) for k, v in before.items()})
chk('B 頭身: 整形後は1.9頭身±0.03(%.2f〜%.2f)' % (min(after.values()), max(after.values())), all(abs(v - 1.9) <= 0.03 for v in after.values()), {k: round(v, 2) for k, v in after.items()})
hd = []; tr = []; lg = []
for k in TABLE:
    im = cut[k]; sh, chin = shp[k]; _, hip, torso, legs, r = P.zones(k, im.height)
    if not np.array_equal(np.array(sh.crop((0, 0, sh.width, chin))), np.array(im.crop((0, 0, im.width, chin)))): hd.append(k)
    if torso != round((hip - chin) * 0.9): tr.append(k)
    if not (P.LEG_MIN - 0.005 <= r < 1.0) or sh.height != chin + torso + legs: lg.append((k, round(r, 3)))
chk('B 3ゾーン: 頭(上端〜あご)は無加工(画素一致)', not hd, hd)
chk('B 3ゾーン: 胴は縦×0.9', not tr, tr)
chk('B 3ゾーン: 足の縮率は一人ずつ(0.50以上1.0未満)・高さの合計が一致', not lg, lg)
chk('B 3ゾーン: 足の縮率は全員同じ値ではない(一律圧縮ではない)', len({round(P.zones(k, cut[k].height)[4], 2) for k in TABLE}) >= 5)
# ---- D ----
payload, rep = V.azv_payload(data.D, V.load_order()); vg = V.voice_gender_map(V.parse_table())
R = dict((r['key'], r) for r in rep)
mis = []
for k, (g, vid, old, hp) in TABLE.items():
    sk = 'syd:s_' + k; r = R.get(sk)
    if not (SG.gender_of(sk) and SG.gender_of(sk)[0] == g and r and r['voice'] and vg[r['voice']] == g and SG.SPEAKER_ART.get(sk) == 'n151h%d-%s' % (hp, k)):
        mis.append((sk, SG.gender_of(sk), r and r['voice'], SG.SPEAKER_ART.get(sk)))
chk('D 11人の性別: 指示書の表 = 絵の登録 = 声の性別(食い違いなし)', not mis, mis[:4])
mis2 = [n for k, t, n in jobs if SG.SPRITE_GENDER.get(n, ('',))[0] != TABLE[k][0] or SG.SPRITE_GENDER[n][1] != 'n']
chk('D 絵%d点すべてが SPRITE_GENDER に表の性別・根拠 n で登録' % len(jobs), not mis2, mis2)
# ---- C・E・F ----
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,startVid:startVid,ARTFAIL:ARTFAIL,SP:SP,applyCtx:applyCtx};" + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "window.__drawn={};window.__sc={};(function(){var o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(i){"
        "if(i&&i.src){var m=i.src.match(/npc\\/([^\\/]+)\\.png/);if(m)window.__drawn[m[1]]=this.canvas.id;var a=arguments,k=a.length===5?a[3]/i.naturalWidth:a.length===9?a[7]/a[3]:1;var m2=i.src.match(/\\/([^\\/]+)\\.png/);if(m2&&i.naturalWidth)window.__sc[m2[1]]=k}return o.apply(this,arguments)}})();"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
with sync_playwright() as pw:
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox'])
    def run(vid, block=None, shot=None, page='tour/sydney', cx=None):
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.route(re.compile(r'.*/index\.html.*'), hooked)
        if block: pg.route(re.compile(block), lambda route: route.abort())
        pg.goto('%s/%s/index.html?check=1' % (base, page)); pg.wait_for_timeout(1000)
        found = pg.evaluate("(v)=>{var T=window.__T,pl=null;for(var k in T.PBY){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=k}if(!pl)return false;T.startVid(T.PBY[pl],v,'ev');return true}", vid)
        pg.wait_for_timeout(3500)
        if cx is not None:   # 実際の番の始まり(camp.js: applyCtx(G.scene.turns[G.ti].ctx))と同じ呼び方で、cx のある番へ進める
            pg.evaluate('(n)=>{var T=window.__T;T.G.ti=n;T.applyCtx(T.G.scene.turns[n].ctx)}', cx); pg.wait_for_timeout(1500)
        r = pg.evaluate("()=>{var a=document.getElementById('sceneA');return {drawn:window.__drawn,sc:window.__sc,err:window.__errs,fail:Object.keys(__T.ARTFAIL),art:!!a&&!a.hidden,vid:__T.G.scene&&__T.G.scene.vid}}")
        r['found'] = found
        if shot and SHOTS:
            os.makedirs(SHOTS, exist_ok=True)
            d = pg.evaluate("(c)=>document.getElementById(c).toDataURL('image/png')", 'sceneA' if r['art'] else 'scene')
            open(os.path.join(SHOTS, shot + '.png'), 'wb').write(base64.b64decode(d.split(',')[1]))
        ctx.close(); return r
    shown = []
    for key, (g, vid, old, hp) in TABLE.items():
        r = run(vid, shot=key, cx=CX.get(key))
        names = [n for n in r['drawn'] if re.match(r'n151h\d+-%s$' % key, n)]
        ok = r['found'] and r['vid'] == vid and r['art'] and names == ['n151h%d-%s' % (hp, key)] and old not in r['drawn'] and not r['err'] and not r['fail']
        if ok: shown.append(key)
        chk('C %s(%s): n151h%d-%s のPNGで表示・汎用(%s)は出ない・エラー0・読み込み失敗0' % (key, vid, hp, key, old), ok, '' if ok else r)
    chk('C 11人中 %d人が表示' % len(shown), len(shown) == 11)
    # C2. 頭の大きさの基準(タスク138・142): ふたりは大きい後ろ姿(tk-。キングの頭108px×画面の縮尺)で、相手の頭(素材の頭px×画面の縮尺)÷キングの頭 = 0.98〜1.12
    for key, (g, vid, old, hp) in TABLE.items():
        r = run(vid, cx=CX.get(key)); sc = r['sc']; nm = 'n151h%d-%s' % (hp, key)
        ok = all(w in r['drawn'] for w in ('tk-lulu-back', 'tk-king-back')) and not any(o in r['drawn'] for o in ('hall-lulu-back', 'hall-king-back')) and nm in sc and 'tk-king-back' in sc
        ratio = hp * sc[nm] / (108 * sc['tk-king-back']) if ok else None
        chk('C2 %s(頭%d): ふたりは大きい後ろ姿・相手の頭÷キングの頭 = %s(0.98〜1.12)' % (key, hp, ratio and round(ratio, 3)), bool(ratio) and .98 <= ratio <= 1.12, '' if ok else sorted(r['drawn']))
    for key, (g, vid, old, hp) in TABLE.items():
        r = run(vid, block=r'.*/npc/n151h\d+-.*', shot='fb1_' + key, cx=CX.get(key))
        ok = not r['art'] and r['drawn'].get('n151-' + key) == 'scene' and not r['err']
        chk('E1 %s: 大きい絵が読めない→コード描画+25pxの絵・エラー0' % key, ok, '' if ok else r)
        r = run(vid, block=r'.*/npc/n151.*', shot='fb2_' + key, cx=CX.get(key))
        ok = not r['art'] and not [n for n in r['drawn'] if n.startswith('n151')] and not r['err'] and r['vid'] == vid
        chk('E2 %s: どちらも読めない→ドット絵・エラー0' % key, ok, '' if ok else r)
    # F. 同じ汎用PNGを使う他の都市は今までのまま(アテネの a_metro=o-front-officer-blue・a_shop=t-woman-hijab-front。シンガポールは153で専用絵になった)
    for vid, page, gen in [('ath_transit1', 'tour/athens', 'o-front-officer-blue'), ('ath_shop1', 'tour/athens', 't-woman-hijab-front')]:
        r = run(vid, page=page, shot='f_' + vid)
        ok = r['found'] and gen in r['drawn'] and not [n for n in r['drawn'] if n.startswith('n151')] and not r['err']
        chk('F %s の相手は汎用(%s)のまま・n151は出ない' % (vid, gen), ok, '' if ok else r)
    # G. s_pcheck は syd_dep_exit1 の中で cx として登場する。最初の番(s_sec)では出ず、cx の番で専用絵(n151h56-pcheck)に切り替わる(仕組みは変えていない)
    r0 = run('syd_dep_exit1'); r3 = run('syd_dep_exit1', cx=3); r4 = run('syd_dep_exit1', cx=4)
    chk('G 最初の番は係(sec)の専用絵・出国の係はまだ出ない', 'n151h56-sec' in r0['drawn'] and 'n151h56-pcheck' not in r0['drawn'], sorted(r0['drawn']))
    chk('G cx の番(3・4)で s_pcheck の専用絵 n151h56-pcheck が出る・汎用(o-front-officer-blue)は出ない・エラー0', all('n151h56-pcheck' in r['drawn'] and 'o-front-officer-blue' not in r['drawn'] and not r['err'] for r in (r3, r4)), [sorted(r3['drawn']), sorted(r4['drawn'])])
    # H. 絵の名前と配置(足もと・影の幅)は今までのまま: SP.<キー>.png=n151-<キー>・pcx=228・pby=147
    pg_ctx = br.new_context(viewport={'width': 430, 'height': 900}); pg_ctx.add_init_script(INIT); pgx = pg_ctx.new_page(); pgx.route(re.compile(r'.*/index\.html.*'), hooked)
    pgx.goto('%s/tour/sydney/index.html?check=1' % base); pgx.wait_for_timeout(1000)
    sp = pgx.evaluate("()=>{var o={};for(var k in __T.SP)if(k.indexOf('s_')===0)o[k]=[__T.SP[k].png,__T.SP[k].pcx,__T.SP[k].pby];return o}")
    chk('H 11人の SP.s_<キー>.png=n151-<キー>・pcx=228・pby=147', all(sp.get('s_' + k) == ['n151-' + k, 228, 147] for k in TABLE), sp); pg_ctx.close()
    br.close()
print('NG: %d' % len(bad) if bad else 'ALL OK'); sys.exit(1 if bad else 0)

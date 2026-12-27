# -*- coding: utf-8 -*-
"""タスク153(スタッフ絵バッチ6=シンガポール11人の正式な絵)の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_npc153.py [--shots DIR]
A. 素材: 元絵(tour-src/art/npc153-src)→ 切り抜き + 3ゾーン頭身整形 + NEAREST 縮小の結果が、出力の絵と画素まで一致
B. 頭px・頭身: 出力の絵の頭の高さを実測。小さい版は25px(キングの頭24pxの1.04倍・±1px)、大きい版は差し替え前の汎用の絵の頭の高さ。
   整形前は2.0〜2.5頭身 → 整形後は1.9頭身(±0.03)。頭のゾーンは無加工(画素一致)・胴は×0.9・足の縮率は一人ずつ(下限0.5)
C. 表示: 11人全員が対象の場面で PNG(n153h…)として描かれる・エラーなし・読み込み失敗なし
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
import prep_npc153 as P, data, voice_data as V, speaker_gender as SG
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
# 指示書§1の表: キー → (性別, 場面ID, 差し替え前の汎用PNG, 差し替え前の頭px)
TABLE = {'guide': ('m', 'sin_immig1', 'o2-front-officer-green-1', 114), 'lane': ('f', 'sin_immig2', 'o-front-officer-blue', 56),
         'cust': ('m', 'sin_customs1', 'o-front-officer-green-2', 56), 'mrt': ('m', 'sin_mrt1', 'w-front-man-suit-1', 56),
         'hawk': ('f', 'sin_hawker1', 't-woman-hijab-front', 56), 'pass': ('m', 'sin_street1', 't-backpacker-front', 56),
         'front': ('f', 'sin_hotel1', 'o-front-woman-blonde-suit', 114), 'ktv': ('f', 'sin_ktv1', 'o-front-officer-blue', 56),
         'check': ('f', 'sin_dep_checkin1', 'o-front-woman-blonde-suit', 114), 'board': ('f', 'sin_dep_board1', 'o-front-officer-blue', 56),
         'gate': ('m', 'sin_dep_gate1', 'o-front-officer-green-1', 56)}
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
chk('B 頭身: 整形前は2.0〜2.5頭身(%.2f〜%.2f)' % (min(before.values()), max(before.values())), all(2.0 <= v <= 2.5 for v in before.values()), {k: round(v, 2) for k, v in before.items()})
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
    sk = 'sin:sg_' + k; r = R.get(sk)
    if not (SG.gender_of(sk) and SG.gender_of(sk)[0] == g and r and r['voice'] and vg[r['voice']] == g and SG.SPEAKER_ART.get(sk) == 'n153h%d-%s' % (hp, k)):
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
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,startVid:startVid,ARTFAIL:ARTFAIL,SP:SP};" + HOOK, 1))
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
    def run(vid, block=None, shot=None, page='tour/singapore'):
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.route(re.compile(r'.*/index\.html.*'), hooked)
        if block: pg.route(re.compile(block), lambda route: route.abort())
        pg.goto('%s/%s/index.html?check=1' % (base, page)); pg.wait_for_timeout(1000)
        found = pg.evaluate("(v)=>{var T=window.__T,pl=null;for(var k in T.PBY){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=k}if(!pl)return false;T.startVid(T.PBY[pl],v,'ev');return true}", vid)
        pg.wait_for_timeout(3500)
        r = pg.evaluate("()=>{var a=document.getElementById('sceneA');return {drawn:window.__drawn,sc:window.__sc,err:window.__errs,fail:Object.keys(__T.ARTFAIL),art:!!a&&!a.hidden,vid:__T.G.scene&&__T.G.scene.vid}}")
        r['found'] = found
        if shot and SHOTS:
            os.makedirs(SHOTS, exist_ok=True)
            d = pg.evaluate("(c)=>document.getElementById(c).toDataURL('image/png')", 'sceneA' if r['art'] else 'scene')
            open(os.path.join(SHOTS, shot + '.png'), 'wb').write(base64.b64decode(d.split(',')[1]))
        ctx.close(); return r
    shown = []
    for key, (g, vid, old, hp) in TABLE.items():
        r = run(vid, shot=key)
        names = [n for n in r['drawn'] if re.match(r'n153h\d+-%s$' % key, n)]
        ok = r['found'] and r['vid'] == vid and r['art'] and names == ['n153h%d-%s' % (hp, key)] and old not in r['drawn'] and not r['err'] and not r['fail']
        if ok: shown.append(key)
        chk('C %s(%s): n153h%d-%s のPNGで表示・汎用(%s)は出ない・エラー0・読み込み失敗0' % (key, vid, hp, key, old), ok, '' if ok else r)
    chk('C 11人中 %d人が表示' % len(shown), len(shown) == 11)
    # 2026-12-20 シンガポール素材パック: チェックイン(front)は吹き抜けのフロントのカウンターの向こうの係員(頭118px以下・キングの頭の0.75倍以上=タスク237の決まり)
    CLERK1220 = {'front'}
    # C2. 頭の大きさの基準(タスク138・142): ふたりは大きい後ろ姿(tk-。キングの頭108px×画面の縮尺)で、相手の頭(素材の頭px×画面の縮尺)÷キングの頭 = 0.98〜1.12
    for key, (g, vid, old, hp) in TABLE.items():
        r = run(vid); sc = r['sc']; nm = 'n153h%d-%s' % (hp, key)
        ok = all(w in r['drawn'] for w in ('tk-lulu-back', 'tk-king-back')) and not any(o in r['drawn'] for o in ('hall-lulu-back', 'hall-king-back')) and nm in sc and 'tk-king-back' in sc
        ratio = hp * sc[nm] / (108 * sc['tk-king-back']) if ok else None
        lo, hi = (.89, 1.11) if key in CLERK1220 else (.98, 1.12)   # 2026-12-25 キング「話し相手の頭はキングの0.9〜1.1倍」(前は0.75〜0.9)
        chk('C2 %s(頭%d): ふたりは大きい後ろ姿・相手の頭÷キングの頭 = %s(%s〜%s)' % (key, hp, ratio and round(ratio, 3), lo, hi), bool(ratio) and lo <= ratio <= hi, '' if ok else sorted(r['drawn']))
    for key, (g, vid, old, hp) in TABLE.items():
        r = run(vid, block=r'.*/npc/n153h\d+-.*', shot='fb1_' + key)
        ok = not r['art'] and r['drawn'].get('n153-' + key) == 'scene' and not r['err']
        chk('E1 %s: 大きい絵が読めない→コード描画+25pxの絵・エラー0' % key, ok, '' if ok else r)
        r = run(vid, block=r'.*/npc/n153.*', shot='fb2_' + key)
        ok = not r['art'] and not [n for n in r['drawn'] if n.startswith('n153')] and not r['err'] and r['vid'] == vid
        chk('E2 %s: どちらも読めない→ドット絵・エラー0' % key, ok, '' if ok else r)
    # F. 同じ汎用PNGを使う他の都市は今までのまま(アテネの a_metro=o-front-officer-blue・a_shop=t-woman-hijab-front。シドニーは151で専用絵になった)
    for vid, page, gen in [('ath_transit1', 'tour/athens', 'o-front-officer-blue'), ('ath_shop1', 'tour/athens', 't-woman-hijab-front')]:
        r = run(vid, page=page, shot='f_' + vid)
        ok = r['found'] and gen in r['drawn'] and not [n for n in r['drawn'] if n.startswith('n153')] and not r['err']
        chk('F %s の相手は汎用(%s)のまま・n153は出ない' % (vid, gen), ok, '' if ok else r)
    br.close()
print('NG: %d' % len(bad) if bad else 'ALL OK'); sys.exit(1 if bad else 0)

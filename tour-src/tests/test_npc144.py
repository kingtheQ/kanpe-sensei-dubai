# -*- coding: utf-8 -*-
"""タスク144(スタッフ絵バッチ2・29人の正式な絵)の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_npc144.py [--shots DIR]
A. 素材: 元絵(tour-src/art/npc144-src)→ 切り抜き + 3ゾーン整形 + NEAREST 縮小の結果が、出力の絵と画素まで一致
B. 頭px・頭身: 出力の絵の高さ ÷ 整形後の高さ × あご を実測。小さい版は25px(キングの頭24pxの1.04倍)、大きい版は差し替え前の絵の頭の高さ(±1px)。
   整形後は1.9頭身(±0.02。元から1.9頭身以下の人は整形しない)。頭(あごより上)は無加工
C. 表示: 29人全員が対象の場面でPNGとして描かれる・エラーなし・読み込み失敗なし(ロヴァニエミ21人=コード描画に小さい版 / アテネ・ローマ8人=実写背景に大きい版)
D. 性別: 絵の登録が(2026-12-15のキング指摘で絵に合わせて直した表と)一致し、SPEAKER_CODE の既存登録・声の性別とも一致
E. 予備: 大きい絵が読めない → コード描画+25pxの絵。小さい絵も読めない → ドット絵。どちらもエラーなし
F. 配置は今までのまま(アテネ・ローマの足もと x・by・影の幅、ロヴァニエミの足もと pcx=228・pby=147)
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
import prep_npc144 as P, data, voice_data as V, speaker_gender as SG
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
TABLE = dict(x.split(':') for x in ('r_officer:m r_officer2:f r_bag:m r_skier:m r_info:f r_wifi:f r_stop:m r_driver:m r_santa:m r_herder:m r_hfront:m r_ck1:m r_ck2:f '
    'r_sec1:m r_sec2:f r_shop1:f r_shop2:m r_waiter1:m r_diner:m r_gate1:f r_gate2:m a_tout:m a_driver:m m_tout:m m_info:f m_rank:m m_driver:m m_pax:m m_cond:m').split())
CTRY = {'r': 'rvn', 'a': 'ath', 'm': 'rom'}
PAGE = {'r': 'tour/rovaniemi', 'a': 'tour/athens', 'm': 'tour/rome'}
chk('A0 対象は29人(ロヴァニエミ21・アテネ2・ローマ6)', len(TABLE) == 29 and sorted(TABLE) == sorted(P.CHIN) and sum(k[0] == 'r' for k in TABLE) == 21
    and sum(k[0] == 'a' for k in TABLE) == 2 and sum(k[0] == 'm' for k in TABLE) == 6, len(TABLE))
chk('A0 予備2点(spare-herder-b・spare-navy)は元絵にも出力にも入れていない',
    not [f for f in os.listdir(os.path.join(ROOT, 'tour-src/art/npc144-src')) if f.startswith('spare')] and not [f for f in os.listdir(NPC) if 'spare' in f])
# ---- A・B ----
jobs = list(P.jobs()); prep = {}
okA, okB, okH = [], [], []
for key, target, name in jobs:
    if key not in prep: prep[key] = P.prepared(key)
    im, head = prep[key]
    exp = P.scaled(im, head, target)
    got = Image.open(os.path.join(NPC, name + '.png')).convert('RGBA')
    if not (got.size == exp.size and np.array_equal(np.array(got), np.array(exp))): okA.append(name)
    measured = got.height / im.height * head
    if abs(measured - target) > 1.0: okB.append((name, round(measured, 2), target))
chk('A 出力%d点が、元絵の切り抜き+3ゾーン整形+NEAREST縮小と画素一致' % len(jobs), not okA, okA)
chk('B 頭pxの実測が基準±1px(%d点)' % len(jobs), not okB, okB)
small = {k: round(Image.open(os.path.join(NPC, n + '.png')).height / prep[k][0].height * prep[k][1], 2) for k, t, n in jobs if t == P.SMALL}
chk('B 小さい版は29人・頭25px(実測 %.2f〜%.2f)・キングの頭24pxの%.2f倍' % (min(small.values()), max(small.values()), 25 / 24), len(small) == 29 and P.SMALL == 25)
M = {k: P.measure(k) for k in P.CHIN}
chk('B 整形前の頭身は 1.81〜2.60(Gemini製は2.0〜2.5頭身。サンタだけ元から約1.8頭身)', min(m['heads0'] for m in M.values()) > 1.8 and max(m['heads0'] for m in M.values()) < 2.61,
    (round(min(m['heads0'] for m in M.values()), 2), round(max(m['heads0'] for m in M.values()), 2)))
chk('B 整形後は全員 1.90頭身(±0.02)。1.9頭身以下だった人(サンタ)は整形しない', all(abs(m['heads1'] - 1.9) <= .02 or (m['heads0'] <= 1.9 and m['heads1'] == m['heads0']) for m in M.values()),
    [(k, round(m['heads1'], 3)) for k, m in M.items() if abs(m['heads1'] - 1.9) > .02])
chk('B 整形した28人の整形後は 1.90頭身ちょうど(誤差±0.005)', all(abs(m['heads1'] - 1.9) <= .005 for k, m in M.items() if m['waist']), [(k, round(m['heads1'], 4)) for k, m in M.items() if m['waist'] and abs(m['heads1'] - 1.9) > .005])
# 頭(あごより上)は無加工、足の縮率は一人ずつ違う(一律に縮めていない)
from prep_npc144 import cutout, shape
headok = []
for k in P.CHIN:
    im, chin = cutout(k); s, c2, w, kk = shape(im, chin)
    if not np.array_equal(np.array(im)[:chin], np.array(s)[:chin]): headok.append(k)
chk('B 頭(あごより上)は整形前後で画素まで同じ(無加工)', not headok, headok)
ks = sorted(round(m['k'], 2) for m in M.values() if m['waist'])
chk('B 足の縮率は一人ずつ決めている(%d人・%.2f〜%.2f・種類%d)・一律×0.5ではない' % (len(ks), ks[0], ks[-1], len(set(ks))), len(set(ks)) >= 15 and ks[-1] - ks[0] > .2)
chk('B 胴は縦×0.9・足は0.3〜1.0倍の範囲', P.TORSO_K == .9 and all(.3 < m['k'] <= 1.0 for m in M.values()))
# ---- D ----
payload, rep = V.azv_payload(data.D, V.load_order()); vg = V.voice_gender_map(V.parse_table())
R = dict((r['key'], r) for r in rep)
mis = []
for k, g in TABLE.items():
    sk = '%s:%s' % (CTRY[k[0]], k); r = R.get(sk)
    if not (SG.SPEAKER_CODE.get(sk, ('',))[0] == g and SG.gender_of(sk) and SG.gender_of(sk)[0] == g and r and r['voice'] and vg[r['voice']] == g and (k in SG.SPEAKER_ART.get(sk, '') or k in ('r_santa', 'r_hfront', 'r_ck1', 'r_ck2'))):   # この4人は実画の場面(2026-12-15)で別の絵(n250h145・n153h114・n139h114)になった。性別は上の3つで引き続き照合
        mis.append((sk, SG.SPEAKER_CODE.get(sk), SG.gender_of(sk), r and r['voice'], SG.SPEAKER_ART.get(sk)))
chk('D 29人の性別: 指示書の表 = SPEAKER_CODE の既存登録 = 絵の登録 = 声の性別', not mis, mis[:4])
mis2 = [n for k, t, n in jobs if SG.SPRITE_GENDER.get(n, ('',))[0] != TABLE[k] or SG.SPRITE_GENDER[n][1] not in ('n', 'v')]   # 2026-12-15のキング指摘: 表と絵が食い違っていた5人(ck1・ck2・wifi・stop・hfront)は、絵に合わせて直し根拠を v にした
chk('D 絵%d点すべてが SPRITE_GENDER に表の性別・根拠 n で登録' % len(jobs), not mis2, mis2)
# ---- C・E・F ----
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,startVid:startVid,ARTFAIL:ARTFAIL,SP:SP,ART:ART};" + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "window.__drawn={};(function(){var o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(i){"
        "if(i&&i.src){var m=i.src.match(/npc\\/(n144[^\\/]*)\\.png/);if(m)window.__drawn[m[1]]=this.canvas.id}return o.apply(this,arguments)}})();"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
SC = [('r_officer', 'rvn_immig1'), ('r_officer2', 'rvn_immig2'), ('r_bag', 'rvn_bag1'), ('r_skier', 'rvn_bag2'), ('r_info', 'rvn_wifi1'), ('r_wifi', 'rvn_wifi2'),
      ('r_stop', 'rvn_bus1'), ('r_driver', 'rvn_bus2'), ('r_santa', 'rvn_santa1'), ('r_herder', 'rvn_reindeer1'), ('r_hfront', 'rvn_hotel1'), ('r_ck1', 'rvn_checkin1'),
      ('r_ck2', 'rvn_checkin2'), ('r_sec1', 'rvn_sec1'), ('r_sec2', 'rvn_sec2'), ('r_shop1', 'rvn_shop1'), ('r_shop2', 'rvn_shop2'), ('r_waiter1', 'rvn_ahkio1'),
      ('r_diner', 'rvn_ahkio2'), ('r_gate1', 'rvn_gate1'), ('r_gate2', 'rvn_gate2'), ('a_tout', 'ath_taxi1'), ('a_driver', 'ath_taxi1'),
      ('m_tout', 'rom_info1'), ('m_info', 'rom_info1'), ('m_rank', 'rom_taxi1'), ('m_driver', 'rom_taxi1'), ('m_pax', 'rom_dep_train1'), ('m_cond', 'rom_dep_train1')]
chk('C0 確認する場面は29人ぶん', sorted(k for k, v in SC) == sorted(TABLE))
# 2026-12-15: ロヴァニエミのホテル・サンタの部屋・チェックインは実画(ART.rhotel/rsanta/rchk)になった。この4人の表示・配置は tests/test_rovaniemi_bit1215.py と test_size237 が見る
ARTNOW = {'r_santa', 'r_hfront', 'r_ck1', 'r_ck2'}
SC = [(k, v) for k, v in SC if k not in ARTNOW]
LARGE = {k: ['n144h%d-%s' % (h, k) for h in v] for k, v in P.LARGE.items()}
with sync_playwright() as pw:
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox'])
    def run(key, vid, block=None, shot=None):
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.route(re.compile(r'.*/index\.html.*'), hooked)
        if block: pg.route(re.compile(block), lambda route: route.abort())
        pg.goto('%s/%s/index.html?ev=all&fr=quiet&mr=0' % (base, PAGE[key[0]])); pg.wait_for_timeout(900); pg.mouse.click(4, 450); pg.wait_for_timeout(300)
        found = pg.evaluate("(v)=>{var T=window.__T,pl=null;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0)pl=k}"
                            "if(!pl)return false;T.startVid(T.PBY[pl],v,'ev');return true}", vid)
        pg.wait_for_timeout(3500)
        r = pg.evaluate("(k)=>{var a=document.getElementById('sceneA');return {drawn:window.__drawn,err:window.__errs,fail:Object.keys(__T.ARTFAIL),art:!!a&&!a.hidden,vid:__T.G.scene&&__T.G.scene.vid,png:__T.SP[k]&&__T.SP[k].png,pcx:__T.SP[k]&&__T.SP[k].pcx,pby:__T.SP[k]&&__T.SP[k].pby}}", key)
        r['found'] = found
        if shot and SHOTS:
            os.makedirs(SHOTS, exist_ok=True)
            d = pg.evaluate("(c)=>document.getElementById(c).toDataURL('image/png')", 'sceneA' if r['art'] else 'scene')
            open(os.path.join(SHOTS, shot + '.png'), 'wb').write(base64.b64decode(d.split(',')[1]))
        ctx.close(); return r
    shown = []
    for key, vid in SC:
        r = run(key, vid, shot=key)
        if key in LARGE:   # アテネ・ローマ: 実写背景に大きい版
            ok = r['found'] and r['vid'] == vid and r['art'] and all(r['drawn'].get(n) == 'sceneA' for n in LARGE[key]) and not r['err'] and not r['fail']
            chk('C %s(%s): 実写背景に PNG(%s)で表示・エラー0・読み込み失敗0' % (key, vid, LARGE[key][0]), ok, '' if ok else r)
        else:              # ロヴァニエミ: コード描画の背景に小さい版
            ok = r['found'] and r['vid'] == vid and not r['art'] and r['drawn'].get('n144-' + key) == 'scene' and not r['err'] and not r['fail']
            chk('C %s(%s): コード描画の画面に PNG(n144-%s)で表示・エラー0・読み込み失敗0' % (key, vid, key), ok, '' if ok else r)
        if ok: shown.append(key)
        chk('F %s: SP.%s.png=n144-%s・足もと pcx=228 pby=147(今までのまま)' % (key, key, key), r['png'] == 'n144-' + key and r['pcx'] == 228 and r['pby'] == 147, (r['png'], r['pcx'], r['pby']))
    chk('C 25人中 %d人が表示(残り4人は実画の場面へ)' % len(shown), len(shown) == 25)
    for key, vid in SC:
        if key in LARGE:
            r = run(key, vid, block=r'.*/npc/n144h\d+-.*', shot='fb1_' + key)
            first = [k for k, v in SC if v == vid][0]   # 2人が出る場面(アテネ・ローマ)では、コード描画に出るのは最初に話す人
            ok = not r['art'] and r['drawn'].get('n144-' + first) == 'scene' and not r['err']
            chk('E1 %s: 大きい絵が読めない→コード描画+25pxの絵・エラー0' % key, ok, '' if ok else r)
        r = run(key, vid, block=r'.*/npc/n144.*', shot='fb2_' + key)
        ok = not r['art'] and not r['drawn'] and not r['err'] and r['vid'] == vid
        chk('E2 %s: どちらも読めない→ドット絵・エラー0' % key, ok, '' if ok else r)
    br.close()
# F. 配置の値(art.js の people の足もと x・by・影の幅)が、差し替え前(タスク141時点の main)と同じ
new = open(os.path.join(ROOT, 'tour-src/art.js'), encoding='utf-8').read()
OLD = [('n144h56-a_tout', 1040, 890, 90), ('n144h56-a_driver', 1250, 850, 70), ('n144h56-m_tout', 1040, 890, 90), ('n144h56-m_info', 1250, 880, 70),
       ('n144h56-m_rank', 1040, 890, 70), ('n144h56-m_driver', 1250, 880, 70), ('n144h52-m_pax', 1290, 905, 79), ('n144h54-m_cond', 1410, 905, 80)]
okp = True
for n, x, by, sw in OLD:
    b = re.findall(r"\{id:'\w+',n:'%s',x:(\d+),by:(\d+),sw:(\d+)\}" % n, new)
    if b != [(str(x), str(by), str(sw))]: okp = False; print('   ', n, b, (x, by, sw))
chk('F アテネ・ローマ8人の足もと(x・by・影の幅)は差し替え前と同じ', okp)
print('NG: %d' % len(bad) if bad else 'ALL OK'); sys.exit(1 if bad else 0)

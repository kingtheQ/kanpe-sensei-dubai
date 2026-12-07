"""タスク150(ホノルルのスタッフ10人=バッチ7)の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_npc150.py [--shots DIR]
A. 素材: 元絵(tour-src/art/npc150-src)→ 切り抜き+3ゾーン整形+NEAREST縮小の結果が、出力の絵と画素まで一致
B. 頭px・頭身: 小は25px(キングの頭24pxの1.04倍)、大は差し替え前の汎用の絵の頭の高さ。整形後はどの1人も約1.9頭身(1.85〜1.95)。頭(上端〜あご)は整形前と画素まで一致(無加工)
C. 表示: 10人全員が対象の場面で PNG(n150h…)として描かれる・エラーなし・読み込み失敗なし
D. 性別: 絵の登録が指示書の表と一致。声の性別とも一致(h_bagst だけは既知の食い違い=絵は女性・声は男で据え置き。落とさない)。声は変更前と同じ
E. 予備: 大きい絵が読めない → コード描画+25pxの絵。両方読めない → ドット絵。どちらもエラーなし
F. 他の国の同じ汎用の絵は差し替えていない(n150 が他の場面に出ない)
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
import prep_npc150 as P, data, voice_data as V, speaker_gender as SG
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
TABLE = dict(x.split(':') for x in 'h_agri:m h_bagst:f h_lei:f h_bus:m h_ice:m h_shop:f h_front:f h_board:f h_ticket:m h_tsa:f'.split())
HOLD = {'hnl:h_bagst': ('f', 'm')}   # 既知の食い違い: 絵は女性・声は男のまま据え置き(PMの判断待ち。落とさない)
chk('A0 対象は10人', len(TABLE) == 10, len(TABLE))
# ---- A・B ----
jobs = list(P.jobs()); shp = {}
okA, okB, okH = [], [], []
for key, target, name in jobs:
    if key not in shp: shp[key] = P.shaped(key)
    out, chin = shp[key][0], shp[key][1]
    exp = P.scaled(out, chin, target)
    got = Image.open(os.path.join(NPC, name + '.png')).convert('RGBA')
    if not (got.size == exp.size and np.array_equal(np.array(got), np.array(exp))): okA.append(name)
    head_px = chin * got.height / out.height   # 出力の絵の高さ ÷ 整形後の高さ × 頭(あごまで)の画素 = 出力での頭の高さ
    if abs(head_px - target) > 1.0: okB.append((name, round(head_px, 2), target))
chk('A 出力%d点が、元絵の切り抜き+3ゾーン整形+NEAREST縮小と画素一致' % len(jobs), not okA, okA)
chk('B 頭pxの実測が基準±1px(%d点)' % len(jobs), not okB, okB)
heads = {k: round(shp[k][5], 3) for k in P.KEYS}
chk('B 整形後の頭身は10人とも1.85〜1.95(実測 %.2f〜%.2f)' % (min(heads.values()), max(heads.values())), all(1.85 <= v <= 1.95 for v in heads.values()), heads)
for k in P.KEYS:
    im, chin = P.cutout(k)
    if not np.array_equal(np.array(im.crop((0, 0, im.width, chin))), np.array(shp[k][0].crop((0, 0, im.width, chin)))): okH.append(k)
chk('B 頭(上端〜あご)は整形前と画素まで一致(無加工)', not okH, okH)
chk('B 小さい版は10人・頭25px(キングの頭24pxの%.2f倍)' % (25 / 24), len([1 for k, t, n in jobs if t == P.SMALL]) == 10 and P.SMALL == 25)
# タスク138の基準: 相手の頭 = キングの頭の 1.0〜1.1 倍。ホノルルの9人はキングの後ろ姿 hall-king-back(頭54px)の場面、ホテルのフロントだけ大きい後ろ姿 tk-king-back(頭108px)の場面
KING = {k: (108 if k == 'h_front' else 54) for k in P.KEYS}
rat = {k: round(P.LARGE[k] / KING[k], 3) for k in P.KEYS}
chk('B 大きい版の頭px ÷ キングの頭 = 1.0〜1.1(10人。実測 %.3f〜%.3f)' % (min(rat.values()), max(rat.values())), all(1.0 <= v <= 1.1 for v in rat.values()), rat)
# ---- D ----
payload, rep = V.azv_payload(data.D, V.load_order()); vg = V.voice_gender_map(V.parse_table())
R = dict((r['key'], r) for r in rep)
mis, known = [], []
for k, g in TABLE.items():
    sk = 'hnl:' + k
    r = R.get(sk)
    ok_art = SG.gender_of(sk) and SG.gender_of(sk)[0] == g and k in SG.SPEAKER_ART.get(sk, '')
    vgn = vg.get(r['voice']) if r and r['voice'] else None
    if not ok_art or not vgn: mis.append((sk, SG.gender_of(sk), r and r['voice'])); continue
    if vgn != g:
        if HOLD.get(sk) == (g, vgn): known.append((sk, '絵', g, '声', vgn, r['voice']))
        else: mis.append((sk, g, vgn))
chk('D 10人の性別: 指示書の表 = 絵の登録(h_bagst は表どおり女性)。声の性別とも一致(既知の食い違いを除く)', not mis, mis[:4])
chk('D 声の性別との食い違いは、既知の h_bagst だけ(絵=女・声=男で据え置き)', [x[0] for x in known] == ['hnl:h_bagst'], known)
chk('D h_bagst の声は変更前と同じ(en-US-BrandonNeural・rate1.00)', R['hnl:h_bagst']['voice'] == 'en-US-BrandonNeural' and R['hnl:h_bagst']['rate'] == 1.0, R['hnl:h_bagst']['voice'])
chk('D h_bagst の根拠(声の性別を決めた根拠 g)ではなく絵の登録は n・メモは指示書150の表', SG.SPRITE_GENDER['n150-h_bagst'] == ('f', 'n', '指示書150の表'))
mis2 = [n for k, t, n in jobs if SG.SPRITE_GENDER.get(n, ('',))[0] != TABLE[k] or SG.SPRITE_GENDER[n][1:] != ('n', '指示書150の表')]
chk('D 絵%d点すべてが SPRITE_GENDER に表の性別・根拠 n・メモ「指示書150の表」で登録' % len(jobs), not mis2, mis2)
# ---- C・E・F ----
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,startVid:startVid,ARTFAIL:ARTFAIL,SP:SP};" + HOOK, 1))
INIT = ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "window.__drawn={};(function(){var o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(i){"
        "if(i&&i.src){var m=i.src.match(/npc\\/(n150[^\\/]*)\\.png/);if(m)window.__drawn[m[1]]=this.canvas.id}return o.apply(this,arguments)}})();"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
SC = [('h_agri', 'hnl_form1'), ('h_bagst', 'hnl_bag1'), ('h_lei', 'hnl_lei1'), ('h_bus', 'hnl_trolley1'), ('h_ice', 'hnl_cafe1'), ('h_shop', 'hnl_shop1'),
      ('h_front', 'hnl_hotel1'), ('h_board', 'hnl_dep_board1'), ('h_ticket', 'hnl_dep_ticket1'), ('h_tsa', 'hnl_dep_gate1')]
chk('C0 確認する場面は10人ぶん', sorted(k for k, v in SC) == sorted(TABLE))
with sync_playwright() as pw:
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox'])
    def run(vid, block=None, shot=None):
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.route(re.compile(r'.*/index\.html.*'), hooked)
        if block: pg.route(re.compile(block), lambda route: route.abort())
        page = {'hnl_': 'tour/honolulu', 'doh_': 'tour/doha', 'lis_': 'tour/lisbon', 'ath_': 'tour/athens'}.get(vid[:4], 'tour')
        pg.goto('%s/%s/index.html?ev=all&fr=quiet&mr=0' % (base, page)); pg.wait_for_timeout(900); pg.mouse.click(4, 450); pg.wait_for_timeout(300)
        found = pg.evaluate("(v)=>{var T=window.__T,pl=null;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0)pl=k}"
                            "if(!pl&&v.indexOf('ticket_')===0)pl=Object.keys(T.PBY)[0];if(!pl)return false;T.startVid(T.PBY[pl],v,'ev');return true}", vid)
        pg.wait_for_timeout(3500)
        r = pg.evaluate("()=>{var a=document.getElementById('sceneA');return {drawn:window.__drawn,err:window.__errs,fail:Object.keys(__T.ARTFAIL),art:!!a&&!a.hidden,vid:__T.G.scene&&__T.G.scene.vid}}")
        r['found'] = found
        if shot and SHOTS:
            os.makedirs(SHOTS, exist_ok=True)
            d = pg.evaluate("(c)=>document.getElementById(c).toDataURL('image/png')", 'sceneA' if r['art'] else 'scene')
            open(os.path.join(SHOTS, shot + '.png'), 'wb').write(base64.b64decode(d.split(',')[1]))
        ctx.close(); return r
    shown = []
    for key, vid in SC:
        r = run(vid, shot=key)
        names = [n for n in r['drawn'] if re.match(r'n150h\d+-%s$' % key, n)]
        ok = r['found'] and r['vid'] == vid and r['art'] and bool(names) and not r['err'] and not r['fail']
        if ok: shown.append(key)
        chk('C %s(%s): PNGで表示・エラー0・読み込み失敗0' % (key, vid), ok, names if ok else r)
    chk('C 10人中 %d人が表示' % len(shown), len(shown) == 10)
    for key, vid in SC:
        r = run(vid, block=r'.*/npc/n150h\d+-.*', shot='fb1_' + key)
        ok = not r['art'] and r['drawn'].get('n150-' + key) == 'scene' and not r['err']
        chk('E1 %s: 大きい絵が読めない→コード描画+25pxの絵・エラー0' % key, ok, '' if ok else r)
        r = run(vid, block=r'.*/npc/n150.*', shot='fb2_' + key)
        ok = not r['art'] and not r['drawn'] and not r['err'] and r['vid'] == vid
        chk('E2 %s: どちらも読めない→ドット絵・エラー0' % key, ok, '' if ok else r)
    # F. 他の国で同じ汎用の絵を使う場面には、n150 が出ない(ホノルルの10場面だけが対象)
    other = [('nbo_immig1', ''), ('doh_immig1', ''), ('lis_immig1', ''), ('ath_immig1', '')]
    for vid, pg_ in other:
        r = run(vid)
        ok = r['found'] and not [n for n in r['drawn'] if n.startswith('n150')] and not r['err']
        chk('F %s(別の国)に n150 の絵は出ない' % vid, ok, '' if ok else r)
    br.close()
print('NG: %d' % len(bad) if bad else 'ALL OK'); sys.exit(1 if bad else 0)

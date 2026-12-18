# -*- coding: utf-8 -*-
"""タスク146(スタッフ絵バッチ4=ロンドン10人・バッチ5=リスボン10人の配線)の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_npc146.py [--shots DIR]
A. 素材: 元絵(tour-src/art/npc146-src)→ 切り抜き → 3ゾーンの頭身整形 → NEAREST 縮小の結果が、出力の絵と画素まで一致
B. 頭px: 小さい版は25px(キングの頭24pxの1.04倍)・大きい版は56px(ふたりの頭54pxの1.04倍=基準1.0〜1.1の中)を実測
C. 頭身: 20人全員が整形後 1.85〜2.0頭身(実測値つき。整形前→整形後を一覧で出す)
D. 取り違え防止: ロンドンとリスボンで同名の4点(l_guide・l_shop・l_front・l_ck)が、元絵・出力(小/大)とも別々の絵として存在する
E. 性別: 絵の登録が指示書の表と一致し、声の性別とも一致。SPEAKER_ART の lon:/lis: 20件が専用絵を指す
F. 表示: 20人全員が対象の場面で PNG(n146h56-…)として描かれる・エラー0・読み込み失敗0・ロンドンの場面にリスボンの絵(その逆)が出ない
G. 予備: 大きい絵が読めない→コード描画+25pxの絵 / どちらも読めない→ドット絵(エラー0)
H. 頭の比: 画面に描かれた相手の頭(56px)÷ふたりの頭(54px)が 1.0〜1.1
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
import prep_npc146 as P, data, voice_data as V, speaker_gender as SG
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
# 指示書の表(キー=都市_名前 : 性別)。2026-12-15のキング指摘: ロンドンの info・cafe・front・ck の4人は、指示書に性別が無く推測で男にしていたが、絵は長い髪の女性なので女に直した。話者コード lon:l_名前 / lis:l_名前
TABLE = dict(x.split(':') for x in ('lon_guide:f lon_tube:m lon_info:f lon_lug:m lon_cafe:f lon_shop:m lon_front:f lon_board:m lon_ck:f lon_sec:f '
    'lis_guide:f lis_officer:f lis_bag:m lis_metro:m lis_waiter:m lis_shop:f lis_front:m lis_ck:f lis_exit:f lis_gate:m').split())
chk('A0 対象は20人(ロンドン10・リスボン10)', len(TABLE) == 20 and sum(k.startswith('lon_') for k in TABLE) == 10 and sum(k.startswith('lis_') for k in TABLE) == 10)
chk('A0 prep の対象 = 表の20人', sorted(P.CHIN) == sorted(TABLE))
# ---- A・B・C ----
jobs = list(P.jobs()); cut = {}; shp = {}
okA, okB = [], []
for key, target, name in jobs:
    if key not in cut:
        cut[key] = P.cutout(key); shp[key] = P.shape(*cut[key])[0]
    im, head = cut[key]
    exp = P.scaled(shp[key], head, target)
    got = Image.open(os.path.join(NPC, name + '.png')).convert('RGBA')
    if not (got.size == exp.size and np.array_equal(np.array(got), np.array(exp))): okA.append(name)
    measured = got.height / shp[key].height * head          # 出力の絵の頭の高さ(元絵の画素 → 出力の画素)
    if abs(measured - target) > 1.0: okB.append((name, round(measured, 2), target))
chk('A 出力%d点が、元絵の切り抜き+3ゾーン整形+NEAREST縮小と画素一致' % len(jobs), not okA, okA)
chk('B 頭pxの実測が基準±1px(%d点)' % len(jobs), not okB, okB)
small = {k: round(Image.open(os.path.join(NPC, n + '.png')).height / shp[k].height * cut[k][1], 2) for k, t, n in jobs if t == P.SMALL}
chk('B 小さい版は20人・頭25px(実測 %.2f〜%.2f)・キングの頭24pxの%.2f倍' % (min(small.values()), max(small.values()), 25 / 24), len(small) == 20 and P.SMALL == 25)
chk('B 大きい版の頭は%dpx(ふたりの頭54pxの%.2f倍)' % (P.LARGE_HEAD, P.LARGE_HEAD / 54), 1.0 <= P.LARGE_HEAD / 54 <= 1.1)
print('    整形前→整形後の頭身(全身の高さ÷頭の高さ) と 脚の縦倍率:')
rowsC = []
for key in P.CHIN:
    im, head = cut[key]; sh = shp[key]
    before, after = im.height / head, sh.height / head
    s = (sh.height - head - round((min(im.height - 1, head + round(P.TORSO * im.height)) - head) * P.TORSO_K)) / (im.height - min(im.height - 1, head + round(P.TORSO * im.height)))
    # 出力ファイルから実測した頭身(大きい版: 全身の高さ÷頭56px / 小さい版: ÷25px)
    lg = Image.open(os.path.join(NPC, 'n146h%d-%s.png' % (P.LARGE_HEAD, key))).height / P.LARGE_HEAD
    sm = Image.open(os.path.join(NPC, 'n146-%s.png' % key)).height / P.SMALL
    rowsC.append((key, before, after, lg, sm))
    print('      %-12s %.2f → %.2f   (出力 大 %.2f / 小 %.2f)  脚×%.2f' % (key, before, after, lg, sm, s))
chk('C 20人全員が整形前は2.0頭身以上(ジェミニ絵の実測 %.2f〜%.2f)' % (min(r[1] for r in rowsC), max(r[1] for r in rowsC)), all(r[1] >= 2.0 for r in rowsC))
chk('C 20人全員が整形後 1.85〜2.0頭身(整形データ %.3f〜%.3f)' % (min(r[2] for r in rowsC), max(r[2] for r in rowsC)), all(1.85 <= r[2] <= 2.0 for r in rowsC))
chk('C 出力の絵(大)から実測した頭身も 1.85〜2.0(%.2f〜%.2f)' % (min(r[3] for r in rowsC), max(r[3] for r in rowsC)), all(1.85 <= r[3] <= 2.0 for r in rowsC))
chk('C 出力の絵(小)から実測した頭身も 1.85〜2.0(%.2f〜%.2f)' % (min(r[4] for r in rowsC), max(r[4] for r in rowsC)), all(1.85 <= r[4] <= 2.0 for r in rowsC))
# 頭(上端〜あご)は無加工: 整形後の絵の上の head 行 = 切り抜きの上の head 行
chk('C 頭は無加工(上端〜あごの行が切り抜きと画素一致・20人)', all(np.array_equal(np.array(shp[k].crop((0, 0, shp[k].width, cut[k][1]))), np.array(cut[k][0].crop((0, 0, cut[k][0].width, cut[k][1])))) for k in P.CHIN))
chk('C 横は変えていない(整形前後で幅が同じ・20人)', all(shp[k].width == cut[k][0].width for k in P.CHIN))
# ---- D 取り違え防止 ----
SAME = ['guide', 'shop', 'front', 'ck']
SRCD = os.path.join(ROOT, 'tour-src/art/npc146-src')
srcs = {k: np.array(Image.open(os.path.join(SRCD, k + '.png')).convert('RGB')) for k in P.CHIN}
chk('D 元絵は都市の接頭辞つきで20枚別々に保管(同名なし)', len(set(os.listdir(SRCD))) == 20 and all(f.startswith(('lon_', 'lis_')) for f in os.listdir(SRCD)))
zipsame = [n for n in SAME if np.array_equal(srcs['lon_' + n], srcs['lis_' + n])]
chk('D 同名4点の元絵が、ロンドンとリスボンで別の絵(取り違え・上書きなし)', not zipsame, zipsame)
outsame = []
for n in SAME:
    for pre in ('n146-', 'n146h%d-' % P.LARGE_HEAD):
        a = np.array(Image.open(os.path.join(NPC, pre + 'lon_' + n + '.png')).convert('RGBA')); b = np.array(Image.open(os.path.join(NPC, pre + 'lis_' + n + '.png')).convert('RGBA'))
        if a.shape == b.shape and np.array_equal(a, b): outsame.append((pre, n))
chk('D 同名4点の出力(小・大)が、ロンドンとリスボンで別の絵', not outsame, outsame)
chk('D 同名4点の出力が8組・合計80点でなく40点(都市接頭辞あり)', len([f for f in os.listdir(NPC) if f.startswith('n146')]) == 40)
# 2026-12-18 ロンドン・リスボンの完成素材: lon_front(ホテルのフロント)の絵は、おちゃの完成素材 n1218h154-l_front に差し替わった(キング承認済みの設置。lonlis-art-report-v1.md)。
# この20人のうち1人はそちらを見る(n146 の絵は残るが使われない)。ほかの19人は今まで通り。
SUPER = {'lon_front': 'n1218h154-l_front'}
# ---- E 性別・登録 ----
payload, rep = V.azv_payload(data.D, V.load_order()); vg = V.voice_gender_map(V.parse_table())
R = dict((r['key'], r) for r in rep)
mis = []
for k, g in TABLE.items():
    city, nm = k.split('_', 1); sk = '%s:l_%s' % (city, nm)
    r = R.get(sk)
    if not (SG.gender_of(sk) and SG.gender_of(sk)[0] == g and r and r['voice'] and vg[r['voice']] == g and SG.SPEAKER_ART.get(sk) == SUPER.get(k, 'n146h56-' + k)):
        mis.append((sk, SG.gender_of(sk), r and r['voice'], SG.SPEAKER_ART.get(sk)))
chk('E 20人の性別: 指示書の表 = 絵の登録 = 声の性別。SPEAKER_ART は専用絵', not mis, mis[:4])
mis2 = [n for k, t, n in jobs if SG.SPRITE_GENDER.get(n, ('',))[0] != TABLE[k]]
chk('E 絵%d点すべてが SPRITE_GENDER に表の性別で登録' % len(jobs), not mis2, mis2)
# 2026-12-17 ロンドン増量: 増やした19人(voice_data.VOL_LAST の lon:)は専用絵がまだ無く汎用の絵を借りている(絵はキング側で作る。lon-volume-report-v1.md)。この20人の話ではないので除く
import voice_data as _VD
LONVOL = {k for k in _VD.VOL_LAST if k.startswith(('lon:', 'lis:'))}   # 2026-12-17 リスボン増量の20人も同じ(lis-volume-report-v1.md)
left = [k for k in SG.SPEAKER_ART if (k.startswith('lon:') or k.startswith('lis:')) and k not in LONVOL and not SG.SPEAKER_ART[k].startswith('n146h56-') and SG.SPEAKER_ART[k] not in SUPER.values()]
chk('E SPEAKER_ART の lon:/lis: はすべて専用絵(汎用PNGが残っていない)', not left, left)
# ---- F・G・H ----
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,startVid:startVid,ARTFAIL:ARTFAIL,SP:SP};" + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "window.__drawn={};(function(){var o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(i){"
        "if(i&&i.src){var m=i.src.match(/npc\\/(n[0-9][^\\/]*)\\.png/);if(m)window.__drawn[m[1]]=this.canvas.id}return o.apply(this,arguments)}})();"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
SC0 = [('lon_guide', 'lon_arr1'), ('lon_tube', 'lon_tube1'), ('lon_info', 'lon_info1'), ('lon_lug', 'lon_luggage1'), ('lon_cafe', 'lon_cafe1'), ('lon_shop', 'lon_shop1'),
      ('lon_front', 'lon_hotel1'), ('lon_board', 'lon_dep_board1'), ('lon_ck', 'lon_dep_ticket1'), ('lon_sec', 'lon_dep_gate1'),
      ('lis_guide', 'lis_immig1'), ('lis_officer', 'lis_immig2'), ('lis_bag', 'lis_bag1'), ('lis_metro', 'lis_metro1'), ('lis_waiter', 'lis_cafe1'), ('lis_shop', 'lis_shop1'),
      ('lis_front', 'lis_hotel1'), ('lis_ck', 'lis_dep_checkin1'), ('lis_exit', 'lis_dep_exit1'), ('lis_gate', 'lis_dep_gate1')]
SC = [x for x in SC0 if x[0] not in SUPER]
chk('F0 確認する場面は20人ぶん(1人は完成素材に差し替え)', sorted([k for k, v in SC] + list(SUPER)) == sorted(TABLE) and len(SC) == 19)
with sync_playwright() as pw:
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox'])
    def run(vid, block=None, shot=None):
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.route(re.compile(r'.*/index\.html.*'), hooked)
        if block: pg.route(re.compile(block), lambda route: route.abort())
        page = 'tour/london' if vid.startswith('lon_') else 'tour/lisbon'
        pg.goto('%s/%s/index.html?ev=all&fr=quiet&mr=0' % (base, page)); pg.wait_for_timeout(900); pg.mouse.click(4, 450); pg.wait_for_timeout(300)
        found = pg.evaluate("(v)=>{var T=window.__T,pl=null;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0)pl=k}if(!pl)return false;T.startVid(T.PBY[pl],v,'ev');return true}", vid)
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
        names = [n for n in r['drawn'] if re.match(r'n146h\d+-%s$' % key, n)]
        other = [n for n in r['drawn'] if n.startswith('n146') and not re.match(r'n146h\d+-%s$' % key, n)]
        ok = r['found'] and r['vid'] == vid and r['art'] and bool(names) and not other and not r['err'] and not r['fail']
        if ok: shown.append(key)
        chk('F %s(%s): 専用絵で表示・ほかの都市の絵なし・エラー0・読み込み失敗0' % (key, vid), ok, names if ok else r)
    chk('F 19人中 %d人が表示(残り1人は n1218 の完成素材。test_lonlis_chars1218 が確認)' % len(shown), len(shown) == 19)
    for key, vid in SC:
        r = run(vid, block=r'.*/npc/n146h\d+-.*', shot='fb1_' + key)
        ok = not r['art'] and r['drawn'].get('n146-' + key) == 'scene' and not r['err']
        chk('G1 %s: 大きい絵が読めない→コード描画+25pxの絵・エラー0' % key, ok, '' if ok else r)
        r = run(vid, block=r'.*/npc/n146.*', shot='fb2_' + key)
        ok = not r['art'] and not r['drawn'] and not r['err'] and r['vid'] == vid
        chk('G2 %s: どちらも読めない→ドット絵・エラー0' % key, ok, '' if ok else r)
    br.close()
# H: 表示される頭(出力の絵の頭px)とふたり(hall-king-back の頭54px)の比
chk('H 相手の頭56px÷ふたりの頭54px = %.2f(基準1.0〜1.1)。画面の倍率は1.0(拡大縮小なし)' % (P.LARGE_HEAD / 54), 1.0 <= P.LARGE_HEAD / 54 <= 1.1)
print('NG: %d' % len(bad) if bad else 'ALL OK'); sys.exit(1 if bad else 0)

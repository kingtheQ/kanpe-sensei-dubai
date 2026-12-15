# -*- coding: utf-8 -*-
"""タスク142の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_task142.py
(a) 基準外だった24場面の止まった状態の頭の比(相手÷キング)が 0.98〜1.12 (測定値を表示)
(b) 歩いて入る28場面の、歩行中の頭px(直す前→後)。キング・ルルの頭が約140px、相手との比が 0.98〜1.12
(c) 止まった状態のキングの頭が100px未満だった143場面: そろえた129場面は頭≥100px、そろえなかった14場面は一覧どおり(増減したら失敗)
(d) doh_sim2 の相手がコードの人形でなく正式な絵(t2-woman-hijab-front)で、頭の比が 1.0〜1.1
測り方: 画面に描かれた縮尺 × 素材の頭の高さ(タスク138と同じ)。マイク・実機の見え方は確認できない。"""
import os, sys, re, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '', flush=True)
    if not ok: bad.append(name)
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,PBY:PBY,startVid:startVid,ART:(typeof ART!=='undefined'?ART:null),aid:(typeof artIdFor==='function'?artIdFor:null)};"
def route(r):
    x = r.fetch(); r.fulfill(response=x, body=x.text().replace(HOOK, EXPOSE + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
 "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
 "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
 "window.__rec=[];function FR(){this.start=function(){window.__rec.push(this)};this.stop=function(){};this.abort=this.stop}"
 "window.SpeechRecognition=FR;window.webkitSpeechRecognition=FR;"
 "window.__dr=null;(function(){var o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(im){"
 "if(window.__dr&&this.canvas.width===1536&&im.src){var a=arguments,n=im.src.split('/').pop().replace('.png',''),k=a.length==9?a[7]/a[3]:(a.length==5?a[3]/im.naturalWidth:1);"
 "if(!window.__dr[n])window.__dr[n]={k:k,w:im.naturalWidth,h:im.naturalHeight}}return o.apply(this,arguments)}})();")
# 素材の頭px(帽子の上端〜あご。後ろ向きはえりまで)。丸ごと頭のhexit-officerは 117
KING = {'room-king-idle': 140, 'room-king-walk-a': 102, 'room-king-walk-b': 102, 'tk-king-back': 108, 'hall-king-back': 54, 'wide-king-idle': 70,
        'wide-king-walk-a': 51, 'wide-king-walk-b': 51}
NPC = {'o-front-officer-blue': 54, 'o-front-officer-green-1': 58, 'o-front-officer-green-2': 58, 'o2-front-officer-blue': 118, 'o-front-woman-blonde-suit': 112, 'o-front-woman-blonde-coat': 112,
       'hexit-officer': 117, 'ca-front-274': 114, 't-man-dashiki-sit-front': 85, 't2-woman-hijab-front': 110}
def nhead(n):
    m = re.match(r'n139h(\d+)-', n)
    if m: return int(m.group(1))
    if n.startswith('n131-'): return 70
    return NPC.get(n)
def drawn(pg):
    pg.evaluate('()=>{window.__dr={}}'); pg.wait_for_timeout(250); return pg.evaluate('window.__dr')
def openp(br, page):
    ctx = br.new_context(viewport={'width': 390, 'height': 750}); ctx.add_init_script(INIT); pg = ctx.new_page()
    pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort()); pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), route)
    pg.goto('%s/tour/%sindex.html?ev=all&fr=quiet&mr=0' % (BASE, page + '/' if page else '')); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(500); pg.mouse.click(4, 375)
    return ctx, pg
def start(pg, vid, walk):
    pg.evaluate("(v)=>{var T=__T;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0){T.startVid(T.PBY[k],v,'ev');return}}}", vid)
    pg.wait_for_timeout(250)
    pg.evaluate('()=>{__T.G.scene.artT0=%s}' % ('null' if walk else '-100')); pg.wait_for_timeout(600 if walk else 450)
    d = drawn(pg)
    info = pg.evaluate("()=>{var S=__T.G.scene,id=__T.aid?__T.aid(S):null,c=id&&__T.ART?__T.ART[id]:null;return {id:id,px:c&&c.npc?c.npc.px:null,big2:c?c.big2:null}}")
    return d, info
def king_head(d):
    for n in KING:
        if n in d: return KING[n] * d[n]['k'], n
    return None, None
def npc_heads(d, info):
    out = {n: nhead(n) * x['k'] for n, x in d.items() if nhead(n) and n not in KING}
    if not out and info.get('px'): out = {'dot-doll': 6 * info['px'] * (2 if info.get('big2') else 1)}   # ドット人形は 6行×px
    return out
# ---- 直す前の値(タスク142着手前のmainで同じ測り方をした実測。キングの頭px, 相手の頭px)
WALK_BEFORE = {'nbo_sim1': (51, 56), 'nbo_sim2': (51, 56), 'nbo_taxi1': (51, 56), 'nbo_taxi2': (51, 56), 'doh_sim1': (51, 74), 'doh_taxi': (51, 74), 'doh_metro': (51, 72),
    'doh_city_t2': (51, 70), 'doh_city_t1': (51, 70), 'doh_city_t3': (51, 54), 'doh_city_h2': (51, 70), 'doh_city_s1': (51, 70), 'doh_city_s2': (51, 70), 'doh_city_s3': (51, 54),
    'doh_city_r1': (51, 70), 'doh_city_r2': (51, 72), 'doh_city_r3': (51, 70), 'doh_city_h3': (51, 72), 'doh_city_c1': (51, 54), 'doh_city_c2': (51, 70), 'doh_city_c3': (51, 70),
    'doh_dep_checkin': (51, 72), 'doh_dep_bear': (51, 72), 'doh_dep_train': (51, 72), 'doh_dep_orchard': (51, 70), 'doh_dep_lounge': (51, 72), 'doh_dep_gate': (51, 72), 'doh_dep_plane': (51, 72)}
# (a) 24場面(タスク225で羽田の出国審査 hnd_exit は係官の絵を外したので外した。いまは23場面): 直す前のキングの頭・相手÷キング(頭の測り直しで ath/rom/hnd_exit の hexit-officer は頭117に訂正)と、判定する相手の絵
S24 = {'ath_checkin1': (54, 2.17, ['hexit-officer']), 'ath_immig1': (54, 2.17, ['hexit-officer']), 'rom_bag1': (54, 2.17, ['hexit-officer']), 'rom_dep_ticket1': (54, 2.17, ['hexit-officer']),
    'doh_city_c1': (70, 0.77, ['dot-doll']), 'doh_city_s3': (70, 0.77, ['t2-man-thobe-front']), 'doh_city_t3': (70, 0.77, ['t2-man-thobe-front']),   # タスク243: s3・t3 の相手は点の人形から正式な絵に
    'doh_city_h1': (140, 0.80, ['o-front-woman-blonde-suit']), 'doh_city_h4': (140, 0.80, ['o-front-woman-blonde-suit']),
    'doh_dep_passport': (70, 0.72, ['o-front-officer-blue']), 'doh_immig1': (70, 0.74, ['n139h52-d_officer']), 'doh_immig2': (70, 0.74, ['n139h52-d_officer2']),
    'hnd_plane_ow': (141, 0.81, ['ca-front-274']), 'hnd_plane_star': (141, 0.81, ['ca-front-274']),
    'nbo_immig1': (70, 0.80, ['n139h56-officer']), 'nbo_immig2': (70, 0.80, ['n139h56-officer2']), 'nbo_lounge2': (108, 0.79, ['t-man-dashiki-sit-front']),
    'nbo_plane1': (141, 0.81, ['n139h114-qr_crew']), 'nbo_plane2': (141, 0.81, ['n139h114-qr_crew2']), 'nbo_sim1': (70, 0.80, ['n139h56-sim_staff']),
    'nbo_sim2': (70, 0.80, ['n139h56-sim_staff2']), 'nbo_taxi1': (70, 0.80, ['n139h56-taxi_staff']), 'nbo_taxi2': (70, 0.80, ['n139h56-driver'])}
# (c) そろえなかった14場面(止まった状態のキングの頭が100px未満のまま)
NOT_ALIGNED = {'nbo_immig1', 'nbo_immig2', 'nbo_bag1', 'nbo_bag2', 'sage_1', 'sage_2', 'sage_3', 'hnd_gate_ow', 'hnd_gate_star', 'hnd_board_ow', 'hnd_board_star', 'hnd_return', 'ath_immig2'}   # タスク159: lon_hotel1 は他都市のフロントと同じ大きさにそろえたので一覧から外した(13場面)
PAGES = ['', 'doha', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok', 'rovaniemi']
idle = {}; walkd = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for page in PAGES:
        ctx, pg = openp(br, page)
        vids = [x for k, l in pg.evaluate("()=>{var r=[];for(var k in __T.PBY){var v=__T.PBY[k].v;if(v)r.push([k,v])}return r}") for x in l]
        for vid in vids:
            if vid in idle: continue
            try:
                d, info = start(pg, vid, False); kh, kn = king_head(d); idle[vid] = (kh, kn, d, info)
                if vid in WALK_BEFORE: walkd[vid] = start(pg, vid, True)
            except Exception as ex:
                idle[vid] = (None, None, {}, {'err': str(ex)[:80]})
        ctx.close()
    # ---- (a)
    print('---- (a) 基準外だった24場面: 止まった状態の頭の比(直す前 → 後)')
    for vid, (kb, rb, spk) in S24.items():
        kh, kn, d, info = idle[vid]
        hs = npc_heads(d, info)
        if kh is None: chk('a %s' % vid, False, 'キングの絵が出ていない'); continue
        rs = {n: round(hs[n] / kh, 2) for n in spk if n in hs}
        chk('a %s 頭の比 %.2f→%s (キング頭 %d→%d)' % (vid, rb, rs, kb, round(kh)), bool(rs) and all(.98 <= r <= 1.12 for r in rs.values()))
    # ---- (b)
    print('---- (b) 歩いて入る28場面: 歩行中の頭px(キング 直す前→後 / 相手÷キング 直す前→後)')
    for vid, (kb, nb) in WALK_BEFORE.items():
        d, info = walkd[vid]; kh, kn = king_head(d); hs = npc_heads(d, info)
        if kh is None or not hs: chk('b %s' % vid, False, '歩く絵が出ていない'); continue
        top = max(hs.values()); r = top / kh
        chk('b %s キング頭 %d→%d px / 相手÷キング %.2f→%.2f' % (vid, kb, round(kh), nb / kb, r), kh >= 130 and .98 <= r <= 1.12)
    # ---- (c)
    print('---- (c) 止まった状態のキングの頭が100px未満だった場面の一覧')
    sm = {v: x for v, x in idle.items() if x[0] is not None and x[0] < 100}
    chk('c 100px未満のまま残った場面 = 一覧の%d場面ちょうど' % len(NOT_ALIGNED), set(sm) == NOT_ALIGNED, sorted(set(sm) ^ NOT_ALIGNED) or len(sm))
    for v in sorted(sm): print('     そろえていない', v, '頭%dpx' % round(sm[v][0]), sm[v][1])
    big = [v for v, x in idle.items() if x[0] is not None and x[0] >= 100]
    chk('c そろえた場面の数(100px以上) ≥ 129', len(big) >= 129, len(big))
    # ---- (d)
    print('---- (d) doh_sim2 の相手')
    kh, kn, d, info = idle['doh_sim2']
    chk('d doh_sim2 の相手は正式な絵 t2-woman-hijab-front', 't2-woman-hijab-front' in d, sorted(n for n in d if 't2-' in n))
    if 't2-woman-hijab-front' in d:
        r = nhead('t2-woman-hijab-front') * d['t2-woman-hijab-front']['k'] / kh
        chk('d doh_sim2 相手÷キング=1.0〜1.1', .98 <= r <= 1.12, round(r, 3))
    src = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
    chk('d ART.dsim2 に絵(npcS)が入っている=コード人形を使わない', re.search(r"ART\.dsim2=\{[^\n]*npcS:\{d_sim2:'t2-woman-hijab-front'\}", src) is not None)
    br.close()
print('\n失敗', len(bad), bad)
sys.exit(1 if bad else 0)

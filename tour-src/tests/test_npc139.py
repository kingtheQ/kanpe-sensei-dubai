# -*- coding: utf-8 -*-
"""タスク139(スタッフ28人の正式な絵)の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_npc139.py [--shots DIR]
A. 素材: 元絵(tour-src/art/npc139-src)→ 切り抜き + NEAREST 縮小の結果が、出力の絵と画素まで一致
B. 頭px: 出力の絵の高さ ÷ 切り抜きの高さ × 元の頭px を実測。小さい版は25px(キングの頭24pxの1.04倍)、大きい版は差し替え前の絵の頭の高さ
C. 表示: 28人全員が対象の場面で PNG(n139h…)として描かれる・エラーなし・読み込み失敗なし
D. 性別: 絵の登録が指示書の表と一致し、声の性別とも一致
E. 予備: 大きい絵が読めない → コード描画+25pxの絵。両方読めない → ドット絵。どちらもエラーなし
F. 羽田の同じキーの人は差し替えていない
G. カフェ3人は下半身がカウンターに隠れる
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
import prep_npc139 as P, data, voice_data as V, speaker_gender as SG
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
TABLE = dict(x.split(':') for x in ('desk_star:f desk_ow:m officer:m officer2:f sec_n1:m sec_n2:f qr_checkin:f qr_checkin2:m qr_crew:f qr_crew2:f '
    'bag_staff2:f sim_staff:m sim_staff2:m cafe_staff:f cafe_staff3:f cafe_staff4:f duty_staff:m duty_staff2:f gate_agent:f gate_agent2:m lounge_staff:f '
    'taxi_staff:m driver:m d_officer:m d_officer2:f d_bag:m d_sim:f d_taxi:m').split())
SHARED = ['officer', 'sec_n1', 'qr_checkin', 'qr_crew', 'gate_agent', 'gate_agent2']
chk('A0 対象は28人', len(TABLE) == 28, len(TABLE))
# ---- A・B ----
jobs = list(P.jobs()); cut = {}
okA, okB = [], []
for key, target, name in jobs:
    if key not in cut: cut[key] = P.cutout(key)
    im, head = cut[key]
    exp = P.scaled(im, head, target)
    got = Image.open(os.path.join(NPC, name + '.png')).convert('RGBA')
    if not (got.size == exp.size and np.array_equal(np.array(got), np.array(exp))): okA.append(name)
    measured = got.height / im.height * head
    if abs(measured - target) > 1.0: okB.append((name, round(measured, 2), target))
chk('A 出力%d点が、元絵の切り抜き+NEAREST縮小と画素一致' % len(jobs), not okA, okA)
chk('B 頭pxの実測が基準±1px(%d点)' % len(jobs), not okB, okB)
small = {k: round(Image.open(os.path.join(NPC, n + '.png')).height / cut[k][0].height * cut[k][1], 2) for k, t, n in jobs if t == P.SMALL}
chk('B 小さい版は28人・頭25px(実測 %.2f〜%.2f)・キングの頭24pxの%.2f倍' % (min(small.values()), max(small.values()), 25 / 24), len(small) == 28 and P.SMALL == 25)
# ---- D ----
payload, rep = V.azv_payload(data.D, V.load_order()); vg = V.voice_gender_map(V.parse_table())
R = dict((r['key'], r) for r in rep)
mis = []
for k, g in TABLE.items():
    sk = ('doh:' if k.startswith('d_') else 'hnd:' if k.startswith('desk_') else 'nbo:') + k
    r = R.get(sk)
    if not (SG.gender_of(sk) and SG.gender_of(sk)[0] == g and r and r['voice'] and vg[r['voice']] == g and k in SG.SPEAKER_ART.get(sk, '')):
        mis.append((sk, SG.gender_of(sk), r and r['voice'], SG.SPEAKER_ART.get(sk)))
chk('D 28人の性別: 指示書の表 = 絵の登録 = 声の性別', not mis, mis[:4])
mis2 = [n for k, t, n in jobs if SG.SPRITE_GENDER.get(n, ('',))[0] != TABLE[k]]
chk('D 絵%d点すべてが SPRITE_GENDER に表の性別で登録' % len(jobs), not mis2, mis2)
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
        "window.__drawn={};(function(){var o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(i){"
        "if(i&&i.src){var m=i.src.match(/npc\\/(n139[^\\/]*)\\.png/);if(m)window.__drawn[m[1]]=this.canvas.id}return o.apply(this,arguments)}})();"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
SC = [('desk_star', 'ticket_star'), ('desk_ow', 'ticket_ow'), ('officer', 'nbo_immig1'), ('officer2', 'nbo_immig2'), ('bag_staff2', 'nbo_bag2'),
      ('sim_staff', 'nbo_sim1'), ('sim_staff2', 'nbo_sim2'), ('taxi_staff', 'nbo_taxi1'), ('driver', 'nbo_taxi2'), ('cafe_staff', 'nbo_java1'),
      ('cafe_staff3', 'nbo_art1'), ('cafe_staff4', 'nbo_art2'), ('lounge_staff', 'nbo_lounge1'), ('duty_staff', 'nbo_duty1'), ('duty_staff2', 'nbo_duty2'),
      ('gate_agent', 'nbo_gate1'), ('gate_agent2', 'nbo_gate2'), ('qr_checkin', 'nbo_checkin1'), ('qr_checkin2', 'nbo_checkin2'), ('sec_n1', 'nbo_sec1'),
      ('sec_n2', 'nbo_sec2'), ('qr_crew', 'nbo_plane1'), ('qr_crew2', 'nbo_plane2'), ('d_officer', 'doh_immig1'), ('d_officer2', 'doh_immig2'),
      ('d_bag', 'doh_bag1'), ('d_sim', 'doh_sim1'), ('d_taxi', 'doh_taxi')]
chk('C0 確認する場面は28人ぶん', sorted(k for k, v in SC) == sorted(TABLE))
with sync_playwright() as pw:
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox'])
    def run(vid, block=None, shot=None):
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.route(re.compile(r'.*/index\.html.*'), hooked)
        if block: pg.route(re.compile(block), lambda route: route.abort())
        page = 'tour/doha' if vid.startswith('doh_') else 'tour'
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
        names = [n for n in r['drawn'] if re.match(r'n139h\d+-%s$' % key, n)]
        ok = r['found'] and r['vid'] == vid and r['art'] and bool(names) and not r['err'] and not r['fail']
        if ok: shown.append(key)
        chk('C %s(%s): PNGで表示・エラー0・読み込み失敗0' % (key, vid), ok, names if ok else r)
    chk('C 28人中 %d人が表示' % len(shown), len(shown) == 28)
    for key, vid in SC:
        r = run(vid, block=r'.*/npc/n139h\d+-.*', shot='fb1_' + key)
        ok = not r['art'] and r['drawn'].get('n139-' + key) == 'scene' and not r['err']
        chk('E1 %s: 大きい絵が読めない→コード描画+25pxの絵・エラー0' % key, ok, '' if ok else r)
        r = run(vid, block=r'.*/npc/n139.*', shot='fb2_' + key)
        ok = not r['art'] and not r['drawn'] and not r['err'] and r['vid'] == vid
        chk('E2 %s: どちらも読めない→ドット絵・エラー0' % key, ok, '' if ok else r)
    # G. カフェ3人(139の続き): 下半身はカウンターの天板(y=508)より下に描かない
    from PIL import Image as _I
    import tempfile
    prev = SHOTS; SHOTS = prev or tempfile.mkdtemp()
    for key, vid, bg in [('cafe_staff', 'nbo_java1', 'java'), ('cafe_staff3', 'nbo_art1', 'art'), ('cafe_staff4', 'nbo_art2', 'art')]:
        run(vid, shot='g_' + key)
        a = np.array(_I.open(os.path.join(SHOTS, 'g_%s.png' % key)).convert('RGB')).astype(int)
        b = np.array(_I.open(os.path.join(ROOT, 'tour/assets/art/nairobi-cafe-%s-v1.png' % bg)).convert('RGB')).astype(int)
        diff = (np.abs(a - b).sum(axis=2) > 30)[:, 640:900]
        above, below = int(diff[330:508].sum()), int(diff[508:600].sum())
        chk('G %s: 天板より上に店員が描かれ、天板から下は背景のまま' % key, above > 3000 and below == 0, (above, below))
    SHOTS = prev
    # F. 羽田の同じキー
    hnd = [d for d in data.D if d['id'].startswith('hnd_') and d['sp'] in SHARED]
    first = {}
    for d in hnd: first.setdefault(d['sp'], d['id'])
    for key, vid in sorted(first.items()):
        r = run(vid, shot='hnd_' + key)
        ok = r['found'] and not r['drawn'] and not r['err']
        chk('F 羽田の %s(%s)は今までの絵のまま' % (key, vid), ok, '' if ok else r)
    print('    (参考) 羽田で同じキーを使う話者: %s' % sorted(first))
    br.close()
print('NG: %d' % len(bad) if bad else 'ALL OK'); sys.exit(1 if bad else 0)

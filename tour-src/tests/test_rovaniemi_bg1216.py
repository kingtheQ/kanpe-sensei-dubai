# -*- coding: utf-8 -*-
"""恒常テスト: ロヴァニエミ背景5枚(保安検査場・ギフトショップ・Ahkio・出発ゲート・サンタの部屋)の入れ替え(キング 2026-12-16。タスク251。250 の4枚を v2 に、サンタの部屋 v4 を追加)。
使い方: python3 -I -B tour-src/tests/test_rovaniemi_bg1216.py   (先に python3 tour-src/build.py)
  背景はおちゃが実写真から描き直した完成素材(v2・v4)。加工しない(画素のハッシュで固定)。別素材=トレーとバッグ・トムテ人形・サーモンスープ・窓の雪(+雪の型紙)・暖炉の炎。
(1) 素材: 10枚が指示書の版そのもの(画素ハッシュ)・サイズ・旧版(v1)の素材は残っていない・雪の型紙は再現と一致
(2) 結びつき: ART.rsec/rshop/rahk/rgate/rsanta の背景名・足もとの線(指示書の数値)・別素材(ovl)の数値(位置・大きさ)・話し手の絵
(3) 別素材の動き(実ブラウザ): トレー=横に動き機械の口 x=860 より先に出ない・トムテ=足もと固定で上ほど揺れる・スープ=器は動かず湯気だけ・雪=窓ガラスの中だけ下へ流れてループ・炎=暖炉の口の中で揺れる
(4) 人物と背景はぼかさない(#sceneA が pixelated・拡大の補間なし)
(5) 頭の大きさ: キングを基準(頭140px)。スタッフの頭÷キングの頭 = 1.00〜1.10・サンタ = 1.10以上(ちびにしない)。足もと: 指示書の線に合わせる(5場面10画面の実測)
(6) 5場面10画面が絵で出て、JSエラー0・看板が欠けない
マイク・実機(Android)の見え方・実機の声は確認できない。"""
import os, sys, io, re, json, base64, hashlib, threading, http.server, socketserver, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.dont_write_bytecode = True
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np
ART = os.path.join(ROOT, 'tour/assets/art')
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
def img(n): return Image.open(os.path.join(ART, n)).convert('RGBA')
def rgb(n): return np.array(img(n).convert('RGB')).astype(int)
def pix_hash(n): return hashlib.sha256(np.array(img(n)).astype('uint8').tobytes()).hexdigest()[:16]
EXPECT = json.load(open(os.path.join(HERE, 'fixtures', 'rovaniemi-bg1216-hash.json'), encoding='utf-8'))
FILES = {'sec': 'rovaniemi-security-v2.png', 'shop': 'rovaniemi-giftshop-v2.png', 'ahk': 'rovaniemi-ahkio-v2.png', 'gate': 'rovaniemi-gate-v2.png', 'santa': 'rovaniemi-santa-office-v4.png',
         'tray': 'rovaniemi-security-tray-bag-v2.png', 'gnome': 'rovaniemi-giftshop-gnome-sprite.png', 'soup': 'rovaniemi-ahkio-salmon-soup-v2.png', 'snow': 'rovaniemi-gate-snow-overlay-v2.png', 'flame': 'rovaniemi-santa-fireplace-flame.png'}
MASK = 'rovaniemi-gate-snow-glassmask-v2.png'
SIZE = {'sec': (1536, 960), 'shop': (1536, 960), 'ahk': (1536, 960), 'gate': (1536, 960), 'santa': (1536, 960), 'tray': (640, 236), 'gnome': (132, 288), 'soup': (256, 280), 'snow': (1536, 960), 'flame': (128, 144)}
# ---------------- (1) 素材 ----------------
for k, n in FILES.items():
    chk('素材 %s が %dx%d' % (n, *SIZE[k]), img(n).size == SIZE[k], img(n).size)
    chk('素材 %s は指示書の版(画素のハッシュが一致=加工していない)' % n, pix_hash(n) == EXPECT[k], (pix_hash(n), EXPECT[k]))
for k in ('tray', 'gnome', 'soup', 'flame'):
    a = np.array(img(FILES[k]))[..., 3]
    chk('%s は透明つきの別素材(透明な画素がある)' % FILES[k], int((a == 0).sum()) > 100 and int((a > 0).sum()) > 1000)
old = ['rovaniemi-security-bit.png', 'rovaniemi-giftshop-bit.png', 'rovaniemi-ahkio-bit.png', 'rovaniemi-gate-bit.png', 'rovaniemi-santa-office-bit.png', 'rovaniemi-security-tray-bag.png', 'rovaniemi-ahkio-salmon-soup.png', 'rovaniemi-gate-snow-overlay.png', 'rovaniemi-gate-snow-glassmask.png', 'rovaniemi-santa-fire-strip.png']
chk('旧版(v1)の背景・別素材は残していない(読み込まれない大きなファイルを置かない)', not [n for n in old if os.path.exists(os.path.join(ART, n))], [n for n in old if os.path.exists(os.path.join(ART, n))])
sn = np.array(img(FILES['snow']))[..., 3]
ys, xs = np.nonzero(sn)
chk('雪の素材: 粒は窓の範囲(y 200〜585)の中・柔らかい透明(段階がある)', ys.min() >= 200 and ys.max() <= 585 and len(np.unique(sn)) >= 4, (int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max()), len(np.unique(sn))))
tmp = os.path.join(tempfile.mkdtemp(), 'mask.png')
subprocess.check_call([sys.executable, '-I', '-B', os.path.join(ROOT, 'tour-src/tools/make_gate_glassmask.py'), os.path.join(ART, FILES['gate']), tmp])
chk('雪の型紙は 再現(tour-src/tools/make_gate_glassmask.py)と画素が一致', (np.array(Image.open(tmp).convert('RGBA')) == np.array(img(MASK))).all())
mk = np.array(img(MASK))[..., 3] > 0
for nm, (x0, y0, x1, y1) in {'看板 Portti suljettu・✈4': (0, 228, 416, 410), '天井': (0, 0, 1536, 228), '床・カウンター・ベンチ': (0, 604, 1536, 960), '縦の柱1': (300, 228, 306, 604), '縦の柱2': (610, 228, 614, 604), '縦の柱3': (922, 228, 926, 604), '縦の柱4': (1234, 228, 1238, 604)}.items():
    chk('雪の型紙: %s には雪を残さない(型紙 0)' % nm, int(mk[y0:y1, x0:x1].sum()) == 0, int(mk[y0:y1, x0:x1].sum()))
chk('雪の型紙: 窓ガラスが広く残っている(10万画素以上)', int(mk.sum()) > 100000, int(mk.sum()))
# ---------------- (2) 結びつき ----------------
artjs = open(os.path.join(ROOT, 'tour-src/art.js'), encoding='utf-8').read()
bldpy = open(os.path.join(ROOT, 'tour-src/build.py'), encoding='utf-8').read()
AIDS = [('rsec', 'sec', 'rvn_sec'), ('rshop', 'shop', 'rvn_shop'), ('rahk', 'ahk', 'rvn_ahkio'), ('rgate', 'gate', 'rvn_gate'), ('rsanta', 'santa', 'rvn_santa')]
BASEV = {'rsec': 720, 'rshop': 780, 'rahk': 875, 'rgate': 875, 'rsanta': 830}   # 指示書の足元ライン(保安 720・ギフト 780・Ahkio/ゲート 870〜880・サンタ ラグ上端 820付近)
for aid, k, pre in AIDS:
    m = re.search(r"^ART\.%s=\{bg:'([^']+)'" % aid, artjs, re.M)
    chk('ART.%s の背景は %s' % (aid, FILES[k]), bool(m) and m.group(1) == FILES[k], m and m.group(1))
    mb = re.search(r"^ART\.%s=\{[^\n]*?\bbase:(\d+)" % aid, artjs, re.M)
    chk('ART.%s の足もとの線は指示書の数値 y=%d' % (aid, BASEV[aid]), bool(mb) and int(mb.group(1)) == BASEV[aid], mb and mb.group(1))
m = re.search(r"function artIdFor\(S\)\{var v=String\(S&&S\.vid\|\|''\);if\(v==='rvn_ev_shop2'\)return'rsouv';return ([^}]+)\}", bldpy)
idfor = m.group(1) if m else ''
for aid, k, pre in AIDS:
    for n in (1, 2):
        chk('build.py の artIdFor: %s%d → %s' % (pre, n, aid), ("'%s'" % aid) in idfor and (pre + '[12]') in idfor)
chk('別素材(ovl)の数値(指示書どおり): トレー 幅340・底 y=642・中心 x=700 を通る', "k:'tray',img:'%s',w:640,h:236,dw:340,bot:642,x0:495,x1:860" % FILES['tray'] in artjs)
chk('別素材(ovl)の数値: トムテ 66×144 を (700,496)=底 y=640', "k:'sway',img:'%s',w:132,h:288,dw:66,x:700,bot:640" % FILES['gnome'] in artjs)
chk('別素材(ovl)の数値: スープ 幅144・中心 x=768・器の底 y=662', "k:'soup',img:'%s',w:256,h:280,dw:144,cx:768,bot:662" % FILES['soup'] in artjs)
chk('別素材(ovl)の数値: 雪=窓ガラスの中(y228〜604)を下へ流す・型紙つき', "k:'flow',img:'%s',mask:'%s',y0:228,y1:604" % (FILES['snow'], MASK) in artjs)
chk('別素材(ovl)の数値: 炎 200×225・中心 x=545・底 y=775(暖炉の口)', "k:'flame',img:'%s',w:128,h:144,cx:545,bot:775,dw:200,dh:225" % FILES['flame'] in artjs)
chk('サンタの部屋の炎は背景に描かない(旧 strips の炎は使わない)', 'rovaniemi-santa-fire-strip' not in artjs)
sys.path.insert(0, os.path.dirname(HERE))
import speaker_gender as SG
NPC = {'r_sec1': 'n139h114-sec_n1', 'r_sec2': 'n139h114-sec_n2', 'r_shop1': 'n145h114-z_shop', 'r_shop2': 'n139h114-qr_checkin2', 'r_waiter1': 'n139h114-duty_staff', 'r_diner': 'n153h114-guide', 'r_gate1': 'n139h114-gate_agent', 'r_gate2': 'n139h114-gate_agent2', 'r_santa': 'n250h145-r_santa'}
for sp, nm in NPC.items():
    chk('話し手 %s の絵は %s(ART の npcS・声の表 SPEAKER_ART)' % (sp, nm), ("%s:'%s'" % (sp, nm)) in artjs and SG.SPEAKER_ART.get('rvn:' + sp) == nm, SG.SPEAKER_ART.get('rvn:' + sp))
# ---------------- ブラウザ ----------------
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
def serve(d):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=d, **k)
        def log_message(s, *a): pass
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, "window.__T={G:G,save:save,PBY:PBY,startVid:startVid,ART:ART,artIdFor:artIdFor,ARTFAIL:ARTFAIL,gt:function(){return t}};" + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "window.__say=[];try{speechSynthesis.speak=function(u){window.__say.push(u.text);setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
# 人物の描きを記録する(どの絵を・どこへ・どの大きさで描いたか)。#sceneA への drawImage だけ
REC = ("(function(){var o=CanvasRenderingContext2D.prototype.drawImage;window.__dr=[];CanvasRenderingContext2D.prototype.drawImage=function(im){"
       "try{if(im&&im.src&&this.canvas&&this.canvas.id==='sceneA'){var a=arguments,n=a.length,d=n===9?[a[5],a[6],a[7],a[8]]:n===5?[a[1],a[2],a[3],a[4]]:[a[1],a[2],im.naturalWidth,im.naturalHeight];"
       "var s=im.src.split('/').pop();if(/room-(king|lulu)|n\\d+h\\d+-/.test(s))window.__dr.push([s,d[0],d[1],d[2],d[3],im.naturalHeight])}}catch(e){}return o.apply(this,arguments)}})();")
LEGS = [('HND', 'DOH'), ('DOH', 'NBO'), ('NBO', 'DOH'), ('DOH', 'HEL'), ('HEL', 'RVN'), ('RVN', 'MAD'), ('MAD', 'LIM'), ('LIM', 'CUZ'), ('CUZ', 'LIM'), ('LIM', 'MIA'), ('MIA', 'DFW'), ('DFW', 'HNL'), ('HNL', 'HND')]
def seed(landed, td, day):
    return {'v': 1, 'trip': 1, 'tk': 'ow', 'day': day, 'td': td, 'ph': 'day', 'bun': 1,
            'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < landed else 0, 'l': 1 if i < landed else 0} for i, (a, b) in enumerate(LEGS)], 'days': [], 'cur': {'led': [], 'pick': []}}
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
def snap(p):
    d = p.evaluate("()=>document.getElementById('sceneA').toDataURL('image/png')")
    return np.array(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB')).astype(int)
def newpage(br, sd):
    ctx = br.new_context(viewport={'width': 430, 'height': 900}, device_scale_factor=1)
    ctx.add_init_script(INIT + REC)
    ctx.add_init_script("if(!localStorage.getItem('__seeded')){localStorage.setItem('__seeded','1');localStorage.setItem('kanpe-trip-v1',%s);localStorage.setItem('kanpe-tour-save-v1',%s)}" % (json.dumps(json.dumps(sd)), json.dumps(json.dumps({'seen': {}, 'tick': 0}))))
    pg = ctx.new_page()
    pg.route(re.compile(re.escape('/tour/rovaniemi/index.html') + r'(\?.*)?$'), hooked)
    pg.goto(base + '/tour/rovaniemi/index.html'); pg.wait_for_timeout(1300); return pg
def dismiss(pg): pg.mouse.click(4, 450); pg.wait_for_timeout(900)
def play(p, pl, vid): p.evaluate("(a)=>{var T=window.__T;T.startVid(T.PBY[a[0]],a[1],'ev')}", [pl, vid])
SCN = [('rsec', 'rvn_sec1'), ('rsec', 'rvn_sec2'), ('rshop', 'rvn_shop1'), ('rshop', 'rvn_shop2'), ('rahk', 'rvn_ahkio1'), ('rahk', 'rvn_ahkio2'), ('rgate', 'rvn_gate1'), ('rgate', 'rvn_gate2'), ('rsanta', 'rvn_santa1'), ('rsanta', 'rvn_santa2')]
AID = {'rvn_sec': 'rsec', 'rvn_shop': 'rshop', 'rvn_ahkio': 'rahk', 'rvn_gate': 'rgate', 'rvn_santa': 'rsanta'}
KEY = {'rsec': 'sec', 'rshop': 'shop', 'rahk': 'ahk', 'rgate': 'gate', 'rsanta': 'santa'}
SIGN = {'rsec': [('SECURITY / Turvatarkastus', 640, 140, 955, 260)], 'rshop': [('Napapiirin Lahja', 510, 60, 1030, 150)],
        'rahk': [('KITCHEN AND BAR・AHKIO・ROVANIEMI', 590, 120, 950, 290)], 'rgate': [('Portti suljettu / FINAVIA', 20, 237, 272, 405), ('ゲート4', 275, 263, 412, 368)], 'rsanta': []}
KING_HEAD = 140
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for pl, vid in SCN:
        aid = AID[vid[:-1]]; k = KEY[aid]
        pg = newpage(br, seed(5, 12, 12)); dismiss(pg)
        pg.evaluate("()=>{window.__dr=[]}")
        play(pg, pl, vid); pg.wait_for_timeout(5200)
        pg.evaluate("()=>{window.__dr=[]}"); pg.wait_for_timeout(800)
        dr = pg.evaluate("()=>window.__dr.slice()"); last = {}
        for r in dr: last[r[0]] = r
        r = pg.evaluate("(function(){var T=__T,id=T.artIdFor(T.G.scene);var c=T.ART[id]||{};return {id:id,fail:T.ARTFAIL[id]||0,base:c.base,bg:c.bg,sp:(T.G.scene.d||{}).sp,npcS:c.npcS||{}}})()")
        chk('%s: 絵の場面 %s(コード描画に戻らない)・背景 %s・失敗なし' % (vid, aid, FILES[k]), r['id'] == aid and r['bg'] == FILES[k] and not r['fail'], r)
        chk('%s: 話し相手の絵が割り当てられている(sp=%s)' % (vid, r['sp']), r['sp'] in r['npcS'], (r['sp'], list(r['npcS'])))
        chk('%s: #sceneA はぼかさない(image-rendering: pixelated)' % vid, pg.evaluate("getComputedStyle(document.getElementById('sceneA')).imageRendering") == 'pixelated')
        s = snap(pg); b = rgb(FILES[k]); bs = BASEV[aid]
        for nm, x0, y0, x1, y1 in SIGN[aid]:
            reg = (slice(y0, y1), slice(x0, x1)); same = float((s[reg] == b[reg]).all(axis=2).mean())
            chk('%s: 看板「%s」が欠けない(看板の範囲が背景と一致 %.3f)' % (vid, nm, same), same > .995, round(same, 4))
        # ---- 頭の大きさ(キング基準)と足もと ----
        kg = last.get('room-king-idle.png'); lu = last.get('room-lulu-idle.png')
        npcs = [v for n, v in last.items() if n.startswith('n')]
        chk('%s: キング・ルル・相手の人物がすべて描かれている(キング%s・ルル%s・相手%d人)' % (vid, bool(kg), bool(lu), len(npcs)), bool(kg) and bool(lu) and len(npcs) == 1)
        if kg and lu and len(npcs) == 1:
            kh = KING_HEAD * kg[4] / kg[5]      # キングの頭(描いた高さ ÷ 絵の高さ × 頭140px)
            nm_, nx, ny, nw, nh, nat = npcs[0]; hn = int(re.search(r'n\d+h(\d+)-', nm_).group(1)); nhead = hn * nh / nat
            ratio = nhead / kh
            if aid == 'rsanta':
                chk('%s: サンタの頭 %.0fpx ÷ キングの頭 %.0fpx = %.2f(1.10以上=ちびにしない。1.35以下)' % (vid, nhead, kh, ratio), 1.10 <= ratio <= 1.35, round(ratio, 3))
            else:
                chk('%s: スタッフの頭 %.0fpx ÷ キングの頭 %.0fpx = %.2f(1.00〜1.10=巨大化・ちび化しない)' % (vid, nhead, kh, ratio), 1.0 <= ratio <= 1.10, round(ratio, 3))
            for who, d in (('キング', kg), ('ルル', lu), ('相手', npcs[0])):
                foot = d[2] + d[4]
                chk('%s: %sの足裏 y=%d が足もとの線 y=%d に合っている(±8。待機のゆれ4pxを含む)' % (vid, who, foot, bs), bs - 8 <= foot <= bs + 4, foot)
            chk('%s: ルルが左・キングが右(ルル x=%d < キング x=%d)' % (vid, lu[1], kg[1]), lu[1] < kg[1])
        # ---- 別素材 ----
        # 人物(キング・ルル・相手)が動いて重なる画素は、別素材の判定から外す(人物の絵の範囲+8px)
        cm = np.zeros((960, 1536), bool)
        for d_ in last.values(): cm[max(0, int(d_[2]) - 8):int(d_[2] + d_[4]) + 8, max(0, int(d_[1]) - 8):int(d_[1] + d_[3]) + 8] = True
        fr = []
        for i in range(8): fr.append(snap(pg)); pg.wait_for_timeout(430)
        if aid == 'rsec':
            far = (slice(300, 660), slice(861, 1000))
            same = float(np.mean([((f[far] == b[far]).all(axis=2) | cm[far]).mean() for f in fr]))
            chk('%s: トレーとバッグは機械の口 x=860 より先に出ない(口の中は背景と一致 %.4f)' % (vid, same), same > .995, round(same, 4))
            reg = (slice(500, 660), slice(480, 861))
            diffs = [(f[reg] != b[reg]).any(axis=2) for f in fr]
            moved = float(np.mean([(diffs[i] != diffs[i + 1]).mean() for i in range(len(diffs) - 1)]))
            chk('%s: トレーが横に動く(ベルトの上で時間とともに変わる %.4f)' % (vid, moved), moved > .004, round(moved, 4))
            cols = [np.nonzero(d.any(axis=0))[0] for d in diffs if d.any()]
            chk('%s: トレーの横の幅は 340px(背景から変わる範囲 最大 %d)' % (vid, max(int(c.max() - c.min()) + 1 for c in cols)), max(int(c.max() - c.min()) + 1 for c in cols) <= 346)
            rows = np.nonzero(np.logical_or.reduce(diffs).any(axis=1))[0]
            chk('%s: トレーの底は y=642(変わる範囲の下端 %d)' % (vid, 500 + int(rows.max()) + 1), 640 <= 500 + int(rows.max()) + 1 <= 644)
            trc = {tuple(c) for c in np.array(img(FILES['tray']).convert('RGB')).reshape(-1, 3).tolist()}
            bgc = {tuple(c) for c in b[500:660, 480:861].reshape(-1, 3).tolist()}
            nov = len({tuple(c) for c in fr[3][reg].reshape(-1, 3).tolist()} - trc - bgc)
            chk('%s: トレーの色は素材と背景の色だけ(ぼかして新しい色を作らない。新色 %d)' % (vid, nov), nov == 0, nov)
        if aid == 'rshop':
            reg = (slice(480, 650), slice(680, 790))
            ds = [(f[reg] != b[reg]).any(axis=2) & ~cm[reg] for f in fr]
            yy = np.nonzero(np.logical_or.reduce(ds).any(axis=1))[0]
            chk('%s: トムテ人形が棚の上にいる(66×144 を (700,496)。変わる範囲 y %d〜%d)' % (vid, 480 + int(yy.min()), 480 + int(yy.max()) + 1), 494 <= 480 + int(yy.min()) <= 500 and 638 <= 480 + int(yy.max()) + 1 <= 642)
            moving = np.logical_or.reduce([(fr[i][reg] != fr[i + 1][reg]).any(axis=2) & ~cm[reg] for i in range(len(fr) - 1)])
            my = np.nonzero(moving.any(axis=1))[0]
            chk('%s: トムテ人形がゆらゆら揺れる(動く画素 %d)・足もとは動かない(下の20pxは変化なし=棚板に立つ)' % (vid, int(moving.sum())), moving.sum() > 40 and (my.max() + 480) < 640 - 20 + 6, (int(moving.sum()), int(my.max()) + 480))
        if aid == 'rahk':
            reg = (slice(480, 680), slice(690, 850))
            ds = [(f[reg] != b[reg]).any(axis=2) for f in fr]
            yy = np.nonzero(np.logical_or.reduce(ds).any(axis=1))[0]; xx = np.nonzero(np.logical_or.reduce(ds).any(axis=0))[0]
            chk('%s: スープは幅144・器の底 y=662(カウンター・テーブルの上)に置く(変わる範囲 x %d〜%d・底 %d)' % (vid, 690 + int(xx.min()), 690 + int(xx.max()) + 1, 480 + int(yy.max()) + 1), 138 <= int(xx.max() - xx.min()) + 1 <= 152 and 660 <= 480 + int(yy.max()) + 1 <= 663)
            moving = np.logical_or.reduce([(fr[i][reg] != fr[i + 1][reg]).any(axis=2) for i in range(len(fr) - 1)])
            my = np.nonzero(moving.any(axis=1))[0]
            chk('%s: 湯気だけが動く(動く画素は y<%d=器の上。器は動かない。実測 最大 y=%d)' % (vid, 480 + 80, 480 + int(my.max())), len(my) > 0 and 480 + int(my.max()) < 480 + 80, int(my.max()) + 480)
        if aid == 'rgate':
            sk = [(f != b).any(axis=2) & mk for f in fr]
            chk('%s: 窓ガラスの中に雪がある(型紙の中で背景から変わった画素 %d)' % (vid, int(sk[0].sum())), int(sk[0].sum()) > 3000, int(sk[0].sum()))
            out = [((f != b).any(axis=2) & ~mk) for f in fr]
            for o in out: o[:, 440:1115] = False; o[740:] = False   # 人物の範囲・床の影をのぞく
            for o in out: o[600:740, 1120:] = False
            chk('%s: 窓ガラスの外(看板・枠・天井・カウンター・ベンチ)には雪が出ない(はみ出し 最大 %d)' % (vid, max(int(o.sum()) for o in out)), max(int(o.sum()) for o in out) == 0)
            # 下へ流れる: 1秒前の雪の粒を下へずらすと、あとの画面と重なる(流れる速さ 24px/秒)
            tfm = 1.0
            A = [(f != b).any(axis=2) & mk for f in fr]; dts = 430
            best = None
            for d in range(0, 40):
                sc_ = float(np.mean([(np.roll(A[i], d, axis=0) & A[i + 1]).sum() / max(1, A[i].sum()) for i in range(len(A) - 1)]))
                if best is None or sc_ > best[1]: best = (d, sc_)
            chk('%s: 雪は下へ流れる(0.43秒ごとの画面で 下へ %dpx ずらすと粒が重なる。24px/秒×0.43秒≒10px)' % (vid, best[0]), 6 <= best[0] <= 14 and best[1] > .5, best)
            # ループ: 時間が進んでも粒の数が減らない(窓の中で巻き戻る)
            cnt = [int(a.sum()) for a in A]
            chk('%s: 雪はループして途切れない(粒の画素数が一定 %d〜%d)' % (vid, min(cnt), max(cnt)), min(cnt) > .6 * max(cnt), cnt)
        if aid == 'rsanta':
            reg = (slice(500, 800), slice(400, 700))
            ds = [(f[reg] != b[reg]).any(axis=2) & ~cm[reg] for f in fr]
            yy = np.nonzero(np.logical_or.reduce(ds).any(axis=1))[0]; xx = np.nonzero(np.logical_or.reduce(ds).any(axis=0))[0]
            chk('%s: 炎が暖炉の中(x430〜660・y540〜775。炎の絵は 200×225 で上の先が少しゆれる)にある(変わる範囲 x %d〜%d・y %d〜%d)' % (vid, 400 + int(xx.min()), 400 + int(xx.max()) + 1, 500 + int(yy.min()), 500 + int(yy.max()) + 1),
                400 + int(xx.min()) >= 430 and 400 + int(xx.max()) + 1 <= 660 and 500 + int(yy.min()) >= 540 and 500 + int(yy.max()) + 1 <= 777)
            moving = np.logical_or.reduce([(fr[i][reg] != fr[i + 1][reg]).any(axis=2) & ~cm[reg] for i in range(len(fr) - 1)])
            chk('%s: 炎が揺れる(動く画素 %d)' % (vid, int(moving.sum())), int(moving.sum()) > 300, int(moving.sum()))
            rr = b[560:775, 435:650]; nfl = int(((rr[..., 0] > 200) & (rr[..., 1] > 80) & (rr[..., 2] < 90)).sum())
            chk('%s: 暖炉の口の背景には炎が描かれていない(炎の色の画素 %d=0。炎は別素材だけ)' % (vid, nfl), nfl == 0, nfl)
        chk('%s: JSエラーなし' % vid, pg.evaluate('window.__errs') == [], pg.evaluate('window.__errs'))
        pg.context.close()
    br.close()
srv.shutdown()
print('\n項目の結果: NG %d' % len(bad)); print('NG一覧:', bad)
sys.exit(1 if bad else 0)

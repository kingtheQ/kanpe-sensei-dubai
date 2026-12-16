# -*- coding: utf-8 -*-
"""恒常テスト: ロヴァニエミ背景4枚(保安検査場・ギフトショップ・Ahkio・出発ゲート)を本編に入れる(キング 2026-12-16。タスク250)。
使い方: python3 -I -B tour-src/tests/test_rovaniemi_bg1216.py   (先に python3 tour-src/build.py)
  背景はおちゃが実写真から描き直した完成素材。加工しない(画素のハッシュで固定)。別素材=トレーとバッグ・サーモンスープ・窓の外の雪(+雪の型紙)。
(1) 素材: 7枚が指示書の版そのもの(画素ハッシュ)・サイズ・透明(0/255、雪は柔らかい透明)・雪の型紙は背景から作った再現と一致(背景・雪は加工なし)
(2) 結びつき: ART.rsec/rshop/rahk/rgate の背景名・artIdFor(8場面)・別素材(ovl)・話し手8人の絵(声の性別と一致)・旧コード描画(BGS)に戻らない
(3) 重ね方: トレーは機械の口 x=700 より先に出ない(1/3の最近傍)・スープはカウンターの上・湯気だけ動く・雪は窓ガラスの外側だけ(看板・カウンター・ベンチ・植物・天井・枠に出ない)・瞬く
(4) 人物と背景はぼかさない(#sceneA が pixelated・拡大の補間なし)
(5) 足もと: 壁と床の境(実測)に足裏・頭の大きさ: スタッフの頭÷キングの頭 = 1.00〜1.10
(6) 4場面×2本が絵で出て、JSエラー0・看板が欠けない(看板の範囲は背景と一致)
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
FILES = {'sec': 'rovaniemi-security-bit.png', 'shop': 'rovaniemi-giftshop-bit.png', 'ahk': 'rovaniemi-ahkio-bit.png', 'gate': 'rovaniemi-gate-bit.png',
         'tray': 'rovaniemi-security-tray-bag.png', 'soup': 'rovaniemi-ahkio-salmon-soup.png', 'snow': 'rovaniemi-gate-snow-overlay.png'}
MASK = 'rovaniemi-gate-snow-glassmask.png'
SIZE = {'sec': (1536, 960), 'shop': (1536, 960), 'ahk': (1536, 960), 'gate': (1536, 960), 'tray': (693, 283), 'soup': (812, 903), 'snow': (1536, 960)}
# ---------------- (1) 素材 ----------------
for k, n in FILES.items():
    chk('素材 %s が %dx%d' % (n, *SIZE[k]), img(n).size == SIZE[k], img(n).size)
    chk('素材 %s は指示書の版(画素のハッシュが一致=加工していない)' % n, pix_hash(n) == EXPECT[k], (pix_hash(n), EXPECT[k]))
for k in ('tray', 'soup'):
    a = np.array(img(FILES[k]))[..., 3]
    chk('%s の透明は 0/255 だけ(はめ込み用)' % FILES[k], set(np.unique(a).tolist()) <= {0, 255})
sn = np.array(img(FILES['snow']))[..., 3]
ys, xs = np.nonzero(sn)
chk('雪の素材: 粒は x15〜1507・y185〜692 の中・柔らかい透明(段階が多い)', xs.min() >= 15 and xs.max() <= 1507 and ys.min() >= 185 and ys.max() <= 692 and len(np.unique(sn)) > 50, (xs.min(), xs.max(), ys.min(), ys.max(), len(np.unique(sn))))
tmp = os.path.join(tempfile.mkdtemp(), 'mask.png')
subprocess.check_call([sys.executable, '-I', '-B', os.path.join(ROOT, 'tour-src/tools/make_gate_glassmask.py'), os.path.join(ART, FILES['gate']), tmp])
chk('雪の型紙は 背景から作った再現と画素が一致(tour-src/tools/make_gate_glassmask.py)', (np.array(Image.open(tmp).convert('RGBA')) == np.array(img(MASK))).all())
mk = np.array(img(MASK))[..., 3] > 0
# 型紙: 看板2枚・カウンター・ベンチ・植物・天井(y<228)・床(y>=738)・窓の右の柱は 0
for nm, (x0, y0, x1, y1) in {'看板 Portti suljettu': (1105, 323, 1315, 415), '看板 ✈4': (1342, 318, 1505, 400), 'カウンター・モニタ': (1130, 545, 1536, 740), 'ベンチ': (80, 620, 470, 735), '観葉植物': (5, 550, 95, 745), '天井': (0, 0, 1536, 228), '床': (0, 738, 1536, 960)}.items():
    chk('雪の型紙: %s には雪を残さない(型紙 0)' % nm, int(mk[y0:y1, x0:x1].sum()) == 0, int(mk[y0:y1, x0:x1].sum()))
chk('雪の型紙: 窓ガラスの外側が広く残っている(30万画素以上)', int(mk.sum()) > 300000, int(mk.sum()))
# ---------------- (2) 結びつき ----------------
artjs = open(os.path.join(ROOT, 'tour-src/art.js'), encoding='utf-8').read()
bldpy = open(os.path.join(ROOT, 'tour-src/build.py'), encoding='utf-8').read()
AIDS = [('rsec', 'sec', 'rvn_sec'), ('rshop', 'shop', 'rvn_shop'), ('rahk', 'ahk', 'rvn_ahkio'), ('rgate', 'gate', 'rvn_gate')]
for aid, k, pre in AIDS:
    m = re.search(r"^ART\.%s=\{bg:'([^']+)'" % aid, artjs, re.M)
    chk('ART.%s の背景は %s' % (aid, FILES[k]), bool(m) and m.group(1) == FILES[k], m and m.group(1))
m = re.search(r"function artIdFor\(S\)\{var v=String\(S&&S\.vid\|\|''\);if\(v==='rvn_ev_shop2'\)return'rsouv';return ([^}]+)\}", bldpy)
idfor = m.group(1) if m else ''
for aid, k, pre in AIDS:
    for n in (1, 2):
        chk('build.py の artIdFor: %s%d → %s' % (pre, n, aid), ("'%s'" % aid) in idfor and (pre + '[12]') in idfor)
seg = artjs[artjs.index('ART.rsec='):]
seg = seg[:seg.index('\nART.', 10)] if '\nART.' in seg[10:] else seg
chk('別素材(ovl)の結びつき: rsec=tray・rahk=soup・rgate=snow(+型紙)', "k:'tray',img:'%s'" % FILES['tray'] in artjs and "k:'soup',img:'%s'" % FILES['soup'] in artjs and "k:'snow',img:'%s',mask:'%s'" % (FILES['snow'], MASK) in artjs)
sys.path.insert(0, os.path.dirname(HERE))
import speaker_gender as SG
NPC = {'r_sec1': 'n139h114-sec_n1', 'r_sec2': 'n139h114-sec_n2', 'r_shop1': 'n145h114-z_shop', 'r_shop2': 'n139h114-qr_checkin2', 'r_waiter1': 'n139h114-duty_staff', 'r_diner': 'n153h114-guide', 'r_gate1': 'n139h114-gate_agent', 'r_gate2': 'n139h114-gate_agent2'}
HEAD = 114
for sp, nm in NPC.items():
    chk('話し手 %s の絵は %s(ART の npcS・声の表 SPEAKER_ART)' % (sp, nm), ("%s:'%s'" % (sp, nm)) in artjs and SG.SPEAKER_ART.get('rvn:' + sp) == nm, SG.SPEAKER_ART.get('rvn:' + sp))
    chk('  頭の比: %s 頭%dpx×npcZ 1.25 ÷ 140 = %.3f(1.00〜1.10)' % (nm, HEAD, HEAD * 1.25 / 140), 1.0 <= HEAD * 1.25 / 140 <= 1.10 and ("%s:1.25" % sp) in artjs)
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
    route.fulfill(response=r, body=body.replace(HOOK, "window.__T={G:G,save:save,PBY:PBY,startVid:startVid,ART:ART,artIdFor:artIdFor,ARTFAIL:ARTFAIL,AZV:(typeof AZV!=='undefined'?AZV:null),gt:function(){return t}};" + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "window.__say=[];try{speechSynthesis.speak=function(u){window.__say.push(u.text);setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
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
    ctx.add_init_script(INIT)
    ctx.add_init_script("if(!localStorage.getItem('__seeded')){localStorage.setItem('__seeded','1');localStorage.setItem('kanpe-trip-v1',%s);localStorage.setItem('kanpe-tour-save-v1',%s)}" % (json.dumps(json.dumps(sd)), json.dumps(json.dumps({'seen': {}, 'tick': 0}))))
    pg = ctx.new_page()
    pg.route(re.compile(re.escape('/tour/rovaniemi/index.html') + r'(\?.*)?$'), hooked)
    pg.goto(base + '/tour/rovaniemi/index.html'); pg.wait_for_timeout(1300); return pg
def dismiss(pg): pg.mouse.click(4, 450); pg.wait_for_timeout(900)
def play(p, pl, vid): p.evaluate("(a)=>{var T=window.__T;T.startVid(T.PBY[a[0]],a[1],'ev')}", [pl, vid])
SCN = [('rhotel', 'rvn_hotel1'), ('rhotel', 'rvn_hotel2'), ('rsanta', 'rvn_santa1'), ('rsanta', 'rvn_santa2'), ('rchk', 'rvn_checkin1'), ('rchk', 'rvn_checkin2')]
BASE = {'rhotel': 928, 'rsanta': 892, 'rchk': 908}
BAND = {'rhotel': (896, 960), 'rsanta': (816, 900), 'rchk': (848, 960)}
KEY = {'rhotel': 'hotel', 'rsanta': 'santa', 'rchk': 'chk'}

# ---------------- ブラウザ ----------------
SCN = [('rsec', 'rvn_sec1'), ('rsec', 'rvn_sec2'), ('rshop', 'rvn_shop1'), ('rshop', 'rvn_shop2'), ('rahk', 'rvn_ahkio1'), ('rahk', 'rvn_ahkio2'), ('rgate', 'rvn_gate1'), ('rgate', 'rvn_gate2')]
AID = {'rvn_sec': 'rsec', 'rvn_shop': 'rshop', 'rvn_ahkio': 'rahk', 'rvn_gate': 'rgate'}
KEY = {'rsec': 'sec', 'rshop': 'shop', 'rahk': 'ahk', 'rgate': 'gate'}
# 足もとの線(ART の base)と、背景を測った壁と床の境(行の変わり目)。足裏は境〜境+12 の中
BASE = {'rsec': 742, 'rshop': 732, 'rahk': 778, 'rgate': 742}
FLOOR = {'rsec': 736, 'rshop': 726, 'rahk': 771, 'rgate': 736}
KX = {'rsec': 1290, 'rshop': 1160, 'rahk': 1180, 'rgate': 1040}
SIGN = {'rsec': [('SECURITY / Turvatarkastus', 590, 170, 965, 280)], 'rshop': [('Napapiirin Lahja', 1000, 40, 1600, 170)],
        'rahk': [('KITCHEN AND BAR・AHKIO・ROVANIEMI', 760, 100, 1100, 260)], 'rgate': [('Portti suljettu / FINAVIA', 1105, 323, 1315, 415), ('ゲート4', 1342, 318, 1505, 400)]}
SIGN['rshop'] = [('Napapiirin Lahja', 1000, 40, 1536, 170)]   # 画面の右端まで
SIGN['rahk'] = [('KITCHEN AND BAR・AHKIO・ROVANIEMI', 760, 100, 1100, 260)]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for pl, vid in SCN:
        aid = AID[vid[:-1]]; k = KEY[aid]
        pg = newpage(br, seed(5, 12, 12)); dismiss(pg)
        play(pg, pl, vid); pg.wait_for_timeout(5200)
        r = pg.evaluate("(function(){var T=__T,id=T.artIdFor(T.G.scene);var c=T.ART[id]||{};return {id:id,fail:T.ARTFAIL[id]||0,base:c.base,bg:c.bg,sp:(T.G.scene.d||{}).sp,npcS:c.npcS||{}}})()")
        chk('%s: 絵の場面 %s(コード描画に戻らない)・背景 %s・失敗なし' % (vid, aid, FILES[k]), r['id'] == aid and r['bg'] == FILES[k] and not r['fail'], r)
        chk('%s: 足もとの線 y=%d・壁と床の境(実測 %d)〜+12 の中' % (vid, BASE[aid], FLOOR[aid]), r['base'] == BASE[aid] and FLOOR[aid] <= r['base'] <= FLOOR[aid] + 12, r['base'])
        chk('%s: 話し相手の絵が割り当てられている(sp=%s)' % (vid, r['sp']), r['sp'] in r['npcS'], (r['sp'], list(r['npcS'])))
        s = snap(pg); b = rgb(FILES[k])
        chk('%s: #sceneA はぼかさない(image-rendering: pixelated)' % vid, pg.evaluate("getComputedStyle(document.getElementById('sceneA')).imageRendering") == 'pixelated')
        for nm, x0, y0, x1, y1 in SIGN[aid]:
            reg = (slice(y0, y1), slice(x0, x1))
            same = float((s[reg] == b[reg]).all(axis=2).mean())
            chk('%s: 看板「%s」が欠けない(看板の範囲が背景と一致 %.3f)' % (vid, nm, same), same > .995, round(same, 4))
        # 足裏: 描かれたキングの足もと(最下行)が決めた線 base にある
        bs = BASE[aid]; kx = KX[aid]
        sx_ = [s]
        for _i in range(2): pg.wait_for_timeout(430); sx_.append(snap(pg))
        dm = np.logical_and.reduce([(a[bs - 320:bs + 60, kx - 70:kx + 70] != b[bs - 320:bs + 60, kx - 70:kx + 70]).any(axis=2) for a in sx_])   # 3コマすべてで変わる画素=人物(瞬く雪をのぞく)
        yy = np.nonzero(dm.any(axis=1))[0]; bottom = bs - 320 + int(yy.max()) if len(yy) else -1
        chk('%s: キングの足裏が線 y=%d にある(最下行 %d。影を含めて base-2〜base+12)' % (vid, bs, bottom), bs - 2 <= bottom <= bs + 12, bottom)
        # キングの頭(室内 140px)の実測: 頭の上端〜足裏。キング全体の高さ(最上行〜最下行)が 248px ± 6(頭140pxの絵)
        rowsany = dm.any(axis=1); ib = int(yy.max()); it = ib
        while it > 0 and rowsany[it - 1]: it -= 1   # 足裏から上へ、途切れずに続く行=人物(上空に散る雪の粒はつなげない)
        top_ = bs - 320 + it; chk('%s: キングの高さ(最上行〜足裏)= 248px ± 14(頭140pxの室内の大きさ。ゆれ4px+影を含む。実測 %d)' % (vid, bottom - top_ + 1), abs((bottom - top_ + 1) - 248) <= 14, bottom - top_ + 1)
        if aid == 'rsec':
            # トレー: 機械の口(x=700)より先に出ない・ベルトの上を動く・橙のバッグが見える
            far = (slice(480, 640), slice(701, 826))
            chk('%s: トレーとバッグは機械の口 x=700 より先に出ない(口の中・機械は背景と一致)' % vid, float((s[far] == b[far]).all(axis=2).mean()) > .999, float((s[far] == b[far]).all(axis=2).mean()))
            ph = []
            for i in range(12):
                a = snap(pg); ph.append(a[480:640, 360:701]); pg.wait_for_timeout(700)
            moved = float(np.mean([(ph[i] != ph[i + 1]).any(axis=2).mean() for i in range(11)]))
            chk('%s: トレーが動く(ベルトの上で時間とともに変わる %.3f)' % (vid, moved), moved > .004, round(moved, 4))
            bw_ = [(lambda d: (int(np.ptp(np.nonzero(d.any(axis=0))[0])) + 1, int(np.ptp(np.nonzero(d.any(axis=1))[0])) + 1) if d.any() else (0, 0))((p != b[480:640, 360:701]).any(axis=2)) for p in ph]
            chk('%s: トレーは 1/3(231×94px)の大きさ(背景から変わる範囲 %s。ベルトの端で切れるときは小さい)' % (vid, max(bw_)), 0 < max(w for w, h in bw_) <= 236 and 0 < max(h for w, h in bw_) <= 98, max(bw_))
            # トレーは粒のまま(拡大・縮小の補間をしない): 描かれた色の数は素材の色の数を超えない
            cols = len({tuple(c) for c in ph[3].reshape(-1, 3).tolist()} - {tuple(c) for c in b[480:640, 360:701].reshape(-1, 3).tolist()})
            tr = np.array(img(FILES['tray']).convert('RGB')).reshape(-1, 3); trc = {tuple(c) for c in tr.tolist()}
            nov = len({tuple(c) for c in ph[3].reshape(-1, 3).tolist()} - {tuple(c) for c in b[480:640, 360:701].reshape(-1, 3).tolist()} - trc)
            chk('%s: トレーの色は素材と背景の色だけ(ぼかして新しい色を作らない。新色 %d)' % (vid, nov), nov == 0, nov)
        if aid == 'rahk':
            # スープ: 1/5・x=790 中心・カウンターの上。湯気だけが動く(器は動かない)
            sn_ = []
            for i in range(8): sn_.append(snap(pg)[380:580, 700:880]); pg.wait_for_timeout(310)
            s1 = sn_[0]
            chg = [((a != c).any(axis=2)) for a in sn_ for c in sn_]
            rows = np.nonzero(np.logical_or.reduce(chg).any(axis=1))[0]
            chk('%s: スープの湯気だけが動く(動く画素は上の 55px=湯気。器は動かない)' % vid, len(rows) > 0 and rows.max() <= 70 + 5, (int(rows.min()) if len(rows) else -1, int(rows.max()) if len(rows) else -1))
            diffb = (s1 != b[380:580, 700:880]).any(axis=2); yy2 = np.nonzero(diffb.any(axis=1))[0]; xx2 = np.nonzero(diffb.any(axis=0))[0]
            chk('%s: スープの大きさ=1/5(162×181 の中・カウンター y=572 に置く)' % vid, yy2.max() + 380 <= 574 and (xx2.max() - xx2.min()) <= 166 and (yy2.max() - yy2.min()) <= 185, (int(yy2.min()) + 380, int(yy2.max()) + 380, int(xx2.min()) + 700, int(xx2.max()) + 700))
        if aid == 'rgate':
            # 雪: 窓ガラスの外側にだけある。看板・カウンター・ベンチ・植物・天井・窓の枠は背景と一致(人物の範囲 x<=1115 は y 450〜742 をのぞく)
            ok_all = True; info = []
            for nm, (x0, y0, x1, y1) in {'天井': (0, 0, 1536, 228), '看板Portti': (1105, 323, 1315, 415), '看板✈4': (1342, 318, 1505, 400), 'カウンター': (1135, 560, 1536, 740), '観葉植物': (5, 555, 95, 745), '床': (0, 745, 1536, 960)}.items():
                reg = (slice(y0, y1), slice(x0, x1)); m_ = (s[reg] != b[reg]).any(axis=2)
                if nm == '床': m_[:, 440:1200] = False   # 人物の影は床にかかる
                info.append((nm, int(m_.sum()))); ok_all &= (m_.sum() == 0)
            chk('%s: 室内(天井・看板・カウンター・植物・床)に雪が降らない(背景と一致): %s' % (vid, info), ok_all)
            sk = (s != b).any(axis=2) & mk
            chk('%s: 窓ガラスの外側には雪がある(型紙の中で背景から変わった画素 %d)' % (vid, int(sk.sum())), int(sk.sum()) > 3000, int(sk.sum()))
            # 窓の枠(暗い画素)の上にも雪を置かない: 型紙の外=枠。人物(x 880〜1115・y 400〜742)と雪の範囲をのぞいて、背景と一致
            fr = (~mk); fr[:, 440:1115] = False; fr[:228] = False; fr[740:] = False
            dd = ((s != b).any(axis=2) & fr)
            chk('%s: 枠・室内の画素(型紙の外・人物の範囲をのぞく)は背景と一致(はみ出し %d)' % (vid, int(dd.sum())), int(dd.sum()) == 0, int(dd.sum()))
            fs = [snap(pg)[200:700] for _ in range(1)]
            for i in range(6): pg.wait_for_timeout(400); fs.append(snap(pg)[200:700])
            fl = float(np.mean([(fs[i] != fs[i + 1]).any(axis=2).mean() for i in range(len(fs) - 1)]))
            chk('%s: 雪が瞬く(時間で粒の位置が変わる %.3f)' % (vid, fl), fl > .01, round(fl, 4))
        chk('%s: JSエラーなし' % vid, pg.evaluate('window.__errs') == [], pg.evaluate('window.__errs'))
        pg.context.close()
    br.close()
srv.shutdown()
print('\n項目の結果: NG %d' % len(bad)); print('NG一覧:', bad)
sys.exit(1 if bad else 0)

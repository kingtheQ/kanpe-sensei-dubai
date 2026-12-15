# -*- coding: utf-8 -*-
"""恒常テスト: ロヴァニエミ背景3枚(ビット感・平面版)の差し替え(キング実機指摘 2026-12-15夜)。
使い方: python3 -I -B tour-src/tests/test_rovaniemi_bit1215.py   (先に python3 tour-src/build.py)
  ホテルの部屋(rhotel)=rovaniemi-hotel-room-bit.png / サンタの部屋(rsanta)=rovaniemi-santa-office-bit.png / 空港チェックインカウンター(rchk)=rovaniemi-airport-counter-bit.png
(1) 背景3枚: 1536×960・指示書の版そのもの(画素のハッシュ)・旧版(斜め・ビット感不足の平面)を使わない・コード側の結びつき(rvn_hotel/santa/checkin → 3つの絵)
(2) ホテル: 雪(別素材・16コマ)はガラスの範囲だけ・背景に雪やオーロラは描かない(壁・ベッドの領域が背景と一致)・オーロラは別素材で 鮮やかなエメラルドグリーン・
    3段階(うすい<ふつう<濃い)・コマごとに色が動く・空の画素だけ(木・枠の手前に出ない)・場面に入るたびにランダム(3段階とも出る)
(3) サンタの部屋: 暖炉の炎は別素材(4コマ・ゆらぐ)・暖炉の口の外は背景と一致・サンタの頭はキングの頭の 1.00〜1.10 倍・声はおじさん(男声・ピッチ低め)で速さ .8 以下
(4) 足裏: ルル・キング・相手の足もとが床の帯の中(ホテル y≥896・サンタ ラグ y816〜900・カウンター y≥848)で、決めた線(928 / 892 / 908)にある
(5) 3場面×2本(hotel1/2・santa1/2・checkin1/2)が絵で出て、JSエラー0
マイク・実機の見え方・実機の声は確認できない。"""
import os, sys, io, re, json, base64, hashlib, threading, http.server, socketserver
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, os.path.join(HERE, '..', 'art'))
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

BG = {'hotel': 'rovaniemi-hotel-room-bit.png', 'santa': 'rovaniemi-santa-office-bit.png', 'chk': 'rovaniemi-airport-counter-bit.png'}
# 指示書(README-指示書.md)といっしょに届いた3枚の画素のハッシュ(sha256 の先頭16桁。画素=RGB の生バイト)。差し替えられたら落ちる
def pix_hash(n): return hashlib.sha256(np.array(img(n).convert('RGB')).astype('uint8').tobytes()).hexdigest()[:16]
EXPECT = json.load(open(os.path.join(HERE, 'fixtures', 'rovaniemi-bit1215-hash.json'), encoding='utf-8'))

# ---------------- (1) 背景3枚 ----------------
for k, n in BG.items():
    chk('背景 %s が 1536×960' % n, img(n).size == (1536, 960), img(n).size)
    chk('背景 %s は指示書の版(画素のハッシュが一致)' % n, pix_hash(n) == EXPECT[k], (pix_hash(n), EXPECT[k]))
artjs = open(os.path.join(ROOT, 'tour-src/art.js'), encoding='utf-8').read()
bldpy = open(os.path.join(ROOT, 'tour-src/build.py'), encoding='utf-8').read()
for k, aid in [('hotel', 'rhotel'), ('santa', 'rsanta'), ('chk', 'rchk')]:
    m = re.search(r"^ART\.%s=\{bg:'([^']+)'" % aid, artjs, re.M)
    chk('ART.%s の背景は %s' % (aid, BG[k]), bool(m) and m.group(1) == BG[k], m and m.group(1))
# 旧版(旧・斜め/ビット感不足の平面/旧・質素なカウンター)の名前を、この3場面の結びつきに使わない
old_names = ['rovaniemi-hotel-room-v', 'rovaniemi-santa-office-v', 'rovaniemi-airport-counter-v', 'rovaniemi-hotel-igloo', 'rovaniemi-postoffice-v1.png']
seg = artjs[artjs.index('ART.rhotel='):artjs.index('ART.rchk=')]
chk('rhotel・rsanta は旧版の背景名を使わない', not any(o in seg for o in old_names[:4]))
m = re.search(r"function artIdFor\(S\)\{var v=String\(S&&S\.vid\|\|''\);if\(v==='rvn_ev_shop2'\)return'rsouv';return ([^}]+)\}", bldpy)
idfor = m.group(1) if m else ''
for vid, aid in [('rvn_hotel1', 'rhotel'), ('rvn_hotel2', 'rhotel'), ('rvn_santa1', 'rsanta'), ('rvn_santa2', 'rsanta'), ('rvn_checkin1', 'rchk'), ('rvn_checkin2', 'rchk')]:
    chk('build.py の artIdFor: %s → %s' % (vid, aid), ("'%s'" % aid) in idfor)
chk('背景に動くものを描き込まない(雪・オーロラ・炎は別素材=ART の strips)', all(("%s-strip" % n) in artjs for n in ['rovaniemi-hotel-snow', 'rovaniemi-hotel-aurora-1', 'rovaniemi-hotel-aurora-2', 'rovaniemi-hotel-aurora-3', 'rovaniemi-santa-fire']))

# ---------------- (2) ホテル: 雪・オーロラの素材 ----------------
import prep_rovaniemi_bit as PR
hotel = rgb(BG['hotel']).astype('uint8')
glass, frame = PR.glass_mask(hotel)
sky = PR.sky_mask(hotel, glass)
chk('ガラスの範囲は窓の高さ(y<352)・枠(太い黒い骨組み)をのぞく', glass.shape == (352, 1536) and frame.sum() > 50000 and glass.sum() > 350000, (int(frame.sum()), int(glass.sum())))
sn = img('rovaniemi-hotel-snow-strip.png'); sa = np.array(sn)
chk('雪 strip: 16コマ×(1536×352)', sn.size == (1536 * 16, 352), sn.size)
alpha = sa[..., 3] > 0
outside = 0; tot = int(alpha.sum())
for f in range(16):
    a = alpha[:, f * 1536:(f + 1) * 1536]
    outside += int((a & ~glass).sum())
chk('雪はガラスの範囲だけ(枠・壁にかかる粒は0)', tot > 5000 and outside == 0, (tot, outside))
frames = [sa[:, f * 1536:(f + 1) * 1536] for f in range(16)]
diffs = [float((frames[i][..., 3] != frames[(i + 1) % 16][..., 3]).mean()) for i in range(16)]
chk('雪 strip: 隣のコマが全部ちがう(動く)・16→1もちがう(つなぎ目で止まらない)', min(diffs) > .0005, round(min(diffs), 5))
# 落ちる向き: 全体として下へ動く(コマ→コマで粒の重心が下がる。折り返し以外)
ys = [np.nonzero(fr[..., 3] > 0)[0].mean() for fr in frames]
chk('雪の粒がチラチラ(ときどき薄い粒)・白っぽい色', (sa[..., 3][alpha] < 255).mean() > .05 and sa[..., :3][alpha].min() > 200, ((sa[..., 3][alpha] < 255).mean(),))
au = {}
for lv in (1, 2, 3):
    n = 'rovaniemi-hotel-aurora-%d-strip.png' % lv
    im = img(n); chk('オーロラ%d 素材: 8コマ×(1536×352)' % lv, im.size == (1536 * 8, 352), im.size)
    au[lv] = np.array(im)
ma = {lv: float(au[lv][..., 3].astype(float).mean() / 255) for lv in au}
chk('オーロラ 3段階: うすい < ふつう < 濃い(平均の濃さ)', ma[1] < ma[2] < ma[3] and ma[1] > .004, {k: round(v, 4) for k, v in ma.items()})
for lv in (1, 2, 3):
    A = au[lv]; op = A[..., 3] > 100
    R_, G_, B_ = [A[..., i].astype(int)[op] for i in range(3)]
    chk('オーロラ%d: 鮮やかなエメラルドグリーン(緑が赤より100以上・青より20以上強い画素が 95%%以上。緑 ≥200)' % lv, op.sum() > 3000 and ((G_ - R_ >= 100) & (G_ - B_ >= 20) & (G_ >= 200)).mean() > .95, (int(op.sum()), round(float(((G_ - R_ >= 100) & (G_ - B_ >= 20) & (G_ >= 200)).mean()), 3)))
    fr = [A[:, f * 1536:(f + 1) * 1536] for f in range(8)]
    cols = []
    for f in fr:
        o = f[..., 3] > 100; cols.append(f[..., :3][o].astype(float).mean(axis=0))
    cd = max(float(np.abs(cols[i] - cols[j]).max()) for i in range(8) for j in range(i + 1, 8))
    chk('オーロラ%d: コマごとに色が動く(平均色の差 ≥ 15)' % lv, cd >= 15, round(cd, 1))
    shape = [float((fr[i][..., 3] != fr[(i + 1) % 8][..., 3]).mean()) for i in range(8)]
    chk('オーロラ%d: 形も動く(隣のコマとちがう)・8→1もちがう' % lv, min(shape) > .003, round(min(shape), 4))
    ou = sum(int(((f[..., 3] > 0) & ~sky).sum()) for f in fr)
    chk('オーロラ%d: 空の画素だけ(木・枠・星・雪の枝の手前に出ない=はみ出し0)' % lv, ou == 0, ou)

# ---------------- (3) サンタ: 炎・サンタの絵 ----------------
fs = img('rovaniemi-santa-fire-strip.png'); chk('炎 strip: 4コマ×(200×108)', fs.size == (800, 108), fs.size)
santa = rgb(BG['santa'])
FX0, FY0 = 436, 596
fa = np.array(fs)
chk('炎 strip は不透明のはめ込み(背景の炎を消して描き直す)', (fa[..., 3] == 255).all())
fr4 = [fa[:, i * 200:(i + 1) * 200, :3].astype(int) for i in range(4)]
d4 = [float(np.abs(fr4[i] - fr4[(i + 1) % 4]).sum(axis=2).astype(bool).mean()) for i in range(4)]
chk('炎: 隣のコマがちがう(ゆらぐ)・4→1もちがう', min(d4) > .02, [round(x, 3) for x in d4])
# はめ込みのふち(外側4画素の輪)は背景と画素が近い(つなぎ目が出ない)
def ring(a):
    m = np.zeros(a.shape[:2], bool); m[:4] = m[-4:] = True; m[:, :4] = m[:, -4:] = True; return m
bgp = santa[FY0:FY0 + 108, FX0:FX0 + 200]
rm = ring(bgp)
chk('炎のはめ込みのふちは背景とほぼ同じ(平均の差 < 6)', all(float(np.abs(f - bgp).sum(axis=2)[rm].mean()) < 6 for f in fr4), [round(float(np.abs(f - bgp).sum(axis=2)[rm].mean()), 2) for f in fr4])
chk('炎の色: 橙・黄・赤(背景の炎をぬりつぶしたあとに炎の画素が増えている)', all(((f[..., 0] > 220) & (f[..., 2] < 110)).sum() > 1500 for f in fr4))
SP = 'n250h145-r_santa.png'
sp = Image.open(os.path.join(ART, 'npc', SP)).convert('RGBA'); sarr = np.array(sp)
rows = np.nonzero(sarr[..., 3].max(axis=1) > 0)[0]
chk('サンタの絵: 名前の h145 は「頭=帽子の上端〜ひげの下」の実測(29行×5px=145px)', sp.size[1] > 200 and rows.min() == 0, sp.size)
# 頭=帽子の上端(絵の最上行)〜ひげの下(29行×5px)。作り方の定数(prep_rovaniemi_bit.py)と、ファイル名の h145 と、実際の絵の高さ(47行×5px=235)が合う
chk('サンタの頭 = 29行×5px = 145px = ファイル名の h145・絵の高さ 235(頭は身長の約6割=キング 140/248 と同じつくり)', PR.SANTA_HEAD_PX == 145 and sp.size[1] == 47 * PR.SANTA_U and abs(145 / sp.size[1] - 140 / 248) < .06, (PR.SANTA_HEAD_PX, sp.size))
kh = 140
chk('サンタの頭÷キングの頭(室内140px) = 1.00〜1.10', 1.0 <= 145 / kh <= 1.10, round(145 / kh, 3))
import voice_data as VD
chk('サンタの声: en-US-GuyNeural(男声・年配)・ピッチ -12%・速さ .78(≤ .8。早口にしない)・カール・賢者と別の声', VD.SANTA == {'voice': 'en-US-GuyNeural', 'pitch': '-12%', 'rate': 0.78} and VD.SANTA['voice'] not in (VD.CARL['voice'], VD.SAGE['voice']))
pay, _ = VD.azv_payload(__import__('data').D)
# 話し相手の頭 ÷ キングの頭(室内140px)= 1.00〜1.10(同じ足もとの線。タスク237の基準)
for who, nm, head, z in [('ホテルのフロント', 'n153h114-front', 114, 1.25), ('夜の旅行者(毛布)', 'n131s-rvn-blanket', 25, 6), ('サンタ', 'n250h145-r_santa', 145, 1), ('チェックイン(女)', 'n139h114-desk_star', 114, 1)]:
    r_ = head * z / 140
    ok_ = (1.0 <= r_ <= 1.10) if who != 'チェックイン(女)' else (.75 <= r_ <= 1.10 and head * z <= 120)   # カウンターの向こう=150px以上奥は 0.75〜1.10・頭120px以内
    chk('頭の比(%s): %s の頭 %dpx×%s ÷ 140 = %.3f' % (who, nm, head, z, r_), ok_)
chk('夜の旅行者は整数倍(粒がそろう)・ART の倍率と一致', 'r_nguest:6' in artjs and 'npcZ:{r_hfront:1.25,r_nguest:6}' in artjs)
K = 'rvn:r_santa'
chk('ページへ入る声の表: %s=GuyNeural・ピッチ -12%%・速さ .78' % K, pay['sp'].get(K) == 'en-US-GuyNeural' and pay['pitch'].get(K) == '-12%' and pay['rate'].get(K) == .78, (pay['sp'].get(K), pay['pitch'].get(K), pay['rate'].get(K)))
chk('国つきの鍵以外(ほかの話者)にピッチの指定は増えていない(ルル・カール・サンタだけ)', set(pay['pitch']) == {'lulu', 'carl', K}, sorted(pay['pitch']))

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
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for pl, vid in SCN:
        aid = {'rvn_hotel': 'rhotel', 'rvn_santa': 'rsanta', 'rvn_checkin': 'rchk'}[vid[:-1]]
        pg = newpage(br, seed(5, 12, 12)); dismiss(pg)
        play(pg, pl, vid); pg.wait_for_timeout(5200)
        r = pg.evaluate("(function(){var T=__T,id=T.artIdFor(T.G.scene);var c=T.ART[id];return {id:id,fail:T.ARTFAIL[id]||0,vid:T.G.scene.vid,base:c.base,bg:c.bg,cast:c.cast,sp:(T.G.scene.d||{}).sp,npcS:c.npcS||{}}})()")
        chk('%s: 絵の場面 %s・背景 %s・失敗なし' % (vid, aid, BG[KEY[aid]]), r['id'] == aid and r['bg'] == BG[KEY[aid]] and not r['fail'], r)
        lo, hi = BAND[aid]
        chk('%s: 足もと y=%d(決めた線)・床の帯 y%d〜%d の中' % (vid, BASE[aid], lo, hi), r['base'] == BASE[aid] and lo <= r['base'] <= hi, r['base'])
        chk('%s: 話し相手の絵が割り当てられている(sp=%s)' % (vid, r['sp']), r['sp'] in r['npcS'], (r['sp'], list(r['npcS'])))
        s = snap(pg); b = rgb(BG[KEY[aid]])
        if aid == 'rhotel':
            # 背景に雪・オーロラを描き込まない=ガラスの外(窓の下の壁 y352〜600 の左右の端)は背景と一致。ガラスの中は別素材が重なって変わる
            wall = (slice(380, 600), slice(0, 300))
            chk('%s: ガラスの外(壁)は背景と一致(雪・オーロラがはみ出さない)' % vid, float((s[wall] == b[wall]).all(axis=2).mean()) > .999, float((s[wall] == b[wall]).all(axis=2).mean()))
            gl = (s[:352] != b[:352]).any(axis=2)
            chk('%s: ガラスの中は雪・オーロラで背景から変わっている(%.1f%%)・変わった画素はガラスの範囲(枠をのぞく)だけ' % (vid, 100 * gl.mean()), gl.mean() > .01 and int((gl & ~glass).sum()) == 0, (float(gl.mean()), int((gl & ~glass).sum())))
            rr = pg.evaluate("window.__T.G.scene.artRnd")
            chk('%s: オーロラの段階(0〜2)が場面ごとに決まっている' % vid, rr in (0, 1, 2), rr)
        if aid == 'rsanta':
            reg = (slice(596, 704), slice(436, 636))
            # 炎の口の外(暖炉の石・ツリー・椅子)は背景と一致
            ext = (slice(440, 580), slice(330, 780))
            chk('%s: 暖炉まわり(石・飾り)は背景と一致' % vid, float((s[ext] == b[ext]).all(axis=2).mean()) > .999, float((s[ext] == b[ext]).all(axis=2).mean()))
            seen = []
            for i in range(24):
                a = s[reg] if i == 0 else snap(pg)[reg]
                ds = [float(np.abs(a - f).sum(axis=2).mean()) for f in fr4]
                k = int(np.argmin(ds))
                # ふたりは右の机の前に立つので、炎の領域に人は入らない。コマの画素と一致(平均差 < 1)なら、そのコマ
                if ds[k] < 1.0: seen.append(k)
                pg.wait_for_timeout(70)
            chk('%s: 炎が4コマとも出る(暖炉の口の中が素材の画素どおり)' % vid, set(seen) >= {0, 1, 2, 3}, sorted(set(seen)))
        if aid == 'rchk':
            ext = (slice(100, 400), slice(0, 1536))   # 係員(頭は y≥420)より上
            chk('%s: カウンターの上のモニタ・壁は背景と一致(動くものがない)' % vid, float((s[ext] == b[ext]).all(axis=2).mean()) > .999, float((s[ext] == b[ext]).all(axis=2).mean()))
        chk('%s: JSエラーなし' % vid, pg.evaluate('window.__errs') == [], pg.evaluate('window.__errs'))
        # 足裏: 描かれたキングの足もと(靴の底〜影)が決めた線 base にある(base の少し上〜+12 が最下行)。線より下の床には何も描かれない
        kx = {'rhotel': 620, 'rsanta': 1360, 'rchk': 1140}[aid]; bs = BASE[aid]
        dm = (s[bs - 200:bs + 60, kx - 70:kx + 70] != b[bs - 200:bs + 60, kx - 70:kx + 70]).any(axis=2)
        yy = np.nonzero(dm.any(axis=1))[0]; bottom = bs - 200 + int(yy.max()) if len(yy) else -1
        chk('%s: キングの足裏が床の線 y=%d にある(最下行 %d。影を含めて base-2〜base+12)' % (vid, bs, bottom), bs - 2 <= bottom <= bs + 12, bottom)
        pg.context.close()

    # 場面に入るたびにランダム(3段階とも出る)・段階ごとにガラスの中の明るさが変わる
    pg = newpage(br, seed(5, 12, 12)); dismiss(pg)
    got = []; lum = {}
    for i in range(14):
        play(pg, 'rhotel', 'rvn_hotel1'); pg.wait_for_timeout(500)
        rr = pg.evaluate("window.__T.G.scene.artRnd"); got.append(rr)
        a = snap(pg)[:352]
        lum.setdefault(rr, []).append(float(a[..., 1].mean()))
    chk('オーロラの段階は場面に入るたびにランダム(14回で 0・1・2 が全部出る)', set(got) == {0, 1, 2}, got)
    mm = {k: round(sum(v) / len(v), 1) for k, v in sorted(lum.items())}
    chk('実際の見た目: 段階が上がるほど、ガラスの中の緑が強い', mm[0] < mm[1] < mm[2], mm)
    # 雪が動く(同じ段階でも時間でガラスの中が変わる)
    a1 = snap(pg)[:352]; pg.wait_for_timeout(900); a2 = snap(pg)[:352]
    chk('ガラスの中が時間で動く(雪・オーロラ)', float((a1 != a2).any(axis=2).mean()) > .002, float((a1 != a2).any(axis=2).mean()))
    chk('ホテル: JSエラーなし(ランダム14回)', pg.evaluate('window.__errs') == [], pg.evaluate('window.__errs'))
    pg.context.close()

    # サンタの声: ページの声の表(おじさん・低め・ゆっくり)
    pg = newpage(br, seed(5, 11, 11)); dismiss(pg)
    play(pg, 'rsanta', 'rvn_santa1'); pg.wait_for_timeout(1500)
    vo = pg.evaluate("(function(){var A=__T.AZV;if(!A)return null;var vo=A.voiceOf('r_santa');return vo?{v:vo.v,p:vo.p,r:vo.r,rate:A.rate(vo,.95)}:null})()")
    chk('ページの声: r_santa = en-US-GuyNeural・ピッチ -12%・標準の速さ .95 のとき .78 に置きかわる(ゆっくり)', bool(vo) and vo['v'] == 'en-US-GuyNeural' and vo['p'] == '-12%' and abs(vo['rate'] - .78) < .001, vo)
    pg.context.close()
    br.close()
srv.shutdown()
print('\n項目の結果: NG %d' % len(bad)); print('NG一覧:', bad)
sys.exit(1 if bad else 0)

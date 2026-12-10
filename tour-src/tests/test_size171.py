# -*- coding: utf-8 -*-
"""タスク171 常設テスト: 人物の実表示サイズ(場面に置いた実際の描画で測る。素材データの数字では測らない)。
使い方: python3 -I tour-src/tests/test_size171.py [--write]   (--write: いまの測定値を基準ファイルに書く。大きさを意図して変えたときだけ)
測り方: 全14ページの全場面を開き、歩き入りを飛ばした止まった状態で、1536×960 の場面の絵に描かれた人物の絵(drawImage)を記録する。
  ・頭px = 素材の頭の高さ(帽子の上端〜あご。後ろ向きはえりまで) × 描いた縮尺。頭〜足 = 素材の不透明部分の上端〜下端 × 縮尺(切れていない立ち姿だけ)
  ・判定の基準はタスク170で「キングと同じ足もとの線に立つ話し相手は、頭〜足がキングの1.04倍(キング以上)」になった(確認は test_task170 の C)。
    タスク131の「頭の1.0〜1.1倍」とは両立しない(スタッフ約1.9頭身・キング約2.8頭身のため)ので、このテストは頭の比を表示するだけで判定しない
(a) 参考: 頭の比(相手÷キング)の分布と、頭〜足の比(切れていない立ち姿どうし)の分布を表示する
(b) 基準ファイル(fixtures/size171.json)と比べて、キングの頭px・相手の頭の比が 8% を超えて変わった場面がない(大きさの再発防止)。場面の増減も出す
マイク・実機の見え方は確認できない。"""
import os, re, sys, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(HERE, 'flow025'))
from play import serve
from playwright.sync_api import sync_playwright
from PIL import Image
FIX = os.path.join(HERE, 'fixtures', 'size171.json')
TOL = .08   # 待機中の揺れ(呼吸の上下・拡大)で、撮る瞬間により最大で約5%変わるため。これまでの大きさの直し(142・159 など)は1.3〜2倍の変化
WRITE = '--write' in sys.argv
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)

# 素材の頭px(帽子の上端〜あご。後ろ向きはえりまで)。出どころ: タスク138/142 の実測表(test_task142.py)・ファイル名の h<頭px>
KING = {'room-king-idle': 140, 'room-king-walk-a': 102, 'room-king-walk-b': 102, 'tk-king-back': 108, 'hall-king-back': 54, 'wide-king-idle': 70,
        'wide-king-walk-a': 51, 'wide-king-walk-b': 51}
NPC = {'o-front-officer-blue': 54, 'o-front-officer-green-1': 58, 'o-front-officer-green-2': 58, 'o2-front-officer-blue': 118, 'o-front-woman-blonde-suit': 112,
       'hexit-officer': 117, 'ca-front-274': 114, 't-man-dashiki-sit-front': 85, 't2-woman-hijab-front': 110}
def nhead(n):
    m = re.match(r'(?:n\d+|fr19)h(\d+)-', n)
    if m: return int(m.group(1))
    if n.startswith('n131-'): return 70
    return NPC.get(n)

HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,PBY:PBY,startVid:startVid};"
INIT = ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
        "window.__rec=[];function FR(){this.start=function(){window.__rec.push(this)};this.stop=function(){};this.abort=this.stop}"
        "window.SpeechRecognition=FR;window.webkitSpeechRecognition=FR;"
        "window.__dr=null;(function(){var o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(im){"
        "try{if(window.__dr&&this.canvas.id==='sceneA'&&im&&im.src){var a=arguments,n=im.src.split('/').slice(-2).join('/').replace(/\\.png.*$/,''),r;"
        "if(a.length===9)r=[a[1],a[2],a[3],a[4],a[5],a[6],a[7],a[8]];else if(a.length===5)r=[0,0,im.naturalWidth,im.naturalHeight,a[1],a[2],a[3],a[4]];else r=[0,0,im.naturalWidth,im.naturalHeight,a[1],a[2],im.naturalWidth,im.naturalHeight];"
        "var m=this.getTransform();window.__dr.push([n,im.naturalWidth,im.naturalHeight].concat(r).concat([m.a,m.d,m.e,m.f]))}}catch(e){}"
        "return o.apply(this,arguments)}})();")
ART = os.path.join(ROOT, 'tour', 'assets', 'art')
_bb = {}
def bbox(n):
    if n in _bb: return _bb[n]
    f = os.path.join(ART, n + '.png') if not n.startswith('art/') else os.path.join(ART, n.split('/', 1)[1] + '.png')
    if not os.path.exists(f): _bb[n] = None; return None
    a = Image.open(f).convert('RGBA').split()[3]
    _bb[n] = (a.size, a.point(lambda v: 255 if v > 40 else 0).getbbox()); return _bb[n]
def figures(spr):
    best = {}
    for s in spr or []:
        n, nw, nh, sx, sy, sw, sh, dx, dy, dw, dh, ma, md, me, mf = s
        if nw >= 1000 or 'strip' in n or md < 0 or sh <= 0: continue
        b = bbox(n)
        if not b or not b[1]: continue
        (W, H), (x0, y0, x1, y1) = b
        top, bot = max(y0, sy), min(y1, sy + sh)
        if bot <= top: continue
        k = dh / sh * abs(md); base = n.split('/')[-1]
        y_top = (dy + (top - sy) * dh / sh) * md + mf; y_bot = (dy + (bot - sy) * dh / sh) * md + mf
        rec = {'n': base, 'k': k, 'vis': (bot - top) * k, 'cut': (bot - top) < (y1 - y0) - 2 or y_bot > 958 or y_top < 2}
        if base not in best or rec['vis'] > best[base]['vis']: best[base] = rec
    return list(best.values())
def measure(spr):
    f = figures(spr)
    kg = [x for x in f if x['n'] in KING]
    if not kg: return None
    K = max(kg, key=lambda x: x['vis']); kh = KING[K['n']] * K['k']
    out = {'king': K['n'], 'kh': round(kh, 1), 'kfull': None if K['cut'] else round(K['vis']), 'npc': {}}
    for x in f:
        h = nhead(x['n'])
        if h and x['n'] not in KING and 'lulu' not in x['n']:
            out['npc'][x['n']] = {'r': round(h * x['k'] / kh, 3), 'full': None if x['cut'] or K['cut'] else round(x['vis'] / K['vis'], 3)}
    return out

PAGES = ['', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
M = {}; ERR = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for page in PAGES:
        ctx = br.new_context(viewport={'width': 390, 'height': 750}); ctx.add_init_script(INIT); pg = ctx.new_page()
        pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
        def hk(route):
            x = route.fetch(); route.fulfill(response=x, body=x.text().replace(HOOK, EXPOSE + HOOK, 1))
        pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
        pg.goto('%s/tour/%sindex.html?ev=all&fr=quiet&mr=0' % (BASE, page + '/' if page else '')); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(500); pg.mouse.click(4, 375)
        vids = [x for k, l in pg.evaluate("()=>{var r=[];for(var k in __T.PBY){var v=__T.PBY[k].v;if(v)r.push([k,v])}return r}") for x in l]
        for vid in vids:
            key = (page or 'nbo') + ':' + vid
            if key in M: continue
            try:
                pg.evaluate("(v)=>{var T=__T;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0){T.startVid(T.PBY[k],v,'ev');return}}}", vid)
                pg.wait_for_timeout(200); pg.evaluate('()=>{__T.G.scene.artT0=-100}'); pg.wait_for_timeout(400)
                pg.evaluate('()=>{window.__dr=[]}'); pg.wait_for_timeout(230)
                M[key] = measure(pg.evaluate('()=>{var d=window.__dr;window.__dr=null;return d}'))
            except Exception as ex:
                ERR[key] = str(ex)[:120]
        ctx.close()
    br.close()

print('測った場面 %d(キングが描かれた場面 %d・相手の頭が分かる場面 %d)・開けなかった %d' % (len(M), sum(1 for v in M.values() if v), sum(1 for v in M.values() if v and v['npc']), len(ERR)))
chk('0 全場面が開けた', not ERR, list(ERR.items())[:3])
# (a)
rs = sorted(x['r'] for v in M.values() if v for x in v['npc'].values())
if rs: print('     参考 頭の比(相手÷キング) %d組: 最小 %.2f・中央 %.2f・最大 %.2f・0.98〜1.12 の内 %d組' % (len(rs), rs[0], rs[len(rs) // 2], rs[-1], sum(1 for r in rs if .98 <= r <= 1.12)))
# 参考: 頭〜足の高さの比(切れていない立ち姿どうし)
full = [(k, n, x['full']) for k, v in sorted(M.items()) if v for n, x in v['npc'].items() if x['full']]
print('     参考 頭〜足の比(相手÷キング・切れていない立ち姿どうし %d組): 1.0〜1.1 の外 %d組' % (len(full), sum(1 for _, _, f in full if not (.98 <= f <= 1.12))))
# (b)
if WRITE:
    json.dump(M, open(FIX, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True); print('基準ファイルを書いた', FIX)
else:
    old = json.load(open(FIX, encoding='utf-8')) if os.path.exists(FIX) else None
    chk('b 基準ファイルがある', old is not None)
    if old is not None:
        moved = []
        for key in sorted(set(old) & set(M)):
            a, b = old[key], M[key]
            if (a is None) != (b is None): moved.append((key, 'キングの有無', bool(a), bool(b))); continue
            if not a: continue
            if a['king'] != b['king'] or abs(a['kh'] - b['kh']) > a['kh'] * TOL: moved.append((key, 'キング', a['king'], a['kh'], b['king'], b['kh']))
            for n in set(a['npc']) | set(b['npc']):
                x, y = a['npc'].get(n), b['npc'].get(n)
                if not x or not y or abs(x['r'] - y['r']) > TOL: moved.append((key, n, x and x['r'], y and y['r']))
        chk('b 基準から 8%% を超えて変わった大きさがない(%d場面を比較)' % len(set(old) & set(M)), not moved, moved[:10])
        chk('b 場面の増減(基準にない %d・なくなった %d)' % (len(set(M) - set(old)), len(set(old) - set(M))), not (set(old) - set(M)), sorted(set(old) - set(M))[:5])
        if set(M) - set(old): print('     新しい場面(基準に足すには --write):', sorted(set(M) - set(old))[:10])
print('\n失敗', len(bad), bad)
sys.exit(1 if bad else 0)

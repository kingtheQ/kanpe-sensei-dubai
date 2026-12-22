# -*- coding: utf-8 -*-
"""ルルのポケットの「世界マップ」(キング 2026-12-20)の恒常テスト。使い方: python3 tour-src/tests/test_pocketmap.py [shots]
キングの言葉: 「ルルのポケット(道具箱)の中に『世界マップ』を入れてください。クリックすると世界一周のルートが見られ、今いる都市が分かり、
済んだ都市にはスタンプが付く形。設定画面には入れないこと。」「世界マップを開いたときの音は、小さめのタイトル/オープニング曲ではなく、もう一つのテーマソング」
確かめること:
  A. ナイロビと14都市のページに入り、終わりのページ・ドバイ・グアム・world には入らない。設定パネルには入れていない。通信しない・保存に書かない。
  B. 曲はメインテーマ song-theme.mp3(This Is My Promise, Lulu)。タイトルの曲 song-chant.mp3(Travel Together)ではない。
  C. (ブラウザ) 15ページとも、地図の 🔊 の左に 🎒 が1つ → ポケット → 🗺 世界マップ → 区間の線・済んだ都市の赤いスタンプ・いまの都市の輪と「いま」。
  D. (ブラウザ) 開くと曲がだんだん大きくなり、地図の音楽を止める。閉じるとだんだん小さくなって止まり、地図の音楽に戻す。音オフなら鳴らさない。
  E. (ブラウザ) 水晶やきっかけ帳のポケットがあるときは 🎒 を2つ出さない。水晶のポケットの中にも「世界マップ」。
  shots を付ける(または GitHub Actions の中)と、開いた世界マップの画像を残す(ci-results/shots-pocketmap/ か docs/pm/deliverables/pocketmap-shots/)。
実機の音量・指の感触は見ない(実機で確認)。"""
import os, re, sys, json, threading, http.server, socketserver
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)
rd = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read()

CITIES = ['', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
PAGES = ['tour/' + (c + '/' if c else '') for c in CITIES]
CITY_ID = {'': 'nairobi'}
for c in CITIES[1:]: CITY_ID[c] = c

# ---------------- ソース ----------------
src = rd('tour-src/pocketmap.js')
code = re.sub(r'/\*.*?\*/', '', src, flags=re.S)
chk('A 通信しない(fetch・XMLHttpRequest・sendBeacon・WebSocket なし)', not re.search(r'\bfetch\s*\(|XMLHttpRequest|sendBeacon|WebSocket', code))
chk('A 保存に書かない(localStorage.setItem・removeItem なし)', 'setItem' not in code and 'removeItem' not in code)
chk('A 設定パネル(sSec)には入れない', 'sSec' not in code and 'せってい' not in code)
chk('A 見本(pkdemo)は点検モードだけ・保存を変えない', "if(!window.__CHK)return -1;" in code)
chk('B 曲はメインテーマ song-theme.mp3', "'song-theme.mp3'" in code and 'song-chant' not in code)
for p in PAGES:
    t = rd(p + 'index.html')
    chk('A %s に世界マップのポケットが入っている' % p, t.count('var PKMAP=(function(){') == 1 and t.count('<polygon') >= 20 and "/*PKLAND*/''" not in t)
for p in ['tour/ending/index.html', 'dubai/index.html', 'guam/index.html']:
    chk('A %s には入らない' % p, 'var PKMAP=(function(){' not in rd(p))
# 2026-12-21夜(fix1221 段階7「次の国への飛行機演出」): world/index.html には、次の都市へ飛ぶ演出(PKMAP.legFly)のためだけに入れる。
# __PKM_NOINIT を先に立てるので、🎒 のボタンもポケットも出さない(地図の画面は前のまま)。
_w = rd('world/index.html')
chk('A world/index.html には飛ぶ演出(legFly)のためだけに入る(__PKM_NOINIT が先・ポケットは出さない)',
    _w.count('var PKMAP=(function(){') == 1 and 0 <= _w.find('window.__PKM_NOINIT=1') < _w.find('var PKMAP=(function(){') and 'legFly' in _w)
cj, sj = rd('tour-src/crystal.js'), rd('tour-src/stalk.js')
chk('E 水晶のポケットの中に「🗺 世界マップ」', "btn('🗺 世界マップ',function(){ovClose();PKMAP.open()})" in cj and "'ルルのポケット'));wmRow(c);" in cj)
chk('E きっかけ帳のポケットは、世界マップときっかけ帳の2つを出す', "PKMAP.menu([{t:'きっかけ帳',f:book}])" in sj)
chk('B 曲のファイルがある', os.path.getsize(os.path.join(ROOT, 'tour/assets/song/song-theme.mp3')) > 500000)

# ---------------- ブラウザ ----------------
try:
    from playwright.sync_api import sync_playwright
except Exception:
    print('ブラウザ(playwright)が無いので、ブラウザの確認は飛ばした')
    sys.exit(1 if bad else 0)

class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = 'http://127.0.0.1:%d/' % srv.server_address[1]
SHOTS = None
if 'shots' in sys.argv[1:]: SHOTS = os.path.join(ROOT, 'docs', 'pm', 'deliverables', 'pocketmap-shots')
elif os.environ.get('GITHUB_ACTIONS'): SHOTS = os.path.join(ROOT, 'ci-results', 'shots-pocketmap')
if SHOTS: os.makedirs(SHOTS, exist_ok=True)

STAR = [('HND', 'NBO'), ('NBO', 'DOH'), ('DOH', 'RVN'), ('RVN', 'ATH'), ('ATH', 'FCO'), ('FCO', 'ZRH'), ('ZRH', 'FRA'), ('FRA', 'LON'), ('LON', 'LIS'),
        ('LIS', 'JFK'), ('JFK', 'HNL'), ('HNL', 'AKL'), ('AKL', 'SYD'), ('SYD', 'SIN'), ('SIN', 'BKK'), ('BKK', 'HND')]
def init_js(landed, cleared, snd=True, at='haneda'):
    trip = {'v': 1, 'trip': 1, 'rev': 187, 'tk': 'star', 'day': 12, 'td': 13, 'ph': 'morning', 'bun': 1,
            'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < landed else 0, 'l': 1 if i < landed else 0} for i, (a, b) in enumerate(STAR)],
            'days': [], 'cur': {'led': [], 'pick': []}}
    w = {'v': 1, 'at': at, 'seen': dict((k, 1) for k in cleared), 'cleared': dict((k, 1) for k in cleared)}
    return ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
            "try{speechSynthesis.speak=function(u){setTimeout(function(){try{if(u.onend)u.onend({})}catch(e){}},5)};speechSynthesis.cancel=function(){}}catch(e){}"
            "window.SpeechRecognition=undefined;window.webkitSpeechRecognition=undefined;"
            "if(!sessionStorage.getItem('pk-seed')){sessionStorage.setItem('pk-seed','1');"
            "['','chk1:'].forEach(function(P){localStorage.setItem(P+'kanpe-trip-v1',%s);localStorage.setItem(P+'kanpe-world-v1',%s);localStorage.setItem(P+'kanpe-tour-save-v1',%s);"
            "localStorage.setItem(P+'kd_snd',%s);localStorage.setItem(P+'kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))})}"
            % (json.dumps(json.dumps(trip)), json.dumps(json.dumps(w)), json.dumps(json.dumps({'ticket': 'star', 'seen': {}})), json.dumps('on' if snd else 'off')))
# ?check=1 では check_shim.js が localStorage の名前を chk1: へ向けるので、両方に置く

INFO = """()=>{var o=document.getElementById('pkmOv'),sv=o&&o.querySelector('svg');if(!sv)return null;
 var t=[].map.call(sv.querySelectorAll('text'),function(x){return x.textContent});
 var vb=sv.viewBox.baseVal,r=sv.getBoundingClientRect();
 var lab=[].map.call(sv.querySelectorAll('text'),function(x){var b=x.getBoundingClientRect();return [x.textContent,b.left,b.top,b.right,b.bottom]});
 var ov=[];for(var i=0;i<lab.length;i++)for(var j=i+1;j<lab.length;j++){var a=lab[i],b=lab[j];var ix=Math.min(a[3],b[3])-Math.max(a[1],b[1]),iy=Math.min(a[4],b[4])-Math.max(a[2],b[2]);if(ix>2&&iy>2)ov.push(a[0]+'×'+b[0]+' '+Math.round(ix)+'x'+Math.round(iy))}
 return {paths:sv.querySelectorAll('path').length,solid:[].filter.call(sv.querySelectorAll('path'),function(p){return !p.getAttribute('stroke-dasharray')}).length,
  stamps:sv.querySelectorAll('g.pkm-stamp').length,edge:sv.querySelectorAll('text.pkm-edge').length,now:t.filter(function(x){return /^いま /.test(x)}),labels:t,ring:sv.querySelectorAll('.pkm-now').length,
  land:sv.querySelectorAll('polygon').length,w:r.width,h:r.height,overlap:ov,
  lu:(o.querySelector('.lu')||{}).textContent||'',list:[].map.call(o.querySelectorAll('.pkmlist li'),function(x){return x.textContent})}}"""
ERR = []
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    def openp(page, landed=4, cleared=('haneda', 'nairobi', 'doha', 'rovaniemi'), snd=True, vp=(390, 844), at='haneda'):
        ctx = br.new_context(viewport={'width': vp[0], 'height': vp[1]})
        ctx.add_init_script(init_js(landed, cleared, snd, at)); pg = ctx.new_page()
        pg.on('pageerror', lambda e, p=page: ERR.append(p + ' ' + str(e)[:200]))
        pg.goto(BASE + page + '?check=1'); pg.wait_for_timeout(1500)
        pg.evaluate("()=>{try{if(G.view!=='map')showMap()}catch(e){}}")
        pg.wait_for_timeout(900)
        return ctx, pg
    for page in PAGES:
        cid = CITY_ID[page[5:].strip('/')]
        ctx, pg = openp(page, at=cid)
        b = pg.evaluate("()=>{var m=document.getElementById('mapPocket'),s=document.getElementById('sndBtn');return {has:!!m,n:document.querySelectorAll('#mapPocket,#crysPocket,#stalkPocket').length,"
                        "aria:m&&m.getAttribute('aria-label'),next:m&&m.nextElementSibling===s,vis:!!(m&&m.offsetParent)}}")
        chk('C %s 地図の 🔊 の左に 🎒 が1つ' % page, b['has'] and b['n'] == 1 and b['aria'] == 'ルルのポケット' and b['next'] and b['vis'], b)
        if not b['has']: ctx.close(); continue
        e0 = pg.evaluate("()=>window.__errs.length"); p0 = len(ERR)
        pg.evaluate("()=>document.getElementById('mapPocket').click()"); pg.wait_for_timeout(300)
        mt = pg.evaluate("()=>{var o=document.getElementById('pkmOv');return o?[].map.call(o.querySelectorAll('button'),function(x){return x.textContent}):null}")
        chk('C %s ポケットの中に「🗺 世界マップ」' % page, bool(mt) and mt[0] == '🗺 世界マップ' and 'とじる' in mt, mt)
        pg.evaluate("()=>[].filter.call(document.querySelectorAll('#pkmOv button'),function(b){return /世界マップ/.test(b.textContent)})[0].click()"); pg.wait_for_timeout(180)
        v0 = pg.evaluate("()=>PKMAP.vol()")
        pg.wait_for_timeout(1000)
        d = pg.evaluate(INFO)
        st = pg.evaluate("()=>({play:PKMAP.playing(),held:PKMAP.held(),vol:PKMAP.vol(),file:PKMAP.file})")
        chk('C %s 世界一周の16区間を線で(大西洋の区間は端をまたいで2本)' % page, d and d['paths'] == 17 and d['land'] >= 40, d and d['paths'])
        chk('C %s 地図の端に「ヨーロッパへ ▶」「◀ アメリカへ」' % page, d and d['edge'] == 2)
        chk('C %s 着いた4区間は実線' % page, d and d['solid'] == 4, d and d['solid'])
        chk('C %s 済んだ都市(ナイロビ・ドーハ・ロヴァニエミ)に赤いスタンプ。羽田には付けない' % page, d and d['stamps'] == (3 if cid not in ('nairobi', 'doha', 'rovaniemi') else 3), d and d['stamps'])
        want = {'nairobi': 'ナイロビ', 'doha': 'ドーハ', 'rovaniemi': 'ロヴァニエミ', 'athens': 'アテネ', 'rome': 'ローマ', 'zurich': 'チューリッヒ', 'frankfurt': 'フランクフルト',
                'london': 'ロンドン', 'lisbon': 'リスボン', 'newyork': 'ニューヨーク', 'honolulu': 'ホノルル', 'sydney': 'シドニー', 'singapore': 'シンガポール', 'bangkok': 'バンコク'}[cid]
        chk('C %s いまの都市に輪と「いま」' % page, d and d['now'] == ['いま ' + want] and d['ring'] == 1 and ('いまは ' + want) in d['lu'], d and (d['now'], d['lu']))
        chk('C %s 一覧: 1 羽田(スタート)〜16 羽田(ゴール)、乗り継ぎはオークランド' % page,
            d and d['list'][0].startswith('1 羽田(スタート)') and d['list'][-1].startswith('16 羽田(ゴール)') and '(乗り継ぎ オークランド)' in d['list'], d and d['list'])
        chk('C %s 札が重ならない' % page, d and not d['overlap'], d and d['overlap'])
        chk('D %s 開くとメインテーマが少しずつ大きく鳴り、地図の音楽を止める' % page,
            st['play'] and st['held'] and st['file'].endswith('song/song-theme.mp3') and 0 <= v0 < .5 and abs(st['vol'] - .55) < .02, (v0, st))
        if SHOTS: pg.screenshot(path=os.path.join(SHOTS, (cid or 'nbo') + '.png'))
        pg.evaluate("()=>[].filter.call(document.querySelectorAll('#pkmOv button'),function(b){return b.textContent==='とじる'})[0].click()"); pg.wait_for_timeout(150)
        mid = pg.evaluate("()=>({open:!!document.getElementById('pkmOv'),vol:PKMAP.vol()})")
        pg.wait_for_timeout(600)
        st2 = pg.evaluate("()=>({play:PKMAP.playing(),held:PKMAP.held()})")
        chk('D %s 閉じると少しずつ小さくなって止まり、地図の音楽に戻す' % page, not mid['open'] and 0 < mid['vol'] < .55 and not st2['play'] and not st2['held'], (mid, st2))
        ne = pg.evaluate("(n)=>window.__errs.slice(n)", e0) + ERR[p0:]
        chk('A %s ポケットと世界マップを開け閉めしてもJSのエラーなし' % page, not ne, ne)
        ctx.close()
    # 音オフ
    ctx, pg = openp('tour/athens/', snd=False, at='athens')
    pg.evaluate("()=>PKMAP.open()"); pg.wait_for_timeout(400)
    chk('D 音オフなら曲を鳴らさない(世界マップは開く)', pg.evaluate("()=>!!document.getElementById('pkmOv')&&!PKMAP.playing()"))
    ctx.close()
    # 横長の画面(タブレット)
    ctx, pg = openp('tour/newyork/', landed=10, cleared=('haneda', 'nairobi', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon'), vp=(1024, 768), at='newyork')
    pg.evaluate("()=>PKMAP.open()"); pg.wait_for_timeout(900); d = pg.evaluate(INFO)
    chk('C 旅の後半(ニューヨーク・10区間)でもスタンプ9こ・実線11本(着いた10区間のうちリスボン→ニューヨークは地図の端で2本)', d and d['stamps'] == 9 and d['solid'] == 11, d and (d['stamps'], d['solid']))
    chk('C 横長の画面でも札が重ならない', d and not d['overlap'], d and d['overlap'])
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'newyork-tablet.png'))
    ctx.close()
    # 水晶・きっかけ帳のポケットがあるとき
    ctx, pg = openp('tour/', at='nairobi')
    pg.evaluate("()=>{var r=document.getElementById('sndBtn'),b=document.createElement('button');b.id='crysPocket';b.textContent='🎒';r.parentNode.insertBefore(b,r)}")
    pg.wait_for_timeout(900)
    chk('E 水晶のポケットがあるときは 🎒 を2つ出さない', pg.evaluate("()=>document.querySelectorAll('#mapPocket,#crysPocket,#stalkPocket').length===1&&!document.getElementById('mapPocket')"))
    pg.evaluate("()=>{CRYS.pocket()}"); pg.wait_for_timeout(300)
    has = pg.evaluate("()=>{var o=document.querySelector('.crysov');return o?[].map.call(o.querySelectorAll('button'),function(x){return x.textContent}):null}")
    chk('E 水晶のポケットの中に「🗺 世界マップ」', bool(has) and '🗺 世界マップ' in has, has)
    pg.evaluate("()=>[].filter.call(document.querySelectorAll('.crysov button'),function(b){return /世界マップ/.test(b.textContent)})[0].click()"); pg.wait_for_timeout(400)
    chk('E 水晶のポケットから世界マップが開く', pg.evaluate("()=>!!document.getElementById('pkmOv')&&!document.querySelector('.crysov')"))
    pg.evaluate("()=>{var b=document.getElementById('crysPocket');if(b&&b.parentNode)b.parentNode.removeChild(b)}")   # 水晶をもらっていないので、水晶のポケットを閉じたとき crystal.js が自分で消すこともある; pg.wait_for_timeout(900)
    st3 = pg.evaluate("()=>({map:!!document.getElementById('mapPocket'),crys:!!document.getElementById('crysPocket'),stalk:!!document.getElementById('stalkPocket'),snd:!!document.getElementById('sndBtn'),ov:!!document.getElementById('pkmOv')})")
    chk('E 水晶のポケットが消えたら、また 🎒 が出る', st3['map'] and not st3['crys'], st3)
    ctx.close()
    br.close()
if ERR: print('INFO ページを開いたときのエラー(この部品の前から。数えない)', len(ERR), ERR[:3])
print('NG件数', len(bad))
sys.exit(1 if bad else 0)

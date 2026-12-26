# -*- coding: utf-8 -*-
"""2026-12-26 ストアに出す前の表示の直し、の恒常テスト。使い方: python3 tour-src/tests/test_storefix1226.py [写真を置くフォルダ]
  S  「私用」の札・旧い名前・「20の空港」が、遊ぶ人の見る所に無い。14都市は旅の都市の数と同じ / licenses.txt に、使っているものと全文がある
  T  タイトル画面の1文が、390×844 と 320×538 で1行に収まる
  W  地図の天気: いまの天気のときだけ小さく「Open-Meteo」。リンク先が正しい・札や丸に新しく重ならない・画面の中。平年値のときは出ない
  C  せってい「クレジット」: ふだんは1つだけ・押すと6つ・licenses.txt が開ける・とじるで戻る・44px以上・はみ出しなし
写真のフォルダを渡すと、直す前(origin/main)と後を同じ画面で撮る。実機(Android)は、ここでは分からない(未確認)。"""
import json, os, re, subprocess, sys, tempfile, threading, http.server, socketserver
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []; cnt = [0]
def chk(n, ok, v=''):
    cnt[0] += 1; print(('OK  ' if ok else 'NG  ') + n, '' if ok else v, flush=True)
    if not ok: bad.append(n)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
OUT = sys.argv[1] if len(sys.argv) > 1 else None
if OUT: os.makedirs(OUT, exist_ok=True)
CITIES = ['doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
TOUR = ['tour/index.html', 'tour/ending/index.html'] + ['tour/%s/index.html' % c for c in CITIES]

# ---------------- 静的 ----------------
def shown(h): return re.sub(r'/\*.*?\*/|<!--.*?-->', '', h, flags=re.S)
for pg in TOUR + ['world/index.html', 'index.html', 'dubai/index.html', 'guam/index.html']:
    h = shown(rd(pg)); t = re.search(r'<title>([^<]*)</title>', h).group(1)
    chk('S1 %s: 「私用」「カンペ先生」「20の空港」が無い・題は 空港えいご物語' % pg, not re.search('私用|カンペ先生|20の空港', h) and t.startswith('空港えいご物語'), (t, re.findall('.{12}(?:私用|カンペ先生|20の空港).{8}', h)[:3]))
w = rd('world/index.html'); impl = re.findall(r'(\w{3}):1', re.search(r'var IMPL=\{([^}]*)\}', w).group(1)); n = int(re.search(r'<p>ルルと 世界(\d+)都市で えいごを はなそう</p>', w).group(1))
chk('S2 タイトルの都市の数は、遊べる都市の数(羽田のほか)と同じ', n == len([x for x in impl if x != 'HND']) == 14, (n, impl))
lic, cr = rd('licenses.txt'), rd('tour-src/credits1226.js')
for name in ['Open-Meteo', 'M PLUS Rounded 1c', 'Zen Kurenaido', 'DotGothic16', 'Noto Emoji', 'CMU Pronouncing Dictionary', 'Speech SDK', 'Pocket TTS', 'pocket-tts-js', 'ONNX Runtime']:
    chk('S3 %s: 画面と licenses.txt の両方にある' % name, name in cr and name in lic)
chk('S4 licenses.txt に全文(OFL・Apache・CMU・MIT)がある', all(x in lic for x in ['SIL OPEN FONT LICENSE Version 1.1', 'END OF TERMS AND CONDITIONS', 'CARNEGIE MELLON UNIVERSITY ``AS IS', 'THE SOFTWARE IS PROVIDED "AS IS"']))
fam = set(x.replace('+', ' ') for p in TOUR + ['world/index.html'] for u in re.findall(r'fonts\.googleapis\.com/css2\?([^"\')]*)', rd(p)) for x in re.findall(r'family=([^:&]+)', u))
chk('S5 読みこむ字は、全部クレジットにある', len(fam) >= 3 and all(f in cr and f in lic for f in fam), fam)
chk('S6 「のの」が無い(せっていの かいわの数)', not any('のの かいわ' in rd(p) for p in TOUR))

# ---------------- 動作 ----------------
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
def serve(root):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=root, **k)
        def log_message(s, *a): pass
    s = Q(('127.0.0.1', 0), H); threading.Thread(target=s.serve_forever, daemon=True).start(); return 'http://127.0.0.1:%d' % s.server_address[1]
from playwright.sync_api import sync_playwright
def page(br, w, h, wx=True, scale=1):
    p = br.new_page(viewport={'width': w, 'height': h}, device_scale_factor=scale)
    p.add_init_script("try{localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));localStorage.setItem('kanpe-voice-v1',JSON.stringify({v:1,ai:1,consent:{az:false,at:1,ver:99}}))}catch(e){}")
    def route(r):
        u = r.request.url
        if wx and 'api.open-meteo.com' in u:
            one = {'current': {'temperature_2m': 17.2, 'relative_humidity_2m': 60, 'weather_code': 3}}; k = u.split('latitude=')[1].split('&')[0].count(',') + 1
            r.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps(one if k == 1 else [one] * k)); return
        if '127.0.0.1' in u or (OUT and 'fonts.g' in u): r.continue_(); return
        r.abort()
    p.route('**/*', route); p.errs = []; p.on('pageerror', lambda e: p.errs.append(str(e)[:200])); return p
def shot(p, n):
    if OUT: p.wait_for_timeout(300); p.screenshot(path=os.path.join(OUT, n + '.png'))
def city(p, base, c): p.goto('%s/tour/%sindex.html?check=1' % (base, c + '/' if c else '')); p.wait_for_function("()=>typeof OM198!=='undefined'&&document.querySelectorAll('#omap .om-spot').length", timeout=30000); p.wait_for_timeout(900)
HITS = """()=>{function R(e){var r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]}
 var W=document.getElementById('omwx'),c=W.querySelector('.omcr');function hit(n){var o=[];[W].concat(n?[n]:[]).forEach(function(q){var w=R(q);document.querySelectorAll('#omap .om-disc,#omap .om-plate').forEach(function(e,i){var b=R(e),x=Math.min(w[2],b[2])-Math.max(w[0],b[0]),y=Math.min(w[3],b[3])-Math.max(w[1],b[1]);if(b[2]>b[0]&&x>1&&y>1)o.push(i)})});return o}
 if(!c)return {c:null};var on=hit(c);c.style.display='none';var off=hit();c.style.display='';var r=R(c),w=R(W);
 return {c:c.textContent,href:c.href,rel:c.rel,target:c.target,fs:parseFloat(getComputedStyle(c).fontSize),add:on.filter(function(i){return off.indexOf(i)<0}),ck:Math.min.apply(null,[].map.call(W.querySelectorAll('span,.omck'),function(e){return Math.round((R(e)[1]-r[3])*10)/10})),inside:r[0]>=w[0]&&r[2]<=w[2]&&r[1]>=R(document.getElementById('map'))[1]&&w[0]>=0&&w[2]<=innerWidth}}"""
def settings(p): p.click('#mapView .setbtn:not(.wb)', timeout=8000); p.wait_for_selector('#setView:not([hidden])')
with sync_playwright() as pw:
    base = serve(ROOT); br = pw.chromium.launch(args=['--no-sandbox'])
    for w_, h_ in [(390, 844), (320, 538)]:
        p = page(br, w_, h_, scale=2 if OUT else 1); p.goto(base + '/world/index.html'); p.wait_for_selector('#sTitle .logo p'); p.wait_for_timeout(1500)
        r = p.evaluate("()=>{var e=document.querySelector('#sTitle .logo p'),g=document.createRange();g.selectNodeContents(e);var b=g.getBoundingClientRect();return {n:g.getClientRects().length,l:b.left,r:b.right,w:innerWidth,t:document.title}}")
        chk('T1 %d×%d: タイトルの1文が1行・画面の中' % (w_, h_), r['n'] == 1 and r['l'] >= 0 and r['r'] <= r['w'] and r['t'] == '空港えいご物語', r); chk('T2 %d×%d JSエラーなし' % (w_, h_), not p.errs, p.errs)
        if w_ == 390: shot(p, 'title-after')
        p.close()
        for c in [''] + CITIES:
            p = page(br, w_, h_); city(p, base, c); r = p.evaluate(HITS)
            chk('W1 %d×%d %s: 天気の札に Open-Meteo・リンク・画面の中・札や丸や時刻に新しく重ならない' % (w_, h_, c or 'nairobi'), r['c'] == 'Open-Meteo' and r['href'] == 'https://open-meteo.com/' and r['target'] == '_blank' and 'noopener' in r['rel'] and r['fs'] >= 10 and not r['add'] and r['inside'] and r['ck'] >= -1, r)
            chk('W2 %d×%d %s: 「私用」の札が無い・JSエラーなし' % (w_, h_, c or 'nairobi'), not p.query_selector('#mapView .badge') and not p.errs, p.errs); p.close()
    p = page(br, 390, 844, wx=False); city(p, base, 'athens'); chk('W3 天気が取れず平年値のときは、出どころを出さない', p.get_attribute('#omwx', 'data-typ') == '1' and not p.query_selector('#omwx .omcr'), p.inner_text('#omwx')); p.close()
    for w_, h_ in [(390, 844), (320, 538)]:
        for c in ['', 'athens']:
            t = '%d×%d %s' % (w_, h_, c or 'nairobi'); p = page(br, w_, h_, scale=2 if OUT else 1); city(p, base, c)
            if OUT and w_ == 390 and c: shot(p, 'map-after')
            settings(p); chk('C1 %s: せっていに「クレジット」が1つ・閉じている' % t, len(p.query_selector_all('#cred1226')) == 1 and p.is_visible('#cred1226>.btn') and not p.is_visible('#cred1226 .airp'))
            p.evaluate("()=>document.getElementById('cred1226').scrollIntoView({block:'end'})")
            if w_ == 390 and c: shot(p, 'settings-closed-after')
            p.click('#cred1226>.btn'); p.evaluate("()=>document.getElementById('cred1226').scrollIntoView({block:'start'})")
            if w_ == 390 and c: shot(p, 'settings-open-after')
            r = p.evaluate("()=>{var s=document.getElementById('cred1226'),v=document.getElementById('setView');return {rows:s.querySelectorAll('.crrow').length,ov:[s.scrollWidth-s.clientWidth,v.scrollWidth-v.clientWidth],h:[].map.call(s.querySelectorAll('a,button'),function(e){return e.offsetParent?Math.round(e.getBoundingClientRect().height):99}),a:[].map.call(s.querySelectorAll('a'),function(a){return a.href})}}")
            chk('C2 %s: 開くと6つ・はみ出しなし・押す所は44px以上' % t, r['rows'] == 6 and max(r['ov']) <= 0 and min(r['h']) >= 44, r)
            chk('C3 %s: 全文のリンクが、本当にあるファイルを指す' % t, r['a'] == ['https://open-meteo.com/', base + '/licenses.txt'] and p.request.get(r['a'][1]).status == 200, r['a'])
            p.click('#cred1226 .airp>.btn'); chk('C4 %s: とじると元の1つ・JSエラーなし' % t, p.is_visible('#cred1226>.btn') and not p.is_visible('#cred1226 .airp') and not p.errs, p.errs); p.close()
    if OUT:   # 直す前(origin/main)を同じ画面で撮る
        old = tempfile.mkdtemp(); a = subprocess.Popen(['git', '-C', ROOT, 'archive', 'origin/main', 'world', 'tour', 'index.html', 'sw.js'], stdout=subprocess.PIPE); subprocess.check_call(['tar', '-x', '-C', old], stdin=a.stdout)
        ob = serve(old); p = page(br, 390, 844, scale=2); p.goto(ob + '/world/index.html'); p.wait_for_timeout(1800); shot(p, 'title-before'); print('題(前):', p.title()); p.close()
        p = page(br, 390, 844, scale=2); city(p, ob, 'athens'); shot(p, 'map-before'); settings(p); p.evaluate("()=>document.getElementById('setBody').lastElementChild.scrollIntoView({block:'end'})"); shot(p, 'settings-before'); p.close()
    br.close()
print('\n%d / %d 件 OK' % (cnt[0] - len(bad), cnt[0]))
sys.exit(1 if bad else 0)

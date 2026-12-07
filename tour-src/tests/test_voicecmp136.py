# -*- coding: utf-8 -*-
"""タスク136「ルルの声 聞き比べ(点検モード限定)」の確認(ヘッドレス)。使い方: python3 tour-src/tests/test_voicecmp136.py
Azure(トークン・Speech SDK・<audio>)はにせもの(test_azure127 と同じ考え)。実際の声の音・速さの聞こえ方は確認できない(未確認)。
(a) ?check=1 で聞き比べページが開き、9候補(136の7つ＋137の Ana 速め2つ)がすべて合成・再生される(点検モードのある全ページ)
(b) 通常プレイ(check=1 なし)には、入口もページも出ない
(c) Aria(速め)は rate +10% で、通常の Aria(rate 指定なし)と違う
(137) Ana 速め2つは rate +10% / +15%・ピッチ -6%。(154) ゲーム内のルルは rate 1.15(.95 の台詞は +15%)"""
import os, sys, re, json, glob
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, ROOT
from playwright.sync_api import sync_playwright

SRC = open(os.path.join(ROOT, 'tour-src', 'tests', 'test_azure127.py'), encoding='utf-8').read()
INIT = re.search(r'\nINIT = """\n(.*?)\n"""\n', SRC, re.S).group(1)
LINE = 'King, one question before we start. That was beautiful, King.'
WANT = [('Ana(現行)', 'en-US-AnaNeural', '-6%', None), ('Ana(速め 1.10)', 'en-US-AnaNeural', '-6%', '+10%'), ('Ana(速め 1.15)', 'en-US-AnaNeural', '-6%', '+15%'),
        ('Emma', 'en-US-EmmaNeural', None, None), ('Michelle', 'en-US-MichelleNeural', None, None),
        ('Ashley', 'en-US-AshleyNeural', None, None), ('Cora', 'en-US-CoraNeural', None, None), ('Aria', 'en-US-AriaNeural', None, None),
        ('Aria(速め)', 'en-US-AriaNeural', None, '+10%')]
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)

pages = sorted(os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, 'tour', '**', 'index.html'), recursive=True)
               if 'id=\'chkBtn\'' in open(p, encoding='utf-8').read() or "btn.id='chkBtn'" in open(p, encoding='utf-8').read())
chk('0a 点検モードのあるページ 14', len(pages) == 14, len(pages))
w = open(os.path.join(ROOT, 'tour-src', 'window.js'), encoding='utf-8').read()
wd = open(os.path.join(ROOT, 'tour-src', 'window_data.py'), encoding='utf-8').read()
chk('0b 台詞は既存の2文だけ', "'King, one question before we start.'" in w and '"That was beautiful, King."' in wd)
tour = open(os.path.join(ROOT, 'tour', 'index.html'), encoding='utf-8').read()
mp = json.loads(re.search(r'var AZV_MAP=(\{.*?\});\n', tour).group(1))
chk('0c ゲーム内のルルは Ana・-6%・rate 1.15(154: 話者ごとの rate = ページの Ana 速め 1.15 と同じ)', mp['sp']['lulu'] == 'en-US-AnaNeural' and mp['pitch']['lulu'] == '-6%' and mp['rate'].get('lulu') == 1.15)

srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
TOKRE = re.compile(r'https://kanpe-speech-relay\..*/token$')
def tok_ok(route, req):
    route.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps({'token': 'MOCK', 'region': 'eastus', 'expiresInSec': 600}))
def tok_503(route, req):
    route.fulfill(status=503, headers={'access-control-allow-origin': '*'}, body='{}')
def mk(br, path, query, tok=tok_ok, size=(430, 900)):
    ctx = br.new_context(viewport={'width': size[0], 'height': size[1]}); ctx.add_init_script(INIT)
    ctx.add_init_script("localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))")
    p = ctx.new_page(); p.route(TOKRE, tok)
    p.route('**/assets/voice/manifest.json', lambda r, q: r.fulfill(status=404, body=''))
    p.goto(base + '/' + path + query); p.wait_for_timeout(1500); return p
def close(p):
    try: p.unroute_all(behavior='ignoreErrors')
    except Exception: pass
    p.context.close()
def press(p, sel, text=None):
    p.evaluate("(a)=>{var L=[].slice.call(document.querySelectorAll(a[0]));(a[1]?L.filter(function(b){return b.textContent===a[1]})[0]:L[0]).click()}", [sel, text])
def open_cmp(p):
    p.mouse.click(215, 450); p.wait_for_timeout(500)
    press(p, '#chkBtn'); p.wait_for_timeout(150)
    press(p, '#chkPan button', 'ルルの声 聞き比べ'); p.wait_for_timeout(300)
    p.evaluate("()=>{window.__ssml=[];window.__spoken=[];window.__played=[]}")
def voice_btn(p, i):
    p.evaluate("(i)=>document.querySelectorAll('#chkVc button:not(.x)')[i].click()", i)

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for path in pages:
        p = mk(br, path, '?check=1'); open_cmp(p)
        n = p.evaluate("()=>document.querySelectorAll('#chkVc button:not(.x)').length")
        got = []
        for i, (name, v, pitch, rate) in enumerate(WANT):
            before = p.evaluate("()=>window.__ssml.length"); voice_btn(p, i)
            try: p.wait_for_function("(a)=>document.getElementById('chkVcMsg').textContent===a[0]+': 再生おわり'", arg=[name], timeout=5000); done = True
            except Exception: done = False
            s = p.evaluate("()=>window.__ssml.slice(-1)[0]||''")
            new = p.evaluate("()=>window.__ssml.length") == before + 1
            mv = re.search(r'<voice name="([^"]+)"', s); mpi = re.search(r'pitch="([^"]+)"', s); mr = re.search(r'rate="([^"]+)"', s)
            got.append(done and new and mv and mv.group(1) == v and (mpi.group(1) if mpi else None) == pitch and (mr.group(1) if mr else None) == rate
                       and re.sub(r'<[^>]+>', '', s) == LINE)
        chk('a %s: 9ボタンが指定どおりの声/ピッチ/rateで再生' % path, n == 9 and len(got) == 9 and all(got), (n, got))
        chk('a %s: 端末の読み上げに置きかえない・エラーなし' % path, p.evaluate("()=>window.__spoken") == [] and p.evaluate("()=>window.__errs") == [], p.evaluate("()=>window.__errs"))
        if path == 'tour/index.html':
            ss = p.evaluate("()=>window.__ssml.slice()")
            chk('c Aria(速め)は rate +10%、通常の Aria は指定なし', 'rate="+10%"' in ss[8] and 'rate=' not in ss[7] and ss[7] != ss[8])
            chk('137a Ana 速めは +10% / +15% で、現行(指定なし)と違う', 'rate=' not in ss[0] and 'rate="+10%"' in ss[1] and 'rate="+15%"' in ss[2])
            chk('137b Ana 3つともピッチ -6%', all('en-US-AnaNeural' in x and 'pitch="-6%"' in x for x in ss[:3]))
            c0 = len(ss); voice_btn(p, 7); p.wait_for_timeout(400)
            chk('a 同じ声の2回目はキャッシュで鳴る', len(p.evaluate("()=>window.__ssml")) == c0)
            labels = p.evaluate("()=>[].map.call(document.querySelectorAll('#chkVc button:not(.x)'),function(b){return b.textContent})")
            chk('a ボタンに声名とピッチ/rate', all(v in t and ('ピッチ ' + (pi or '既定')) in t and ('rate ' + {None: '1.00', '+10%': '1.10', '+15%': '1.15'}[r]) in t for t, (_n, v, pi, r) in zip(labels, WANT)), labels)
            press(p, '#chkVc button.x'); p.wait_for_timeout(200)
            chk('a 戻ると点検モードの一覧になる', p.evaluate("()=>document.getElementById('chkVc').hidden&&!document.getElementById('chkPan').hidden"))
        close(p)
        for q in ('', '?check=0'):
            p = mk(br, path, q); p.mouse.click(215, 450); p.wait_for_timeout(500)
            r = p.evaluate("()=>({el:!!document.getElementById('chkVc')||!!document.getElementById('chkBtn'),txt:document.body.innerText.indexOf('聞き比べ')>=0,errs:window.__errs})")
            chk('b %s%s: 通常プレイに入口もページも無い' % (path, q), not r['el'] and not r['txt'] and r['errs'] == [], r)
            close(p)
    p = mk(br, 'tour/index.html', '?check=1', tok=tok_503); open_cmp(p); voice_btn(p, 3); p.wait_for_timeout(1500)
    m = p.evaluate("()=>document.getElementById('chkVcMsg').textContent")
    chk('d 合成できないときは理由を出し、別の声で鳴らさない', '鳴らせませんでした' in m and p.evaluate("()=>window.__spoken") == [], m)
    close(p)
    p = mk(br, 'tour/index.html', '?check=1', size=(320, 568)); open_cmp(p)
    r = p.evaluate("()=>{var v=document.getElementById('chkVc');return {sw:v.scrollWidth,cw:v.clientWidth,min:Math.min.apply(null,[].map.call(v.querySelectorAll('button'),function(b){return b.offsetHeight}))}}")
    chk('e 幅320pxで横はみ出しなし・ボタン高さ44px以上', r['sw'] <= r['cw'] and r['min'] >= 44, r)
    p.screenshot(path=os.environ.get('SHOT', '/tmp/voicecmp136.png'))
    close(p)
    # 137/154: ゲーム本体の場面で、ルルの台詞がいま読まれる rate(窓口の宣言のお手本=相手の台詞 .95 → 1.15 → +15%)
    p = mk(br, 'tour/index.html', '?check=1'); p.mouse.click(215, 450); p.wait_for_timeout(500)
    press(p, '#chkBtn'); p.wait_for_timeout(150); p.evaluate("()=>{window.__ssml=[]}"); press(p, '#chkPan button', 'win_decl')
    p.wait_for_timeout(9000)
    lu = [x for x in p.evaluate("()=>window.__ssml") if 'en-US-AnaNeural' in x]
    chk('137c/154 ゲーム内の場面のルルは rate +15%(=1.15)・ピッチ -6%', bool(lu) and all('rate="+15%"' in x and 'pitch="-6%"' in x for x in lu), lu[:1])
    close(p)
    br.close()
print('\nNG %d' % len(bad)); sys.exit(1 if bad else 0)

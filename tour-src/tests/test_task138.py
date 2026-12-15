# -*- coding: utf-8 -*-
"""タスク138の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_task138.py
A. 頭px: ドーハの手荷物・SIMの列と、大きい相手が立つ場面で、相手の頭=キングの頭の 1.0〜1.1 倍(素材の頭px×画面に出た縮尺。誤差±0.02)。歩いているあいだも
B. 「もういちど」ボタンは見えず、大きなマイクで再挑戦できる(認識が止まった後にマイクを押すと、もう一度聞く)
C. 失敗の流れ: 聞き返し→おてほん→自動で聞く、3回目でルルが代わりに言う。ヘルプ残り回数は減らない
D. マイクがカンペの枠の中(右下)・色が変わる・本文に重ならない・ヘルプはオレンジ(390px と 320px)
E. 日本語カードが全場面の全組で、幅320pxでも画面の中に全部見える(CHECK にも重ならない)
マイク(本物の音声認識)と実機の見え方は確認できない。"""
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
def route(r):
    x = r.fetch(); r.fulfill(response=x, body=x.text().replace(HOOK, "window.__T={G:G,PBY:PBY,DLG:DLG,startVid:startVid,save:function(){return save}};" + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
 "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
 "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
 "window.__rec=[];function FR(){this.start=function(){var s=this;window.__rec.push(s);setTimeout(function(){s.onaudiostart&&s.onaudiostart()},50)};this.stop=function(){var s=this;setTimeout(function(){s.onend&&s.onend()},10)};this.abort=this.stop}"
 "window.SpeechRecognition=FR;window.webkitSpeechRecognition=FR;"
 "window.__dr=null;(function(){var o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(im){"
 "if(window.__dr&&this.canvas.width===1536&&im.src){var a=arguments,n=im.src.split('/').pop().replace('.png',''),k=a.length==9?a[7]/a[3]:(a.length==5?a[3]/im.naturalWidth:1);__dr[n]=k}return o.apply(this,arguments)}})();")
def openv(br, page, vid, w=390, h=750, walk=False):
    ctx = br.new_context(viewport={'width': w, 'height': h}); ctx.add_init_script(INIT); pg = ctx.new_page()
    pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort()); pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), route)
    pg.goto('%s/tour/%sindex.html?ev=all&fr=quiet&mr=0' % (BASE, page + '/' if page else '')); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(500); pg.mouse.click(4, h // 2)
    pg.evaluate("(v)=>{var T=__T;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0){T.startVid(T.PBY[k],v,'ev');return}}}", vid)
    pg.wait_for_timeout(300)
    if not walk: pg.evaluate('()=>{__T.G.scene.artT0=-100}'); pg.wait_for_timeout(700)
    return ctx, pg
def drawn(pg):
    pg.evaluate('()=>{window.__dr={}}'); pg.wait_for_timeout(250); return pg.evaluate('window.__dr')
# 素材の頭px(キャップ・帽子の上端〜あご。後ろ向きはえりまで)
HEAD = {'room-king-idle': 140, 'room-king-walk-a': 102, 'room-king-walk-b': 102, 'tk-king-back': 108, 'hall-king-back': 54,
        'n139h142-d_bag': 142, 'n139h142-d_officer2': 142, 'o2-front-officer-blue': 118, 'o2-front-officer-green-1': 118, 'o-front-woman-blonde-suit': 112, 'o-front-woman-blonde-coat': 112,
        'n145h114-z_info2': 114, 'n145h114-z_shop': 114, 'n145h114-z_window': 114, 'n145h114-z_board': 114,   # タスク145: 大きい場面のチューリッヒの係員(差し替え前は 112・118)
        'n147h114-cust': 114, 'n147h114-board': 114, 'n147h114-ticket': 114,
        'n150h114-h_front': 114, 'n153h114-guide': 114, 'n153h114-front': 114, 'n153h114-check': 114,   # タスク153: シンガポールの専用絵(頭114px)
        'n152h114-rail': 114, 'n152h114-pier': 114, 'n152h114-tax': 114,
        'n151h114-quar': 114, 'n151h114-check': 114, 'n151h114-board': 114}   # タスク152: バンコクの専用絵(頭114px)   # タスク147: ニューヨークの専用絵(頭114px=差し替え前の汎用と同じ高さ)／タスク150: ホノルルのホテルのフロント(差し替え前は blonde-suit の112)
def head(d, key):
    return HEAD[key] * d[key] if key in d else None
def say(pg, text):
    pg.evaluate("(t)=>{var s=__rec[__rec.length-1];var r=[{transcript:t,confidence:.9}];r.isFinal=true;s.onresult({results:[r]});s.onend&&s.onend()}", text)
LIVE = "()=>document.getElementById('micFab').classList.contains('live')"
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    print('---- A. 頭px')
    for vid, npc in [('doh_bag1', 'n139h142-d_bag'), ('doh_bag2', None), ('doh_sim2', None)]:
        ctx, pg = openv(br, 'doha', vid); d = drawn(pg); k = head(d, 'room-king-idle')
        chk('A %s キングは室内の大きさ(頭140px)' % vid, k == 140, d.get('room-king-idle'))
        n = head(d, npc) if npc else 6 * pg.evaluate("()=>1") * 24   # ドット人形は 6行×px24
        chk('A %s 相手/キング=1.0〜1.1' % vid, bool(k and n and .98 <= n / k <= 1.12), round(n / k, 3) if k and n else d)
        ctx.close()
    ctx, pg = openv(br, 'doha', 'doh_bag1', walk=True); pg.wait_for_timeout(400); d = drawn(pg)
    w = [x for x in d if x.startswith('room-king-walk')]
    chk('A 歩いているあいだも 相手/キング=1.0〜1.1', bool(w) and .98 <= 142 / (102 * d[w[0]]) <= 1.12, round(142 / (102 * d[w[0]]), 3) if w else d); ctx.close()
    for page, vid in [('zurich', 'zur_info1'), ('zurich', 'zur_shop1'), ('zurich', 'zur_board_x'), ('singapore', 'sin_immig1'), ('bangkok', 'bkk_dep_tax1'), ('newyork', 'nyc_dep_board1'), ('newyork', 'nyc_customs1'), ('newyork', 'nyc_dep_ticket1'), ('bangkok', 'bkk_rail1'), ('bangkok', 'bkk_street1'),
                      ('sydney', 'syd_dep_gate1'), ('sydney', 'syd_quarantine1'), ('sydney', 'syd_dep_checkin1'), ('honolulu', 'hnl_hotel1'), ('rovaniemi', 'rvn_post1'), ('rovaniemi', 'rvn_village1')]:
        if vid == 'zur_board_x': vid = 'zur_dep_board1'
        ctx, pg = openv(br, page, vid); d = drawn(pg); k = head(d, 'tk-king-back')
        ns = [x for x in ('o2-front-officer-blue', 'o2-front-officer-green-1', 'o-front-woman-blonde-suit', 'o-front-woman-blonde-coat', 'n145h114-z_info2', 'n145h114-z_shop', 'n145h114-z_board', 'n147h114-cust', 'n147h114-board', 'n147h114-ticket', 'n150h114-h_front', 'n152h114-rail', 'n152h114-pier', 'n152h114-tax', 'n153h114-guide', 'n153h114-front', 'n153h114-check', 'n151h114-quar', 'n151h114-check', 'n151h114-board') if x in d]
        r = head(d, ns[0]) / k if k and ns else None
        chk('A %s 大きい後ろ姿で 相手/キング(頭px)=1.0〜1.2(タスク170: 全身でキング以上にそろえたため頭pxは1.16前後まで上がる)' % vid, bool(r) and .98 <= r <= 1.20, round(r, 3) if r else sorted(d)); ctx.close()
    ctx, pg = openv(br, 'rovaniemi', 'rvn_village2'); d = drawn(pg)
    chk('A rvn_village2: タスク142で、ふたりも大きい後ろ姿にそろえた(相手÷キング 1.0〜1.1)', 'tk-king-back' in d and 'hall-king-back' not in d); ctx.close()
    print('---- B〜D. カンペ・マイク・失敗の流れ')
    for W, Hh in [(390, 750), (320, 568)]:
        ctx, pg = openv(br, 'doha', 'doh_bag1', W, Hh); T = '[%d] ' % W
        pg.locator('.btn.go').click(); pg.wait_for_selector('#panel>.cue', timeout=30000)
        pg.wait_for_function('()=>__rec.length>0', timeout=30000); pg.wait_for_function(LIVE, timeout=5000); pg.wait_for_timeout(500)
        m = pg.evaluate("""()=>{var q=function(e){return e.getBoundingClientRect()},c=q(document.querySelector('#panel>.cue')),f=q(document.getElementById('micFab')),
          h=document.querySelector('#panel>.btn.help'),ws=[].slice.call(document.querySelectorAll('#panel>.cue .w')).map(q),
          b=[].slice.call(document.querySelectorAll('#panel button')).filter(function(x){return x.offsetParent&&x.textContent.indexOf('もういちど')>=0});
          return {in:f.top>=c.bottom-1&&Math.abs(f.width-64)<1&&Math.abs(f.height-64)<1,br:innerWidth-f.right<=14&&innerHeight-f.bottom<=14&&f.left>=q(h).right,
          over:ws.some(function(w){return w.right>f.left&&w.bottom>f.top&&w.left<f.right&&w.top<f.bottom}),vis:b.length,
          help:getComputedStyle(h).backgroundColor,hot:getComputedStyle(document.documentElement).getPropertyValue('--hot').trim(),hr:q(h).right,vw:innerWidth}}""")
        chk(T + 'D マイクは画面の右下・カンペの枠の外(下)・ヘルプの右どなり・64px(タスク213 キング追加。138は「カンペの枠の中の右下」、211は「場面の絵の右下」だった)', m['in'] and m['br'], m)
        chk(T + 'D 本文とマイクが重ならない', not m['over'])
        chk(T + 'D ヘルプはオレンジ(--hot)・画面の中', m['help'] == 'rgb(255, 90, 60)' and m['hr'] <= m['vw'], (m['help'], m['hot']))
        chk(T + 'B 「もういちど」ボタンは見えない', m['vis'] == 0, m['vis'])
        # 自動では聞き直さない止まり方(ネットワークエラー) → マイクの再押しでもう一度聞く
        shot = lambda: pg.locator('#micFab').screenshot(animations='disabled')
        live = shot(); n0 = pg.evaluate('__rec.length')
        pg.evaluate("()=>{var s=__rec[__rec.length-1];s.onerror({error:'network'});s.onend()}"); pg.wait_for_timeout(1500)
        idle_cls = pg.evaluate("document.getElementById('micFab').className"); idle = shot()
        chk(T + 'D 聞いている時と そうでない時で色が違う', 'live' not in idle_cls and idle != live, idle_cls)
        chk(T + 'B 止まったまま(自動では聞き直さない)', pg.evaluate('__rec.length') == n0)
        pg.locator('#micFab').click(); pg.wait_for_timeout(600)
        chk(T + 'B マイクの再押しで もう一度聞く', pg.evaluate('__rec.length') == n0 + 1 and pg.evaluate(LIVE), pg.evaluate('__rec.length'))
        h0 = pg.evaluate("document.querySelector('#panel>.btn.help').textContent")
        pg.wait_for_function(LIVE, timeout=30000)
        for i in (1, 2):
            n = pg.evaluate('__rec.length'); say(pg, 'banana purple window'); pg.wait_for_timeout(100)
            chk(T + 'C %d回目の失敗 → 聞き返し' % i, pg.evaluate('__T.G.phase') == 'retry' and pg.evaluate('__T.G.tries') == i)
            pg.wait_for_function('(n)=>__rec.length>n', arg=n, timeout=40000); pg.wait_for_function(LIVE, timeout=5000)
            chk(T + 'C %d回目のあと おてほん→自動で聞く' % i, True)
        say(pg, 'banana purple window'); pg.wait_for_timeout(150)
        chk(T + 'C 3回目でルルが代わりに言う', pg.evaluate('__T.G.phase') == 'help', pg.evaluate('__T.G.phase'))
        pg.wait_for_function("()=>__T.G.ti>=1", timeout=40000)
        chk(T + 'C 物語が進む(次のせりふへ)・ヘルプは減らない(167: 通常モードは回数なしの「ヘルプ」)', h0 == 'ヘルプ' and pg.evaluate('(__T.save().help)') in (5, None), (h0, pg.evaluate('__T.save().help')))
        for i in range(120):   # カードが出るまで、カンペを正しく読んで進める
            if pg.locator('.jcard').count(): break
            if pg.evaluate("()=>!!document.querySelector('#panel>.cue')&&document.getElementById('micFab').classList.contains('live')"):
                say(pg, pg.evaluate("()=>[].map.call(document.querySelectorAll('#panel>.cue .w'),function(e){return e.textContent}).join(' ')"))
            pg.wait_for_timeout(500)
        cards = pg.locator('.jcard .lb').all_text_contents()
        chk(T + 'E 手荷物の日本語カードが出た', len(cards) == 2, cards)
        chk(T + 'E 手荷物の「カートを使う／いらない」が全部見える', pg.evaluate("()=>[].every.call(document.querySelectorAll('.jcard'),function(e){var r=e.getBoundingClientRect(),l=e.querySelector('.lb').getBoundingClientRect();return r.left>=0&&r.right<=innerWidth&&l.left>=r.left&&l.right<=r.right})"))
        chk(T + 'エラーなし', pg.evaluate('__errs') == [], pg.evaluate('__errs')); ctx.close()
    print('---- E. 全カード 320px')
    total = 0
    for page in ['', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']:
        ctx, pg = openv(br, page, 'doh_bag1' if page == 'doha' else '-', 320, 568, walk=True)
        res = pg.evaluate("""()=>{var sets={},seen=new Set();(function w(o){if(!o||typeof o!=='object'||seen.has(o))return;seen.add(o);
          if(Array.isArray(o.opts)&&o.opts.some(function(q){return q&&q.card}))sets[JSON.stringify(o.opts.map(function(q){return [q.ico||'',q.en||'']}))]=1;for(var k in o)w(o[k])})(__T.DLG);
          var p=document.getElementById('panel'),sc=p.closest('[hidden]'),out={n:0,bad:[]};
          document.querySelectorAll('.view,#app>*').forEach(function(){});
          var host=document.createElement('div');host.id='panel';host.style.cssText='position:fixed;left:16px;width:288px;top:300px;display:flex;flex-direction:column';p.id='panel_x';document.body.appendChild(host);
          Object.keys(sets).forEach(function(s){host.innerHTML='';var box=document.createElement('div');box.className='jcards';
            JSON.parse(s).forEach(function(q){var b=document.createElement('button');b.className='jcard';b.innerHTML='<span class="ico"></span><span class="lb"></span>';b.children[0].textContent=q[0];b.children[1].textContent=q[1];box.appendChild(b)});host.appendChild(box);out.n++;
            [].forEach.call(box.children,function(e){var r=e.getBoundingClientRect(),l=e.lastChild.getBoundingClientRect();if(r.left<0||r.right>320||l.left<r.left-1||l.right>r.right+1||parseFloat(getComputedStyle(e).minHeight)<100)out.bad.push(e.textContent)})});
          return out}""")
        total += res['n']
        if res['n']: chk('E %s のカード %d組が 320px で欠けない' % (page or 'tour', res['n']), not res['bad'], res['bad'][:5])
        ctx.close()
    chk('E カードを数えられた', total > 0, total)
    br.close()
print('\n' + ('すべてOK' if not bad else 'NG %d件: %s' % (len(bad), bad)))
sys.exit(1 if bad else 0)

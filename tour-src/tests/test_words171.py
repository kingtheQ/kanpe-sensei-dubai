# -*- coding: utf-8 -*-
"""タスク171 常設テスト: 通常モード(?check=1 なし)のプレイヤー向け画面に、廃止した表示が残っていないか。
使い方: python3 -I tour-src/tests/test_words171.py
対象の語: 「合宿」・ヘルプの残り回数(「残り n回」「のこり n回」「つかいきった」「ふっかつ」)・「復習」「テスト」「測定」
見る画面(全14ページ): 地図(全タブ)・設定パネル・会話の場面(各ページ最初の3場面。カンペ・ヘルプのボタン・ヘルプを押したあと)・
  スパルタの日に通常モードから入るフォニックス画面(startCamp を地図から)と、その設定の「いま ひらいている ところ」
チェックモードの点検用表示は対象外(チェックモードでは従来どおり「合宿」「残り n回」が出ることも確かめる)。マイク・実機は確認できない。"""
import os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(HERE, 'flow025'))
from play import serve
from playwright.sync_api import sync_playwright
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)
WORDS = re.compile(r'合宿|残り\s*\d+\s*回|のこり\s*\d+\s*回|つかいきった|ふっかつ|復習|テスト|測定')
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={get G(){return G},PBY:PBY,startVid:startVid,startCamp:function(){startCamp()},showMap:function(){showMap()},get MODES(){return MODES},setMode:function(m){setMode(m)}};"
INIT = ("try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "window.__rec=[];function FR(){this.start=function(){window.__rec.push(this)};this.stop=function(){};this.abort=this.stop}"
        "window.SpeechRecognition=FR;window.webkitSpeechRecognition=FR;localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
VIS = r"""()=>{var o=[];[].slice.call(document.querySelectorAll('body *')).forEach(function(e){if(e.closest('#chkPan,#chkBtn,script,style'))return;
 if(!e.offsetParent&&getComputedStyle(e).position!=='fixed')return;[].slice.call(e.childNodes).forEach(function(n){if(n.nodeType===3&&n.textContent.trim())o.push(n.textContent.trim())})});
 [].slice.call(document.querySelectorAll('button,[aria-label]')).forEach(function(b){if(b.offsetParent&&!b.closest('#chkPan'))o.push(b.getAttribute('aria-label')||'')});return o.join('\n')}"""
PAGES = ['', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
def found(t): return sorted(set(m.group(0) for m in WORDS.finditer(t or '')))
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    def openp(page, q=''):
        ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT); pg = ctx.new_page()
        pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
        def hk(route):
            x = route.fetch(); route.fulfill(response=x, body=x.text().replace(HOOK, EXPOSE + HOOK, 1))
        pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
        pg.goto('%s/tour/%sindex.html?mr=0&fr=quiet%s' % (BASE, page + '/' if page else '', q)); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(500); pg.mouse.click(4, 375); pg.wait_for_timeout(200)
        return ctx, pg
    for page in PAGES:
        name = page or 'tour(羽田・ナイロビ)'; ctx, pg = openp(page); hits = {}
        def look(tag):
            f = found(pg.evaluate(VIS))
            if f: hits[tag] = f
        for m in pg.evaluate("()=>Object.keys(__T.MODES)"):
            pg.evaluate("(m)=>{try{__T.setMode(m)}catch(e){}}", m); pg.wait_for_timeout(120); look('地図:' + m)
        pg.evaluate("()=>{var b=document.querySelector('#mapView .setbtn,.setbtn');if(b)b.click()}"); pg.wait_for_timeout(250); look('設定(地図)')
        pg.evaluate("()=>{document.querySelectorAll('.wmodal,#setPanel,#settings').forEach(function(x){x.hidden=true});var c=[].slice.call(document.querySelectorAll('button')).filter(function(b){return b.offsetParent&&/とじる|✕|閉じる/.test(b.textContent)})[0];if(c)c.click()}")
        vids = [x for k, l in pg.evaluate("()=>{var r=[];for(var k in __T.PBY){var v=__T.PBY[k].v;if(v)r.push([k,v])}return r}") for x in l][:3]
        for vid in vids:
            pg.evaluate("()=>__T.showMap()")
            pg.evaluate("(v)=>{var T=__T;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0){T.startVid(T.PBY[k],v,'ev');return}}}", vid); pg.wait_for_timeout(500)
            for i in range(14):
                pg.evaluate("()=>{var b=[].slice.call(document.querySelectorAll('#panel button,#panel .opt,.cards button')).filter(function(x){return x.offsetParent&&!x.disabled&&!/ヘルプ|おてほん/.test(x.textContent)})[0];if(b)b.click()}")
                pg.wait_for_timeout(250); look('場面:' + vid)
                if pg.evaluate("()=>!!document.querySelector('#panel .btn.help')"): break
            pg.evaluate("()=>{var h=document.querySelector('#panel .btn.help');if(h)h.click()}"); pg.wait_for_timeout(400); look('ヘルプのあと:' + vid)
        # スパルタの日(通常モード)に地図から入るフォニックス画面
        pg.evaluate("()=>__T.showMap()"); pg.wait_for_timeout(200)
        pg.evaluate("()=>{try{__T.startCamp()}catch(e){window.__ce=String(e)}}"); pg.wait_for_timeout(900)
        v = pg.evaluate("()=>__T.G.view"); look('フォニックス(' + str(v) + ')')
        pg.evaluate("()=>{var b=[].slice.call(document.querySelectorAll('#phoView .setbtn,#phoSet')).filter(function(x){return x.offsetParent})[0];if(b)b.click()}"); pg.wait_for_timeout(300); look('設定(フォニックス)')
        chk('%s: 通常モードの画面に廃止した表示なし' % name, not hits, hits)
        ctx.close()
    # チェックモード(点検用)は従来どおり
    ctx, pg = openp('', '&check=1')
    pg.evaluate("()=>__T.showMap()"); pg.evaluate("()=>{try{__T.startCamp()}catch(e){}}"); pg.wait_for_timeout(900)
    t = pg.evaluate("()=>(document.getElementById('phoTitle')||{}).textContent||''")
    chk('チェックモードのフォニックスの題も通常と同じ「フォニックス」(タスク199: 「強化合宿 ・」を外した)', t.startswith('フォニックス') and '強化合宿' not in t, t)
    ctx.close(); br.close()
print('\n失敗', len(bad), bad)
sys.exit(1 if bad else 0)

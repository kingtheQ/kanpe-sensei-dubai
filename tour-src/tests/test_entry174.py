# -*- coding: utf-8 -*-
"""タスク174 常設テスト: 通常モード(?check=1 なし)で、発音練習(フォニックス画面・161の練習・合宿の場面)に入れる入口が「カールの遭遇」だけか。
使い方: python3 tour-src/tests/test_entry174.py
決定(2026-12-11 キング・指示書174): スパルタの日(休養の翌日の★)に旧フォニックス画面(旧・強化合宿)が開く入口は廃止。発音練習の入口はカールの遭遇に一本化。
★の置き方・休養日の仕組みは変えない。フォニックスの中身は消さず、チェックモードからは点検用に届く。
全14ページ(羽田・ナイロビ＋13都市)それぞれで:
 (a) 地図(全タブ): 「強化合宿」ボタン(boothBtn)が出ない・合宿の場所(camp)が地図に出ない
 (b) 会話の場面: ヘルプは「ヘルプ」だけで、押しても練習の画面へ行かない(phoView・合宿の場面・161の練習が開かない)
 (c) スパルタの日: 朝の1枚の文が「ルルの計画」を予告しない・閉じてもフォニックス画面が開かず、その日が終わって夜の1枚になる(止まらない)
 (d) URL の ?camp=1 (土台のドバイ編から来た口)で合宿が始まらない
 (e) カールの遭遇(移動で現れる)の部品があり、▶ 読む で161の練習へ届く(入口が1つは残っている)
チェックモード: 点検用の「強化合宿」ボタンでフォニックス画面に届く・?camp=1 で合宿が始まる(従来どおり)。
マイク・実機は確認できない(音声認識・声は偽物)。"""
import os, re, sys, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(HERE, 'flow025'))
from play import serve
from playwright.sync_api import sync_playwright
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={get G(){return G},PBY:PBY,startVid:startVid,showMap:function(){showMap()},get MODES(){return MODES},setMode:function(m){setMode(m)},"
          "carl:function(){return [typeof carlMove,typeof carlMeet,typeof carlRead,typeof mthEnter]},carlTest:function(k){carlTest(k)}};")
INIT = ("try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "window.__rec=[];function FR(){this.start=function(){window.__rec.push(this)};this.stop=function(){};this.abort=this.stop}"
        "window.SpeechRecognition=FR;window.webkitSpeechRecognition=FR;localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
LEGS = [('HND', 'DOH'), ('DOH', 'NBO'), ('NBO', 'DOH'), ('DOH', 'HEL'), ('HEL', 'RVN'), ('RVN', 'MAD'), ('MAD', 'LIM'), ('LIM', 'CUZ'), ('CUZ', 'LIM'), ('LIM', 'MIA'), ('MIA', 'DFW'), ('DFW', 'HNL'), ('HNL', 'HND')]
def sparta_seed():
    return {'v': 1, 'trip': 1, 'tk': 'ow', 'day': 23, 'td': 24, 'ph': 'morning', 'bun': 1,
            'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < 12 else 0, 'l': 1 if i < 12 else 0} for i, (a, b) in enumerate(LEGS)],
            'days': [], 'cur': {'led': [], 'pick': []}}
# 練習の画面が開いているか(フォニックス画面・合宿の場面・161の練習の画面・カールの画面)
PRACTICE = r"""()=>{var G=__T.G,v=function(id){var e=document.getElementById(id);return !!(e&&!e.hidden&&e.offsetParent!==null)};
 var mth=[].slice.call(document.querySelectorAll('[id^=mth],[class*=mth]')).some(function(e){return e.offsetParent!==null&&!e.hidden&&e.getBoundingClientRect().height>40});
 return {view:G.view,pho:v('phoView'),camp:!!G.camp,camp78:!!(G.scene&&G.scene.d&&G.scene.d.camp78),mth:mth}}"""
OV = "()=>{var o=document.querySelector('.trip-ov');return o?o.innerText.replace(/\\s+/g,' ').slice(0,160):null}"
PAGES = ['', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
ERR = []
def none_open(p): return not (p['pho'] or p['camp'] or p['camp78'] or p['mth'] or p['view'] in ('pho', 'carl'))
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    def openp(page, q='', init=''):
        ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT + init); pg = ctx.new_page()
        pg.on('pageerror', lambda e: ERR.append((page, str(e)[:160])))
        pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
        def hk(route):
            x = route.fetch(); route.fulfill(response=x, body=x.text().replace(HOOK, EXPOSE + HOOK, 1))
        pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
        pg.goto('%s/tour/%sindex.html?mr=0&fr=quiet%s' % (BASE, page + '/' if page else '', q)); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(500)
        return ctx, pg
    summary = {}
    for page in PAGES:
        name = page or 'tour'; res = []
        ctx, pg = openp(page); pg.mouse.click(4, 375); pg.wait_for_timeout(200)
        # (a) 地図
        hits = []
        for m in pg.evaluate("()=>Object.keys(__T.MODES)"):
            pg.evaluate("(m)=>{try{__T.setMode(m)}catch(e){}}", m); pg.wait_for_timeout(100)
            r = pg.evaluate("()=>{var b=document.getElementById('boothBtn');var c=[].slice.call(document.querySelectorAll('#map [data-id],#map .node,#map button')).filter(function(e){return e.offsetParent&&/camp|合宿/.test((e.dataset&&e.dataset.id||'')+e.textContent)}).length;return [!!(b&&!b.hidden&&b.offsetParent),c]}")
            if r[0] or r[1]: hits.append([m] + r)
        chk('%s (a) 地図(全タブ)に強化合宿のボタン・合宿の場所なし' % name, not hits, hits); res.append(not hits)
        # (b) 会話の場面のヘルプ
        vids = [x for k, l in pg.evaluate("()=>{var r=[];for(var k in __T.PBY){var v=__T.PBY[k].v;if(v&&k!=='camp')r.push([k,v])}return r}") for x in l][:2]
        hb = []
        for vid in vids:
            pg.evaluate("()=>__T.showMap()")
            pg.evaluate("(v)=>{var T=__T;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0){T.startVid(T.PBY[k],v,'ev');return}}}", vid); pg.wait_for_timeout(500)
            for i in range(14):
                if pg.evaluate("()=>!!document.querySelector('#panel .btn.help')"): break
                pg.evaluate("()=>{var b=[].slice.call(document.querySelectorAll('#panel button,#panel .opt,.cards button')).filter(function(x){return x.offsetParent&&!x.disabled&&!/ヘルプ|おてほん/.test(x.textContent)})[0];if(b)b.click()}")
                pg.wait_for_timeout(250)
            t = pg.evaluate("()=>{var h=document.querySelector('#panel .btn.help');return h?h.textContent:null}")
            for k in range(3):
                pg.evaluate("()=>{var h=document.querySelector('#panel .btn.help');if(h)h.click()}"); pg.wait_for_timeout(500)
            p = pg.evaluate(PRACTICE); hb.append([vid, t, p])
        okb = bool(hb) and all(x[1] in (None, 'ヘルプ') and none_open(x[2]) for x in hb)
        chk('%s (b) ヘルプは「ヘルプ」だけ・押しても練習の画面へ行かない' % name, okb, hb); res.append(okb)
        ctx.close()
        # (c) スパルタの日
        sd = json.dumps(json.dumps(sparta_seed()))
        ctx, pg = openp(page, '', "localStorage.setItem('kanpe-trip-v1',%s);localStorage.setItem('kanpe-tour-save-v1','{\"seen\":{\"hnl_ev_sea\":1},\"ticket\":\"ow\"}');" % sd)   # タスク185: ホノルルのスパルタの日には「海の出来事」(hnl_ev_sea)を1回だけ足した。ここは練習画面の入口の点検なので 見たことにして 従来どおりの動きを確かめる(出来事そのものは test_ending185)
        pg.wait_for_timeout(1000); o = pg.evaluate(OV)
        if o and 'DAY 24' in o:
            pg.evaluate("()=>document.querySelector('.trip-ov').click()"); pg.wait_for_timeout(1800)
            p = pg.evaluate(PRACTICE); n = pg.evaluate(OV); ph = pg.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-trip-v1')).ph")
            okc = 'plan' not in o and none_open(p) and bool(n) and "Let's go around the island." in n and ph == 'night'   # 181: 夜の1枚は ルルの一言(表にない日は翌日の朝のひとこと)
            chk('%s (c) スパルタの日: 朝の1枚のあと練習の画面なし・夜の1枚で終わる' % name, okc, [o, p, n, ph])
        else:
            okc = None; print('--  %s (c) このページでは朝の1枚が出ない(旅の記録を読まないページ)' % name, o)
        res.append(okc); ctx.close()
        # (d) ?camp=1
        ctx, pg = openp(page, '&camp=1'); pg.wait_for_timeout(1300)
        p = pg.evaluate(PRACTICE); okd = none_open(p)
        chk('%s (d) ?camp=1 で合宿が始まらない' % name, okd, p); res.append(okd)
        # (e) カールの遭遇は残っている
        c = pg.evaluate("()=>__T.carl()")
        oke = c == ['function'] * 4
        chk('%s (e) カールの遭遇の部品(carlMove/carlMeet/carlRead/mthEnter)がある' % name, oke, c); res.append(oke)
        ctx.close()
        summary[name] = res
    # (e2) 代表(tour)で、カール → ▶ 読む → 161の練習の画面に届く(チェックモードの呼び出しで遭遇を出す)
    ctx, pg = openp('', '&check=1'); pg.evaluate("()=>__T.showMap()"); pg.evaluate("()=>__T.carlTest(0)"); pg.wait_for_timeout(5000)
    pg.evaluate("()=>{var b=[].slice.call(document.querySelectorAll('#carlEnc button')).filter(function(x){return x.offsetParent&&!x.disabled})[0];if(b)b.click()}"); pg.wait_for_timeout(2500)
    v = pg.evaluate("()=>__T.G.view"); chk('(e2) カールの ▶ 読む で練習へ入る(地図・カールの画面を離れる)', v not in ('carl', 'map'), v)
    # チェックモード: フォニックスに今までどおり届く
    pg.evaluate("()=>{try{document.getElementById('carlEnc')&&document.getElementById('carlEnc').remove()}catch(e){};__T.showMap()}"); pg.wait_for_timeout(300)
    r = pg.evaluate("()=>{var b=document.getElementById('boothBtn');return !!(b&&!b.hidden)}"); chk('チェックモード: 地図に点検用の「強化合宿」ボタン', r)
    pg.evaluate("()=>document.getElementById('boothBtn').click()"); pg.wait_for_timeout(1200)
    chk('チェックモード: フォニックス画面に届く', pg.evaluate("()=>__T.G.view") == 'pho', pg.evaluate("()=>__T.G.view")); ctx.close()
    ctx, pg = openp('', '&check=1&camp=1'); pg.wait_for_timeout(1300)
    chk('チェックモード: ?camp=1 で合宿が始まる(従来どおり)', pg.evaluate("()=>__T.G.view") == 'pho', pg.evaluate("()=>__T.G.view")); ctx.close()
    br.close()
chk('JSエラーなし', not ERR, ERR[:5])
print('\n一覧', json.dumps(summary, ensure_ascii=False))
print('失敗', len(bad), bad)
sys.exit(1 if bad else 0)

# -*- coding: utf-8 -*-
"""点検モード(?check=1)の「友達」の入口の動作確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_friendchk.py
背景: 点検モードは割りこみ(出来事)を切ってあり(EVQ='off')、地図に戻ってもチャットは自動で開かない(FR.onMap)ため、このモードでは友達に会えなかった。
      点検パネルに「友達」の欄を足し、友達14人(ドーハ→…→バンコク→ナイロビの歌手)ごとに 出会う・チャット・困りごと・イベント(とそれぞれのあとの一言)へ直接行けるようにした。
 A. 素材と仕組み: fr_data.PAGE が友達の国・チャットの届く国の全部を覆い、どれも tour/ の実ページを指す。check.js・chat.js に入口がある
 B. 点検モードの全14ページ: 点検パネルに友達の欄が14行ある
 C. 友達ごと(14人): 出会い=その国のページ・困りごと/イベント=チャットが届く次の国のページ(別の都市からは ?check=1&frgo=… で移って自動で開く)・チャット=その場で開く
 D. 通常モード: 点検の欄も CHECK ボタンもない・友達の出会いの条件は今までどおり(点検モードでだけ、割りこみは切ったまま)
マイク・実機の見え方・実機の音は確認できない(音声認識と声は偽物)。"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, INIT, ROOT
from playwright.sync_api import sync_playwright
import fr_data as F

bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
def rd(rel): return open(os.path.join(ROOT, rel), encoding='utf-8').read()

PG = dict(F.PAGE)
PAGES = sorted(set(PG[c] for c in PG))   # ページ id(nbo = tour/)
def url(base, pg, q=''): return base + '/tour/' + ('' if pg == 'nbo' else pg + '/') + (q if q else '')

# ---------- A. 素材と仕組み ----------
codes = [f['code'] for f in F.FRIENDS]
chk('A: 友達は14人(ドーハ→…→バンコク→ナイロビの歌手)', len(codes) == 14 and codes[0] == 'doh' and codes[-1] == 'nbo', codes)
chk('A: PAGE が友達の国と、チャットの届く国(HOSTS)を全部覆う', all(c in PG for c in codes) and all(h in PG for h in F.HOSTS), [c for c in codes + F.HOSTS if c not in PG])
chk('A: PAGE の指す先が tour/ の実ページ(羽田・ナイロビ=tour/)', all(os.path.exists(os.path.join(ROOT, 'tour', '' if p == 'nbo' else p, 'index.html')) for p in PG.values()), [p for p in set(PG.values()) if not os.path.exists(os.path.join(ROOT, 'tour', '' if p == 'nbo' else p, 'index.html'))])
cj, ck = rd('tour-src/chat.js'), rd('tour-src/check.js')
chk("A: chat.js の FR.chk は点検モード(__CHK)のときだけ働く", 'FR.chk=function' in cj and "if(!window.__CHK||!FRD.f[c])return false" in cj)
chk('A: check.js に友達の欄(frSec)・直接開く(frRun)・別の都市から着いたとき(frauto)がある', all(k in ck for k in ('function frSec', 'function frRun', 'function frauto', 'frgo=')))
chk('A: check.js の友達の欄は本番の出会いの条件(evGate・EVQ・FRS)を書きかえない', not re.search(r'FR\.S\.|FRS\.|EVQ\s*=|evS\(\)', ck[ck.index('function frScene'):ck.index('function cidxSec')]))
for p in PAGES:
    t = rd('tour/' + ('' if p == 'nbo' else p + '/') + 'index.html')
    chk('A %s: 生成ページに友達の欄とデータ(pg)が入っている' % p, 'function frSec' in t and re.search(r'"pg":\s*\{', t) is not None and 'FR.chk=function' in t)

HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,DLG:DLG,save:save,evGate:evGate,EVSLOTS:EVSLOTS};" + HOOK, 1))
ERR = []
def newpage(ctx, pg):
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(pg + ':' + str(e)[:160]))
    q.route(re.compile(r'/tour/%s(index\.html)?(\?.*)?$' % ('' if pg == 'nbo' else pg + '/')), hooked)
    return q
def scene(q): return q.evaluate("()=>window.__T&&__T.G.scene&&__T.G.scene.vid||null")
def chatopen(q): return q.evaluate("()=>{var p=document.querySelector('.frp');return !!p&&!p.hidden}")
def press(q, c, label_re):
    """点検パネルの友達 c の行から、ラベルが label_re に合うボタンを押す。押したラベルを返す"""
    return q.evaluate("""([c,re])=>{var b=document.getElementById('chkBtn');if(document.getElementById('chkPan').hidden)b.click();
      var rows=[].filter.call(document.querySelectorAll('#chkFr .row'),function(r){return r.querySelector('.pn').textContent.indexOf('['+c+']')>=0});
      var bt=[].filter.call(rows[0].querySelectorAll('button'),function(x){return new RegExp(re).test(x.textContent)})[0];
      if(!bt)return null;var t=bt.textContent;bt.click();return t}""", [c, label_re])

with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # ---------- B. 全14ページの点検パネル ----------
    for pg in PAGES:
        ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
        q = newpage(ctx, pg); q.goto(url(base, pg, '?check=1')); q.wait_for_timeout(1500)
        q.click('#chkBtn'); q.wait_for_timeout(200)
        rows = q.evaluate("()=>[].map.call(document.querySelectorAll('#chkFr .row'),function(r){return [r.querySelector('.pn').textContent,r.querySelectorAll('button').length]})")
        chk('B %s: 点検パネルに友達の欄が14行ある' % pg, len(rows) == 14, len(rows))
        chk('B %s: 友達ごとのボタン数(困りごと・イベントのある12人=6・バンコク/ナイロビ=2)' % pg, [r[1] for r in rows] == [6] * 12 + [2, 2], [r[1] for r in rows])
        # 友達の欄はパネルの上の方(全都市インデックスのすぐ下)にある
        order = q.evaluate("()=>[].map.call(document.querySelectorAll('#chkPan h3'),function(h){return h.textContent}).slice(0,4)")
        fi = [i for i, t in enumerate(order) if '友達' in t]
        chk('B %s: 友達の欄は全都市インデックスのあと(水晶の欄をはさむ)・パネルの上のほうにある' % pg, 'インデックス' in order[0] and len(fi) == 1 and fi[0] <= 3 and all(('水晶' in t) for t in order[1:fi[0]]), order)
        small = q.evaluate("()=>[].filter.call(document.querySelectorAll('#chkFr button'),function(b){return b.getBoundingClientRect().height<40}).length")
        chk('B %s: 友達のボタンは高さ40px以上' % pg, small == 0, small)
        chk('B %s: パネルが横にはみ出さない(友達の欄)' % pg, q.evaluate("()=>{var f=document.getElementById('chkFr');return f.scrollWidth<=f.clientWidth+1}"))
        ctx.close()
    # ---------- C. 友達ごと ----------
    for f in F.FRIENDS:
        c = f['code']; own = PG[c]
        # 出会い=その国のページ。別の都市(羽田・ナイロビのページ)から押して移る
        ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
        start_pg = 'nbo' if own != 'nbo' else 'doha'
        q = newpage(ctx, start_pg); q.goto(url(base, start_pg, '?check=1')); q.wait_for_timeout(1500)
        lab = press(q, c, r'^出会う')
        if own == start_pg: q.wait_for_timeout(1200)
        else: q.wait_for_url(url(base, own, '?check=1'), timeout=30000); q.wait_for_timeout(300)   # 移った先で、使ったクエリ(frgo)は消える。重いページへの移動は混んだランナーで8秒を超えたことがある(2026-12-21 main 06a4d3c の1回目)ので30秒まで待つ
        chk('C %s: 「出会う」を押すと %s のページへ移る(ラベル %s)' % (c, own, lab), q.url.startswith(url(base, own)) and ('→' in (lab or '') or own == start_pg), (lab, q.url))
        ctx.close()
        ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
        q = newpage(ctx, own); q.goto(url(base, own, '?check=1&frgo=%s.m' % c)); q.wait_for_timeout(3000)
        chk('C %s: ?check=1&frgo=%s.m で着くと、友達になる場面 fr_%s_meet が自動で始まる' % (c, c, c), scene(q) == 'fr_%s_meet' % c, scene(q))
        chk('C %s: 着いたあと、クエリは消える(再読込でもう一度開かない)' % c, 'frgo' not in q.url, q.url)
        q.evaluate("()=>{document.querySelector('#exitBtn').click()}"); q.wait_for_timeout(400)
        chk('C %s: 出会いの場面は、マップにもどるで閉じられる' % c, q.evaluate("()=>__T.G.view") == 'map', q.evaluate("()=>__T.G.view"))
        # チャット=その場で開く
        lab = press(q, c, r'^チャット$'); q.wait_for_timeout(2600)
        chk('C %s: 「チャット」を押すと、このページで友達(%s)のチャットが開く' % (c, f['name']), chatopen(q) and q.evaluate("()=>document.querySelector('.frnm').textContent") == f['name'], lab)
        n = q.evaluate("()=>document.querySelectorAll('.frm.f:not(.t)').length")
        chk('C %s: チャットの最初の1通が届く' % c, n >= 1, n)
        q.evaluate("()=>document.querySelector('.frx').click()"); q.wait_for_timeout(200)
        ctx.close()
        if not f['tr']: continue
        h = f['host']; hp = PG[h]
        # 困りごと・イベント=チャットが届く次の国のページ
        for k, vid in (('t', 'fr_%s_trouble' % c), ('e', 'fr_%s_event' % c)):
            ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
            q = newpage(ctx, hp); q.goto(url(base, hp, '?check=1&frgo=%s.%s' % (c, k))); q.wait_for_timeout(3000)
            chk('C %s: ?check=1&frgo=%s.%s で、%s のページに着くと %s が始まる' % (c, c, k, hp, vid), scene(q) == vid, scene(q))
            ctx.close()
        # 同じページから(パネルのボタン)押しても開く
        ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
        q = newpage(ctx, hp); q.goto(url(base, hp, '?check=1')); q.wait_for_timeout(1500)
        lab = press(q, c, r'^困りごと$'); q.wait_for_timeout(1200)
        chk('C %s: %s のページで「困りごと」を押すと、その場で fr_%s_trouble が始まる(ラベル %s)' % (c, hp, c, lab), scene(q) == 'fr_%s_trouble' % c, (lab, scene(q)))
        q.evaluate("()=>{document.querySelector('#exitBtn').click()}"); q.wait_for_timeout(300)
        lab = press(q, c, r'^イベント$'); q.wait_for_timeout(1200)
        chk('C %s: 「イベント」を押すと、その場で fr_%s_event が始まる' % (c, c), scene(q) == 'fr_%s_event' % c, (lab, scene(q)))
        q.evaluate("()=>{document.querySelector('#exitBtn').click()}"); q.wait_for_timeout(300)
        # あとの一言(チャットの続き)。2026-12-26 キング「自分の文章も残す」から、前のやりとりの下に届く(いちばん下が新しい一言)
        lab = press(q, c, r'^困りごとのあとの一言'); q.wait_for_timeout(2400)
        t1 = q.evaluate("()=>[].map.call(document.querySelectorAll('.frm.f:not(.t)'),x=>x.textContent.replace('🔊',''))")
        chk('C %s: 「困りごとのあとの一言」で、その友達の一言が届く' % c, chatopen(q) and t1[-1:] == [F.CHAT[c]['afterT']], t1)
        q.evaluate("()=>document.querySelector('.frx').click()"); q.wait_for_timeout(200)
        lab = press(q, c, r'^イベントのあとの一言'); q.wait_for_timeout(2400)
        t2 = q.evaluate("()=>[].map.call(document.querySelectorAll('.frm.f:not(.t)'),x=>x.textContent.replace('🔊',''))")
        chk('C %s: 「イベントのあとの一言」で、その友達の一言が届く' % c, chatopen(q) and t2[-1:] == [F.CHAT[c]['afterE']], t2)
        ctx.close()
    # ---------- D. 通常モードは今までどおり ----------
    for c, key, at in (('doh', 'calley', 'after'), ('rvn', 'rvil', 'after'), ('nbo', 'hsong', 'song')):
        pg = PG[c]
        ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
        q = newpage(ctx, pg); q.goto(url(base, pg, '?fr=quiet&mr=0')); q.wait_for_timeout(1800)
        chk('D %s: 通常モードに CHECK ボタン・友達の欄はない' % c, q.evaluate("()=>!document.getElementById('chkBtn')&&!document.getElementById('chkFr')"))
        r = q.evaluate("([a,k])=>[__T.evGate(a,k,function(){}),__T.G.scene&&__T.G.scene.vid]", [at, key])
        chk('D %s: 通常モードでは、%s の場面のあと(%s)に友達に会える(条件は今までどおり)' % (c, key, at), r == [True, 'fr_%s_meet' % c], r)
        ctx.close()
        ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
        q = newpage(ctx, pg); q.goto(url(base, pg, '?check=1')); q.wait_for_timeout(1800)
        r = q.evaluate("([a,k])=>[__T.evGate(a,k,function(){}),__T.G.scene&&__T.G.scene.vid]", [at, key])
        chk('D %s: 点検モードの割りこみは今までどおり切ってある(自動では会えない。会うのは友達の欄から)' % c, r == [False, None], r)
        ctx.close()
    br.close()
chk('E: 全ページ・全操作でエラーなし', not ERR, ERR[:3])
print('\n%s: NG %d' % ('PASS' if not bad else 'FAIL', len(bad)))
sys.exit(1 if bad else 0)

# -*- coding: utf-8 -*-
"""タスク202(旧デモ入口の完全削除・チェックモード=本番の見た目)の恒常テスト(ヘッドレス)。使い方: python3 -I tour-src/tests/test_check202.py
キング決定(2026-12-12): 「【旧デモ】強化合宿のボタンは消してほしい、テストは本番の見た目をみたいから」。
(1) 生成HTML(tour/ と全13都市ページ＋ending)に「旧デモ」の語・合宿ボタン(boothBtn)・?camp=1 の入口・点検パネルの合宿の入口(リズムタップ/口の形)が無い
(2) チェックモードの画面(地図・点検パネル・場面一覧・全都市インデックス・タブ)に「旧デモ」「強化合宿」「合宿」の入口が無い(全14ページ)
(3) チェックモードの地図で見えるボタンは、通常と同じ(🌏・⚙・🔊・場所の丸)＋点検用の CHECK だけ。それ以外のチェック専用ボタン・バナーが出ない(再発防止)
(4) ?check=1&camp=1 で合宿が始まらない
(5) 合宿の「場面データ」本体は残っている(カールおじさんの練習が使う)。点検パネルの「カール 1回目」で遭遇が始まる
(6) セーブ分離: 点検の記録は chk1: だけ。通常のセーブは読みも書きも消しもしない(タスク199と同じ検査)
(7) 通常モード(?check なし)にも合宿の入口・旧デモの語が出ない
マイク・実際の声は確認できない(偽物)。"""
import os, re, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, INIT, ROOT
from playwright.sync_api import sync_playwright

CITIES = 'doha rovaniemi athens rome zurich frankfurt honolulu sydney singapore newyork lisbon london bangkok'.split()
PAGES = ['tour/'] + ['tour/%s/' % c for c in CITIES]
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
def rd(rel): return open(os.path.join(ROOT, rel), encoding='utf-8').read()

# ---------- (1) 生成HTML・ソース ----------
for pg in PAGES + ['tour/ending/']:
    t = rd(pg + 'index.html')
    chk('1a %s: 生成HTMLに「旧デモ」の語が無い' % pg, '旧デモ' not in t, t.count('旧デモ'))
    chk('1b %s: 合宿ボタン(boothBtn)の部品が無い' % pg, 'boothBtn' not in t and 'class="boothbtn"' not in t)
    chk('1c %s: ?camp=1 で合宿を始める入口が無い' % pg, "camp=1/.test(location.search))setTimeout" not in t)
    chk('1d %s: 点検パネルの合宿の入口(リズムタップ/口の形の「(合宿)」)が無い' % pg, 'リズムタップ(合宿)' not in t and '口の形 u-e(合宿)' not in t and "start(PBY.camp,'camp_demo1')" not in t.replace("startVid(PBY.camp,'camp_demo1'", ''))
ck = rd('tour-src/check.js')
chk('1e check.js: rhyEnter・mthEnter・PBY.camp・camp_demo1・旧デモ を使う入口が無い', not re.search(r'rhyEnter|mthEnter|PBY\.camp|camp_demo1|旧デモ', ck))
chk('1f check.js: 場面一覧は合宿のモードを飛ばす', "if(k==='camp')return;" in ck)
bp = rd('tour-src/build.py')
chk('1g build.py: 「旧デモ」と明示して残す入口が無い(ソースの置換文字列にも)', '【旧デモ】' not in bp)
chk('1h chk165_index.py: 全インデックスは合宿のモードを飛ばす', "if key == 'camp': continue" in rd('tour-src/chk165_index.py'))
om = rd('tour-src/onemap.js')
chk('1i onemap.js: 合宿の地図ノードは、チェックモードでも出さない(modeVis が chk() より先に false)', re.search(r"function modeVis\(m\)\{\s*if\(m==='camp'\)return false;[^\n]*\n\s*if\(chk\(\)\)return true;", om) is not None)

HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,save:save,PBY:PBY,DLG:DLG};"
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, EXPOSE + HOOK, 1))
SEED = ("if(!localStorage.getItem('__seeded')){localStorage.setItem('__seeded','1');"
        "localStorage.setItem('kanpe-tour-save-v1',JSON.stringify({seen:{nbo_immig1:1},ticket:'star',gold:1,help:3}));"
        "localStorage.setItem('kanpe-trip-v1','SENTINEL_TRIP');localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))}")
def real_state(q):
    return q.evaluate("()=>{var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);if(k.indexOf('chk1:')!==0)o[k]=localStorage.getItem(k)}return o}")
NG_WORD = re.compile(r'旧デモ|強化合宿|合宿')
# 地図で見えてよいボタン: 通常と同じ(🌏 worldBtn・⚙ setbtn・🔊 sndBtn・場所の丸 node)＋点検用の CHECK(chkBtn)
VIS = """()=>{var o=[];document.querySelectorAll('button,a,[role=button]').forEach(function(x){
 var r=x.getBoundingClientRect(),cs=getComputedStyle(x);
 if((!x.offsetParent&&cs.position!=='fixed')||r.width<2||r.height<2||cs.visibility==='hidden'||cs.display==='none')return;
 o.push({id:x.id||'',cls:String(x.className||''),t:x.textContent.trim().replace(/\\s+/g,' ').slice(0,30)})});return o}"""
ALLOWED_ID = {'worldBtn', 'sndBtn', 'chkBtn', 'mapPocket'}   # 2026-12-20: ルルのポケット 🎒(世界マップ。pocketmap.js)は通常の地図にも出るボタン
def allowed(b): return b['id'] in ALLOWED_ID or 'setbtn' in b['cls'].split() or 'node' in b['cls'].split() or b['cls'].split() == ['omcr']   # 2026-12-26: 天気の札の「Open-Meteo」(提供元の条件のリンク)。通常の地図にも同じように出る

srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = br.new_context(viewport={'width': 390, 'height': 800}); ctx.add_init_script(INIT); ctx.add_init_script(SEED)
    static = ctx.new_page(); static.goto(base + '/README.md')
    real0 = real_state(static)
    for pg in PAGES:
        q = ctx.new_page(); q.errs = []; q.on('pageerror', lambda e, q=q: q.errs.append(str(e)[:160]))
        q.goto(base + '/' + pg + '?check=1'); q.wait_for_timeout(1300)
        # (2)(3) 地図の画面
        vis = q.evaluate(VIS)
        extra = [b for b in vis if not allowed(b)]
        chk('3a %s: チェックモードの地図に、通常にないボタン・バナーが無い(見えるボタン %d個・点検用は CHECK だけ)' % (pg, len(vis)), not extra and any(b['id'] == 'chkBtn' for b in vis), extra[:4])
        body = q.evaluate("()=>document.body.innerText")
        chk('2a %s: 地図の画面に「旧デモ」「強化合宿」「合宿」の文字が無い' % pg, not NG_WORD.search(body), NG_WORD.findall(body)[:3])
        chk('2b %s: 合宿ボタン(#boothBtn)が無い・合宿のタブ(data-m=camp)が見えない' % pg,
            q.evaluate("()=>!document.getElementById('boothBtn')&&![].some.call(document.querySelectorAll('[data-m=camp]'),function(b){return !!b.offsetParent})"))
        # (2) 点検パネル(場面一覧・全都市インデックスも全部ひらく)
        q.evaluate("()=>document.getElementById('chkBtn').click()"); q.wait_for_timeout(250)
        info = q.evaluate("""()=>{var pan=document.getElementById('chkPan');[].forEach.call(pan.querySelectorAll('details'),function(d){d.open=true});
          var bt=[].map.call(pan.querySelectorAll('button,a'),function(b){return b.textContent.trim()});
          var h=[].map.call(pan.querySelectorAll('h2,h3,summary b'),function(e){return e.textContent});
          var rows=[].map.call(pan.querySelectorAll('.cix .rw'),function(r){return r.dataset.v});
          return {bt:bt,h:h,rows:rows,text:pan.innerText}}""")
        chk('2c %s: 点検パネルに「旧デモ」「強化合宿」「合宿」「リズムタップ」の文字が無い(ボタン %d・見出し %d)' % (pg, len(info['bt']), len(info['h'])),
            not NG_WORD.search(info['text']) and 'リズムタップ' not in info['text'], NG_WORD.findall(info['text'])[:3])
        chk('2d %s: 点検パネルのボタンに camp_demo1 が無い・全都市インデックス(%d行)に camp_demo1 が無い' % (pg, len(info['rows'])),
            'camp_demo1' not in info['bt'] and 'camp_demo1' not in info['rows'] and len(info['rows']) >= 14)
        chk('2e %s: 点検パネルは残っている(CHECK・都市インデックス・変更点チェック・カール入口・券)' % pg,
            any(h.startswith('全都市・全場面インデックス') for h in info['h']) and any(h.startswith('変更点チェック') for h in info['h'])
            and any(h.startswith('カールおじさん') for h in info['h']) and 'Star Alliance' in info['bt'] and 'oneworld' in info['bt'])
        chk('2f %s: JSエラー0' % pg, not q.errs, q.errs[:2])
        q.close()

    # ---------- (4) ?check=1&camp=1 で合宿が始まらない ----------
    q = ctx.new_page(); q.errs = []; q.on('pageerror', lambda e, q=q: q.errs.append(str(e)[:160]))
    q.route(re.compile(r'/index\.html'), hooked)
    q.goto(base + '/tour/index.html?check=1&camp=1'); q.wait_for_timeout(2000)
    st = q.evaluate("()=>({view:__T.G.view,camp:!!__T.G.camp,scene:!!document.getElementById('sceneView')&&!document.getElementById('sceneView').hidden,booth:!!document.getElementById('boothView')&&!document.getElementById('boothView').hidden})")
    chk('4 ?check=1&camp=1: 合宿は始まらない(地図のまま・場面も合宿画面も出ない)・エラー0', st == {'view': 'map', 'camp': False, 'scene': False, 'booth': False} and not q.errs, (st, q.errs[:2]))
    q.close()

    # ---------- (5) 合宿の場面データは残る(カールの練習が使う)・カールのテスト入口が動く ----------
    for pg in ['tour/', 'tour/rome/']:
        q = ctx.new_page(); q.errs = []; q.on('pageerror', lambda e, q=q: q.errs.append(str(e)[:160]))
        q.route(re.compile(r'/index\.html'), hooked)
        q.goto(base + '/' + pg + 'index.html?check=1'); q.wait_for_timeout(1300)
        parts = q.evaluate("()=>({pbc:!!__T.PBY.camp,dlg:!!__T.DLG.camp_demo1,nm:__T.PBY.camp&&__T.PBY.camp.name})")
        chk('5a %s: 合宿の場所・場面データは残っている(カールの練習の部品)・名前に「旧デモ」なし' % pg, parts['pbc'] and parts['dlg'] and '旧デモ' not in (parts['nm'] or ''), parts)
        q.evaluate("()=>document.getElementById('chkBtn').click()"); q.wait_for_timeout(150)
        q.evaluate("()=>{[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent==='カール 1回目'})[0].click()}")
        ok = False
        for _ in range(100):
            if q.evaluate("()=>!!document.getElementById('carlEnc')"): ok = True; break
            q.wait_for_timeout(100)
        chk('5b %s: 「カール 1回目」で遭遇(#carlEnc)が始まる・エラーなし' % pg, ok and not q.errs, q.errs[:2])
        q.close()

    # ---------- (7) 通常モード ----------
    ctxN = br.new_context(viewport={'width': 390, 'height': 800}); ctxN.add_init_script(INIT)   # 通常モードは別の入れ物(通常のセーブを書くので、セーブ分離の見本と混ぜない)
    for pg in ['tour/', 'tour/athens/']:
        q = ctxN.new_page(); q.errs = []; q.on('pageerror', lambda e, q=q: q.errs.append(str(e)[:160]))
        q.goto(base + '/' + pg); q.wait_for_timeout(1300)
        body = q.evaluate("()=>document.body.innerText")
        chk('7 %s: 通常モードにも「旧デモ」「強化合宿」「合宿」の文字・#boothBtn が無い・エラー0' % pg,
            not NG_WORD.search(body) and q.evaluate("()=>!document.getElementById('boothBtn')") and not q.errs, (NG_WORD.findall(body)[:3], q.errs[:2]))
        q.close()

    # ---------- (6) セーブ分離 ----------
    q = ctx.new_page(); q.goto(base + '/tour/?check=1'); q.wait_for_timeout(1000)
    q.evaluate("()=>document.getElementById('chkBtn').click()"); q.wait_for_timeout(200)
    q.evaluate("()=>{[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent==='oneworld'})[0].click()}"); q.wait_for_timeout(200)
    after = real_state(static)
    chk('6a 点検パネルを開いて操作しても、通常のセーブ(見本)は変わらない', after == real0, [(k, after.get(k), real0.get(k)) for k in set(after) | set(real0) if after.get(k) != real0.get(k)][:4])
    keys = q.evaluate("()=>{var o=[];for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);if(k.indexOf('chk1:')===0)o.push(k)}return o}")
    chk('6b 点検の記録は chk1: の専用キーに入る(%d個)' % len(keys), len(keys) >= 1, keys[:3])
    br.close()

print('\nNG %d件' % len(bad) if bad else '\n全部OK')
sys.exit(1 if bad else 0)

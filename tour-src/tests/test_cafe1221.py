# -*- coding: utf-8 -*-
"""2026-12-21夜(恒常テスト・実ブラウザ): 英会話カフェ(英語スクール)に入ると、まず先生選びになる。知らない人などの出来事は割りこまない。
  キング実機: 英会話カフェに入ると、チケットセンター風の背景で知らない人「Excuse me! Do you speak English?」が出て、そのあと先生選び(Clara/Liam/Cafe teacher)になった。
  原因: 地図で場所へ歩いたあとの出来事(carl.js の carlMove → enc1220.js の ENC.meet)が行き先を見ずに起き、絵は school の場所を飛ばして別の場所の絵を使っていた。
  直し: 行き先が school の場所なら出来事を出さない(carlNoEv)。数えは次の移動へ持ち越す。
  全ページ(羽田・ナイロビの tour/ と13都市): 出来事が出る状態(save.carl の数えが目安を超えた)で、ページと同じ順(carlMove→enterPlace)に英会話カフェへ入る
   → 出来事の場面は始まらず、先生選び(#sch208)が出る。ふつうの場所へ歩いたときは今までどおり出来事が起きる(ドーハで確かめる)。
  写した画面(390px幅): ci-results/cafe1221-shots/<ページ>-1map.png(入る前の地図)・-2teacher.png(入った直後)。手元: python3 -I -B tour-src/tests/test_cafe1221.py [出力フォルダ]"""
import os, re, sys, json
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zurfra1217_lib import serve, ROOT
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'ci-results', 'cafe1221-shots')
os.makedirs(OUT, exist_ok=True)
from playwright.sync_api import sync_playwright
bad = []; n = [0]
def chk(m, ok, v=''):
    n[0] += 1
    print(('OK  ' if ok else 'NG  ') + m, v if (v != '' and not ok) else '', flush=True)
    if not ok: bad.append(m)
SRC = open(os.path.join(ROOT, 'tour-src', 'carl.js'), encoding='utf-8').read()
chk('S1 carlMove は行き先が school の場所なら出来事を出さない(carlNoEv)', 'function carlNoEv(id)' in SRC and re.search(r'function carlMove\(id\)\{\n if\(carlNoEv\(id\)\)return false;', SRC) is not None)
PAGES = ['', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
HOOK = "requestAnimationFrame(frame);\n})();"
EXPO = ("window.__C1221={G:G,PBY:PBY,save:save,storeSave:storeSave,carlMove:function(i){return carlMove(i)},enterPlace:function(i){return enterPlace(i)},"
        "mode:function(){return MODE},modes:function(){return MODES},carlReady:function(){return carlReady()},carlDue:function(){return carlDue()}};")
def hooked(route):
    r = route.fetch(); b = r.text()
    if HOOK not in b: route.fulfill(response=r, body=b); return
    route.fulfill(response=r, body=b.replace(HOOK, EXPO + HOOK, 1))
INIT = ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
        "localStorage.setItem('kanpe-tour-save-v1',JSON.stringify({seen:{ticket_star:1},ticket:'star',carl:{lu:99,th:2,sc:99,sth:6,n:0,ek:0,slot:4}}));")
def url(base, pg, q): return base + '/tour/' + (pg + '/' if pg else '') + 'index.html' + q
srv, base = serve()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    for pg in PAGES:
        name = pg or 'tour'
        ctx = br.new_context(viewport={'width': 390, 'height': 844}); ctx.add_init_script(INIT)
        q = ctx.new_page(); errs = []; q.on('pageerror', lambda e: errs.append(str(e)[:160]))
        q.route(re.compile(r'/tour/%s(index\.html)?(\?.*)?$' % (pg + '/' if pg else '')), hooked)
        q.goto(url(base, pg, '?pho=1')); q.wait_for_timeout(1800)
        if not q.evaluate("!!window.__C1221"): chk('%s: ページを開けた' % name, False); ctx.close(); continue
        sch = q.evaluate("()=>{var P=__C1221.PBY;return Object.keys(P).filter(function(k){return P[k]&&P[k].school})}")
        chk('%s: 英会話カフェ(school の場所)がある(tour/ はナイロビの英会話カフェ eikai)' % name, bool(sch) and (pg != '' or 'eikai' in sch), sch)
        if not sch: ctx.close(); continue
        sid = 'eikai' if 'eikai' in sch else sch[0]
        q.evaluate("document.querySelectorAll('.trip-ov').forEach(function(o){o.remove()})")
        q.screenshot(path=os.path.join(OUT, name + '-1map.png'))
        st = q.evaluate("()=>({ready:__C1221.carlReady(),due:__C1221.carlDue(),view:__C1221.G.view})")
        chk('%s: 出来事が出る状態になっている(数えが目安を超えた)' % name, st['due'], st)
        mv = q.evaluate("(id)=>{var r=__C1221.carlMove(id);if(!r)__C1221.enterPlace(id);return r}", sid)
        q.wait_for_timeout(1600)
        chk('%s: 英会話カフェ(%s)へ歩いても出来事は始まらない' % (name, sid), mv is False, mv)
        vid = q.evaluate("()=>{var S=__C1221.G.scene;return S&&S.vid||''}")
        chk('%s: 知らない人・友達・カールの場面になっていない' % name, not re.match(r'^enc_', vid or '') and not q.evaluate("!!document.querySelector('.ceWin:not([hidden]),#carlEnc:not([hidden])')"), vid)
        tp = q.evaluate("()=>{var e=document.getElementById('sch208');if(!e||e.hidden)return null;return [].map.call(e.querySelectorAll('.opt button'),function(b){return b.textContent.trim()})}")
        chk('%s: 入った直後が先生選び(▶で先生の名前)' % name, bool(tp) and len(tp) >= 2, tp)
        q.screenshot(path=os.path.join(OUT, name + '-2teacher.png'))
        chk('%s: ページのエラーなし' % name, not errs and not q.evaluate('window.__errs'), errs[:2])
        ctx.close()
    # ふつうの場所へ歩いたときは、今までどおり出来事が起きる(ドーハの地図の、school でも hub でもない場所)
    ctx = br.new_context(viewport={'width': 390, 'height': 844}); ctx.add_init_script(INIT)
    q = ctx.new_page(); q.route(re.compile(r'/tour/doha/(index\.html)?(\?.*)?$'), hooked)
    q.goto(url(base, 'doha', '?pho=1')); q.wait_for_timeout(1800)
    pid = q.evaluate("()=>{var P=__C1221.PBY,M=__C1221.modes(),out=null;Object.keys(M).forEach(function(m){(M[m].p||[]).forEach(function(x){var p=P[x.id];if(!out&&p&&!p.school&&!p.hub&&(p.v||[]).length)out=x.id})});return out}")
    mv = q.evaluate("(id)=>__C1221.carlMove(id)", pid) if pid else None
    q.wait_for_timeout(1500)
    chk('ドーハ: 街の場所(%s)へ歩いたときは今までどおり出来事が起きる' % pid, mv is True, mv)
    ctx.close()
    br.close()
srv.shutdown()
print('\n%d 項目中 %d 失敗' % (n[0], len(bad)))
sys.exit(1 if bad else 0)

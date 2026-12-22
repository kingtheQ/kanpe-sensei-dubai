# -*- coding: utf-8 -*-
"""2026-12-21夜(恒常テスト・実ブラウザ): ナイロビ市場の店番(nbo_ev_shop1)で、店の人が代わりを頼んだあと、キングの番の前に気持ちの選択肢(日本語)が3つ出る。
  キング指摘: 英語が分からない人だと、突然自分が店員になったことが分からない。決まり: 誓いの選択肢と同じ型(▶・文字だけ・読み上げない)、どれを選んでも引き受ける(同じカンペへ)。
  A 頼みの台詞のあと、選択肢3つ(文字はキングの指定どおり)・読み上げない
  B どれを選んでも、次はいつものカンペ(引き受ける英語 Of course...)。2往復目からは出ない
  写した画面(390px幅): ci-results/shop1221-shots/。手元: python3 -I -B tour-src/tests/test_shop1221.py [出力フォルダ]"""
import os, re, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zurfra1217_lib import serve, ROOT
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'ci-results', 'shop1221-shots')
os.makedirs(OUT, exist_ok=True)
from playwright.sync_api import sync_playwright
bad = []; n = [0]
def chk(m, ok, v=''):
    n[0] += 1
    print(('OK  ' if ok else 'NG  ') + m, v if (v != '' and not ok) else '', flush=True)
    if not ok: bad.append(m)
WANT = ['スタッフの代わりに店員役を引き受ける', '面倒くさいけど店員やる', '大変だけど、店員の代わりをする']
SRC = open(os.path.join(ROOT, 'tour-src', 'shop1221.js'), encoding='utf-8').read()
chk('S1 選択肢の文はキングの指定どおり', all(w in SRC for w in WANT))
chk('S2 生成ページ(tour/)に入っている', 'function shop1221Due' in open(os.path.join(ROOT, 'tour', 'index.html'), encoding='utf-8').read())
HOOK = "requestAnimationFrame(frame);\n})();"
EXPO = "window.__S1221={G:G,PBY:PBY,startVid:startVid,save:save};"
def hooked(route):
    r = route.fetch(); b = r.text()
    route.fulfill(response=r, body=b.replace(HOOK, EXPO + HOOK, 1) if HOOK in b else b)
INIT = ("window.__errs=[];window.__said=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){window.__said.push(String(u&&u.text||''));setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
srv, base = serve()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    for pick in range(3):
        ctx = br.new_context(viewport={'width': 390, 'height': 844}); ctx.add_init_script(INIT)
        q = ctx.new_page(); errs = []; q.on('pageerror', lambda e: errs.append(str(e)[:160]))
        q.route(re.compile(r'/tour/(index\.html)?(\?.*)?$'), hooked)
        q.goto(base + '/tour/index.html?check=1'); q.wait_for_timeout(1500)
        r = q.evaluate("()=>{var T=__S1221,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf('nbo_ev_shop1')>=0)pl=T.PBY[k]});pl=pl||{id:'shop',snd:'souk',tip:[''],v:['nbo_ev_shop1']};T.startVid(pl,'nbo_ev_shop1','ev');return true}")
        ph = ''
        for _ in range(120):   # GO・▼タップ送り(タスク240)があれば押して進める
            ph = q.evaluate("()=>__S1221.G.phase")
            if ph == 'shopfeel' or ph == 'cue': break
            q.evaluate("()=>{var g=document.querySelector('.btn.go');if(g&&g.offsetParent){g.click();return}var t=document.getElementById('tapHint');if(t&&t.textContent.trim())document.getElementById('msg').click()}")
            q.wait_for_timeout(500)
        chk('#%d 店の人の頼みのあと、気持ちの選択肢の番になる' % pick, ph == 'shopfeel', ph)
        if ph != 'shopfeel': ctx.close(); continue
        msg = ''
        for _ in range(16):   # 店の人の頼みは1文字ずつ出る(打ち終わるまで待つ)
            msg = q.evaluate("()=>{var m=document.getElementById('msgText')||document.querySelector('.msg');return m?m.textContent:''}")
            if 'watch my shop' in (msg or ''): break
            q.wait_for_timeout(500)
        opts = q.evaluate("()=>[].map.call(document.querySelectorAll('.shop1221 .dq'),function(b){return b.textContent.replace('▶','').trim()})")
        chk('#%d 選択肢は3つで、文はキングの指定どおり' % pick, opts == WANT, opts)
        chk('#%d 上には店の人の頼み(英語)が見えている' % pick, 'watch my shop' in (msg or ''), msg)
        said0 = q.evaluate("window.__said.slice()")
        q.wait_for_timeout(1200)
        said1 = q.evaluate("window.__said.slice()")
        chk('#%d 選択肢は読み上げない' % pick, not any(w in ' '.join(said1) for w in WANT) and len(said1) == len(said0), said1[len(said0):])
        if pick == 0: q.screenshot(path=os.path.join(OUT, 'nbo_shop1-1feel.png'))
        q.evaluate("(i)=>document.querySelectorAll('.shop1221 .dq')[i].click()", pick); q.wait_for_timeout(1200)
        st = q.evaluate("()=>({ph:__S1221.G.phase,ti:__S1221.G.ti,cue:(document.querySelector('.cue')||{}).textContent||'',box:!!document.querySelector('.shop1221'),sv:__S1221.save.shop1221})")
        chk('#%d 選んだら、いつものカンペ(引き受ける英語)へ進む' % pick, st['ph'] in ('cue', 'listen', 'rec') and 'Ofcourse' in st['cue'].replace(' ', '') and not st['box'] and st['ti'] == 0, st)
        chk('#%d 選んだ番号を覚える(save.shop1221)' % pick, st['sv'] == pick, st['sv'])
        if pick == 0: q.screenshot(path=os.path.join(OUT, 'nbo_shop1-2cue.png'))
        chk('#%d ページのエラーなし' % pick, not errs and not q.evaluate('window.__errs'), errs[:2])
        ctx.close()
    br.close()
srv.shutdown()
print('\n%d 項目中 %d 失敗' % (n[0], len(bad)))
sys.exit(1 if bad else 0)

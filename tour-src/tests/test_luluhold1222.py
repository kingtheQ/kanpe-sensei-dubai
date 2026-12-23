# -*- coding: utf-8 -*-
"""2026-12-22夜(キング実機「ルルの最後の一言が、言った瞬間に次の場面へ変わるので何と言ったか分からない」): 実ブラウザで確かめる。
  場面を言い終えたときのルルの一言(grow1222.js の grow1222Praise → grow1222Hold)が、
  (1) メッセージ枠に「Lulu」の札つきの文字で出る(▼つき)  (2) クリアの音のあとに声が始まる(すぐには言い始めない)
  (3) 声が終わるまで場面が変わらない  (4) 声が終わって少し置いてから次へ進む  (5) タップするとすぐ進む
  (6) 声の終わりの合図が来なくても、時間で進む(止まらない)  (7) 相手の締めの一言(fin)が先に出てから、ルルの一言
  (8) 全都市のページに同じ仕組みが入っている(前の「1.9秒たったら進む」が残っていない)
使い方: python3 -I -B tour-src/tests/test_luluhold1222.py   (Playwright の Chromium が要る)"""
import os, re, sys, glob
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, os.path.join(HERE, 'flow025'))
from play import serve
from playwright.sync_api import sync_playwright
bad = []
def chk(name, ok, detail=''):
    print(('OK  ' if ok else 'NG  ') + name + ((' ' + str(detail)) if detail and not ok else ''), flush=True)
    if not ok: bad.append(name)

# ---- (8) 全都市のページ(ブラウザ不要) ----
pages = [os.path.join(ROOT, 'tour', 'index.html')] + sorted(p for p in glob.glob(os.path.join(ROOT, 'tour', '*', 'index.html')) if not any(x in p.replace(os.sep, '/') for x in ('/ending/', '/maptest/')))
src = dict((p, open(p, encoding='utf-8').read()) for p in pages)
chk('全都市のページに grow1222Hold が入っている', len(pages) >= 14 and all('function grow1222Hold(txt,next)' in s and 'grow1222Hold(PR0,NX0)' in s for s in src.values()), [p for p, s in src.items() if 'grow1222Hold(PR0,NX0)' not in s])
chk('前の「1.9秒で次へ」が残っていない', not [p for p, s in src.items() if 'Math.max(W0?1300:2000,1900)' in s])
chk('ルルの一言は、選ぶところでは声を出さない(声は grow1222Hold が出す)', all(re.search(r'function grow1222Praise\(\)\{[\s\S]*?storeSave\(\);return txt\}catch', s) for s in src.values()))

HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={G:G,PBY:PBY,startVid:startVid,DLG:DLG,onPass:onPass,GH:GROWHOLD,msg:function(){return {who:document.getElementById('who').textContent,t:document.getElementById('msgText').textContent,"
          "hint:document.getElementById('tapHint').textContent,phase:G.phase,view:G.view,vid:G.scene&&G.scene.vid}}};")
# 声の代わり: 話し始めた時刻と文を記録し、VOICE_MS ミリ秒後に「言い終えた」と返す(VOICE_MS<0 なら返さない=合図が来ない)
INIT = ("window.__say=[];window.__VMS=900;"
        "try{speechSynthesis.speak=function(u){window.__say.push([Date.now(),String(u.text)]);if(window.__VMS>=0)setTimeout(function(){if(u.onend)u.onend({})},window.__VMS)};speechSynthesis.cancel=function(){}}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
        "function FR(){this.start=function(){};this.stop=function(){};this.abort=this.stop}window.SpeechRecognition=FR;window.webkitSpeechRecognition=FR;")
START = ("(v)=>{var T=__T,pl=null;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0){pl=T.PBY[k];break}}T.G.evCont=null;T.startVid(pl,v,'ev')}")
LAST = "()=>{var T=__T,S=T.G.scene;window.__say=[];T.G.ti=S.turns.length-1;T.G.phase='cue';window.__t0=Date.now();T.onPass()}"

srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    def open_page(page):
        ctx = br.new_context(viewport={'width': 390, 'height': 750}); ctx.add_init_script(INIT); pg = ctx.new_page()
        pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
        def hk(route):
            x = route.fetch(); route.fulfill(response=x, body=x.text().replace(HOOK, EXPOSE + HOOK, 1))
        pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
        pg.goto('%s/tour/%sindex.html?ev=off&fr=quiet&mr=0&check=1' % (BASE, page + '/' if page else '')); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(400)
        return ctx, pg
    def to_clear(pg, vid):
        pg.evaluate(START, vid); pg.wait_for_timeout(500); pg.evaluate(LAST)
        pg.wait_for_function("()=>__T.G.phase==='clear'", timeout=15000)
        return pg.evaluate("()=>{window.__tc=Date.now();return __T.msg()}")

    ctx, pg = open_page('doha')
    GH = pg.evaluate('()=>__T.GH')
    chk('待ち時間の数字が1か所(GROWHOLD)', GH and GH['pre'] >= 1000 and GH['hold'] >= 800 and GH['max'] >= 6000, GH)
    # ---- 声あり(0.9秒の声) ----
    m = to_clear(pg, 'doh_taxi')
    said0 = pg.evaluate('()=>window.__say.map(function(x){return x[1]})')
    chk('(7) 相手の締めの一言が先に出る(Good night, sir.)', said0[:1] == ['Good night, sir.'], said0)
    chk('(1) ルルの一言がメッセージ枠に文字で出る(札 Lulu・▼)', m['who'] == 'Lulu' and len(m['t']) >= 4 and m['hint'] == '▼', m)
    praise = m['t']
    pg.wait_for_timeout(700)
    s1 = pg.evaluate('()=>window.__say.map(function(x){return x[1]})'); m1 = pg.evaluate('()=>__T.msg()')
    chk('(2) クリアの音のあいだは、まだ言い始めない', praise not in s1 and m1['phase'] == 'clear', s1)
    pg.wait_for_function("(p)=>window.__say.some(function(x){return x[1]===p})", arg=praise, timeout=5000)
    t_say = pg.evaluate("(p)=>window.__say.filter(function(x){return x[1]===p})[0][0]-window.__tc", praise)
    chk('(2) 声はクリアの音のあと(約%d ミリ秒後)に始まる' % GH['pre'], GH['pre'] - 150 <= t_say <= GH['pre'] + 700, t_say)
    pg.wait_for_timeout(600)
    m2 = pg.evaluate('()=>__T.msg()')
    chk('(3) 声のあいだ、場面は変わらず文字も出たまま', m2['phase'] == 'clear' and m2['t'] == praise and m2['vid'] == 'doh_taxi', m2)
    pg.wait_for_function("()=>__T.G.phase!=='clear'", timeout=8000)
    t_go = pg.evaluate('()=>Date.now()-window.__tc')
    chk('(4) 声が終わってから少し置いて次へ(声の終わり＋%d ミリ秒より前には進まない)' % GH['hold'], t_go >= t_say + 900 + GH['hold'] - 200 and t_go <= GH['max'], (t_say, t_go))
    chk('(4) 進んだあと ▼ が消える', pg.evaluate('()=>__T.msg().hint') != '▼')
    # ---- タップで進む ----
    m = to_clear(pg, 'doh_sim2'); pg.wait_for_timeout(GH['guard'] + 250)
    pg.click('#msg'); pg.wait_for_timeout(250)
    m3 = pg.evaluate('()=>__T.msg()'); t_tap = pg.evaluate('()=>Date.now()-window.__tc')
    chk('(5) メッセージ枠をタップすると、すぐ次へ進む', m3['phase'] != 'clear' and t_tap < GH['pre'] + 600, (m3, t_tap))
    # ---- 声の終わりの合図が来ない ----
    pg.evaluate('()=>{window.__VMS=-1}')
    pg.evaluate(START, 'doh_bag1'); pg.wait_for_timeout(500)
    pg.evaluate("()=>{var T=__T,S=T.G.scene;S.d.fin='';window.__say=[];T.G.ti=S.turns.length-1;T.G.phase='cue';T.onPass()}")   # 相手の締めを言わない場面にして、ルルの声だけ止まる形にする
    pg.wait_for_function("()=>__T.G.phase==='clear'", timeout=15000); pg.evaluate('()=>{window.__tc=Date.now()}')
    pg.wait_for_timeout(GH['pre'] + 1500)
    chk('(6) 合図が来ないあいだは、文字を出したまま待つ', pg.evaluate('()=>__T.msg().phase') == 'clear')
    pg.wait_for_function("()=>__T.G.phase!=='clear'", timeout=GH['max'] + 4000)
    t_max = pg.evaluate('()=>Date.now()-window.__tc')
    chk('(6) 合図が来なくても進む(止まらない。読み上げの保険か、GROWHOLD.max=%d ミリ秒の早いほう)' % GH['max'], GH['pre'] + 2000 <= t_max <= GH['max'] + 2500, t_max)
    ctx.close()
    # ---- ほかの都市でも同じ(バンコク) ----
    ctx, pg = open_page('bangkok')
    vid = pg.evaluate("()=>{for(var k in __T.PBY){var v=__T.PBY[k].v||[];for(var i=0;i<v.length;i++){var d=__T.DLG[v[i]];if(d&&d.conv&&!d.ev&&!d.win&&!d.school&&!d.shop&&!d.nohelp&&!(d.inter&&d.inter.length)&&typeof d.fin==='string'&&d.fin)return v[i]}}return null}")
    chk('バンコクに、ふつうの場面がある', bool(vid), vid)
    if vid:
        m = to_clear(pg, vid); pg.wait_for_timeout(GH['pre'] + 500)
        m4 = pg.evaluate('()=>__T.msg()')
        chk('ほかの都市(バンコク)でも、声のあいだ文字が出たまま場面が変わらない', m['who'] == 'Lulu' and m4['phase'] == 'clear' and m4['t'] == m['t'] and m4['hint'] == '▼', (m, m4))
        pg.wait_for_function("()=>__T.G.phase!=='clear'", timeout=8000)
        chk('ほかの都市(バンコク)でも、そのあと次へ進む', True)
    ctx.close(); br.close()
print('NG %d' % len(bad) if bad else 'ALL OK')
sys.exit(1 if bad else 0)

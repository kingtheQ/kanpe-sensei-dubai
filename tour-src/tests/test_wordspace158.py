# -*- coding: utf-8 -*-
"""タスク158 B8: 単語タップ(こえを ださない モード)で灯った語のあいだの空白を確かめる(ヘッドレス・390×780)。
使い方: python3 -I tour-src/tests/test_wordspace158.py [--root DIR] [--shots DIR]
代表3場面(156報告で名前の出た sage_1・nbo_duty2・doh_city_r2)の、場面の全ての発話ターンで、チップをカンペの順に押していき、
最後の1枚の手前で(全部押すと次の番へ進むため)、灯った語どうしを測る:
  ・同じ行のとなりあう語の間が 4px 以上あいている(重なり・くっつきが無い)。句読点(, . ! ?)も次の語に重ならない
  ・灯った語の文字(画面に見えている文)を、間のあいた所で区切って読み直すと、カンペの文と同じになる
拡大の動き(ぽんと大きくなって戻る)が終わったあとの見た目で測る。動きの途中は数えない。"""
import os, sys, json, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'e2e156'))
import harness
from harness import serve, launch, INIT, Probe, sync_playwright
harness.EXPOSE = harness.EXPOSE[:-2] + ",showCue:function(){return showCue()},showMap:function(){try{return showMap()}catch(e){}},stopAll:function(){try{clearTimers()}catch(e){}try{stopSay()}catch(e){}}};"
def arg(k, d=None): return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
ROOT = arg('--root', harness.ROOT); SHOTS = arg('--shots')
CASES = [('tour/', 'sage_1'), ('tour/', 'nbo_duty2'), ('tour/doha/', 'doh_city_r2')]
PREF = "try{if(!sessionStorage.getItem('__pf')){sessionStorage.setItem('__pf','1');localStorage.setItem('chk1:kd_prefs_v1',JSON.stringify({bgm:70,beat:80,voice:100,rate:1,silent:1,big:0,pitch:1.6,mode:0}))}}catch(e){}"
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
TAP = r"""()=>{var sp=[].slice.call(document.querySelectorAll('#panel .cue .w'));var nx=sp.filter(function(s){return !s.classList.contains('on')});
 if(nx.length<=1)return 'last';var k=nx[0].textContent;var bs=[].filter.call(document.querySelectorAll('#panel .wchip'),function(b){return !b.classList.contains('used')&&b.textContent===k});
 if(!bs.length)return 'nochip:'+k;bs[0].click();return 'ok'}"""
GAPS = r"""()=>{var ws=[].slice.call(document.querySelectorAll('#panel .cue .w.on'));var R=ws.map(function(w){var r=w.getBoundingClientRect();return {t:r.top,b:r.bottom,l:r.left,r:r.right,x:w.textContent}});
 var gaps=[],txt='';for(var i=0;i<R.length;i++){if(i){var p=R[i-1],c=R[i];var same=Math.abs((p.t+p.b)/2-(c.t+c.b)/2)<Math.min(p.b-p.t,c.b-c.t)/2;
   if(same)gaps.push({a:p.x,b:c.x,g:Math.round((c.l-p.r)*10)/10});txt+=(same?(c.l-p.r>=4?' ':''):' ')}txt+=R[i].x}
 return {n:R.length,gaps:gaps,txt:txt,all:[].map.call(document.querySelectorAll('#panel .cue .w'),function(w){return w.textContent}).join(' ')}}"""
with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]; br = launch(pw)
    for pg, v in CASES:
        ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT); ctx.add_init_script(PREF)
        pr = Probe(base, lambda: v); pr.attach(ctx); q = ctx.new_page()
        q.goto(base + '/' + pg + '?check=1'); q.wait_for_selector('#chkBtn', state='attached', timeout=60000); q.wait_for_timeout(900)
        q.mouse.click(4, 450); q.wait_for_timeout(250); q.evaluate("()=>document.getElementById('chkBtn').click()"); q.wait_for_timeout(250)
        q.evaluate("(v)=>{var b=[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent.trim()===v})[0];b.click()}", v)
        q.wait_for_timeout(1500)
        nt = q.evaluate("()=>__T.G.scene.turns.length")
        worst = None; tested = 0
        for ti in range(nt):
            has = q.evaluate("(ti)=>{var T=__T.G.scene.turns[ti];if(T.cue===undefined&&!T.opts)return false;if(T.opts&&!T.pk){var o=T.opts[0];T.pk=o.k||'o0';T.cue=o.y;T.cueJp=o.jp}return true}", ti)
            if not has: continue
            q.evaluate("(ti)=>{__T.stopAll();__T.G.ti=ti;__T.G.phase='npc';__T.showCue()}", ti); q.wait_for_timeout(700)
            r = 'ok'
            for _ in range(80):
                r = q.evaluate(TAP)
                if r != 'ok': break
                q.wait_for_timeout(40)
            q.wait_for_timeout(450)   # 拡大の動き(0.32秒)が終わってから
            g = q.evaluate(GAPS); tested += 1
            mn = min([x['g'] for x in g['gaps']] or [99])
            want = re.sub(r'\s+', ' ', g['all']).strip(); lit = ' '.join(want.split(' ')[:g['n']])
            ok = r == 'last' and mn >= 4 and g['txt'] == lit
            if SHOTS and (ti == 0 or not ok): q.screenshot(path=os.path.join(SHOTS, '158-b8-%s-t%d.png' % (v, ti)))
            if worst is None or mn < worst[0]: worst = (mn, ti, g['txt'])
            chk('%s 番%d: 灯った%d語の間がすべて4px以上・空白つきで読める' % (v, ti, g['n']), ok, '最小の間 %.1fpx「%s」%s' % (mn, g['txt'][:60], '' if r == 'last' else r))
        chk('%s: 発話ターンを%d番ためした' % (v, tested), tested > 0)
        chk('%s: エラーなし' % v, not pr.pageerr, [e[1] for e in pr.pageerr][:2])
        ctx.close()
    br.close()
print('\n結果:', 'すべて合格' if not bad else '不合格 %d' % len(bad))
sys.exit(1 if bad else 0)

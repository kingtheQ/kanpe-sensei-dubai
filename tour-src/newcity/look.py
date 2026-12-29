# -*- coding: utf-8 -*-
"""新しい町のページを実ブラウザ(390px)で開いて、(1)全場面を声の見本(にせのマイク)で最後まで通す (2)決めた瞬間の写真を撮る。
使い方: python3 -B look.py /写し 出力 ページ コード   外への通信は全部止めて、行き先ごとに数える(中継は呼ばない)。"""
import json, os, re, sys, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'tests', 'flow025'))
from play import serve
from playwright.sync_api import sync_playwright
import nckit
TAP = int(os.environ.get('TAP', '1'))   # 1=話している間もメッセージ枠をさわり続ける(意地悪なさわり方)
OVER = "()=>{var c=document.querySelector('#panel .cue');if(!c)return [];var r=c.getBoundingClientRect().right;return [].filter.call(c.querySelectorAll('.w'),function(w){return w.getBoundingClientRect().right>r-2}).map(function(w){return w.textContent})}"
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={G:G,PBY:PBY,DLG:DLG,startVid:startVid,showMap:showMap,VOPT:typeof VOPT!=='undefined'?VOPT:null,PREF:PREF,"
          "ENC:typeof ENC!=='undefined'?ENC:null,FR:typeof FR!=='undefined'?FR:null,SCH:typeof SCH208!=='undefined'?SCH208:null};")
INIT = r"""window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});window.__pick=0;window.__hold=0;window.__vp=0;window.__sr=0;
try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},60)};speechSynthesis.cancel=function(){}}catch(e){}
localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));
(function(){function FS(){this.k=1}
FS.prototype.start=function(){var me=this,n=0;window.__sr++;function go(){if(!me.k||window.__hold){if(me.k&&me.onend)setTimeout(function(){me.onend&&me.onend({})},400);return}
 var t='',b=[].slice.call(document.querySelectorAll('#panel .dqbox .dq,#panel .jcards .jcard'));
 if(b.length){var x=b[window.__pick%b.length];t=x.classList.contains('jcard')?x.querySelector('.lb').textContent:(x.children[1].firstChild?x.children[1].firstChild.textContent:x.textContent);window.__vp++}
 else t=[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ');
 if(!t.trim()&&b.length===0&&document.querySelector('.cue .w')){var T0=window.__T&&__T.G.scene&&__T.G.scene.turns[__T.G.ti];t=T0&&T0.cue?String(T0.cue).replace(/\*/g,''):'';if(t)window.__blank=(window.__blank||0)+1}
 if(!t.trim()&&n++<30){setTimeout(go,100);return}
 window.__heard=(window.__heard||[]).concat([[window.__T?__T.G.phase:'',t]]).slice(-6);
 var rs=[{transcript:t,confidence:.95}];rs.isFinal=true;try{if(me.onaudiostart)me.onaudiostart({});if(t&&me.onresult)me.onresult({results:[rs]})}catch(e){window.__errs.push('sr '+e.message)}setTimeout(function(){if(me.k&&me.onend)me.onend({})},20)}setTimeout(go,60)};
FS.prototype.abort=FS.prototype.stop=function(){this.k=0};window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS})();"""

class Base:
    """本編のシドニー(比べる用)"""
    sc = []
    def vid(self, i): return i


def main():
    root, out, page, code = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
    pi, pn = (int(x) for x in (sys.argv[5] if len(sys.argv) > 5 else '0/1').split('/'))   # 手分け: 0/6 など
    if code == 'base': C = Base()
    else: C = nckit.City(code)
    C.vid = lambda i, f=C.vid: {'fr_meet': 'fr_%s_meet' % code, 'fr_trouble': 'fr_hon_trouble', 'fr_event': 'fr_hon_event'}.get(i) or f(i); os.makedirs(out, exist_ok=True); srv = serve(root); base = 'http://127.0.0.1:%d' % srv.server_address[1]; B = {}; bad = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
        def new(silent=0):
            ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=1.5); ctx.add_init_script(INIT + ("localStorage.setItem('kd_prefs_v1','{\"silent\":%d}');" % silent)); pg = ctx.new_page()
            def stop(r):
                h = re.sub(r'^https?://([^/]+).*$', r'\1', r.request.url); B[h] = B.get(h, 0) + 1; r.abort()
            pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), stop)
            def hk(route):
                x = route.fetch(); b = x.text(); assert HOOK in b; route.fulfill(response=x, body=b.replace(HOOK, EXPOSE + HOOK, 1))
            pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
            pg.on('pageerror', lambda e: bad.append('PAGEERR ' + str(e)[:200])); return pg
        def fresh(pg, q='ev=all&fr=quiet&mr=0'):
            pg.goto('%s/tour/%s/index.html?%s' % (base, page, q)); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(500); pg.mouse.click(4, 375)
        def snap(pg, n): pg.screenshot(path=os.path.join(out, n + '.jpg'), type='jpeg', quality=62)
        START = "(v)=>{var T=__T,pl=null;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0){pl=T.PBY[k];break}}if(!pl)pl=T.PBY[Object.keys(T.PBY)[0]];window.__done=0;T.G.evCont=function(){window.__done=1};T.startVid(pl,v)}"
        STATE = "()=>{var G=__T.G,S=G.scene;return {view:G.view,ph:G.phase,ti:G.ti,vid:S&&S.vid,n:S&&S.turns&&S.turns.length,done:window.__done,opts:document.querySelectorAll('#panel .dqbox .dq,#panel .jcards .jcard').length,sil:__T.PREF.silent,p:(document.getElementById('panel')||{}).innerText,m:(document.getElementById('msg')||{}).innerText}}"
        pg = new(); fresh(pg)
        have = set(pg.evaluate('()=>Object.keys(__T.DLG)'))
        if code == 'base': C.sc = [dict(id=v) for v in sorted(have) if re.match(r'(?!sch_|win_|hnd|camp|.*(sch_|cafe242|les242|chat|_ft$|dream|song))[a-z]+_', v)][:60]
        vids = [C.vid(s['id']) for s in C.sc][pi::pn]
        lost = [v for v in vids if v not in have]; print('ページに無い場面', lost)
        # 1. 声だけで全部の場面を通す
        ok = 0; tot = 0; stall = []; same = 0; over = set(); t0 = time.time()
        for v in vids:
            if v in lost: continue
            tot += 1; last = ''; st = None
            try:
                pg.evaluate("()=>{window.__errs=[];window.__pick=%d}" % (tot % 2)); pg.evaluate(START, v); seen = set(); q = 0
                while q < 900:
                    pg.wait_for_timeout(100); q += 1; st = pg.evaluate(STATE)
                    if st['vid'] == v: seen.add(st['ti'])
                    if st['ph']=='opts' and q % 7 == 0: pg.evaluate("()=>{var b=document.querySelector('#panel .dq,#panel .jcard');if(b)b.click()}")
                    if st['ph'] == 'words' or st['done'] or st['view'] != 'scene' or (st['vid'] and st['vid'] != v): break
                    if q % 4 == 0:
                        ov = pg.evaluate(OVER)
                        if ov and (v, tuple(ov)) not in over: over.add((v, tuple(ov))); bad.append('はみ出し %s %s' % (v, ov))
                    k = (st['ti'], st['ph'], st['m'], st['opts'])
                    if k != last: last, same = k, 0
                    else: same += 1
                    if same == 120: stall.append('%s 番%s %s 12秒動かない 聞いた%s' % (v, st['ti'], st['ph'], json.dumps(pg.evaluate('()=>[window.__heard,window.__sr]'), ensure_ascii=False)[:300])); pg.mouse.click(195, 560); pg.mouse.click(195, 300)
                    if same == 200: break
                    if q % 9 == 0: pg.evaluate("()=>{var m=document.getElementById('msg'),h=document.getElementById('tapHint');if(m&&__T.G.phase!=='opts'&&(%d||(h&&h.textContent==='▼')))m.click();var o=[].slice.call(document.querySelectorAll('button')).filter(function(x){return x.offsetParent&&/^(GO[!！]|OK|▼|Next|つぎへ|とじる|マップにもどる)$/.test(x.textContent.trim())})[0];if(o)o.click()}" % TAP)
                errs = pg.evaluate('()=>window.__errs')
                if q < 900 and same < 200 and not errs: ok += 1
                else: bad.append('%s 止まった場所 %s / エラー %s' % (v, json.dumps(st, ensure_ascii=False)[:420], errs[:2])); snap(pg, 'stuck_' + v); fresh(pg)
            except Exception as ex:
                if '__T is not defined' in str(ex) and st and st['n'] and st['ti'] >= st['n'] - 1: ok += 1; print('最後まで言えて、次の都市へ飛んだ', v)   # 搭乗口の場面は、終わると出発する
                else: bad.append(v + ' ' + str(ex)[:200])
                fresh(pg)
        for x in stall: print('とまりかけ', x)
        print('字を見せない番で言えた回数', pg.evaluate('()=>window.__blank||0'))
        if code == 'base': print('本編 声で通した場面 %d/%d' % (ok, tot)); br.close(); return done(B, bad)
        print('声で通した場面 %d/%d' % (ok, tot), '%.0f秒' % (time.time() - t0), flush=True)
        # 2. 写真
        fresh(pg)
        if not pi: pg.wait_for_timeout(900); pg.evaluate('()=>{window.__hold=1}'); snap(pg, '00_map')
        def until(pg, cond, n=300):
            for i in range(n):
                pg.wait_for_timeout(100); st = pg.evaluate(STATE)
                if cond(st): return st
                if i % 6 == 0 and st['ph'] != 'opts': pg.evaluate("()=>{var m=document.getElementById('msg');if(m)m.click()}")
            return st
        for i, s in enumerate(C.sc):
            v = C.vid(s['id'])
            if i % pn != pi or v in lost: continue
            try:
                pg.evaluate("()=>{window.__hold=1}"); pg.evaluate(START, v); pg.wait_for_timeout(1500); ov = pg.evaluate("()=>{var c=document.querySelector('#panel .cue');if(!c)return [];var r=c.getBoundingClientRect().right;return [].filter.call(c.querySelectorAll('.w'),function(w){return w.getBoundingClientRect().right>r-2}).map(function(w){return w.textContent})}"); bad += ['はみ出し %s %s' % (v, ov)] if ov else []; snap(pg, 'a_%s' % s['id'])
                if s['id'] not in PHOTO: fresh(pg); continue
                pg.evaluate("()=>{window.__hold=0}"); st = until(pg, lambda x: x['opts'] > 0 or x['vid'] != v or x['view'] != 'scene', 260)
                if st['opts'] and s['id'] in PHOTO: pg.evaluate("()=>{window.__hold=1}"); pg.wait_for_timeout(350); snap(pg, 'b_%s_choice' % s['id'])
                fresh(pg)
            except Exception as ex: bad.append('photo ' + v + str(ex)[:120]); fresh(pg)
        if pi: br.close(); return done(B, bad)
        # 話せないモード(指で選ぶ)
        p2 = new(1); fresh(p2)
        s0 = next(s for s in C.sc if s['id'] == 'cafe1'); p2.evaluate(START, C.vid('cafe1'))
        print('話せないモードの場面を開いた', p2.evaluate(STATE)['sil'], '耳を開いた回数', p2.evaluate('()=>window.__sr'))
        # 先生
        try:
            fresh(pg); pg.evaluate("(c)=>{var p=__T.PBY[c+'school'];__T.SCH.open(p||{id:c,code:c})}", code); pg.wait_for_timeout(700); snap(pg, '01_teachers')
        except Exception as ex: bad.append('teacher ' + str(ex)[:150])
        br.close()
    done(B, bad)
def done(B, bad):
    print('外へ出ようとして止めた通信', json.dumps(B)); print('中継への通信(止めた数。届いたのは0)', sum(n for h, n in B.items() if 'relay' in h or 'workers.dev' in h))
    for b in bad: print('NG', b)
    print('失敗', len(bad), flush=True)
PHOTO = ('cafe1', 'hotel1', 'shop1', 'dep_checkin1', 'rv_cafe', 'fr_trouble', 'immig1')
if __name__ == '__main__': main()

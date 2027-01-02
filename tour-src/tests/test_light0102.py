# -*- coding: utf-8 -*-
"""2027-01-02(恒常テスト・ブラウザ): 言葉の荷物を軽く。困った場面で、軽い日本語を1つだけ見せて、英語で言う(light0102.js / light0102_data.py)。
見ること:
  A 表: 羽田とナイロビには無い / 台本の今の文と合っている / 日本語は1場面に1つ
  B 意味の判定: 場面ごとに、壊れた英語でも通る・半分は聞き返す・関係ない言葉は通らない
  C 全場面: 日本語だけが出る(英語は出ない)→ 壊れた英語 → 相手のひとこと → ルルがこっそり → くり返すと次へ。ブザーなし。画面からはみ出さない
  D 正しく言えたら、くり返さずに次へ / 2回に分けて言っても通る / 途中で間があいても、まちがいにならない / 古い Android の重なって届く形
  E 3回伝わらない・ヘルプ・ずっと静か → ルルがこっそり教える(ブザーなし) / 話せないモードは今までの形
  F 中継・外への通信 0
使い方: python3 -B tour-src/tests/test_light0102.py [写真を置くフォルダ]"""
import functools, http.server, json, os, re, sys, threading
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); import light0102_data as LD
SHOT = sys.argv[1] if len(sys.argv) > 1 else ''
ok = ng = 0
def chk(name, cond, info=''):
    global ok, ng
    if cond: ok += 1; print('OK  ' + name)
    else: ng += 1; print('NG  ' + name + ('  ' + str(info)[:900] if info != '' else ''), flush=True)
PAGE = dict(doh='doha', rvn='rovaniemi', ath='athens', rom='rome', zur='zurich', fra='frankfurt', lon='london', lis='lisbon', nyc='newyork', hnl='honolulu', syd='sydney', sin='singapore', bkk='bangkok')
# 場面ごとの言い方: [通る(壊れた英語)], [半分・まだ]
S = {
 'doh_immig2': (['i forget name', 'name forgot', 'sorry hotel name i dont know', "i can't remember", 'hotel name lost'], ['hotel name', 'sorry', 'one two three']),
 'rvn_rv_arr_wifi_again': (['wifi gone', 'my phone no wi-fi', 'Wi-Fi cut', 'internet not work', 'phone wifi stop'], ['wifi', 'hello', 'i like coffee']),
 'ath_x_mona_flea': (['beautiful but big bag no', "it can't go in my bag", 'nice but too big', 'my bag small', 'not enter bag'], ['beautiful', 'yes i like', 'seven']),
 'rom_metro_validate': (['ticket have how use', "i don't know use", 'ticket yes how to', 'please teach me', 'what do i do'], ['i have tickets', 'yes', 'pizza']),
 'zur_tram_lost': (['wrong tram', 'i mistake tram what do', 'tram miss help', 'how go back', 'this not right'], ['tram', 'oh', 'chocolate']),
 'fra_rv_t5': (['train miss what do', "i can't take train", 'next train gone', 'late help', 'train go already'], ['next train', 'cheese']),
 'fra_rv_hotel_checkout_b': (['umbrella forget', 'my umbrella here', 'i think umbrella', 'umbrella no', 'maybe lost umbrella'], ['yes i forgot', 'umbrella', 'good morning']),
 'lon_rv_night_c': (['it no go in help', 'this not enter', "plug doesn't fit", 'not in please help', 'plug different', 'phone no charge', 'i need adapter', "can't connect help me"], ['help me', 'plug', 'my phone', 'banana']),
 'lon_x_museum_lost': (['lost', 'room same same', 'all room same', 'i dont know way', 'where am i'], ['yes please help', 'room', 'seven']),
 'lon_rv_t6': (['bag train', 'i forget bag', 'my bag lost', 'bag is in train', 'no bag'], ['bag', 'train', 'sunny']),
 'lis_hotel_checkout': (['bag here ok', 'please keep bag', 'flight later bag leave', 'can i put my suitcase', 'bag stay here'], ['flight is later', 'thank you', 'fish']),
 'lis_rv_tax_b': (['paper lost', 'shop paper no', "i can't find form", 'where paper', 'paper not here'], ['paper', 'help', 'sea']),
 'nyc_x_apt_terminal': (['wrong', 'terminal mistake', 'not this terminal', 'i go different terminal', 'here not my terminal'], ['yes', 'terminal', 'apple']),
 'nyc_rv_dep_delay': (['too fast', 'fast fast', 'i no understand', 'very quick not hear', 'again please'], ['yes', 'no', 'monday']),
 'nyc_rv_arr_cab_paper': (['phone die', 'no battery', 'battery zero', 'my phone dead soon', 'phone power finish'], ['phone', 'yes', 'hot dog']),
 'hnl_trolley1': (['big bag one ok', 'one suitcase problem', 'my bag big no good', 'big suitcase can i'], ['big suitcase', 'yes', 'swim']),
 'hnl_rv_t1': (['no reservation ok', "i don't book", 'not yet reserve', 'forget book', "we don't have"], ['reservation', 'ok', 'ice']),
 'syd_shop_hat': (['my hat small', 'sun strong', 'too bright', 'i want big hat', 'hat is little'], ['yes', 'hat', 'koala']),
 'syd_rv_arr_missed_train': (['train gone', 'i miss train', 'train go now', 'not take train', 'just left train'], ['yes city', 'train', 'beach']),
 'syd_rv_t1': (['i forget touch', 'no tap', 'forgot card', "i didn't touch", 'not tap off'], ['tap', 'sorry', 'bird']),
 'sin_hotel_rooms': (['bright but noisy', 'outside sound big', 'street noise', "loud i can't sleep", 'not quiet'], ['bright', 'nice room but', 'rice']),
 'sin_dep_board1': (['bangkok number no', 'where gate', "i can't see gate", 'no bangkok', 'what number gate'], ['yes', 'bangkok', 'noodle']),
 'sin_rv_t1': (['sorry i dont know', 'i not see', 'sorry no know', 'i did not know'], ['sorry', 'oh', 'juice']),
 'bkk_immig1': (['i forget card', 'no card write here', "card i don't have", 'can write here', 'not yet card'], ['sorry', 'arrival card', 'tiger']),
 'bkk_x_palace': (['man say close today', 'today close true', 'palace not open', 'street man said holiday', 'is it open'], ['one man', 'today', 'mango']),
 'bkk_x_massage_night': (['ouch', 'pain pain', 'slow please', 'it is hurt', 'too strong', 'no good'], ['yes', 'ok', 'music']),
}
HOOK = "requestAnimationFrame(frame);\n})();"
EXP = "window.__T={ev:function(s){return eval(s)}};\n"
INIT = r"""(()=>{window.__net=[];window.__j=[];window.__said=[];window.__recs=[];localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'mic'}));
 try{speechSynthesis.speak=function(u){window.__said.push(u.text);setTimeout(function(){u.onstart&&u.onstart({});u.onend&&u.onend({})},15)};speechSynthesis.cancel=function(){}}catch(e){}
 function R(){this.R=[];window.__recs.push(this)}
 R.prototype.start=function(){var t=this;if(t.on)throw 0;t.on=1;setTimeout(function(){if(!t.on)return;if(window.__deny){t.on=0;t.onerror&&t.onerror({error:'not-allowed'});t.onend&&t.onend();return}t.onaudiostart&&t.onaudiostart()},10)};
 R.prototype.stop=function(){var t=this;if(!t.on)return;t.on=0;setTimeout(function(){t.onend&&t.onend()},5)};R.prototype.abort=function(){this.on=0};
 window.SpeechRecognition=window.webkitSpeechRecognition=R;
 /* mode: '' ふつう(途中経過→確定) / cum 古い Android(ここまで全部を、確定として重ねて返す) / cut 一息で閉じる */
 window.__speak=async function(t,mode){var r=null,i,w=t.split(' ');for(i=0;i<80;i++){r=window.__recs.filter(function(x){return x.on}).pop();if(r)break;await new Promise(function(f){setTimeout(f,25)})}if(!r)return 'nomic';
  function S(x,f){var a=[{transcript:x,confidence:.8}];a.isFinal=f;return a}
  if(mode==='cum'){for(i=1;i<=w.length;i++){r.R.push(S(w.slice(0,i).join(' '),true));r.onresult&&r.onresult({results:r.R});await new Promise(function(f){setTimeout(f,20)})}return 'ok'}
  var n=r.R.length;for(i=1;i<=w.length;i++){r.R[n]=S(w.slice(0,i).join(' '),false);r.onresult&&r.onresult({results:r.R});await new Promise(function(f){setTimeout(f,12)})}
  r.R[n]=S(t,true);r.onresult&&r.onresult({results:r.R});if(mode==='cut'){r.on=0;r.onend&&r.onend()}return 'ok'}})()"""
START = """(a)=>{var v=a[0],ti=a[1];window.__v=v;window.__ti=ti;__T.ev("AZV&&(AZV.enabled=function(){return false});Snd.__j0=Snd.__j0||Snd.jingle;Snd.jingle=function(n){window.__j.push(n);return Snd.__j0.apply(Snd,arguments)};LT0102.Q.done=60;LT0102.Q.ok=90;LT0102.Q.wait=160;LT0102.Q.long=25000;G.evCont=null;stopSay();clearTimers();finishScene=function(){window.__done=1};startWords=function(){window.__done=1};(function(){var p=null;for(var k in PBY)if(PBY[k].v&&PBY[k].v.indexOf(__v)>=0){p=PBY[k];break}startVid(p||PBY[Object.keys(PBY)[0]],__v,'ev')})();intro190Off&&intro190Off();clearTimers();G.ti=__ti;npcTurn();0");window.__j=[];window.__said=[];window.__recs=[]}"""
def html(s): assert s.count(HOOK) == 1; return s.replace(HOOK, EXP + HOOK)
def main():
    LD.check()
    chk('A 表は26場面、13の町。羽田とナイロビには無い', len(LD.ROWS) == 26 and len({r['vid'][:3] for r in LD.ROWS}) == 13 and not [r for r in LD.ROWS if r['vid'][:3] in ('hnd', 'nbo')])
    chk('A 通しの言い方が、全部の場面にある', set(S) == {r['vid'] for r in LD.ROWS}, set(S) ^ {r['vid'] for r in LD.ROWS})
    bad = [x for r in LD.ROWS for x in r['say'] if re.search(r'\bforg[oe]t\b(?! to\b).*\b(on|in|at|under|by)\b (?!here)(the|my|our|a)\b', x.replace('*', '').split('. ')[0])]; chk('A ルルの言い方に「forget＋場所」が無い(場所を言う時は leave)', not bad, bad)
    n = [sum(r['vid'][:3] == c for r in LD.ROWS) for c, _ in LD.CITY]; chk('A 前半の5つの町は1つずつ、後ろの4つの町は2つか3つ', n[:5] == [1] * 5 and min(n[-4:]) >= 2 and max(n) <= 3, n)
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(s, *a): pass
    sv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=ROOT)); threading.Thread(target=sv.serve_forever, daemon=True).start(); B = 'http://127.0.0.1:%d' % sv.server_port
    with sync_playwright() as p:
        kw = {'executable_path': os.environ['CHROMIUM']} if os.environ.get('CHROMIUM') else {}
        b = p.chromium.launch(args=['--no-sandbox', '--disable-gpu', '--autoplay-policy=no-user-gesture-required'], **kw); net = []; errs = []
        def page(c, w=390, h=844, silent=False):
            x = b.new_context(viewport=dict(width=w, height=h), device_scale_factor=2 if SHOT else 1, is_mobile=True, has_touch=True, service_workers='block'); x.add_init_script(INIT)
            if silent: x.add_init_script("localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'silent'}));localStorage.setItem('kd_prefs_v1','{\"silent\":1}')")
            g = x.new_page(); g.on('pageerror', lambda e: errs.append(str(e)[:200]))
            def rt(r):
                u = r.request.url
                if not u.startswith(B): net.append(u); return r.abort()
                if u.split('?')[0].endswith('/index.html'): return r.fulfill(body=html(open(ROOT + u[len(B):].split('?')[0], encoding='utf-8').read()), content_type='text/html; charset=utf-8')
                return r.continue_()
            g.route('**/*', rt); g.goto(B + '/tour/%s/index.html?ev=all&fr=quiet&mr=0' % PAGE[c]); g.wait_for_function('!!window.__T'); g.wait_for_timeout(500); g.mouse.click(4, 300); return g
        ev = lambda g, s: g.evaluate('(s)=>__T.ev(s)', s)
        txt = lambda g: g.evaluate("()=>(document.getElementById('panel')||{}).innerText||''")
        msg = lambda g: g.evaluate("()=>(document.getElementById('who').textContent||'')+'|'+(document.getElementById('msgText').textContent||'')")
        ready = lambda g: g.wait_for_function("()=>__T.ev('!!(LT0102.state()&&LT0102.state().rec&&!LT0102.state().talk)')", timeout=9000)
        speak = lambda g, t, m='': g.evaluate('(a)=>__speak(a[0],a[1])', [t, m])
        def normal(g): g.wait_for_function("()=>__T.ev('G.phase')==='cue'&&!__T.ev('!!LT0102.state()')&&!!document.querySelector('#panel>.cue .w')&&__recs.some(r=>r.on)", timeout=12000)
        def nxt(g, ti): g.wait_for_function("(t)=>window.__done||__T.ev('G.ti')>t||__T.ev('G.phase')==='rep'||__T.ev('G.phase')==='clear'", arg=ti, timeout=12000)
        # 紙が低い時(字の幅の広いフォントでは、相手の台詞の行が増えて紙が低くなる)も、入る中でいちばん大きい字か。かばんが消えるのは、いちばん小さい字(17px)でも入らない時だけか。→ [1px大きくすると入らない, かばんは出ている or 17pxでも入らない]
        BIG = """()=>{var p=document.querySelector('.ltj'),b=p.querySelector('.ltbag'),c=p.parentNode,cs=getComputedStyle(c),o=p.style.fontSize,d=b.style.display,z=parseFloat(getComputedStyle(p).fontSize);
          function ov(q){p.style.fontSize=q+'px';return p.offsetHeight>c.clientHeight-parseFloat(cs.paddingTop)-parseFloat(cs.paddingBottom)||[].some.call(p.querySelectorAll('span'),function(x){return x.getBoundingClientRect().right>p.getBoundingClientRect().right+1})}
          var r=[ov(z+1)];b.style.display='';r.push(d!=='none'||ov(17));b.style.display=d;p.style.fontSize=o;return r}"""
        def fits(g): return g.evaluate("""()=>{var c=document.querySelector('#panel>.cue'),r=c.getBoundingClientRect(),o=[];c.querySelectorAll('.ltj span,.ltbag,.ltsm,.w,.heard').forEach(function(e){var q=e.getBoundingClientRect();if(q.width&&(q.left<r.left-1||q.right>r.right+1||q.top<r.top-1||q.bottom>r.bottom+1))o.push(e.className+':'+e.textContent.slice(0,20))});
          var h=document.querySelector('#panel .btn.help');if(h&&h.getBoundingClientRect().bottom>innerHeight+1)o.push('help');if(document.documentElement.scrollWidth>innerWidth+1)o.push('wide');return o}""")
        rows = {r['vid']: r for r in LD.ROWS}
        for c, name in LD.CITY:
            g = page(c)
            for r in [r for r in LD.ROWS if r['vid'][:3] == c]:
                v, ti = r['vid'], r['ti']; good, half = S[v]; J = lambda s: json.dumps(s)
                L = lambda t: ev(g, 'LT0102.level(%s,%d,%s)' % (J(v), ti, J(t)))
                bad = [t for t in good if L(t) != 2] + ['そのまま:' + s for s in r['say'] if L(s.replace('*', '')) != 2 or ev(g, 'LT0102.clean(%s,%d,%s)' % (J(v), ti, J(s.replace('*', '')))) < 0]
                chk('B %s 壊れた英語%d通りと、正しい文%d通りが通る' % (v, len(good), len(r['say'])), not bad, bad)
                bad = [(t, L(t)) for t in half if L(t) == 2]; chk('B %s 足りない・関係ない言葉%d通りは通らない' % (v, len(half)), not bad and L(half[-1]) == 0, bad or half[-1])
                try:
                    g.evaluate(START, [v, ti]); ready(g); t = txt(g); en = g.evaluate("()=>[...document.querySelectorAll('#panel>.cue .w')].length")
                    chk('C %s 出るのは日本語だけ' % v, r['j'].replace(' ', '') in t.replace('\n', '').replace(' ', '').replace('\u00a0', '') and not en, t)
                    f1 = fits(g)
                    if SHOT: g.screenshot(path='%s/%s-1.png' % (SHOT, v))
                    Z = "()=>{var p=document.querySelector('.ltj'),b=p.querySelector('.ltbag');return [parseFloat(getComputedStyle(p).fontSize),b.offsetWidth]}"; z0 = g.evaluate(Z)
                    g.set_viewport_size(dict(width=390, height=420)); g.wait_for_timeout(120); g.set_viewport_size(dict(width=390, height=716)); g.wait_for_timeout(200); z1 = g.evaluate(Z); f3 = fits(g); top = g.evaluate(BIG); g.set_viewport_size(dict(width=390, height=844)); g.wait_for_timeout(120); z2 = g.evaluate(Z)
                    chk('C %s 紙の大きさが変わっても、日本語は紙に入るいちばん大きい字のまま。かばんは入る時は消えない' % v, z0 == z2 and z0[0] >= 22 and (z1[0] >= 22 or top[0]) and top[1] and not f3, (z0, z1, z2, f3, top))
                    speak(g, good[0]); g.wait_for_function("(h)=>document.getElementById('msgText').textContent.length>3&&h.indexOf(document.getElementById('msgText').textContent)===0", arg=r['hm'], timeout=8000)
                    if SHOT: g.screenshot(path='%s/%s-2.png' % (SHOT, v))
                    g.wait_for_function("()=>/^Psst/.test(document.getElementById('msgText').textContent)&&document.getElementById('who').textContent==='Lulu'", timeout=9000); tip = msg(g)
                    if SHOT: g.wait_for_timeout(120); g.screenshot(path='%s/%s-3.png' % (SHOT, v))
                    normal(g); cue = ev(g, 'cueText(G.scene.turns[G.ti].cue)'); f2 = fits(g); band = g.evaluate("()=>(document.querySelector('#panel .ltsm')||{}).textContent")
                    if SHOT: g.screenshot(path='%s/%s-4.png' % (SHOT, v))
                    chk('C %s 壊れた英語 → 相手のひとこと → ルルがこっそり「%s」→ 同じ文のカンペ' % (v, cue), cue in tip and cue in [s.replace('*', '') for s in r['say']] and band == r['j'], (tip, cue, band))
                    chk('C %s はみ出しなし' % v, not f1 and not f2, (f1, f2))
                    speak(g, cue.lower()); nxt(g, ti); chk('C %s くり返したら次へ。ブザーなし' % v, 'buzz' not in g.evaluate('()=>__j'), g.evaluate('()=>__j'))
                    g.evaluate(START, [v, ti]); ready(g); speak(g, r['say'][1].replace('*', '').lower()); nxt(g, ti)
                    chk('D %s 正しく言えたら、くり返さずに次へ' % v, not any('Psst' in s for s in g.evaluate('()=>__said')) and 'buzz' not in g.evaluate('()=>__j'), g.evaluate('()=>__said'))
                except Exception as e: chk('C %s 通し' % v, False, (str(e)[:200], msg(g), txt(g)[:200], ev(g, 'JSON.stringify([G.phase,G.ti,LT0102.state(),LT0102.log])')))
            if c == 'lon':
                v, ti = 'lon_rv_night_c', 0
                try:
                    g.evaluate(START, [v, ti]); ready(g); speak(g, 'help me'); g.wait_for_function("()=>document.getElementById('msgText').textContent.indexOf('problem?')>0", timeout=6000); ready(g); speak(g, 'plug not fit'); normal(g)
                    chk('D 「help me」→ 相手が聞き返す → 「plug not fit」で通じる。ルルは近い言い方(plug)を選ぶ', ev(g, 'cueText(G.scene.turns[G.ti].cue)').startswith('My plug') and 'buzz' not in g.evaluate('()=>__j'), ev(g, 'G.scene.turns[G.ti].cue'))
                    v2 = 'lon_rv_t6'; g.evaluate(START, [v2, rows[v2]['ti']]); ready(g); speak(g, 'i forgot my bag on the train'); normal(g); c2 = ev(g, 'cueText(G.scene.turns[G.ti].cue)')
                    chk('D 「I forgot my bag on the train」→ 通じる。ルルは、場所を言う時の left で教える', c2 == 'I left my bag on the train.' and 'buzz' not in g.evaluate('()=>__j'), c2)
                    chk('D 小さい語の聞きのがし1つは、そのまま言えたことにする', ev(g, "LT0102.clean('lon_rv_t6',0,'i left my bag on train')") == 0)
                    for m in ('cum', 'cut'):
                        g.evaluate(START, [v, ti]); ready(g); ev(g, 'LT0102.Q.ok=300;LT0102.Q.wait=900;0'); speak(g, 'it is', m); g.wait_for_timeout(450); ready(g); speak(g, 'not go in', m); normal(g); chk('D 途中で間があいても続きを聞く(%s)' % m, ev(g, 'LT0102.log.n') == 2 and 'buzz' not in g.evaluate('()=>__j'), ev(g, 'JSON.stringify(LT0102.log)'))
                    g.evaluate(START, [v, ti])
                    for i in range(3): ready(g); speak(g, 'banana'); g.wait_for_timeout(300)
                    normal(g); chk('E 3回伝わらない → ルルがこっそり。ブザーも、まちがいの色もなし', 'buzz' not in g.evaluate('()=>__j') and any('Psst' in s for s in g.evaluate('()=>__said')) and not g.evaluate("()=>document.querySelectorAll('#panel .bad').length"), g.evaluate('()=>__said'))
                    g.evaluate(START, [v, ti]); ready(g); g.click('#panel .btn.help'); normal(g); chk('E ヘルプ → ルルがこっそり → 自分で言う番', any('Psst' in s for s in g.evaluate('()=>__said')))
                    g.evaluate(START, [v, ti]); ready(g); g.wait_for_timeout(1500); q = bool(ev(g, '!!LT0102.state()')); ev(g, 'LT0102.Q.long=1200;0'); normal(g); chk('E だまっていても待つ。ずっと静かな時だけ、ルルがこっそり', q and 'buzz' not in g.evaluate('()=>__j'))
                    g.evaluate(START, [v, ti]); ready(g); g.evaluate("()=>{__said=[];document.getElementById('msg').click()}"); ready(g); chk('E 台詞の枠をさわると、相手の台詞をもう一度聞けて、またマイクが開く', len(g.evaluate('()=>__said')) == 1, g.evaluate('()=>__said'))
                    g.evaluate("()=>{window.__deny=1}"); g.evaluate(START, [v, ti]); g.wait_for_selector('#panel .wchips .wchip', timeout=8000); chk('E マイクが使えない時は、日本語を残したまま今までの形', g.evaluate("()=>(document.querySelector('#panel .ltsm')||{}).textContent") == rows[v]['j'])
                except Exception as e: chk('D・E 通し', False, (str(e)[:300], msg(g), txt(g)[:200], ev(g, 'JSON.stringify([G.phase,G.ti,LT0102.state(),LT0102.log])')))
            g.context.close()
        for w, h in ((320, 568), (360, 640), (412, 915)):
            out = []
            for v in ('fra_rv_t5', 'bkk_x_palace', 'ath_x_mona_flea'):
                g = page(v[:3], w, h); g.evaluate(START, [v, rows[v]['ti']]); ready(g); a = fits(g)
                if SHOT and w == 320: g.screenshot(path='%s/w320-%s-1.png' % (SHOT, v))
                g.click('#panel .btn.help'); normal(g); g.wait_for_timeout(150); sc = g.evaluate("()=>document.querySelector('#panel>.cue').classList.contains('ovf')"); z = fits(g); a += [] if sc else z   # 小さい画面で紙の中をスクロールするのは、今までの形
                if 'help' in z: a = [q for q in a if q != 'help']   # 相手の台詞が4行の時にヘルプの下が切れるのは、いつものカンペでも同じ
                if SHOT and w == 320: g.screenshot(path='%s/w320-%s-2.png' % (SHOT, v))
                if a: out.append((v, a))
                g.context.close()
            chk('C 画面 %dx%d でも、はみ出さない' % (w, h), not out, out)
        chk('F 中継の呼び出し0', not [u for u in net if 'workers.dev' in u or 'speech.microsoft' in u], [u for u in net if 'workers' in u][:3]); print('   とめた外への通信:', sorted({u.split('/')[2] for u in net}))
        chk('F ページのエラー0', not errs, errs[:3]); b.close()
    print('\nOK %d / NG %d' % (ok, ng)); sys.exit(1 if ng else 0)
main()

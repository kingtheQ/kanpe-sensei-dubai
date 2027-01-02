# -*- coding: utf-8 -*-
"""2027-01-02 試作3「また会いに行く」の専用テスト。本編のページには入っていない。声・聞き取り・返事はにせもの、外への通信は全部止めて数える。
使い方: python3 tour-src/tests/test_staffmeet0102.py   (写真も撮る: SHOTS=<置き場>)"""
import os, subprocess, sys, tempfile, json, glob, re
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC); sys.path[:0] = [SRC, HERE, HERE + '/flow025']
import staffmeet0102_data as M, staffnyc0102_data as Y
bad = []; n = 0
def ok(c, name, val=''):
    global n; n += 1
    if not c: bad.append(name)
    print(('OK  ' if c else 'NG  ') + name + ('' if c else '  ' + str(val)[:600]), flush=True)
ok(not M.check(), 'A1 長さ・大小・禁止の言葉・言葉の表', M.check())
hit = [f for f in glob.glob(ROOT + '/tour/**/index.html', recursive=True) + glob.glob(ROOT + '/world/index.html') + [SRC + '/build.py'] if 'MEET3' in open(f, encoding='utf-8').read() or 'staffmeet0102' in open(f, encoding='utf-8').read()]
ok(not hit, 'D1 本編のページと build.py に、この試作は入っていない', hit)
from play import serve
from playwright.sync_api import sync_playwright
PART = os.environ.get('PART', '12345')   # 分けて同時に走らせられる(1=390幅 2=360幅 3=そのほか 4・5=ニューヨーク 390幅・412幅)
SH = os.environ.get('SHOTS')
if SH: os.makedirs(SH, exist_ok=True)
O = tempfile.mkdtemp(); subprocess.run([sys.executable, SRC + '/tools/staffstory0102/make.py', ROOT, O], check=True); s = serve(O); BASE = 'http://127.0.0.1:%d' % s.server_address[1]
MOCK = """window.__go=0;window.__ft=[];window.__tts=[];
Object.defineProperty(window,'speechSynthesis',{value:{getVoices:function(){return [{lang:'en-US',name:'x',localService:true}]},cancel:function(){},pause:function(){},resume:function(){},speaking:false,pending:false,addEventListener:function(){},speak:function(u){window.__tts.push(u.text);setTimeout(function(){u.onstart&&u.onstart({})},5);setTimeout(function(){u.onend&&u.onend({})},120)}}});
window.SpeechRecognition=window.webkitSpeechRecognition=function(){};SpeechRecognition.prototype.start=function(){var me=this;me.x=0;setTimeout(function(){me.onaudiostart&&me.onaudiostart();me.onstart&&me.onstart()},10);
 var T=setInterval(function(){if(me.x){clearInterval(T);return}if(!window.__go)return;var t=document.querySelector('.ftbox')?(window.__ft.shift()||''):[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ');if(!t)return;clearInterval(T);window.__go--;
  var a=[{transcript:t,confidence:.9}];a.isFinal=true;me.onresult&&me.onresult({resultIndex:0,results:[a]});if(!document.querySelector('.ftbox'))setTimeout(function(){me.end()},30)},40)};
SpeechRecognition.prototype.end=function(){if(this.x)return;this.x=1;this.onend&&this.onend()};SpeechRecognition.prototype.stop=function(){this.end()};SpeechRecognition.prototype.abort=function(){var m=this;setTimeout(function(){m.end()},5)};
window.__sys=[];window.__chat3=function(b,sys){window.__sys.push(sys);window.__last=b.messages;if(window.__ng)throw new Error('ng');return new Promise(function(r){setTimeout(function(){r('Reply number '+b.messages.length+'. I like that!')},window.__slow||300)})};"""
def page(br, w=390, h=780, sr=True):
    c = br.new_context(viewport=dict(width=w, height=h), device_scale_factor=2, is_mobile=True, has_touch=True)
    p = c.new_page(); p.errs = []; p.ext = []; p.miss = []; p.tagn = 'm%dx%d' % (w, h); p.no = 0
    p.on('pageerror', lambda e: p.errs.append(str(e)[:200])); p.on('response', lambda r: p.miss.append(r.url[-60:]) if r.status >= 400 else None)
    def rt(r):
        if r.request.url.startswith((BASE, 'data:', 'blob:')): r.continue_()
        else: p.ext.append(r.request.url[:80]); r.abort()
    p.route('**/*', rt); p.add_init_script(MOCK if sr else MOCK + "window.SpeechRecognition=window.webkitSpeechRecognition=undefined;"); p.goto(BASE + '/index.html'); p.wait_for_selector('#sc30p button[data-k=b]'); return p
def shot(p, name):
    if SH: p.no += 1; p.screenshot(path='%s/%s-%02d-%s.jpg' % (SH, p.tagn, p.no, name), type='jpeg', quality=62)
CUE = "t=>[].map.call(document.querySelectorAll('.cue .w'),x=>x.textContent).join(' ')===t"
MSG = "t=>[].some.call(document.querySelectorAll('#sceneView *'),x=>!x.children.length&&x.textContent.trim()===t)"
PAT = "r=>[].some.call(document.querySelectorAll('#sceneView *'),x=>!x.children.length&&x.textContent.trim().length>3&&r.indexOf(x.textContent.trim())===0)"
inner = lambda p: p.evaluate("()=>document.querySelector('#sceneView').innerText")[:300]
def wait(p, f, arg, name, to=30000):
    try: p.wait_for_function(f, arg=arg, timeout=to); ok(1, p.tagn + ' ' + name); return True
    except Exception: ok(0, p.tagn + ' ' + name, inner(p)); return False
def talk(p, v, w='', pics=True):   # 決まった会話の所
    S = M if v in M.ROWS else Y
    for i, (who, t, y, r) in enumerate(S.ROWS[v]):
        t = M.fill(t, w) if w else t
        if pics and i in S.EV[v]: p.wait_for_timeout(200); shot(p, '%s-%d-ev' % (v, i))
        if not wait(p, CUE, y.replace('*', ''), '%s %d番「%s」' % (v, i, t)): return False
        ok(p.evaluate(MSG, t), '%s %s %d番: 相手の一言が画面に出ている' % (p.tagn, v, i), inner(p)); p.wait_for_timeout(350)
        ok(p.evaluate("()=>innerWidth===screen.width&&document.documentElement.scrollWidth<=innerWidth&&(!document.querySelector('.cue')||!window.SpeechRecognition||document.querySelector('#sc30p .f button[aria-pressed=true]')||(r=>!!r&&r.width>20&&r.right<=innerWidth+1&&r.bottom<=innerHeight+1)((document.querySelector('#micFab')||{getBoundingClientRect(){return null}}).getBoundingClientRect()))"), '%s %s %d番: 横にはみ出さず、絵のマイクが画面の中にある' % (p.tagn, v, i))
        if pics: shot(p, '%s-%d-say' % (v, i))
        p.evaluate("()=>{window.__go=1}")
        if r:
            wait(p, PAT, r, '%s %d番: 返し「%s」' % (v, i, r), 15000)
            if pics: p.wait_for_timeout(20 if r.startswith('Good!') else 450); shot(p, '%s-%d-rep' % (v, i))
    return True
def free(p, says, first, pics=True):
    p.evaluate('()=>{window.__tts=[]}')
    p.wait_for_selector('.ftbox', timeout=20000); wait(p, MSG, first, '自由に話す所の始まり「%s」' % first)
    if pics: shot(p, 'free-open')
    for k, x in enumerate(says):
        p.wait_for_selector('.ftheard.live', timeout=20000); p.evaluate("x=>{window.__ft=[x];window.__go=1}", x); wait(p, "x=>{var e=document.querySelector('.ftheard.live');return e&&e.textContent===x}", x, '話した言葉が出る「%s」' % x)
        if pics and k == 0: shot(p, 'free-said')
        if re.search(r'\b(bye|see you)\b', x.lower()): return
        if pics and k == 0: p.wait_for_timeout(3700); shot(p, 'free-eat'); p.wait_for_timeout(1000); shot(p, 'free-eat2')
        wait(p, "k=>window.__tts.indexOf('Reply number '+k+'. I like that!')>=0", 2 + k * 2, '%d回目の返事が出る' % (k + 1), 20000)
        if pics and k == 0: p.wait_for_timeout(900); shot(p, 'free-reply')
def home(p): p.wait_for_selector('#sc30p:not([hidden]) button[data-k=b]', timeout=40000)
mem = lambda p: json.loads(p.evaluate("()=>localStorage.getItem('sc30-meet')||'{}'"))
def endc(p, name): ok(not p.errs and not p.miss, '%s %s 画面のエラー0・読めない絵0' % (p.tagn, name), (p.errs, p.miss)); e = [u for u in p.ext if 'fonts.g' not in u]; ok(not e, '%s %s 外への通信0' % (p.tagn, name), e)
go = lambda p: p.click('#sc30p button[data-k=b]')
# 指だけ
def chips(p):
    for _ in range(40):
        p.wait_for_timeout(200)
        if p.locator('.wchip').count(): break
    for x in p.evaluate("()=>[].map.call(document.querySelectorAll('.cue .w'),x=>x.textContent.replace(/[^A-Za-z']/g,'').toLowerCase())"):
        b = p.evaluate_handle("t=>[].filter.call(document.querySelectorAll('.wchip'),b=>!b.disabled&&!b.classList.contains('ok')&&!b.classList.contains('used')&&b.textContent.replace(/[^A-Za-z']/g,'').toLowerCase()===t)[0]||null", x).as_element()
        if b:
            try: b.click(timeout=1500)
            except Exception: pass
            p.wait_for_timeout(100)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # 言葉を拾う決まり
    p = page(br); T = [('I like mangoes', 'mango'), ("I don't like fish but I like sushi.", 'sushi'), ('I love the sea', 'sea'), ('green tea ice cream cake', 'ice cream'), ('I want a dog cake, not a cat cake', 'dog'), ('I have a cold', ''), ('My name is Taro', ''), ('I went to the hospital', ''), ('I have no money', ''), ('I ate my medicine', ''), ('strawberries', 'strawberry'), ('I like to travel', 'travel'), ('The weather was nice', '')]
    for t, w in T: g = p.evaluate("t=>{var x=window.__meet(t);return x?x.w:''}", t); ok(g == w, 'W 「%s」→ %s' % (t, w or '残さない'), g)
    p.context.close()
    for w, h in [x for k, x in (('1', (390, 780)), ('2', (360, 640))) if k in PART]:
        p = page(br, w, h); pic = True; shot(p, 'home'); go(p)
        if not talk(p, 's3_back', pics=pic): continue
        p.evaluate("()=>{window.__slow=3200}"); free(p, ['I like mangoes'], M.OPEN['first'], pic); p.evaluate("()=>{window.__slow=0}"); free2 = ['Yes, it is good', 'See you!']
        for x in free2:
            p.wait_for_selector('.ftheard.live', timeout=20000); p.evaluate("x=>{window.__ft=[x];window.__go=1}", x); p.wait_for_timeout(3600)
        wait(p, MSG, M.fill(M.FT['byeW'], 'mango'), '別れの一言に、話した物が入る', 15000)
        if pic: shot(p, 'free-bye')
        home(p); ok(p.evaluate('()=>innerWidth') == w, p.tagn + ' 終わったあと、画面の幅が元のまま'); ok(mem(p) == dict(n=2, w='mango'), p.tagn + ' 残るのは、回数と言葉1つだけ', mem(p)); shot(p, 'home2')
        go(p); p.wait_for_timeout(300); talk(p, 's3_cake', 'mango', pic); free(p, ['I saw a dog'], M.OPEN['more'][0], False)
        sy = p.evaluate("()=>window.__sys"); ok('"mango"' in sy[-1] and '"mango"' not in sy[0], p.tagn + ' 前に話した物は、次に会った時の返事の材料に入る')
        p.evaluate("()=>{var b=[].filter.call(document.querySelectorAll('.ftbox button'),x=>x.textContent==='Bye')[0];b.click()}"); home(p); ok(mem(p) == dict(n=3, w='dog'), p.tagn + ' Bye のボタンでも終われる', mem(p))
        go(p); talk(p, 's3_again', 'dog', pic); p.wait_for_selector('.ftbox', timeout=20000); p.evaluate("()=>{var b=[].filter.call(document.querySelectorAll('.ftbox button'),x=>x.textContent==='Bye')[0];b.click()}"); home(p); ok(mem(p) == dict(n=4, w=''), p.tagn + ' 何も話さなければ、物は残らない', mem(p))
        go(p); talk(p, 's3_none', '', pic); p.wait_for_selector('.ftbox', timeout=20000)
        if w == 390:   # 返事が作れない時: 作ったふりをせず、仕事に戻る一言で終わる
            p.evaluate("()=>{window.__ng=1}"); p.wait_for_selector('.ftheard.live', timeout=20000); p.evaluate("()=>{window.__ft=['I like snow'];window.__go=1}"); wait(p, MSG, M.fill(M.FT['byeW'], 'snow'), '返事が作れない時も、聞いた物を受けて終わる', 20000); home(p); ok(mem(p)['w'] == 'snow', 'その言葉は残る')
            p.evaluate("()=>{[].filter.call(document.querySelectorAll('#sc30p .f button'),x=>x.textContent==='前の話を消す')[0].click()}"); ok(mem(p) == {}, '「前の話を消す」で全部消える', mem(p))
        endc(p, '通し'); p.context.close()
    if '3' in PART:
        # 6往復で、むこうから仕事に戻る
        p = page(br); p.evaluate("()=>localStorage.setItem('sc30-meet',JSON.stringify({n:3,w:'sea'}))"); p.reload(); home(p); go(p); talk(p, 's3_again', 'sea', False); free(p, ['I like it'] * 6, M.OPEN['more'][1], False); wait(p, MSG, M.FT['bye'], '6往復で、仕事に戻る一言', 20000); home(p); endc(p, '6往復'); p.context.close()
        p = page(br); p.evaluate("()=>localStorage.setItem('sc30-meet',JSON.stringify({n:3,w:'sea'}))"); p.reload(); home(p); go(p); talk(p, 's3_again', 'sea', False); p.wait_for_selector('.ftheard.live', timeout=20000); p.evaluate("()=>{window.__ft=['I like cats'];window.__go=1}"); wait(p, "x=>{var e=document.querySelector('.ftheard.live');return e&&e.textContent===x}", 'I like cats', '話した言葉が出る(すぐBye)'); p.evaluate("()=>{[].filter.call(document.querySelectorAll('.ftbox button'),x=>x.textContent==='Bye')[0].click()}"); wait(p, MSG, M.fill(M.FT['byeW'], 'cat'), '話してすぐ Bye でも、聞こえた物を受ける', 15000); home(p); ok(mem(p)['w'] == 'cat', '話してすぐ Bye でも、物が残る', mem(p)); endc(p, 'すぐBye'); p.context.close()
        # こわれた記録・表に無い言葉
        p = page(br); p.evaluate("()=>localStorage.setItem('sc30-meet','{\"n\":5,\"w\":\"<b>x</b>\"}')"); p.reload(); home(p); go(p); wait(p, CUE, M.NONE[0][2].replace('*', ''), '表に無い言葉の記録は使わない'); endc(p, 'こわれた記録'); p.context.close()
        for sr in (True, False):
            p = page(br, sr=sr); nm = '話せないモード' if sr else '聞き取りの無いブラウザ'
            if sr: p.click('#sc30p .f button')
            go(p)
            for who, t, y, r in M.BACK:
                if not wait(p, CUE, y.replace('*', ''), nm + '「%s」' % y): break
                chips(p)
            p.wait_for_selector('.dqbox .dq', timeout=20000); ok(p.locator('.dqbox .dq').count() == 3, nm + ' 3つの言葉から指でえらべる'); shot(p, 'silent' if sr else 'nosr'); p.click('.dqbox .dq'); home(p); ok(mem(p)['w'] in [w[0] for w in M.words()], nm + ' えらんだ物が残る', mem(p)); ok(p.evaluate("()=>window.__sys.length") == 0, nm + ' 返事を作る所を呼ばない'); endc(p, nm); p.context.close()
    # ニューヨークのベーグル屋: 出会い → また行く → 話した物がメニューにのる → 取っておいてくれる → 話していない時
    BYE = "()=>{[].filter.call(document.querySelectorAll('.ftbox button'),x=>x.textContent==='Bye')[0].click()}"; nm = lambda p: json.loads(p.evaluate("()=>localStorage.getItem('sc30-meet-nyc')||'{}'")); gn = lambda p: p.click('#sc30p button[data-k=n]')
    for w, h in [x for k, x in (('4', (390, 780)), ('5', (412, 915))) if k in PART]:
        p = page(br, w, h); p.tagn = 'n%dx%d' % (w, h); shot(p, 'home'); gn(p)
        if not talk(p, 's4_meet'): continue
        home(p); ok(nm(p) == dict(n=1, w=''), p.tagn + ' 出会いのあと、会った回数だけ残る', nm(p)); gn(p); talk(p, 's4_back'); p.evaluate("()=>{window.__slow=3200}"); free(p, ['I like cats'], Y.OPEN['first']); p.evaluate("()=>{window.__slow=0}")
        p.wait_for_selector('.ftheard.live', timeout=20000); p.evaluate(BYE); wait(p, MSG, M.fill(Y.FT['byeW'], 'cat'), '別れの一言に、話した物が入る', 15000); home(p); ok(nm(p) == dict(n=2, w='cat') and mem(p) == {}, p.tagn + ' 人ごとに別に残る', (nm(p), mem(p)))
        sy = p.evaluate("()=>window.__sys"); ok('New York' in sy[-1] and 'Lisbon' not in sy[-1] and 'cat bagel' in sy[-1], p.tagn + ' 返事の材料が、この店の人の物', sy[-1][:200])
        gn(p); p.wait_for_timeout(300); talk(p, 's4_cake', 'cat'); free(p, ['I want a rainbow bagel'], Y.OPEN['more'][0], False); p.evaluate(BYE); home(p); ok(nm(p) == dict(n=3, w='rainbow'), p.tagn + ' 次の物に入れかわる', nm(p))
        gn(p); p.wait_for_timeout(300); talk(p, 's4_again', 'rainbow'); p.wait_for_selector('.ftheard.live', timeout=20000); p.evaluate(BYE); home(p); ok(nm(p) == dict(n=4, w=''), p.tagn + ' 何も話さなければ、物は残らない', nm(p))
        gn(p); talk(p, 's4_none'); p.wait_for_selector('.ftbox', timeout=20000); wait(p, MSG, Y.OPEN['first'], '話していない時も、自由に話す所へ進む'); p.click('#exitBtn'); home(p); endc(p, 'ニューヨークの通し'); p.context.close()
    if '5' in PART:
        p = page(br); p.tagn = 'n指'; p.click('#sc30p .f button'); gn(p)
        for RW in (Y.MEET, Y.BACK):
            for who, t, y, r in RW:
                if not wait(p, CUE, y.replace('*', ''), '話せないモード「%s」' % y): break
                chips(p)
            if RW is Y.MEET: home(p); gn(p)
        p.wait_for_selector('.dqbox .dq', timeout=20000); p.click('.dqbox .dq'); home(p); ok(nm(p)['w'] in [w[0] for w in M.words()], 'n指 えらんだ物が残る', nm(p)); p.evaluate("()=>{[].filter.call(document.querySelectorAll('#sc30p .f button'),x=>x.textContent==='前の話を消す')[0].click()}"); ok(nm(p) == {}, 'n指 「前の話を消す」で、2人分とも消える', nm(p)); endc(p, '話せないモード'); p.context.close()
    br.close()
print('%d件中%d件' % (n, n - len(bad))); print('NG: ' + ' / '.join(bad) if bad else 'ALL OK'); sys.exit(1 if bad else 0)

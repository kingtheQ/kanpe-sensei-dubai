# -*- coding: utf-8 -*-
"""2026-12-30 試作「スタッフの人柄の窓」の専用テスト。本編のページには入っていない(D が見る)。声・聞き取りはにせもの、外への通信は全部止めて数える。
使い方: python3 tour-src/tests/test_staffcard1230.py   (写真も撮る: SHOTS=<置き場>)
A 中身の決まり / B 390×780 をはじめから通す(さわる・閉じる・知る・えらぶ・3回目) / C 話せないモード・マイクなし・小さい画面・大きい画面 / D 本編のページに入っていない"""
import os, re, subprocess, sys, tempfile, json
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC); sys.path[:0] = [SRC, HERE + '/flow025']
import staffcard1230_data as D
bad = []; n = 0
def ok(c, name, val=''):
    global n; n += 1
    if not c: bad.append(name)
    print(('OK  ' if c else 'NG  ') + name + ('' if c else '  ' + str(val)[:700]), flush=True)
# ---- A ----
ok(not D.check(), 'A1 長さ・年齢・根拠・禁止の言葉', D.check())
ok(all(20 <= D.PEOPLE[k]['age'] for k in D.ORDER) and len({D.PEOPLE[k]['land'] for k in D.ORDER}) == 4, 'A2 4人とも大人・国は4つともちがう')
from PIL import Image
ok(all(os.path.exists(ROOT + '/tour/assets/art/' + D.PEOPLE[k]['art']) for k in D.ORDER), 'A3 絵は今ある物だけ')
import teacher_data as T
ok(D.PEOPLE['jenny']['type'] == T.TW['f03'] and D.PEOPLE['connor']['type'] == T.TW['m08'] and T.TBY['f03']['origin'] in D.PEOPLE['jenny']['frm'] and T.TBY['m08']['origin'] == D.PEOPLE['connor']['frm'], 'A4 先生2人の出身と性格は、先生の正本と同じ')
for k, w in (('jenny', 'beach'), ('connor', 'sing')): ok(w in D.TALK[k][2][1].lower(), 'A5 3回目の自分の番は、カードで知ったことを使う: ' + k)
import names1228_data as N
ok(any(N.flags('*Hello*, *Jenny*.'.replace('*', '').split(' '))) and any(N.flags('Hello, Connor.'.split(' '))), 'A6 人名は発音判定から外れる一覧にある')
# ---- D ----
import glob
hit = [f for f in glob.glob(ROOT + '/tour/**/index.html', recursive=True) + glob.glob(ROOT + '/world/index.html') + [SRC + '/build.py'] if 'STAFF1230' in open(f, encoding='utf-8').read() or 'staffcard1230' in open(f, encoding='utf-8').read()]
ok(not hit, 'D1 本編のページと build.py に、この試作は入っていない', hit)
# ---- B・C ----
from play import serve
from playwright.sync_api import sync_playwright
OUT = tempfile.mkdtemp(); subprocess.run([sys.executable, SRC + '/tools/staffcard1230/make.py', ROOT, OUT], check=True)
SH = os.environ.get('SHOTS')
if SH: os.makedirs(SH, exist_ok=True)
MOCK = """window.__go=0;window.__heard=0;
Object.defineProperty(window,'speechSynthesis',{value:{getVoices:function(){return [{lang:'en-US',name:'x',localService:true}]},cancel:function(){},pause:function(){},resume:function(){},speaking:false,pending:false,addEventListener:function(){},speak:function(u){(window.__tts=window.__tts||[]).push(u.text);setTimeout(function(){u.onstart&&u.onstart({})},5);setTimeout(function(){u.onend&&u.onend({})},120)}}});
window.__sr=[];window.SpeechRecognition=window.webkitSpeechRecognition=function(){};SpeechRecognition.prototype.start=function(){var me=this;window.__sr.push(this);me.x=0;setTimeout(function(){me.onaudiostart&&me.onaudiostart();me.onstart&&me.onstart()},10);
 var T=setInterval(function(){if(me.x){clearInterval(T);return}if(!window.__go)return;var t=[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ');if(!t)return;clearInterval(T);window.__go--;window.__heard++;if(window.__no){t='banana'}
  var a=[{transcript:t,confidence:.9}];a.isFinal=true;me.onresult&&me.onresult({results:[a]});setTimeout(function(){me.end()},30)},40)};
SpeechRecognition.prototype.end=function(){if(this.x)return;this.x=1;this.onend&&this.onend()};SpeechRecognition.prototype.stop=function(){this.end()};SpeechRecognition.prototype.abort=function(){var m=this;setTimeout(function(){m.end()},5)};"""
srv = serve(OUT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
PEOPLE = D.PEOPLE
def newpage(br, w=390, h=780, sr=True):
    c = br.new_context(viewport=dict(width=w, height=h), device_scale_factor=2, is_mobile=True, has_touch=True)
    p = c.new_page(); p.errs = []; p.ext = []; p.miss = []; p.tagn = '%dx%d' % (w, h); p.no = 0
    p.on('pageerror', lambda e: p.errs.append(str(e)[:200])); p.on('response', lambda r: p.miss.append(r.url[-60:]) if r.status >= 400 else None)
    def rt(r):
        if r.request.url.startswith((base, 'data:', 'blob:')): r.continue_()
        else: p.ext.append(r.request.url[:80]); r.abort()
    p.route('**/*', rt); p.add_init_script(MOCK if sr else MOCK + "window.SpeechRecognition=window.webkitSpeechRecognition=undefined;"); p.goto(base + '/index.html'); p.wait_for_selector('#sc30p button[data-k=a]'); return p
def shot(p, name):
    if SH: p.no += 1; p.screenshot(path='%s/%s-%02d-%s.jpg' % (SH, p.tagn, p.no, name), type='jpeg', quality=62)
def rows(p): return p.evaluate("()=>{var w=document.querySelector('.sc30 .w');return w?[w.querySelector('b').textContent].concat([].map.call(w.querySelectorAll('span'),x=>x.textContent)):null}")
WANT = lambda k, m: [PEOPLE[k]['name']] + [str(PEOPLE[k][key]) if m >= r else '? ? ?' for _h, key, r in D.ROWS]
GEO = """()=>{var s=document.querySelector('#sceneView .stage').getBoundingClientRect(),w=document.querySelector('.sc30 .w'),o={};if(!w)return null;var r=w.getBoundingClientRect();
 o.inn=r.left>=s.left-.5&&r.right<=s.right+.5&&r.top>=s.top-.5&&r.bottom<=s.bottom+.5;o.fit=[].every.call(w.querySelectorAll('span,b'),x=>x.scrollWidth<=x.clientWidth+1&&x.getBoundingClientRect().right<=r.right-6);
 function hit(a,b){return Math.max(0,Math.min(a.right,b.right)-Math.max(a.left,b.left))*Math.max(0,Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top))}
 o.x=hit(r,document.querySelector('#exitBtn').getBoundingClientRect());var k=[].filter.call(document.querySelectorAll('.sc30 .h'),b=>b.getAttribute('data-k')===window.__k)[0];o.face=0;if(k){var q=k.getBoundingClientRect();o.face=hit(r,{left:q.left+q.width*.2,right:q.right-q.width*.2,top:q.top,bottom:q.top+q.height*.45})/(q.width*.6*q.height*.45)}
 o.wh=[Math.round(r.width),Math.round(r.height)];return o}"""
def geo(p, k, name):
    p.evaluate("k=>{window.__k=k}", k); g = p.evaluate(GEO)
    ok(g and g['inn'] and g['fit'] and g['x'] == 0 and g['face'] < .02, '%s %s 窓が絵の中におさまり、字が切れず、戻るボタンにも顔にも重ならない' % (p.tagn, name), g)
def say(p, no=False):   # 自分の番の文が出てマイクが開くのを待って、1回言う
    p.wait_for_selector('.cue .w', timeout=20000); p.wait_for_timeout(250); p.evaluate("()=>{window.__go=1}")
def wait_done(p, k): p.wait_for_selector('.sc30 .w', timeout=20000)
ONE = "k=>document.querySelectorAll('.sc30 .g').length===0&&document.querySelectorAll('.sc30 .h').length===1&&!!document.querySelector('.sc30 .h[data-k='+k+']')"
def at_town(p, k): p.wait_for_function(ONE, arg=k, timeout=30000)   # えらぶ画面が消えて、その人の町に着くまで待つ
def face(p, k): return p.locator('.sc30 .h[data-k=%s]' % k)
def talk(p, k, m, shots=True, touch=True):   # 会話1回。m=これまでに会った回数
    at_town(p, k)
    if touch:
        ok(p.locator('.sc30 .h').count() == 1, '%s %s さわれるのは話している人だけ' % (p.tagn, k), p.locator('.sc30 .h').count())
        if shots: shot(p, k + '-before')
        face(p, k).click(); p.wait_for_timeout(500); r = rows(p); ok(r == WANT(k, m), '%s %s 会って%d回の窓の中身' % (p.tagn, k, m), r); geo(p, k, k)
        if shots: shot(p, k + '-window')
        face(p, k).click(); p.wait_for_timeout(150); ok(rows(p) is None, '%s %s もう一度さわると閉じる' % (p.tagn, k))
    p.wait_for_selector('.cue .w', timeout=20000)
    if touch:
        face(p, k).click(); p.wait_for_timeout(400); ok(rows(p) is not None and p.locator('.cue .w').count() > 0, '%s %s 自分の番でも窓が開き、カンペは消えない' % (p.tagn, k))
        if shots: shot(p, k + '-cue')
        p.locator('#sceneA').click(position=dict(x=12, y=150)); p.wait_for_timeout(150); ok(rows(p) is None, '%s %s 絵のほかの所をさわると閉じる' % (p.tagn, k))
    say(p)
def start(p, b): p.click('#sc30p button[data-k=%s]' % b)
def endc(p, name): ok(not p.errs and not p.miss, '%s %s 画面のエラー0・読めない絵0' % (p.tagn, name), (p.errs, p.miss)); e = [u for u in p.ext if 'fonts.g' not in u]; ok(not e, '%s %s 外への通信0(字の形を取りに行く分をのぞく)' % (p.tagn, name), e)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # B はじめから通す
    p = newpage(br); shot(p, 'top'); start(p, 'a')
    for k in ('jenny', 'connor'):
        face(p, k).wait_for(timeout=20000)
        if k == 'jenny': p.wait_for_timeout(300); ok(p.locator('.sc30 .m').count() == 1, 'B 目印▼は、はじめてさわるまで出る')
        else: ok(p.locator('.sc30 .m').count() == 0, 'B 目印▼は、2人目では出ない')
        talk(p, k, 0); wait_done(p, k); p.wait_for_timeout(500); ok(rows(p) == WANT(k, 1) and p.locator('.sc30 .w .new').count() == 1, 'B %s 話し終わると Type が開いて光る' % k, rows(p)); shot(p, k + '-learned')
    p.wait_for_selector('.sc30 .g', timeout=20000); p.wait_for_timeout(1500)
    ok(p.locator('.sc30 .h').count() == 4 and [x for x in p.locator('.sc30 .g').all_text_contents()] == [PEOPLE[k]['land'] for k in D.ORDER], 'B えらぶ画面: 4人と国の名前', p.locator('.sc30 .g').all_text_contents())
    ok(p.locator('.cue').count() == 0, 'B だれかをさわるまで、カンペとマイクは出ない'); shot(p, 'pick')
    lab = p.evaluate("()=>{var r=[].map.call(document.querySelectorAll('.sc30 .g'),x=>x.getBoundingClientRect());return r.every((a,i)=>a.left>=0&&a.right<=innerWidth&&(!i||a.left>=r[i-1].right))}"); ok(lab, 'B 国の名前どうしが重ならず、はみ出さない')
    for k in D.ORDER: face(p, k).click(); p.wait_for_timeout(450); ok(rows(p) == WANT(k, 1 if k in ('jenny', 'connor') else 0), 'B えらぶ画面で %s をさわる' % k, rows(p)); geo(p, k, 'えらぶ画面 ' + k); shot(p, 'pick-' + k)
    say(p)   # 最後にさわった chom に決まる
    for m in (0, 1, 2):
        at_town(p, 'chom'); ok(p.locator('.sc30 .h').count() == 1, 'B 声で決めた人(chom)の町へ行く %d回目' % (m + 1))
        ok(D.TALK['chom'][m][0] in p.evaluate("()=>(window.__tts||[]).slice(-3)") or p.wait_for_function("t=>(window.__tts||[]).indexOf(t)>=0", arg=D.TALK['chom'][m][0], timeout=8000) is not None, 'B %d回目は、%d回目の会話' % (m + 1, m + 1))
        talk(p, 'chom', m, shots=m != 1)
        if m < 2: wait_done(p, 'chom'); p.wait_for_timeout(500); ok(rows(p) == WANT('chom', m + 1), 'B 会うたびに1行ずつ増える %d' % (m + 1), rows(p)); shot(p, 'chom-learned%d' % (m + 1))
        p.wait_for_selector('.sc30 .g', timeout=30000); p.wait_for_timeout(1200)
        if m < 2: face(p, 'chom').click(); p.wait_for_timeout(300); say(p)
    ok(p.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-people-v1')).m.chom") == 3, 'B 残るのは会った回数'); ks = p.evaluate("()=>localStorage.getItem('kanpe-people-v1')"); ok(re.fullmatch(r'\{"m":\{("\w+":\d+,?)+\},"t":1\}', ks), 'B 残す物は回数だけ', ks)
    p.click('#exitBtn'); p.wait_for_selector('#sc30p button[data-k=a]'); ok(p.locator('.sc30 .w').count() == 0, 'B 戻るボタンで入口へ戻る'); endc(p, '通し'); p.context.close()
    # えらぶ画面から: 4人とも1回ずつ
    p = newpage(br); start(p, 'b')
    for i, k in enumerate(D.ORDER):
        p.wait_for_selector('.sc30 .g', timeout=30000); face(p, k).click(); p.wait_for_timeout(300); say(p); face(p, k).wait_for(timeout=20000); m = 1 if i < 2 else 0; talk(p, k, m, shots=k in ('pastry',)); wait_done(p, k); p.wait_for_timeout(400); ok(rows(p) == WANT(k, m + 1), 'B2 %s と話して1行増える' % k, rows(p))
    endc(p, 'えらぶ画面から'); p.context.close()
    # 言えなかった時も止まらない
    p = newpage(br); start(p, 'b'); p.wait_for_selector('.sc30 .g', timeout=20000); face(p, 'connor').click(); p.evaluate("()=>{window.__no=1;window.__go=9}"); p.wait_for_timeout(300)
    at_town(p, 'connor'); ok(p.locator('.sc30 .g').count() == 0, 'C 決める言葉が通じない時も、3回で先へ進む'); endc(p, '通じない'); p.context.close()
    # C 話せないモード
    for w, h, sr, nm in ((390, 780, True, '話せないモード'), (390, 780, False, '聞き取りの無いブラウザ')):
        p = newpage(br, w, h, sr)
        if sr: p.click('#sc30p .f button')
        start(p, 'b'); p.wait_for_selector('.sc30 .g', timeout=20000); face(p, 'jenny').click()
        def chips():
            for _ in range(60):
                p.wait_for_timeout(250)
                if p.locator('.wchip').count(): break
            ks = p.evaluate("()=>[].map.call(document.querySelectorAll('.cue .w'),x=>x.textContent.replace(/[^A-Za-z']/g,'').toLowerCase())")
            for x in ks:
                b = p.evaluate_handle("t=>[].filter.call(document.querySelectorAll('.wchip'),b=>!b.disabled&&!b.classList.contains('ok')&&!b.classList.contains('used')&&b.textContent.replace(/[^A-Za-z']/g,'').toLowerCase()===t)[0]||null", x).as_element()
                if b:
                    try: b.click(timeout=1500)
                    except Exception: pass
                    p.wait_for_timeout(120)
        p.wait_for_selector('.cue .w', timeout=20000); p.wait_for_timeout(1200); shot(p, 'silent-pick'); chips(); p.wait_for_timeout(500)
        try: p.wait_for_function("()=>document.querySelectorAll('.sc30 .g').length===0&&document.querySelectorAll('.sc30 .h').length===1", timeout=30000); r = 1
        except Exception: r = 0
        ok(r, 'C %s: さわる→単語を押す、で会話へ進む' % nm); shot(p, 'silent-talk'); endc(p, nm); p.context.close()
    # C ほかの大きさ
    for w, h in ((360, 640), (412, 915)):
        p = newpage(br, w, h); shot(p, 'top'); start(p, 'b'); p.wait_for_selector('.sc30 .g', timeout=20000); p.wait_for_timeout(800)
        for k in D.ORDER: face(p, k).click(); p.wait_for_timeout(420); geo(p, k, 'えらぶ画面 ' + k)
        shot(p, 'pick'); say(p); face(p, 'chom').wait_for(timeout=20000); talk(p, 'chom', 0); endc(p, '大きさ'); p.context.close()
    # E 声のファイルを入れた形: 決まった文はファイルの声だけで進み、読み上げは使わない(音は短い無音のにせもの)
    import wave
    vd = tempfile.mkdtemp(); vm = {}
    with wave.open(vd + '/z.mp3', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(8000); w.writeframes(bytes(4800))
    for sc in D.scenes().values():
        who = sc.get('staff') or 'lulu'
        for t in [l['n'] for l in sc['lines'] if 'n' in l] + [sc['fin']]: vm.setdefault(who, {})[t] = 'z.mp3'
    json.dump(vm, open(vd + '/map.json', 'w')); O2 = tempfile.mkdtemp(); subprocess.run([sys.executable, SRC + '/tools/staffcard1230/make.py', ROOT, O2, vd], check=True); s2 = serve(O2); base = 'http://127.0.0.1:%d' % s2.server_address[1]
    p = newpage(br); p.evaluate("()=>{var f=HTMLMediaElement.prototype.play;window.__v=0;HTMLMediaElement.prototype.play=function(){if(/\\/v\\//.test(this.src))window.__v++;return f.apply(this,arguments)}}"); start(p, 'b'); p.wait_for_selector('.sc30 .g', timeout=20000); face(p, 'pastry').click(); say(p); talk(p, 'pastry', 0, shots=False, touch=False); wait_done(p, 'pastry')
    v = p.evaluate("()=>[window.__v,(window.__tts||[])]"); fixed = {t for m in vm.values() for t in m if t}; ok(v[0] >= 3 and not [t for t in v[1] if t in fixed], 'E 声のファイルがある文は、ファイルの声で最後まで進む', v); endc(p, '声のファイル'); p.context.close()
    br.close()
print('%d件中%d件' % (n, n - len(bad))); print('NG: ' + ' / '.join(bad) if bad else 'ALL OK'); sys.exit(1 if bad else 0)

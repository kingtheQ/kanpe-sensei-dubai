# -*- coding: utf-8 -*-
"""2027-01-02 試作2「出発の前の、お菓子屋さん」の専用テスト。本編のページには入っていない(D が見る)。声・聞き取りはにせもの、外への通信は全部止めて数える。
使い方: python3 tour-src/tests/test_staffstory0102.py   (写真も撮る: SHOTS=<置き場>)"""
import os, subprocess, sys, tempfile, json, wave, glob
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC); sys.path[:0] = [SRC, HERE + '/flow025']
import staffstory0102_data as D
bad = []; n = 0
def ok(c, name, val=''):
    global n; n += 1
    if not c: bad.append(name)
    print(('OK  ' if c else 'NG  ') + name + ('' if c else '  ' + str(val)[:600]), flush=True)
ok(not D.check(), 'A1 長さ・大小・禁止の言葉', D.check())
hit = [f for f in glob.glob(ROOT + '/tour/**/index.html', recursive=True) + glob.glob(ROOT + '/world/index.html') + [SRC + '/build.py'] if 'STORY2' in open(f, encoding='utf-8').read() or 'staffstory0102' in open(f, encoding='utf-8').read()]
ok(not hit, 'D1 本編のページと build.py に、この試作は入っていない', hit)
js = open(SRC + '/staffstory0102.js', encoding='utf-8').read() + open(SRC + '/tools/staffstory0102/boot.js', encoding='utf-8').read()
ok(not [w for w in ("'From'", "'Age'", "'Type'", "'Likes'") if w in js], 'A2 プロフィールの見出しが、どこにも無い')
from play import serve
from playwright.sync_api import sync_playwright
SH = os.environ.get('SHOTS')
if SH: os.makedirs(SH, exist_ok=True)
def build(voice):
    O = tempfile.mkdtemp(); a = [sys.executable, SRC + '/tools/staffstory0102/make.py', ROOT, O]
    if voice:
        vd = tempfile.mkdtemp(); vm = {}
        with wave.open(vd + '/z.mp3', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(8000); w.writeframes(bytes(4800))
        for who, t in D.voices(): vm.setdefault(who, {})[t] = 'z.mp3'
        json.dump(vm, open(vd + '/map.json', 'w')); a.append(vd)
    subprocess.run(a, check=True); s = serve(O); return 'http://127.0.0.1:%d' % s.server_address[1]
MOCK = """window.__go=0;window.__said=[];
Object.defineProperty(window,'speechSynthesis',{value:{getVoices:function(){return [{lang:'en-US',name:'x',localService:true}]},cancel:function(){},pause:function(){},resume:function(){},speaking:false,pending:false,addEventListener:function(){},speak:function(u){(window.__tts=window.__tts||[]).push(u.text);setTimeout(function(){u.onstart&&u.onstart({})},5);setTimeout(function(){u.onend&&u.onend({})},120)}}});
window.SpeechRecognition=window.webkitSpeechRecognition=function(){};SpeechRecognition.prototype.start=function(){var me=this;me.x=0;setTimeout(function(){me.onaudiostart&&me.onaudiostart();me.onstart&&me.onstart()},10);
 var T=setInterval(function(){if(me.x){clearInterval(T);return}if(!window.__go)return;var t=[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ');if(!t)return;clearInterval(T);window.__go--;window.__said.push(t);if(window.__no)t='banana';
  var a=[{transcript:t,confidence:.9}];a.isFinal=true;me.onresult&&me.onresult({results:[a]});setTimeout(function(){me.end()},30)},40)};
SpeechRecognition.prototype.end=function(){if(this.x)return;this.x=1;this.onend&&this.onend()};SpeechRecognition.prototype.stop=function(){this.end()};SpeechRecognition.prototype.abort=function(){var m=this;setTimeout(function(){m.end()},5)};
var __pl=HTMLMediaElement.prototype.play;window.__v=0;HTMLMediaElement.prototype.play=function(){if(/\\/v\\//.test(this.src))window.__v++;return __pl.apply(this,arguments)};"""
def newpage(br, base, w=390, h=780, sr=True):
    c = br.new_context(viewport=dict(width=w, height=h), device_scale_factor=2, is_mobile=True, has_touch=True)
    p = c.new_page(); p.errs = []; p.ext = []; p.miss = []; p.tagn = '%dx%d' % (w, h); p.no = 0
    p.on('pageerror', lambda e: p.errs.append(str(e)[:200])); p.on('response', lambda r: p.miss.append(r.url[-60:]) if r.status >= 400 else None)
    def rt(r):
        if r.request.url.startswith((base, 'data:', 'blob:')): r.continue_()
        else: p.ext.append(r.request.url[:80]); r.abort()
    p.route('**/*', rt); p.add_init_script(MOCK if sr else MOCK + "window.SpeechRecognition=window.webkitSpeechRecognition=undefined;"); p.goto(base + '/index.html'); p.wait_for_selector('#sc30p button[data-k=a]'); return p
def shot(p, name):
    if SH: p.no += 1; p.screenshot(path='%s/%s-%02d-%s.jpg' % (SH, p.tagn, p.no, name), type='jpeg', quality=62)
LINES = [(w, t, y.replace('*', ''), r) for w, t, y, r in D.SHOP + D.GATE]; NS = len(D.SHOP)
MSG = "t=>{var m=[].map.call(document.querySelectorAll('#sceneView *'),x=>x.children.length?'':x.textContent);return m.some(x=>x.trim()===t)}"
def endc(p, name): ok(not p.errs and not p.miss, '%s %s 画面のエラー0・読めない絵0' % (p.tagn, name), (p.errs, p.miss)); e = [u for u in p.ext if 'fonts.g' not in u]; ok(not e, '%s %s 外への通信0(字の形を取りに行く分をのぞく)' % (p.tagn, name), e)
CUE = "t=>[].map.call(document.querySelectorAll('.cue .w'),x=>x.textContent).join(' ')===t"
def through(p, shots, speak):
    evs = {1: [('eat', 1500), ('eat', 700)], 2: [('notice', 350)], 4: [('eat2', 800)], NS + 1: [('run', 900), ('run', 500)], NS + 4: [('leave', 700)], NS + 5: [('wave', 500)]}
    for i, (w, t, y, r) in enumerate(LINES):
        if shots and i in evs:
            try: p.wait_for_function("i=>{var s=window.STORY2T&&STORY2T();return s&&s[0]===i[0]&&s[1]===i[1]}", arg=['s2_shop' if i < NS else 's2_gate', i if i < NS else i - NS], timeout=20000)
            except Exception as e: ok(False, '%s %d番の出来事が始まる' % (p.tagn, i + 1), e)
            for k, (e, ms) in enumerate(evs[i]): p.wait_for_timeout(ms); shot(p, '%02d-ev-%s%d' % (i + 1, e, k))
        try: p.wait_for_function(CUE, arg=y, timeout=30000); c = 1
        except Exception: c = 0
        ok(c, '%s %d番: 相手「%s」→ カンペ「%s」' % (p.tagn, i + 1, t, y), p.evaluate("()=>document.querySelector('#sceneView').innerText")[:300])
        if not c: return False
        ok(p.evaluate(MSG, t), '%s %d番: 相手の一言が画面に出ている' % (p.tagn, i + 1)); p.wait_for_timeout(350)
        ok(p.evaluate("()=>innerWidth===screen.width&&document.documentElement.scrollWidth<=innerWidth&&(!document.querySelector('.cue')||!window.SpeechRecognition||document.querySelector('#sc30p .f button[aria-pressed=true]')||(r=>!!r&&r.width>20&&r.right<=innerWidth+1&&r.bottom<=innerHeight+1)((document.querySelector('#micFab')||{getBoundingClientRect(){return null}}).getBoundingClientRect()))"), '%s %d番: 横にはみ出さず、絵のマイクが画面の中にある' % (p.tagn, i + 1))
        if shots: shot(p, '%02d-say' % (i + 1))
        speak(p)
        if r and shots:
            try: p.wait_for_function("r=>[].some.call(document.querySelectorAll('#sceneView *'),x=>!x.children.length&&x.textContent.trim().length>3&&r.indexOf(x.textContent.trim())>=0)", arg=r, timeout=15000); p.wait_for_timeout(500); ok(1, '%s %d番: 返し「%s」' % (p.tagn, i + 1, r)); shot(p, '%02d-rep' % (i + 1))
            except Exception as e: ok(0, '%s %d番: 返し「%s」' % (p.tagn, i + 1, r), e)
    p.wait_for_selector('#sc30p button[data-k=a]', timeout=40000); ok(1, p.tagn + ' 最後まで進んで入口へ戻る'); return True
def voice(p): p.wait_for_timeout(200); p.evaluate("()=>{window.__go=1}")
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
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required']); B0 = build(False); B1 = build(True)
    for w, h in ((390, 780), (360, 640), (412, 915)):
        p = newpage(br, B0, w, h); shot(p, 'top'); p.click('#sc30p button[data-k=a]'); through(p, True, voice); endc(p, '通し'); p.context.close()
    p = newpage(br, B1); p.click('#sc30p button[data-k=a]'); through(p, False, voice); fixed = {t for w, t in D.voices()}; v = p.evaluate("()=>[window.__v,(window.__tts||[])]")
    ok(v[0] >= len(LINES) and not [t for t in v[1] if t in fixed], 'E 声のファイルがある文は、ファイルの声で最後まで進む', v); endc(p, '声のファイル'); p.context.close()
    for sr, nm in ((True, '話せないモード'), (False, '聞き取りの無いブラウザ')):
        p = newpage(br, B0, sr=sr)
        if sr: p.click('#sc30p .f button')
        p.click('#sc30p button[data-k=a]'); through(p, False, chips); endc(p, nm); p.context.close()
    p = newpage(br, B0); p.click('#sc30p button[data-k=a]'); p.wait_for_selector('.cue .w', timeout=20000); p.evaluate("()=>{window.__no=1;window.__go=99}"); 
    try: p.wait_for_function(CUE, arg=LINES[1][2], timeout=200000); c = 1
    except Exception: c = 0
    ok(c, 'C 言えなくても、話は次へ進む', p.evaluate("()=>[window.__go,document.querySelector('#sceneView').innerText,(window.__tts||[])]")); p.evaluate("()=>{window.__go=0}"); p.click('#exitBtn'); p.wait_for_selector('#sc30p button[data-k=a]'); ok(1, 'C 戻るボタンで入口へ戻る'); endc(p, '言えない時'); p.context.close()
    br.close()
print('%d件中%d件' % (n, n - len(bad))); print('NG: ' + ' / '.join(bad) if bad else 'ALL OK'); sys.exit(1 if bad else 0)

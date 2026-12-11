# -*- coding: utf-8 -*-
"""タスク191(友達チャットから文字入力欄を消す)の動作確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_chatinput191.py
 S. 静的: chat.js と生成した14ページに入力欄・送信ボタン・Type here が無い
 D. チャットのDOMに input / textarea / contenteditable が出ない(開いた直後・候補が出ている間・返信後・読み直し・つづきの一言・手紙入れ)
 R. 返し方は2つだけ: 候補ボタン(英文)・マイク。候補で返せる／マイク(偽の音声認識)で返せる／話している途中の言葉が薄い吹き出しで見える
 F. マイクが使えなくても候補だけで会話が成立する: 音声認識なし・無声・使用を拒否(not-allowed)・何も聞き取れない・start が例外
 L. 配置と大きさ: マイクは候補より大きく、候補の下(親指の近く)・中央にある。候補は小さめで目立たない
マイク・実機の見え方・実機の指の感触は確認できない(このテストの音声認識と声は偽物)。"""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, ROOT, INIT
from playwright.sync_api import sync_playwright
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
PAGES = ['tour/index.html'] + ['tour/%s/index.html' % x for x in 'doha rovaniemi athens rome zurich frankfurt london lisbon newyork honolulu sydney singapore bangkok'.split()]
# ---------- S. 静的 ----------
c = rd('tour-src/chat.js')
chk('S1 chat.js: 入力欄・送信ボタン・Type here・focus が無い', not re.search(r'<input|<textarea|Type here|frsnd|\.inp\b|\.focus\(', c))
for pg in PAGES:
    s = rd(pg)
    chk('S2 %s: 生成物にも Type here・frsnd・チャットの input が無い' % pg, 'Type here' not in s and 'frsnd' not in s and 'class="frin"><input' not in s)
# ---------- ブラウザ ----------
URL = '/tour/rovaniemi/index.html?mr=0'
SEED = "try{localStorage.setItem('kanpe-friends-v1',JSON.stringify({met:{doh:1},read:{},rep:{},fu:[]}))}catch(e){}"
def SR(kind):
    if kind == 'none': return "delete window.SpeechRecognition;delete window.webkitSpeechRecognition;"
    body = {'ok': "setTimeout(function(){s.onresult&&s.onresult({results:[[{transcript:'I would'}]]});setTimeout(function(){s.onresult&&s.onresult({results:[[{transcript:'I would love to come'}]]});setTimeout(function(){s.onend&&s.onend()},300)},300)},50)",
            'denied': "setTimeout(function(){s.onerror&&s.onerror({error:'not-allowed'});s.onend&&s.onend()},50)",
            'silence': "setTimeout(function(){s.onerror&&s.onerror({error:'no-speech'});s.onend&&s.onend()},50)",
            'throw': "throw new Error('InvalidStateError')"}[kind]
    return "window.webkitSpeechRecognition=window.SpeechRecognition=function(){var s=this;s.start=function(){%s};s.abort=function(){};s.stop=function(){}};" % body
ERR = []
def page(br, base, kind, prefs=None, seed=SEED):
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT); ctx.add_init_script(SR(kind)); ctx.add_init_script(seed)
    if prefs: ctx.add_init_script("try{localStorage.setItem('kd_prefs_v1',%r)}catch(e){}" % prefs)
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:160])); q.goto(base + URL)
    q.wait_for_function("()=>document.querySelector('.frr')&&!document.querySelector('.frr').hidden", timeout=15000)
    return ctx, q
NOINP = "()=>document.querySelectorAll('.frp input,.frp textarea,.frp [contenteditable]').length"
FR_MSGS = "()=>document.querySelectorAll('.frm.f:not(.t)').length"
MINE = "()=>[].map.call(document.querySelectorAll('.frm.p:not(.live)'),x=>x.textContent)"
VIS = "(s)=>{var e=document.querySelector(s);return !!e&&!e.hidden&&e.offsetParent!==null&&e.getBoundingClientRect().width>0}"
with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # --- D/R/L: 声が使える環境 ---
    ctx, q = page(br, base, 'ok')
    chk('D1 候補が出ている間、チャットの input/textarea/contenteditable は0', q.evaluate(NOINP) == 0)
    chk('R1 返し方は候補ボタン3つとマイク1つだけ(ボタンは4+✕+手紙)', q.evaluate("()=>[document.querySelectorAll('.frc button').length,document.querySelectorAll('.frmic').length,document.querySelectorAll('.frr button').length]") == [3, 1, 4])
    chk('R2 候補は英文(日本語・数字なし)', all(re.fullmatch(r"[A-Za-z' !?.,]+", t) for t in q.evaluate("()=>[].map.call(document.querySelectorAll('.frc button'),x=>x.textContent)")))
    # L: 配置と大きさ
    g = q.evaluate("()=>{var m=document.querySelector('.frmic').getBoundingClientRect(),c=[].map.call(document.querySelectorAll('.frc button'),function(b){return b.getBoundingClientRect()}),p=document.querySelector('.frph').getBoundingClientRect();return {mw:m.width,mh:m.height,mcx:m.left+m.width/2,pcx:p.left+p.width/2,mtop:m.top,cbot:Math.max.apply(null,c.map(function(r){return r.bottom})),ch:Math.max.apply(null,c.map(function(r){return r.height})),cw:Math.max.apply(null,c.map(function(r){return r.width})),mbot:m.bottom,pbot:p.bottom,fs:getComputedStyle(document.querySelector('.frc button')).fontSize}}")
    chk('L1 マイクは候補より大きい(高さ・幅とも。声が主)', g['mh'] >= 2 * g['ch'] and g['mw'] > g['ch'] * 1.5, g)
    chk('L2 マイクは候補の下(親指の近く)で、パネルの中央にある', g['mtop'] >= g['cbot'] - 1 and abs(g['mcx'] - g['pcx']) <= 2 and g['mbot'] <= g['pbot'], g)
    chk('L3 マイクの大きさは親指で押せる(64px以上)・候補の文字は主役より小さい(16px未満)', g['mw'] >= 64 and g['mh'] >= 64 and float(g['fs'][:-2]) < 16, g)
    # R: 声で返す(途中経過が薄い吹き出し→確定)
    q.evaluate("()=>document.querySelector('.frmic').click()")
    q.wait_for_function("()=>document.querySelector('.frm.p.live')", timeout=3000)
    chk('R3 話している途中の言葉が薄い吹き出し(live)で見える', q.evaluate("()=>document.querySelector('.frm.p.live').textContent") in ('I would', 'I would love to come'))
    q.wait_for_function("()=>document.querySelectorAll('.frm.p:not(.live)').length===1", timeout=3000)
    chk('R4 マイクで返すと、言った言葉がチャットになる・途中の吹き出しは残らない', q.evaluate(MINE) == ['I would love to come'] and q.evaluate("()=>document.querySelectorAll('.frm.p').length") == 1, q.evaluate(MINE))
    q.wait_for_function(FR_MSGS + ">=5", timeout=8000)
    chk('D2 返信のあとも input/textarea は0・返信の欄は引っこむ', q.evaluate(NOINP) == 0 and q.evaluate("()=>document.querySelector('.frr').hidden"))
    q.evaluate("()=>document.querySelector('.frx').click()")
    # 読み直し(again)でも
    q.evaluate("()=>{FR.btn(1);document.querySelector('.frb').click()}"); q.wait_for_timeout(600)
    chk('D3 読み直しでも input/textarea は0', q.evaluate(NOINP) == 0)
    q.evaluate("()=>document.querySelector('.frx').click()")
    # つづきの一言(困りごとのあと)
    q.evaluate("()=>{FRS=FR.S;FR.S.fu.push({c:'doh',k:'T'});FR.onMap();FR.btn(1);document.querySelector('.frb').click()}"); q.wait_for_timeout(2500)
    chk('D4 つづきの一言のあとの返信(Thank you!など)でも input/textarea は0・候補とマイクだけ', q.evaluate(NOINP) == 0 and q.evaluate("()=>document.querySelectorAll('.frc button').length") >= 1)
    ctx.close()
    # --- R: 候補で返す(マイクは一度も使わない) ---
    ctx, q = page(br, base, 'ok')
    t = q.evaluate("()=>document.querySelectorAll('.frc button')[1].textContent"); q.click('.frc button:nth-child(2)')
    q.wait_for_function(FR_MSGS + ">=5", timeout=8000)
    chk('R5 候補のタップで返せる(自分の吹き出し=その候補・友達の反応と別れの一言が届く)', q.evaluate(MINE) == [t], q.evaluate(MINE))
    chk('R6 返信が保存される', q.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-friends-v1')).rep.doh") == 1)
    ctx.close()
    # --- F: マイクが使えなくても候補だけで成立する ---
    cases = [('none', None, '音声認識がない環境'), ('ok', '{"silent":1}', '無声モード'), ('denied', None, 'マイクの使用を拒否(not-allowed)'),
             ('silence', None, '何も聞き取れない(no-speech)'), ('throw', None, 'start が例外')]
    for kind, prefs, name in cases:
        ctx, q = page(br, base, kind, prefs)
        if kind in ('none', 'ok'):
            chk('F %s: マイクは出ない・候補3つは出る・input なし' % name, q.evaluate(VIS, '.frmic') is False and q.evaluate("()=>document.querySelectorAll('.frc button').length") == 3 and q.evaluate(NOINP) == 0)
        else:
            chk('F %s: 最初はマイクが出る' % name, q.evaluate(VIS, '.frmic') is True)
            q.evaluate("()=>document.querySelector('.frmic').click()"); q.wait_for_timeout(500)
            chk('F %s: マイクを押しても、何も送られず・候補3つが残る・input なし' % name, q.evaluate(MINE) == [] and q.evaluate("()=>document.querySelectorAll('.frc button').length") == 3 and q.evaluate(NOINP) == 0 and not q.evaluate("()=>document.querySelector('.frr').hidden"))
            if kind in ('denied', 'throw'):
                chk('F %s: 使えないとわかったらマイクは引っこむ(候補だけ)' % name, q.evaluate(VIS, '.frmic') is False)
            else:
                chk('F %s: 聞き取れなかっただけなのでマイクは残る(もう一度押せる)・押したあと録音の見た目は戻っている' % name, q.evaluate(VIS, '.frmic') is True and not q.evaluate("()=>document.querySelector('.frmic').classList.contains('on')"))
        q.click('.frc button:first-child'); q.wait_for_function(FR_MSGS + ">=5", timeout=8000)
        chk('F %s: そのまま候補をタップして会話が最後まで進む(友達の別れの一言まで)' % name, len(q.evaluate(MINE)) == 1 and q.evaluate("()=>document.querySelector('.frr').hidden"))
        q.evaluate("()=>document.querySelector('.frx').click()")
        ctx.close()
    # --- D: 手紙入れ(タスク148)にも入力欄は無い ---
    ctx, q = page(br, base, 'ok')
    q.evaluate("()=>document.querySelector('.frx').click()")
    chk('D5 閉じたあとパネルは隠れる・input はどこにも無い', q.evaluate("()=>document.querySelector('.frp').hidden") and q.evaluate("()=>document.querySelectorAll('.frp input,.frp textarea').length") == 0)
    ctx.close()
    br.close()
chk('E: ページのエラーなし', not ERR, ERR[:3])
print('\n失敗:', bad if bad else 'なし')
sys.exit(1 if bad else 0)

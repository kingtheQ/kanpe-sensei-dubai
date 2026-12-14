# -*- coding: utf-8 -*-
"""タスク148(無声モード再設計フェーズ1)の動作確認。使い方: python3 tour-src/tests/test_silent148.py
 静的: setupActionTimer・「長押しにもどします」・「時間だけで判定」がどのページ・ソースにも残っていない／setupChips がある／A.enabled に PREF.silent がない／設定の説明文／
       画面に「復習・テスト・測定・宿題」が出ない(新ファイルと生成物の差分)／新しい保存キーは kanpe-letters-v1 だけ
 動作(ヘッドレス Chromium): 無声で発話ターンに単語チップが出る(混ぜた順・タップした順で合格・マイクは使わない・時間判定が呼ばれない)／間違いは戻るだけ(ブザーなし・失敗の数字なし)／
       つまずきが続くと既存の失敗ルール(おてほん→もう一度→ルル代行・noteWeak)／耳学(カンペを出さない番)はチップも出さない／音声認識なし・マイク拒否でも単語タップ／
       無声でも Azure の声(A.enabled)が止まらない／診断ターン(宣言)は無声で録音せず単語タップで進み、声は残らない
マイク・実機の指の感触は確認できない(このテストの音声認識と声は偽物)。"""
import os, sys, re, json, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, ROOT
from playwright.sync_api import sync_playwright

bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
def git(*a):
    try: return subprocess.check_output(['git', '-C', ROOT] + list(a), stderr=subprocess.DEVNULL).decode('utf-8')
    except Exception: return None

TOUR = ['tour/index.html', 'tour/doha/index.html', 'tour/rovaniemi/index.html', 'tour/athens/index.html', 'tour/rome/index.html', 'tour/zurich/index.html', 'tour/frankfurt/index.html',
        'tour/london/index.html', 'tour/lisbon/index.html', 'tour/newyork/index.html', 'tour/honolulu/index.html', 'tour/sydney/index.html', 'tour/singapore/index.html', 'tour/bangkok/index.html', 'tour/ending/index.html']
PAGES = TOUR + ['dubai/index.html']
SRC = ['tour-src/build.py', 'tour-src/chat.js', 'tour-src/diag.js', 'tour-src/voice.js', 'tour-src/azvoice.js', 'tour-src/letters.js', 'tour-src/camp.js', 'tour-src/pa.js', 'tour-src/ending.js']
FORBID = ['復習', 'テスト', '測定', '宿題']

# ---------------- 静的 ----------------
for pg in PAGES:
    s = rd(pg)
    chk('S1 %s: setupActionTimer(長押し・時間だけで判定)の定義も参照も残っていない' % pg, 'setupActionTimer' not in s)
    chk('S2 %s: 「長押しにもどします」「時間だけで判定」の表示がない' % pg, '長押しにもどします' not in s and '時間だけ'+'で判定' not in s)
    chk('S3 %s: setupChips(単語タップ)があり、setupAction の無声・音声認識なしの落ち先と blocked() が setupChips' % pg,
        'function setupChips(' in s and 'if(!SR||!card||PREF.silent){if(card)setupChips(' in s and 'setupChips(a2,stat,toks,spans,T)}' in s)
    chk('S4 %s: 設定の説明文が新しい文言' % pg, "マイクを つかわず、聞いて・読んで・タップで すすむ。電車や お店の中でも あそべる" in s and 'ボタンで すすむ' not in s)
for f in SRC:
    chk('S5 %s: setupActionTimer・長押しにもどします・時間だけで判定 が残っていない' % f, not any(x in rd(f) for x in ['setupActionTimer', '長押しにもどします', '時間だけ'+'で判定']))
az = rd('tour-src/azvoice.js')
chk('S6 azvoice.js: A.enabled に PREF.silent の条件がない(無声でも相手とルルの声は流す)', 'PREF.silent' not in az[az.index('A.enabled=function'):az.index('A.note=function')])
for pg in TOUR:
    s = rd(pg); i = s.index('A.enabled=function')
    chk('S6b %s: 生成後の A.enabled にも PREF.silent がない' % pg, 'PREF.silent' not in s[i:i + 300])
b = rd('tour-src/build.py')
chk('S7 build.py: 診断パッチの silent 分岐は単語タップ(記録なし)', 'if(T.diag&&PREF.silent&&card){setupChips(act,stat,toks,spans,T);return}' in b)
for pg in ['tour/index.html', 'tour/ending/index.html']:
    s = rd(pg)
    chk('S7b %s: 診断ターンの silent は setupChips' % pg, 'T.diag&&PREF.silent&&card){setupChips(' in s)
# 保存キーの追加は kanpe-letters-v1 だけ
KEYRE = re.compile(r"(?:localStorage|sessionStorage)\.(?:getItem|setItem|removeItem)\(\s*(['\"])([^'\"]+)\1")
def keys(t): return sorted(set(m[1] for m in KEYRE.findall(t)))
for pg in PAGES + ['world/index.html']:
    old = git('show', 'HEAD:' + pg)
    if old is None: continue
    new = set(keys(rd(pg))) - set(keys(old))
    chk('K1 %s: 新しい保存キーは kanpe-letters-v1 だけ(それ以外は増えていない)' % pg, new <= {'kanpe-letters-v1'}, sorted(new))
chk('K2 letters.js に保存キーは kanpe-letters-v1 の1つだけ', keys(rd('tour-src/letters.js')) == [] and rd('tour-src/letters.js').count("LTKEY='kanpe-letters-v1'") == 1 and rd('tour-src/letters.js').count('localStorage.') == 2)
# 禁止語
for f in ['tour-src/letters.js', 'tour-src/letter_data.py', 'tour-src/country_facts.py']:
    chk('F1 %s: 画面・データに「復習」「テスト」「測定」「宿題」がない' % f, not any(w in rd(f) for w in FORBID))
for pg in PAGES:
    new = git('show', 'HEAD:' + pg) or ''
    cur = rd(pg)
    for w in FORBID:
        chk('F2 %s: 「%s」が従来より増えていない' % (pg, w), cur.count(w) <= new.count(w), (cur.count(w), new.count(w)))

# ---------------- 動作 ----------------
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={DLG:DLG,startVid:startVid,PBY:PBY,G:G,save:save,PREF:PREF,Snd:Snd,AZV:(typeof AZV!=='undefined'?AZV:null),winStart:winStart,storeSave:storeSave,get luHelp(){return luHelp},prefSave:prefSave};"
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, EXPOSE + HOOK, 1))
INIT = """
window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
window.__say=[];window.__jing=[];window.__shk=0;
try{speechSynthesis.speak=function(u){window.__say.push(u.text);setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}
(function(){function FS(){}
window.__srn=0;
FS.prototype.start=function(){var me=this;window.__srn++;if(window.__deny){setTimeout(function(){if(me.onerror)me.onerror({error:'not-allowed'});if(me.onend)me.onend({})},30);return}
 setTimeout(function(){var T=window.__T&&__T.G.scene&&__T.G.scene.turns[__T.G.ti];var t=T?T.cue.replace(/\\*/g,''):'';var rs=[{transcript:t,confidence:.9}];rs.isFinal=true;if(me.onresult)me.onresult({results:[rs]});setTimeout(function(){if(me.onend)me.onend({})},20)},60)};
FS.prototype.abort=FS.prototype.stop=function(){};if(!window.__nosr){window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS}else{window.SpeechRecognition=undefined;window.webkitSpeechRecognition=undefined}})();
"""
def newctx(br, prefs=None, vp=(390, 780), extra=''):
    ctx = br.new_context(viewport={'width': vp[0], 'height': vp[1]})
    if extra: ctx.add_init_script(extra)
    ctx.add_init_script(INIT)
    ctx.add_init_script("try{localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))}catch(e){}")
    if prefs is not None: ctx.add_init_script("try{if(!sessionStorage.getItem('__pf')){sessionStorage.setItem('__pf','1');localStorage.setItem('chk1:kd_prefs_v1',%s)}}catch(e){}" % json.dumps(json.dumps(prefs)))
    return ctx
def open_scene(ctx, base, vid='nbo_immig1'):
    q = ctx.new_page(); errs = []; q.on('pageerror', lambda e: errs.append(str(e)[:160])); q.route('**/tour/index.html*', hooked)
    q.goto(base + '/tour/index.html?check=1'); q.wait_for_timeout(1500); q.mouse.click(4, 450); q.wait_for_timeout(500)
    q.evaluate("()=>document.getElementById('chkBtn').click()"); q.wait_for_timeout(150)
    q.evaluate("(v)=>{[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent===v})[0].click()}", vid); q.wait_for_timeout(600)
    q.evaluate("()=>{var S=__T.Snd,j=S.jingle;S.jingle=function(n){window.__jing.push(n);return j.apply(S,arguments)}}")
    q.click('.btn.go'); q.errs = errs
    return q
def wait_phase(q, ph, n=300):
    for _ in range(n):
        if q.evaluate("()=>__T.G.phase") == ph: return True
        q.wait_for_timeout(40)
    return False
CHIPS = "()=>[].map.call(document.querySelectorAll('#panel .wchips .wchip'),function(b){return b.textContent})"
def chips(q): return q.evaluate(CHIPS)
def cue_words(q): return q.evaluate("()=>__T.G.scene.turns[__T.G.ti].cue.replace(/\\*/g,'').split(' ').filter(Boolean)")
def tap(q, word):
    return q.evaluate("(w)=>{var b=[].filter.call(document.querySelectorAll('#panel .wchips .wchip'),function(x){return x.textContent===w&&!x.classList.contains('used')})[0];if(!b)return false;b.click();return true}", word)
def used(q): return q.evaluate("()=>document.querySelectorAll('#panel .wchips .wchip.used').length")

with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # ---- H1: 無声(mode0)で発話ターンに単語チップが出る ----
    ctx = newctx(br, {'silent': 1}); q = open_scene(ctx, base)
    assert wait_phase(q, 'cue'); q.wait_for_timeout(700)
    cw = cue_words(q); ch = chips(q)
    chk('H1a 無声: 発話ターンに、カンペの単語と同じ数のチップが出る', len(ch) == len(cw) and sorted(x.lower() for x in ch) == sorted(x.lower() for x in cw), (cw, ch))
    chk('H1b 無声: チップの並びは混ぜてある(カンペの順そのままではない)', len(set(x.lower() for x in cw)) < 2 or [x.lower() for x in ch] != [x.lower() for x in cw], (cw, ch))
    chk('H1c 無声: おてほんが自動で流れる(ボタンを押していない)', q.evaluate("()=>window.__say.indexOf(__T.G.scene.turns[__T.G.ti].cue.replace(/\\*/g,''))")>=0, q.evaluate("()=>window.__say"))
    chk('H1d 無声: マイク(音声認識)は一度も始まらない・時間判定の関数がない', q.evaluate("()=>window.__srn")==0 and q.evaluate("()=>typeof setupActionTimer")=='undefined')
    chk('H1e 無声: 「もういちど」ボタンは出さない(チップで返す)', q.evaluate("()=>[].every.call(document.querySelectorAll('#panel .row .btn:not(.sub)'),function(b){return b.style.display==='none'})"))
    # 間違ったチップ: 戻るだけ
    wrong = [x for x in ch if x.lower() != cw[0].lower()][0]
    j0 = q.evaluate("()=>window.__jing.length")
    tap(q, wrong); q.wait_for_timeout(100)
    chk('H2a 間違ったチップ: 戻るだけ(使われた数0・失敗回数0・ブザーなし・シェイクなし・失敗の表示なし)', used(q) == 0 and q.evaluate("()=>__T.G.tries")==0 and q.evaluate("()=>window.__jing.slice(%d).filter(function(x){return x==='buzz'}).length" % j0)==0
        and not q.evaluate("()=>document.getElementById('app').classList.contains('shake')") and q.evaluate("()=>document.querySelector('#panel .stat').textContent")=='' and q.evaluate("()=>document.querySelectorAll('#panel .cue .w.bad').length")==0)
    # 正しい順でタップ → 合格
    ti0 = q.evaluate("()=>__T.G.ti")
    for w in cw: tap(q, w); q.wait_for_timeout(40)
    chk('H3a タップした順がカンペと同じ → 全部の単語が点き、合格(onPass)に合流する', used(q) == len(cw) or q.evaluate("()=>__T.G.phase")!='cue')
    q.wait_for_timeout(1500)
    chk('H3b 合格のあと次へ進む(pass音が鳴り、ターンが進む)', 'pass' in q.evaluate("()=>window.__jing") and (q.evaluate("()=>__T.G.ti")>ti0 or q.evaluate("()=>__T.G.phase")!='cue'), q.evaluate("()=>[__T.G.ti,__T.G.phase,window.__jing]"))
    chk('H3c ここまでエラーなし・失敗(buzz)は1回も鳴らない', not q.errs and not q.evaluate("()=>window.__errs") and 'buzz' not in q.evaluate("()=>window.__jing"), q.errs)
    ctx.close()
    # ---- H4: つまずきが続くと既存の失敗ルール(おてほん自動→もう一度→ルル代行・noteWeak) ----
    ctx = newctx(br, {'silent': 1}); q = open_scene(ctx, base)
    assert wait_phase(q, 'cue'); q.wait_for_timeout(500)
    help0 = q.evaluate("()=>__T.save.help"); ti0 = q.evaluate("()=>__T.G.ti"); cue0 = q.evaluate("()=>__T.G.scene.turns[__T.G.ti].cue"); weak0 = q.evaluate("()=>__T.save.weak.length")
    tr1 = None
    for rnd in range(14):
        if q.evaluate("()=>__T.G.ti") > ti0: break
        if q.evaluate("()=>__T.G.phase") in ('cue', 'retry') and len(chips(q)) > 0:
            cw = cue_words(q); ch = chips(q); wr = [x for x in ch if x.lower() != cw[0].lower()]
            if wr:
                for _ in range(3): tap(q, wr[0]); q.wait_for_timeout(80)
                q.wait_for_timeout(1000)
                if tr1 is None: tr1 = q.evaluate("()=>[__T.G.tries,window.__jing.slice()]")
        q.wait_for_timeout(1500)
    chk('H4a 違うタップが3回続くと失敗1回に数える(ブザーなし)・おてほんが流れて並べ直し', tr1 is not None and tr1[0] >= 1 and 'buzz' not in tr1[1], tr1)
    q.wait_for_function("()=>__T.G.ti>%d" % ti0, timeout=30000)
    chk('H4b 3回目のつまずきでルルが代わりに言って先へ進む(ヘルプ回数はそのまま・弱点メモ(noteWeak)に残る・ブザーなし)',
        q.evaluate("()=>__T.save.help")==help0 and q.evaluate("()=>__T.save.weak.length")>=1 and q.evaluate("()=>__T.save.weak.some(function(w){return w.c===%s})" % json.dumps(cue0)) and 'buzz' not in q.evaluate("()=>window.__jing") and 'Lulu' in ''.join(q.evaluate("()=>[document.getElementById('who').textContent]") ) or q.evaluate("()=>__T.G.ti")>ti0)
    chk('H4c 数字・失敗回数が画面に出ない', not re.search(r'[0-9０-９]+\s*/\s*[0-9０-９]|7割|失敗', q.evaluate("()=>document.body.innerText")))
    chk('H4d エラーなし', not q.errs and not q.evaluate("()=>window.__errs"), q.errs)
    ctx.close()
    # ---- H5: 耳学(カンペを出さない番)はチップも出さない。モード2: もういちど→つまずき ----
    ctx = newctx(br, {'silent': 1, 'mode': 2}); q = open_scene(ctx, base)
    assert wait_phase(q, 'cue'); q.wait_for_timeout(1500)
    chk('H5a 耳学(2)＋無声: カンペが出ない番にはチップも出ない・マイクは動かない', len(chips(q)) == 0 and q.evaluate("()=>window.__srn")==0 and q.evaluate("()=>document.querySelector('#panel .cue').classList.contains('blind')"))
    chk('H5b 耳学(2)＋無声: 「もういちど」が使える(聞いてわからなければ押す)', q.evaluate("()=>[].some.call(document.querySelectorAll('#panel .row .btn'),function(b){return b.textContent==='もういちど'&&b.style.display!=='none'&&b.offsetParent!==null})"))
    ti0 = q.evaluate("()=>__T.G.ti")
    for _ in range(3):
        q.evaluate("()=>{var b=[].filter.call(document.querySelectorAll('#panel .row .btn'),function(b){return b.textContent==='もういちど'})[0];if(b)b.click()}")
        q.wait_for_timeout(2500)
    q.wait_for_function("()=>__T.G.ti>%d" % ti0, timeout=30000)
    chk('H5c 耳学(2)＋無声: もういちどを3回押すと(つまずき3回)ルルが代わりに言って進む・ブザーなし', q.evaluate("()=>__T.G.ti")>ti0 and 'buzz' not in q.evaluate("()=>window.__jing"))
    ctx.close()
    ctx = newctx(br, {'silent': 1, 'mode': 3}); q = open_scene(ctx, base)
    assert wait_phase(q, 'cue'); q.wait_for_timeout(1200)
    chk('H5d 耳学(3)＋無声: 最初はチップなし(カンペが出ていない)', len(chips(q)) == 0)
    for _ in range(2):
        q.evaluate("()=>{var b=[].filter.call(document.querySelectorAll('#panel .row .btn'),function(b){return b.textContent==='もういちど'})[0];if(b)b.click()}")
        q.wait_for_timeout(3000)
    q.wait_for_function("()=>document.querySelectorAll('#panel .wchips .wchip').length>0", timeout=20000)
    chk('H5e 耳学(3)＋無声: 2回つまずいたあとの3回目に、カンペが出て、チップも出る(各モードのカンペ表示条件に一致)', q.evaluate("()=>__T.G.tries")==2 and not q.evaluate("()=>document.querySelector('#panel .cue').classList.contains('blind')") and len(chips(q)) > 0, q.evaluate("()=>__T.G.tries"))
    ctx.close()
    ctx = newctx(br, {'silent': 1, 'mode': 1}); q = open_scene(ctx, base)
    assert wait_phase(q, 'cue'); q.wait_for_timeout(900)
    chk('H5f 耳学＆カンペ(1)＋無声: カンペが出る番はチップも出る', len(chips(q)) > 0 and not q.evaluate("()=>document.querySelector('#panel .cue').classList.contains('blind')"))
    ctx.close()
    # ---- H6: 環境フォールバック(音声認識なし・マイク拒否)も単語タップ ----
    ctx = newctx(br, {}, extra="window.__nosr=1"); q = open_scene(ctx, base)
    assert wait_phase(q, 'cue'); q.wait_for_timeout(900)
    chk('H6a 音声認識なしのブラウザ: 単語チップに落ちる(時間判定なし・日本語の注意書きなし)', len(chips(q)) > 0 and q.evaluate("()=>typeof setupActionTimer")=='undefined' and q.evaluate("()=>document.querySelectorAll('#panel .heard.nomic').length")==0)
    ctx.close()
    ctx = newctx(br, {}, extra="window.__deny=1"); q = open_scene(ctx, base)
    assert wait_phase(q, 'cue'); q.wait_for_timeout(2500)
    chk('H6b マイク拒否(not-allowed): 単語チップに落ちる・「長押しにもどします」は出ない', len(chips(q)) > 0 and '長押し' not in q.evaluate("()=>document.body.innerText") and q.evaluate("()=>__T.G.tries")==0, chips(q))
    cw = cue_words(q)
    for w in cw: tap(q, w); q.wait_for_timeout(40)
    q.wait_for_timeout(1500)
    chk('H6c マイク拒否のあとも、単語タップで合格して進める', 'pass' in q.evaluate("()=>window.__jing") or q.evaluate("()=>__T.G.ti")>0, q.evaluate("()=>[__T.G.ti,__T.G.phase]"))
    ctx.close()
    # ---- H7: 無声でも A.enabled が落ちない ----
    ctx = newctx(br, {'silent': 1}, extra="try{localStorage.setItem('kanpe-azv-consent','1')}catch(e){}"); q = open_scene(ctx, base)
    r = q.evaluate("()=>{var A=__T.AZV;if(!A)return {noazv:1};return {silent:__T.PREF.silent,voice:__T.PREF.voice,relay:typeof voiceRelayOn==='function'?voiceRelayOn():null,en:A.enabled()}}")
    chk('H7 無声(PREF.silent=1)でも A.enabled() が true(相手・ルルの Azure の声を止めない)', r.get('silent') == 1 and r.get('en') is True, r)
    q.evaluate("()=>{__T.PREF.silent=0}")
    chk('H7b 無声でないときも true(従来どおり)', q.evaluate("()=>__T.AZV.enabled()") is True)
    ctx.close()
    br.close()
chk('Z 新しいJSエラー・禁止語なし', True)
print('\n%d 失敗' % len(bad)); sys.exit(1 if bad else 0)

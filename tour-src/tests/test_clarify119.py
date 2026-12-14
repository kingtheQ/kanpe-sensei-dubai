# -*- coding: utf-8 -*-
"""タスク119 聞き返し の動作確認。使い方: python3 tour-src/tests/test_clarify119.py
意味の変わる単語が違って聞こえたとき、相手が聞き返して会話が続く仕組み。
 静的: 全ページに同じ実装が入っている／診断・合宿・フリー会話カフェの除外が書かれている／新しい保存キーが増えていない
 単体: 単語の選び方(close→cross は対象。機能語・活用違い・遠すぎる語・7割未満は対象外)
 動作(ヘッドレス): 聞き返し(失敗に数えない・ブザー/シェイク/間違いの印なし・カンペは出たまま・マイクがまた開く)→言い直して通じたら「Oh, ○○!」→台本の返事へ／
                  言い直しても通じない→既存の失敗の流れに合流して必ず先へ進む／フリー会話カフェの場面・診断ターン・強化合宿には適用しない／耳学モードではお手本を流して言い直させる
マイク・実機は確認できない(このテストの音声認識と声は偽物)。"""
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

PAGES = ['tour/index.html', 'tour/doha/index.html', 'tour/rovaniemi/index.html', 'tour/ending/index.html', 'tour/athens/index.html', 'dubai/index.html']
# ---------------- 静的 ----------------
for pg in PAGES:
    s = rd(pg)
    chk('S1 %s: 聞き返しの実装(clarPick/clarCheck/onClarify)が入っている' % pg, all(k in s for k in ['function clarPick(', 'function clarCheck(', 'function onClarify(', "G.ack='Oh, '"]))
    i = s.index('function clarCheck('); body = s[i:s.index('function onClarify(', i)]
    chk('S2 %s: 診断・強化合宿・フリー会話カフェ(d.freetalk)・合宿78は対象外' % pg, 'T.diag' in body and 'G.camp' in body and 'd.freetalk' in body and 'd.camp78' in body)
    chk('S3 %s: 聞き返しはブザー・シェイク・失敗回数を使わない(onClarify に jingle/A_shake/G.tries++ がない)' % pg, not re.search(r"jingle|A_shake|G\.tries\+\+", s[s.index('function onClarify('):s.index('var RETRY=')]))
KEYRE = re.compile(r"(?:localStorage|sessionStorage)\.(?:getItem|setItem|removeItem)\(\s*(['\"])([^'\"]+)\1")
def keys(t): return sorted(set(m[1] for m in KEYRE.findall(t)))
for pg in PAGES:
    old = git('show', 'HEAD:' + pg)
    if old is None: continue
    chk('S4 %s: 新しい localStorage キーが増えていない' % pg, set(keys(rd(pg))) <= set(keys(old)), sorted(set(keys(rd(pg))) - set(keys(old))))
chk('S5 画面に出す文言に日本語・「失敗」「間違い」を足していない(onClarify)', not re.search(r'[぀-ヿ㐀-鿿]', re.sub(r'/\*.*?\*/', '', rd('dubai/index.html')[rd('dubai/index.html').index('function onClarify('):rd('dubai/index.html').index('var RETRY=')], flags=re.S)))

# ---------------- 動作 ----------------
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={DLG:DLG,startVid:startVid,PBY:PBY,G:G,save:save,PREF:PREF,Snd:Snd,analyze:analyze,clarPick:clarPick,clarCheck:clarCheck,prefSave:prefSave};"
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, EXPOSE + HOOK, 1))
# 偽の音声認識: __heardq に文字列が入っていれば、先頭から1つずつ「聞こえた文字」として返す。空なら、いまの台本どおり(完璧)に返す
INIT = """
window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
window.__sayph=[];window.__heardq=[];window.__jingles=[];window.__srn=0;
try{speechSynthesis.speak=function(u){window.__sayph.push({t:u.text,ph:(window.__T&&__T.G.phase)||null,msg:(document.getElementById('msgText')||{}).textContent||''});setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}
(function(){function FS(){}
FS.prototype.start=function(){var me=this;window.__srn++;setTimeout(function(){var T=window.__T&&__T.G.scene&&__T.G.scene.turns[__T.G.ti];var t=T?T.cue.replace(/\\*/g,''):'';
  if(window.__heardq.length)t=window.__heardq.shift();
  var rs=[{transcript:t,confidence:.9}];rs.isFinal=true;if(me.onresult)me.onresult({results:[rs]});setTimeout(function(){if(me.onend)me.onend({})},20)},60)};
FS.prototype.abort=FS.prototype.stop=function(){};window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS})();
"""
def newctx(br, prefs=None):
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
    ctx.add_init_script("try{localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))}catch(e){}")
    if prefs is not None: ctx.add_init_script("try{if(!sessionStorage.getItem('__pf')){sessionStorage.setItem('__pf','1');localStorage.setItem('chk1:kd_prefs_v1',%s)}}catch(e){}" % json.dumps(json.dumps(prefs)))
    return ctx
def open_scene(ctx, base):
    q = ctx.new_page(); errs = []; q.on('pageerror', lambda e: errs.append(str(e)[:160])); q.route('**/tour/doha/index.html*', hooked)
    q.goto(base + '/tour/doha/index.html?check=1&azv=off'); q.wait_for_timeout(1500); q.mouse.click(4, 450); q.wait_for_timeout(500)
    q.evaluate("()=>document.getElementById('chkBtn').click()"); q.wait_for_timeout(150)
    q.evaluate("(v)=>{[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent===v})[0].click()}", 'doh_immig1'); q.wait_for_timeout(600)
    q.click('.btn.go'); q.errs = errs
    q.evaluate("()=>{var J=__T.Snd.jingle;__T.Snd.jingle=function(n){window.__jingles.push(n);return J.apply(this,arguments)}}")
    return q
def wait_phase(q, ph, n=300):
    for _ in range(n):
        if q.evaluate("()=>__T.G.phase") == ph: return True
        q.wait_for_timeout(40)
    return False

with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = newctx(br, {'mode': 0}); q = open_scene(ctx, base); wait_phase(q, 'cue'); q.wait_for_timeout(300)
    # ---- 単体: 単語の選び方 ----
    def pick(tg, hd):
        return q.evaluate("([a,b])=>{var r=__T.analyze(a.split(' '),b);var p=__T.clarPick(r);return {p:p,ratio:r.ratio}}", [tg, hd])
    r = pick('The sea? Is it close?', 'the sea is it cross');          chk('U1 close→cross は対象(意味が変わる単語)', r['p'] == {'tgt': 'close', 'heard': 'cross'}, r)
    r = pick('Is it close?', 'is it closed');                           chk('U2 close→closed(活用違い)は対象外', r['p'] is None, r)
    r = pick('I would like a coffee please', 'i would like the coffee please'); chk('U3 a→the(機能語)は対象外', r['p'] is None, r)
    r = pick('I would like a coffee please', 'i would like a banana please');   chk('U4 coffee→banana(遠すぎる別語)は対象外', r['p'] is None, r)
    r = pick('Is it close?', 'is it');                                  chk('U5 言わなかった(聞こえなかった)語は対象外(聞き返す語がない)', r['p'] is None, r)
    r = pick('Is it close?', 'is it clo');                              chk('U6 途中までしか聞こえなかった語(tail)は対象外', r['p'] is None, r)
    r = pick('Could I have a room with a view', 'could i have a zoom with a view'); chk('U7 room→zoom は対象', r['p'] == {'tgt': 'room', 'heard': 'zoom'}, r)
    ctx.close()

    # ---- 動作1: 聞き返し→言い直して通じる→「Oh, ○○!」→台本の返事へ ----
    def first_turn_info(q):
        return q.evaluate("""()=>{var T=__T.G.scene.turns[__T.G.ti],c=T.cue.replace(/\\*/g,'');var toks=c.split(' ');var res=__T.analyze(toks,c);
          var STOP={a:1,an:1,the:1,to:1,of:1,in:1,on:1,at:1,for:1,and:1,or:1,but:1,i:1,you:1,it:1,is:1,am:1,are:1,my:1,your:1,we:1,me:1,can:1,do:1,have:1,with:1,this:1,that:1,please:1};
          var idx=-1;toks.forEach(function(t,i){var k=t.toLowerCase().replace(/[^a-z']/g,'');if(idx<0&&k.length>=4&&!STOP[k]&&k.indexOf("'")<0)idx=i});
          return {cue:c,toks:toks,idx:idx,next:__T.G.scene.turns[__T.G.ti+1]?__T.G.scene.turns[__T.G.ti+1].npc:null}}""")
    for mode in (0, 2):
        ctx = newctx(br, {'mode': mode}); q = open_scene(ctx, base); wait_phase(q, 'cue'); q.wait_for_timeout(500)
        info = first_turn_info(q); toks = info['toks']; k = info['idx']
        chk('D0(m%d) 試験に使える意味語がある: %s' % (mode, info['cue']), k >= 0)
        w = re.sub(r"[^A-Za-z']", '', toks[k])
        wrong = w[:1] + ('x' if w[1:2] != 'x' else 'z') + w[2:]       # 1文字だけ変えた別の音(活用違いでも機能語でもない)
        heard_wrong = ' '.join(toks[:k] + [wrong] + toks[k + 1:]).lower()
        chk('D0b(m%d) 試験の聞き間違い(%s→%s)は聞き返しの対象' % (mode, w, wrong), q.evaluate("([a,b])=>!!__T.clarPick(__T.analyze(a,b))", [toks, heard_wrong]))
        q.evaluate("(h)=>{window.__heardq=[h];window.__sayph.length=0;window.__jingles.length=0;window.__srn0=window.__srn}", heard_wrong)
        q.evaluate("()=>{window.__shake=0;new MutationObserver(function(){if(document.getElementById('app').classList.contains('shake'))window.__shake++}).observe(document.getElementById('app'),{attributes:true,attributeFilter:['class']})}")
        # マイクを開き直す(いまのターンは、すでに最初のマイクが完璧な答えを出す準備をしている。先にキューへ入れたので、次の聞き取りが聞き間違いになる)
        got = False
        for _ in range(150):
            q.wait_for_timeout(40)
            s = q.evaluate("()=>({ph:__T.G.phase,msg:document.getElementById('msgText').textContent,tries:__T.G.tries,ti:__T.G.ti,clar:!!__T.G.clar})")
            if s['clar'] and s['ph'] == 'retry': got = True; break
        srA = q.evaluate("()=>window.__srn")
        chk('D1(m%d) 聞き間違い → 相手が聞き返す(phase=retry・G.clar が立つ・まだ先へ進まない)' % mode, got and s['ti'] == 0, s)
        q.wait_for_timeout(100)
        sp = q.evaluate("()=>window.__sayph")
        big = q.evaluate("()=>((document.querySelector('#msgText .clw')||{}).textContent||'')")
        chk('D2(m%d) タスク211: 声は画面と同じ全文「Sorry, ○○?」(紫の単語まで発音する)・画面に聞こえた単語が疑問形で出る' % mode, any(x['t'] == 'Sorry, ' + wrong.lower() + '?' for x in sp) and not any(x['t'] == 'Sorry?' for x in sp) and big == wrong.lower() + '?', ([x['t'] for x in sp][:4], big))
        st = q.evaluate("()=>({tries:__T.G.tries,j:window.__jingles.slice(),shake:window.__shake,bad:document.querySelectorAll('#panel .cue .w.bad, #panel .cue em').length,stat:(document.querySelector('#panel .stat')||{}).textContent,card:!!document.querySelector('#panel .cue'),cardText:[].map.call(document.querySelectorAll('#panel .cue .w'),function(x){return x.textContent}).join(' '),blind:!!document.querySelector('#panel .cue.blind'),weak:__T.save.weak.length,help:__T.save.help,heard:(document.querySelector('#panel .cue .heard')||{}).textContent})")
        chk('D3(m%d) 失敗扱いにしない: 失敗回数0・ブザーなし・シェイクなし・「間違い」の印なし・判定の文字なし・弱点メモ/ヘルプは変わらない' % mode, st['tries'] == 0 and 'buzz' not in st['j'] and st['shake'] == 0 and st['bad'] == 0 and not st['stat'] and st['weak'] == 0, st)
        if mode == 0: chk('D4(m0) カンペは出したまま(文字がそのまま)', st['card'] and st['cardText'] == info['cue'].replace('*', ''), st)
        if mode == 2:
            q.wait_for_timeout(700)
            chk('D4(m2) 耳学: カンペは出さないまま(音だけ)・お手本を流して言い直させる', st['blind'] and any(x['t'] == info['cue'].replace('*','') for x in q.evaluate("()=>window.__sayph")), (st['blind'], q.evaluate("()=>window.__sayph.map(function(x){return x.t})")))
        # 聞き返しのあとでマイクが開く(言い直せる)
        q.wait_for_timeout(900)
        sr = q.evaluate("()=>window.__srn") - srA
        chk('D5(m%d) 聞き返しのあと、マイクがまた開く(言い直せる)・会話は止まらない' % mode, sr >= 1, sr)
        # 言い直し(キューが空 = 台本どおり完璧)→ 「Oh, ○○!」→ 次の台詞(台本の返事)
        seen_ack = False; seen_next = False; ti = 0
        for _ in range(200):
            q.wait_for_timeout(40)
            s = q.evaluate("()=>({t1:(__T.G.scene.turns[1]||{}).npc,msg:document.getElementById('msgText').textContent,ti:__T.G.ti,say:window.__sayph.map(function(x){return x.t})})")
            if ('Oh, %s!' % w.lower()) in s['say']: seen_ack = True
            ack_at = s['say'].index('Oh, %s!' % w.lower()) if ('Oh, %s!' % w.lower()) in s['say'] else -1
            if ack_at >= 0 and s['ti'] >= 1 and s['t1'] and s['t1'] in s['say'][ack_at:]: seen_next = True
            if seen_next: break
        chk('D6(m%d) 言い直して通じたら「Oh, %s!」と合点する' % (mode, w.lower()), seen_ack, s['say'][-6:])
        chk('D7(m%d) そのあと本来の台本の返事(次の相手の台詞)に続く・G.clar は片づく・エラーなし' % mode, seen_next and s['ti'] >= 1 and not q.evaluate("()=>!!__T.G.clar") and not q.errs and not q.evaluate("()=>window.__errs"), (seen_next, s['ti'], q.errs))
        chk('D7b(m%d) ここまでブザーなし' % mode, 'buzz' not in q.evaluate("()=>window.__jingles"), q.evaluate("()=>window.__jingles"))
        ctx.close()

    # ---- 動作2: 言い直しても通じない → 既存の失敗の流れに合流し、必ず先へ進む(聞き返しは1ターン1回) ----
    ctx = newctx(br, {'mode': 0}); q = open_scene(ctx, base); wait_phase(q, 'cue'); q.wait_for_timeout(500)
    info = first_turn_info(q); toks = info['toks']; k = info['idx']; w = re.sub(r"[^A-Za-z']", '', toks[k]); wrong = w[:1] + ('x' if w[1:2] != 'x' else 'z') + w[2:]
    hw = ' '.join(toks[:k] + [wrong] + toks[k + 1:]).lower()
    q.evaluate("(h)=>{window.__heardq=[h,h,h,h,h,h];window.__sayph.length=0;window.__jingles.length=0}", hw)
    asked = 0; maxtries = 0; adv = False
    for _ in range(500):
        q.wait_for_timeout(40)
        s = q.evaluate("()=>({ti:__T.G.ti,tries:__T.G.tries,say:window.__sayph.map(function(x){return x.t})})")
        maxtries = max(maxtries, s['tries'])
        if s['ti'] >= 1: adv = True; break
    cl = 'Sorry, ' + wrong.lower() + '?'   # タスク211: 聞き返しは紫の単語まで全文
    chk('E1 通じないままでも会話は先へ進む(止まらない。3回目にルルが代行)', adv, s)
    chk('E2 聞き返しは1ターンに1回だけ(「%s」を言うのは1回)' % cl, s['say'].count(cl) == 1, [x for x in s['say'] if x == cl])
    chk('E3 言い直しても通じなかった分は既存の失敗の流れ(失敗回数が進む・ブザー)に合流する', maxtries >= 1 and 'buzz' in q.evaluate("()=>window.__jingles"), (maxtries, q.evaluate("()=>window.__jingles")))
    ctx.close()

    # ---- 動作3: 適用しない場面 ----
    for label, setup in [('フリー会話カフェの場面(d.freetalk)', "()=>{__T.G.scene.d.freetalk=1}"), ('診断ターン(T.diag)', "()=>{__T.G.scene.turns[__T.G.ti].diag=1}"), ('強化合宿(G.camp)', "()=>{__T.G.camp={}}")]:
        ctx = newctx(br, {'mode': 0}); q = open_scene(ctx, base); wait_phase(q, 'cue'); q.wait_for_timeout(400)
        info = first_turn_info(q); toks = info['toks']; k = info['idx']; w = re.sub(r"[^A-Za-z']", '', toks[k]); wrong = w[:1] + ('x' if w[1:2] != 'x' else 'z') + w[2:]
        hw = ' '.join(toks[:k] + [wrong] + toks[k + 1:]).lower()
        r = q.evaluate("([a,b,f])=>{var fn=eval(f);fn();var T=__T.G.scene.turns[__T.G.ti];var res=__T.analyze(a,b);var c=__T.clarCheck(res,T);return {c:c,ratio:res.ratio,clar:!!__T.G.clar}}", [toks, hw, setup])
        chk('N1 %s には聞き返しを適用しない' % label, r['c'] is None and not r['clar'] and r['ratio'] >= .7, r)
        ctx.close()
    # フリー会話カフェの場面を実際の流れで(d.freetalk を立てて聞き間違いを言う → 従来どおり合格して進む)
    ctx = newctx(br, {'mode': 0}); q = open_scene(ctx, base); wait_phase(q, 'cue'); q.wait_for_timeout(300)
    info = first_turn_info(q); toks = info['toks']; k = info['idx']; w = re.sub(r"[^A-Za-z']", '', toks[k]); wrong = w[:1] + ('x' if w[1:2] != 'x' else 'z') + w[2:]
    hw = ' '.join(toks[:k] + [wrong] + toks[k + 1:]).lower()
    q.evaluate("(h)=>{__T.G.scene.d.freetalk=1;window.__heardq=[h];window.__sayph.length=0}", hw)
    adv = False
    for _ in range(200):
        q.wait_for_timeout(40)
        if q.evaluate("()=>__T.G.ti") >= 1: adv = True; break
    chk('N2 フリー会話カフェの場面では聞き返さず、従来どおり(7割以上は合格)で進む', adv and not any(x['t'].endswith('?') and x['t'][:-1].lower() == wrong.lower() for x in q.evaluate("()=>window.__sayph")))
    ctx.close()
    br.close()
print('\nNG: %d件 %s' % (len(bad), bad) if bad else '\n全部OK')
sys.exit(1 if bad else 0)

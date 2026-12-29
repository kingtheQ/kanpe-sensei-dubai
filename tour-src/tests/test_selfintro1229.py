# -*- coding: utf-8 -*-
"""2026-12-29 ホテルの部屋でルルと自己紹介を作る → キングのノート → 次の国で使う(tour-src/selfintro1229.js・試作)。実ブラウザ(390px)で通す。
  見る所: 日本語の▶を声で選ぶ(話せないモード・マイク不可の時だけ指) / 伝わらない語だけ聞き直す / 名前・町は判定しない / 選んだ時だけノートに残る / 次の国で全部使える
  音声認識・読み上げは作り物。実機のマイク・音は確かめられない。外への通信は全部止め、中継へ出ようとした回数も数える(この2つの場面からは0回)。
使い方: python3 -B tour-src/tests/test_selfintro1229.py   (Playwright の Chromium が要る。SF1229_SHOTS=<フォルダ> で写真を残す)"""
import glob, json, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC); SHOTS = os.environ.get('SF1229_SHOTS')
sys.path.insert(0, os.path.join(HERE, 'flow025')); sys.path.insert(0, SRC)
from play import serve
from playwright.sync_api import sync_playwright
import selfintro1229_data as D
bad = []; n = 0
def chk(name, ok, detail=''):
    global n
    n += 1; print(('OK  ' if ok else 'NG  ') + name + ((' ' + str(detail)[:900]) if not ok else ''), flush=True)
    if not ok: bad.append(name)
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()
pl = lambda s: s.replace('*', '')

# ---------- (1) 表とページ(ブラウザなし) ----------
JS = rd('tour-src/selfintro1229.js'); T = {t['k']: t for t in D.TOPICS}
PAGES = sorted(p for p in ['tour/index.html'] + [os.path.relpath(x, ROOT) for x in glob.glob(ROOT + '/tour/*/index.html')] if 'var SELFI=' in rd(p))
chk('14都市のページに1つずつ入っている', len(PAGES) == 14 and all(rd(p).count('var SELFI=') == 1 for p in PAGES), PAGES)
others = [p for p in ['world/index.html', 'tour/ending/index.html', 'guam/index.html', 'dubai/index.html', 'index.html'] if os.path.exists(os.path.join(ROOT, p)) and 'SELFI' in rd(p)]
chk('タイトル・ドバイ・グアム・終わりのページには入っていない', not others, others)
call = [p for p in PAGES if re.search(r'SELFI\.(room|meet)\(', rd(p).replace(JS[:JS.index('var SELFI=')], ''))]
chk('試作: 本編のどの場面からもまだ呼んでいない', not call, call)
chk('外へつなぐ書き方・AIを呼ぶ書き方がない', not re.search(r'fetch\(|XMLHttp|WebSocket|sendBeacon|https?://|import\(|/chat|CHAT_|relay', JS))
S = D.sentences(); E = [e for _, _, e in S]
chk('型の文は %d・同じ文は1つもない・1文7語まで' % len(S), len(set(E)) == len(E) and all(len(pl(e).split()) <= 7 for e in E), [e for e in E if len(pl(e).split()) > 7])
chk('どの文にも、強く言う語の印と終わりの記号がある', all('*' in e and re.search(r'[.!]$', e) and e.count('*') % 2 == 0 for e in E + D.en_choices()), [e for e in E if '*' not in e])
chk('住んでいる所は47都道府県が全部選べる', len([p for p in D.PLACES if '*' not in p[1]]) == 47)
words = [w for w in D.words() if not D.js()['ipa'].get(w)]
skip = {w for x in D.PLACES for w in re.findall('[a-z]+', x[1].lower()) if '*' not in x[1]} | {'lulu', 'khalid'}
chk('聞き直しで出す語に、発音記号が全部ある', not [w for w in words if w not in skip], [w for w in words if w not in skip])
allt = json.dumps([D.OPEN, D.SAY, D.ROW, D.TOPICS, D.FROM, D.LIVE_REP, D.NAME_REP, D.HELLO, D.NOFROM, D.BYE, D.NOLAST, D.LULU_AGAIN], ensure_ascii=False)
shown = json.dumps([D.OPEN, D.SAY, list(D.ROW.values()), [[t['ja'], t['ask'], t['lead'], t['q']] + [[o[0], o[2], o[3]] for o in t.get('opts', [])] for t in D.TOPICS]], ensure_ascii=False)
chk('画面に出さない言葉がない', not re.search('復習|テスト|測定|レッスン|AIと話す|勉強|正解|点数|診断|レベル', shown), re.findall('復習|テスト|測定|レッスン|勉強|正解', shown))
more = D.SAY['more']; chk('「ほかには？」の一言は、選ぶたびに違う', len(set(more)) == len(D.TOPICS) - 1)
chk('はじめの一言は、キングの文のまま', D.OPEN == '世界の人と友達になれるように、自己紹介できるようになろうよ。キング、どんな自己紹介したい？日本語でいいよ')
rep = [o[3] for t in D.TOPICS for o in t.get('opts', [])] + [o[1] for t in D.TOPICS for o in t.get('no', [])]
chk('相手の返しは英語だけ・英語の上達はほめない', not [r for r in rep if re.search('[ぁ-んァ-ヶ一-龥]|your English|pronunciation|accent', r)])
dup = [r for r in set(rep) if rep.count(r) > 1]
chk('相手の返しは選ぶ物ごとに違う(「犬が好き」の2か所だけ同じ)', len(dup) <= 1, dup)

# ---------- (2) 実ブラウザ ----------
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={ev:function(s){return eval(s)}};"
INIT = r"""
window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
if(!localStorage.getItem('kd_prefs_v1'))localStorage.setItem('kd_prefs_v1',JSON.stringify({silent:0}));
localStorage.setItem('kanpe-voice-v1',JSON.stringify({v:1,consent:{az:false,at:1,ver:4},trips:[],next:null}));
window.__tts=[];window.__say=[];window.__sr=0;window.__srlive=0;window.__cur=null;window.__langs=[];
Object.defineProperty(window,'speechSynthesis',{value:{getVoices:function(){return[{lang:'en-US',name:'x',localService:true}]},cancel:function(){},pause:function(){},resume:function(){},addEventListener:function(){},speak:function(u){window.__tts.push(u.text);setTimeout(function(){if(u.onstart)u.onstart({})},10);setTimeout(function(){if(u.onend)u.onend({})},200+u.text.length*30)}}});
/* 作り物の聞き取り: __say に入れた言葉を、聞いている間に1つずつ返す。''=だまっている / 'DENY'=マイクが使えない */
(function(){function R(){}R.prototype.start=function(){var me=this;window.__sr++;window.__langs.push(me.lang);window.__srlive++;window.__cur=me;me.on=1;setTimeout(function(){if(me.on&&me.onaudiostart)me.onaudiostart({})},30);
  me.t=setInterval(function(){if(!me.on){clearInterval(me.t);return}if(!window.__say.length)return;clearInterval(me.t);var s=window.__say.shift();if(s==='DENY'){if(me.onerror)me.onerror({error:'not-allowed'})}else if(s){var o=[{transcript:s,confidence:.9}];o.isFinal=true;if(me.onresult)me.onresult({resultIndex:0,results:[o]})}setTimeout(function(){me.fin()},30)},50)};
 R.prototype.fin=function(){if(!this.on)return;this.on=0;window.__srlive--;if(this.onend)this.onend({})};R.prototype.stop=R.prototype.fin;R.prototype.abort=function(){var me=this;if(me.on)setTimeout(function(){me.fin()},5)};
 window.SpeechRecognition=R;window.webkitSpeechRecognition=R})();
"""
STATE = r"""()=>{var s=SELFI.state()||{},c=document.querySelector('#panel .cue');return {id:s.id||'',ph:s.ph||'',ti:s.ti==null?-1:s.ti,n:s.n||0,pick:s.pick||null,word:s.word||'',L:s.L||[],msg:document.querySelector('#msgText').textContent,who:document.querySelector('#who').textContent,
 cue:[].map.call(document.querySelectorAll('#panel .cue .w'),function(x){return x.textContent}).join(' '),panel:document.querySelector('#panel').textContent,ov:document.querySelectorAll('.sfov').length,live:window.__srlive,sr:window.__sr,tts:window.__tts,errs:window.__errs,end:window.__end||0,note:localStorage.getItem('chk1:kanpe-note-v1')||localStorage.getItem('kanpe-note-v1'),card:(document.querySelector('.clw244')||{}).textContent||''}}"""
srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
if SHOTS: os.makedirs(SHOTS, exist_ok=True)
outside = []
class P:
    """1つの画面。時計は作り物なので、待ち時間は実際には待たない"""
    def __init__(s, br, path='/tour/index.html', **k):
        s.ctx = br.new_context(viewport={'width': k.pop('w', 390), 'height': k.pop('h', 844)}, **k); s.ctx.add_init_script(INIT); s.g = s.ctx.new_page(); s.g.set_default_timeout(15000); s.g.clock.install(time=1767000000000)
        def off(r): outside.append(r.request.url); r.abort()
        s.g.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), off)
        def hk(route):
            x = route.fetch(); b = x.text(); assert b.count(HOOK) == 1; route.fulfill(response=x, body=b.replace(HOOK, EXPOSE + HOOK))
        s.g.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk); s.path = path; s.open()
    def open(s):
        s.g.goto(BASE + s.path + '?ev=off&check=1'); s.g.wait_for_function('!!window.__T&&!!window.SELFI'); s.g.wait_for_timeout(300); s.t0 = getattr(s, 't0', 1767000600000) + 600000; s.g.clock.pause_at(s.t0)
    def ev(s, js, a=None): return s.g.evaluate("a=>__T.ev(a)", js)
    def st(s): return s.g.evaluate(STATE)
    def start(s, what): s.g.evaluate("w=>{__end=0;__tts.length=0;__say=[];__sr=0;__langs=[];SELFI[w](function(){__end++})}", what); s.g.clock.run_for(300)
    def until(s, f, mx=30000, why=''):
        t = 0; x = s.st()
        while not f(x):
            if t >= mx: raise AssertionError('待っても来ない %s %s' % (why, json.dumps({k: v for k, v in x.items() if k != 'tts'}, ensure_ascii=False)[:600]))
            s.g.clock.run_for(100); t += 100; x = s.st()
        return x
    def say(s, *a): s.g.evaluate("a=>{__say=__say.concat(a)}", list(a))
    def pick(s, msg=None): return s.until(lambda x: x['pick'] and x['pick']['rows'] and (x['pick']['rec'] or x['pick']['f']) and (msg is None or any(m in x['msg'] for m in ([msg] if isinstance(msg, str) else msg))), why='選ぶ所 %s' % msg)
    def tap(s, t): s.g.evaluate("t=>{var b=[].filter.call(document.querySelectorAll('#panel .dq'),function(x){return x.textContent.replace('▶','')===t})[0];if(!b)throw Error('ない: '+t);b.click()}", t)
    def cue(s, ti=None): return s.until(lambda x: x['cue'] and x['ph'] in ('cue', 'retry') and x['live'] > 0 and (ti is None or x['ti'] == ti), why='声に出す所 %s' % ti)
    def shot(s, nme):
        if SHOTS: s.g.wait_for_timeout(80); s.g.screenshot(path=os.path.join(SHOTS, nme + '.png'))
    def silent(s, v=1): s.g.evaluate("v=>__T.ev('PREF.silent='+v)", v)
    def close(s): chk('画面のエラーが0', not s.st()['errs'], s.st()['errs']); s.ctx.close()
NM = ['Jun', 'Tokyo', 'King']
def spoken(c): return ' '.join(w for w in re.sub(r"[.,!?]", '', c).split() if w not in NM)
def run_lines(p, wrong=None):
    """1文ずつ声に出す所を最後まで。wrong={文に入っている語: [聞こえた言葉…]} を先に言う。返り=[(文, 聞き直しに出た語…)]"""
    out = []; last = -1; at = -99; key = None
    for i in range(500):
        x = p.st()
        if x['pick'] and D.SAY['save'] in x['msg']: return out
        if x['end'] or not x['id']: return out
        if x['id'] == 'self_meet' and x['pick'] and x['pick']['rec'] and x['ti'] != last:
            last = x['ti']; out.append((x['pick']['rows'][0], x['msg'])); p.say(x['pick']['rows'][0])
        elif x['cue'] and x['ph'] in ('cue', 'retry') and x['live'] and not p.g.evaluate('__say.length'):
            k = (x['ti'], x['word'], len(x['tts'])); old = k == key and i - at < 45; w = [v for a, v in (wrong or {}).items() if a in x['cue'].lower()]; w = w[0] if w else []   # 聞き取りのあと少し待って判定する(本編の決まり)ので、同じ所で続けて言わない
            if not old:
                if x['ti'] != last: last = x['ti']; k0 = 0; out.append((x['cue'], x['msg']))
                elif x['word'] and k != key: out[-1] += ('?' + x['word'],)
                p.say(w[k0] if k0 < len(w) else x['word'] or spoken(x['cue'])); k0 += 1; key = k; at = i
        p.g.clock.run_for(120)
    raise AssertionError('終わらない ' + json.dumps(p.st(), ensure_ascii=False)[:500])
NOTE = {'v': 1, 'at': 1, 'l': [{'k': 'name', 'e': 'x', 'n': 'Jun'}, {'k': 'from', 'e': "I'm from *Japan*."}, {'k': 'live', 'e': 'I *live* in *Tokyo*.', 'n': 'Tokyo'}, {'k': 'job', 'e': '<img src=x onerror=alert(1)>'}, {'k': 'pet', 'e': 'I *have* a *dog*.'}, {'k': 'trip', 'e': 'I *like* *traveling*.'}, {'k': 'last', 'e': "*Let's* be *friends*."}]}
setnote = "n=>__T.ev('localStorage').setItem('kanpe-note-v1',n)"

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # --- 聞き分け(画面を動かさない) ---
    p = P(br); out0 = len(outside)
    m = p.g.evaluate("""()=>{var L=SELFI.D().topics,f=function(t,any){var r=SELFI.menu(t,L,any);return r===undefined?'?':r==='done'?r:r.t.map(function(k){return k+(r.det[k]?':'+(r.det[k].j):'')}).join(' ')};
      return ['名前','犬のこと','名前と犬','東京に住んでる','旅行が好き','趣味は料理です','動画の仕事をしてます','えっと、仕事のこと','千葉です','日本出身です','猫が好き','犬がいないけど好き','うーん','これでいい'].map(function(t){return f(t,1)}).concat(f('これでいい',0))}""")
    want = ['name', 'pet:犬がいる', 'name pet', 'live:東京', 'trip:旅行が好き', 'hobby:料理', 'job:動画・SNS', 'job', 'live:千葉', 'live', 'pet:動物が好き', 'pet:犬が好き', '?', 'done', '?']
    ok = [a.split(':')[0].split() == b.split(':')[0].split() if b in ('pet:犬がいる', 'name pet') else a == b for a, b in zip(m, want)]
    chk('話題の聞き分け: 1回の声でいくつでも・中身まで言えばそれも決まる・分からない時は決めない(%d例)' % len(want), all(ok), list(zip(m, want)))
    v = p.g.evaluate("""()=>{var out=[];SELFI.D().topics.forEach(function(t){(t.opts||[]).forEach(function(o){var b=SELFI.best(t.opts,SELFI.clean(o.j),true);if(!b||b.j!==o.j)out.push(t.k+':'+o.j+'→'+(b&&b.j))})});SELFI.D().places.forEach(function(o){var b=SELFI.best(SELFI.D().places,SELFI.clean(o.j),true);if(!b||b.j!==o.j)out.push('live:'+o.j+'→'+(b&&b.j))});return out}""")
    nopt = sum(len(t.get('opts', [])) for t in D.TOPICS) + len(D.PLACES)
    chk('画面の文字をそのまま読めば、必ずその選択肢になる(%d個)' % nopt, not v, v)
    v = p.g.evaluate("()=>['ジュンです','純','じゅんって呼んで','King','まさひこ','ミチコがいい','リョウタ','田中太郎','あ'].map(function(t){var r=SELFI.nameOf(t);return r?r.n+r.ok:'-'})")
    chk('名前: 表の名前はそのまま、ほかはローマ字にして1度確かめる、読めない漢字は決めない', v == ['Jun1', 'Jun1', 'Jun1', 'King1', 'Masahiko0', 'Michiko0', 'Ryota0', '-', '-'], v)
    v = p.g.evaluate("()=>['うん、書いといて','書いておく','やめておく','いらない','作りなおす','はい、やめておく','えっと'].map(function(t){return SELFI.keepOf(t)||'?'})")
    chk('ノートに書くか: どちらともとれる時は決めない', v == ['yes', 'yes', 'no', 'no', 'new', '?', '?'], v)

    # --- 部屋: 声だけで通す ---
    p.start('room'); x = p.until(lambda s: s['msg'] == D.OPEN); p.shot('room-open')
    chk('部屋: 始まりはルルの日本語の一言。声は出さない(文字だけ)', x['who'] == 'Lulu' and x['tts'] == [], x)
    x = p.pick(); p.shot('room-menu'); chk('部屋: 選ぶ所は日本語・声で聞く(ja-JP)・指では選べない形', [r for r in x['pick']['rows'] if r in [t['ja'] for t in D.TOPICS]] and not x['pick']['f'] and p.g.evaluate('__langs') == ['ja-JP'], x)
    p.tap(x['pick']['rows'][0]); p.g.clock.run_for(1500); chk('声で選ぶ時は、押しても決まらない', p.st()['msg'] == D.OPEN)
    p.say('名前と犬と東京に住んでる'); x = p.pick(T['name']['ask']); p.shot('room-name'); p.say('ジュン')
    x = p.pick(T['pet']['ask']) if p.until(lambda s: T['pet']['ask'] in s['msg'] or s['msg'] in D.SAY['more'])['msg'].startswith(T['pet']['ask'][:4]) else p.st()
    if x['pick']: p.say('うん、いるよ')
    x = p.pick(D.SAY['more']); p.shot('room-more'); chk('選び終えた話題は、次の▶に出ない・「これでいい」が出る', x['pick']['rows'][0] == D.ROW['done'] and not {'名前', '犬', '出身・住んでいる所'} & set(x['pick']['rows']), x['pick'])
    p.say('うーん', 'これでいい'); x = p.cue(0); p.shot('room-cue')
    want = ["Hello, I'm Jun.", "I'm from Japan.", 'I live in Tokyo.', 'I have a dog.']
    chk('選んだ内容が、型の英文になる', x['L'] == want, x['L'])
    out = run_lines(p, {'live': ['i leave in'], 'dog': ['i have a dock', 'dock', 'duck']}); a = p.st()
    chk('名前と町の名前は、言わなくても進む(判定しない)', out[0][0] == want[0] and len(out[0]) == 2, out)
    chk('伝わらなかった語だけ聞き直す(live の1語だけ・文は言い直さない)', out[2][2:] == ('?live',), out)
    chk('同じ語が2回伝わらなければ、ルルが代わりに言って次へ', a['tts'].count('I have a dog.') == 1 and a['tts'].count('dog?') == 2, a['tts'])
    chk('声に出す所の聞き取りは英語・ルルの声は英語だけ', not [t for t in a['tts'] if re.search('[ぁ-んァ-ヶ一-龥]', t)] and set(p.g.evaluate('__langs')) == {'ja-JP', 'en-US'}, (a['tts'], p.g.evaluate('__langs')))
    x = p.pick(D.SAY['save']); p.shot('room-save'); chk('選ぶまでは、ノートに何も残っていない', not x['note'], x['note'])
    p.say('うん、書いといて'); p.until(lambda s: s['ov']); p.g.clock.run_for(2200); p.shot('room-note'); x = p.until(lambda s: s['end'])
    L = json.loads(x['note'])['l']; chk('「書いておく」で、文がノートに残る(スマホの中だけ)', [pl(i['e']) for i in L] == want and x['ov'] == 0 and x['end'] == 1, x['note'])
    log = p.g.evaluate("()=>{var o='';for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i).replace(/^chk1:/,'');if(!/note-v1/.test(k))o+=k+'='+localStorage.getItem(k)+'\\n'}return o}")
    chk('ほかの記録に、選んだ名前・町・文が残らない(言えなかった語だけ)', not re.search(r"\bJun\b|Tokyo|I have a|I live", log) and '"live"' in log, (re.findall(r".{0,40}(?:Jun\b|Tokyo|I have a|I live).{0,40}", log)[:4], [l[:200] for l in log.split('\n') if 'pron' in l]))

    # --- 見返す・消す・開き直す ---
    p.open(); x = p.g.evaluate("()=>SELFI.note().map(function(x){return x.e.replace(/\\*/g,'')})"); chk('開き直しても、ノートは残っている', x == want, x)
    p.g.evaluate("()=>PKMAP.menu([])"); p.g.clock.run_for(300); p.shot('pocket'); v = p.g.evaluate("()=>[].filter.call(document.querySelectorAll('button'),function(b){return b.textContent.indexOf('キングのリュック')>=0}).length"); chk('🎒の画面に「キングのリュック」が1行だけ増える', v == 1, v)
    p.g.evaluate("()=>{[].filter.call(document.querySelectorAll('button'),function(b){return b.textContent.indexOf('キングのリュック')>=0})[0].click()}"); p.g.clock.run_for(300); p.shot('look'); v = p.g.evaluate("()=>[].map.call(document.querySelectorAll('#sfLook .sfnote button'),function(b){return b.textContent})"); chk('ノートを開くと、作った英文が並ぶ', v == want, v)
    p.g.evaluate("()=>{__tts.length=0;document.querySelectorAll('#sfLook .sfnote button')[3].click()}"); p.g.clock.run_for(1500); chk('文を押すと、その文の声が1回', p.st()['tts'] == ['I have a dog.'], p.st()['tts'])
    B = "t=>{[].filter.call(document.querySelectorAll('#sfLook .pkmbs button'),function(b){return b.textContent===t})[0].click()}"
    p.g.evaluate(B, 'このページを消す'); a = p.st()['note']; p.g.evaluate(B, 'やめる'); b = p.st()['note']; p.g.evaluate(B, 'このページを消す'); p.g.evaluate(B, '消す'); chk('消す前に1度聞く・「やめる」なら残る・「消す」で消える', a and b and not p.st()['note'] and p.g.evaluate("()=>!document.querySelector('#sfLook')"))
    p.g.evaluate("()=>PKMAP.menu([])"); v = p.g.evaluate("()=>document.body.innerText.indexOf('キングのリュック')"); chk('ノートが無い時は、🎒の画面に何も足さない', v < 0, v); p.g.evaluate("()=>PKMAP.close&&PKMAP.close()")

    # --- やめておく・作りなおす・このまま言ってみる ---
    p.start('room'); p.pick(); p.say('旅行が好き'); p.pick(D.SAY['more']); p.say('これでいい'); out = run_lines(p); p.pick(D.SAY['save']); p.say('やめておく'); x = p.until(lambda s: s['end']); chk('「やめておく」なら、何も残らない', [o[0] for o in out] == ['I like traveling.'] and not x['note'], (out, x['note']))
    p.g.evaluate(setnote, json.dumps(NOTE)); old = p.g.evaluate("()=>JSON.stringify(SELFI.note())")
    p.start('room'); x = p.pick(D.SAY['redo']); p.shot('room-redo'); chk('ノートがある時は「このまま言ってみる」「作りなおす」', x['pick']['rows'] == [D.ROW['same'], D.ROW['remake']], x['pick'])
    p.say('このまま言ってみる'); out = run_lines(p); x = p.st(); chk('このまま: ノートの文を言って終わる・もう1度は聞かない・ノートは変わらない', len(out) == 6 and x['end'] == 1 and p.g.evaluate("()=>JSON.stringify(SELFI.note())") == old, (out, x['end']))
    p.start('room'); p.pick(D.SAY['redo']); p.say('作りなおす'); p.pick(D.OPEN); p.say('趣味は料理'); p.pick(D.SAY['more']); p.say('これでいい'); run_lines(p); p.pick(D.SAY['save']); p.say('やめておく'); p.until(lambda s: s['end']); a = p.g.evaluate("()=>JSON.stringify(SELFI.note())")
    p.start('room'); p.pick(D.SAY['redo']); p.say('作りなおす'); p.pick(D.OPEN); p.say('趣味は料理'); p.pick(D.SAY['more']); p.say('これでいい'); run_lines(p); p.pick(D.SAY['save']); p.say('書いておく'); p.until(lambda s: s['end']); b = p.g.evaluate("()=>SELFI.note().map(function(x){return x.e})")
    chk('作りなおす: やめれば前のノートのまま・書けば入れかわる', a == old and b == ['I like *cooking*.'], (a, b))
    p.close()

    # --- 全部の話題・選択肢の画面が収まるか(3つの画面の大きさ) ---
    for w, h in ((360, 640), (390, 844), (412, 915)):
        p = P(br, w=w, h=h); p.start('room'); x = p.pick(); F = "()=>{var b=[].map.call(document.querySelectorAll('#panel .dq'),function(e){var r=e.getBoundingClientRect();return [r.top,r.bottom,r.left,r.right]}),m=document.querySelector('#msg').getBoundingClientRect(),f=document.querySelector('#micFab'),q=f&&f.getBoundingClientRect();return {b:b,m:m.bottom,h:innerHeight,w:innerWidth,f:q&&q.width?[q.top,q.left,q.right]:null,sw:document.documentElement.scrollWidth}}"
        r = []; p.g.clock.run_for(3000); r.append(p.g.evaluate(F)); p.say('仕事のこと'); p.pick(T['job']['ask']); p.g.clock.run_for(2500); r.append(p.g.evaluate(F)); p.shot('size-%d' % w)
        ok = all(q['b'] and all(b[1] <= q['h'] and b[2] >= 0 and b[3] <= q['w'] for b in q['b']) and all(q['b'][i][1] <= q['b'][i + 1][0] + 1 for i in range(len(q['b']) - 1)) and q['sw'] <= q['w'] and (not q['f'] or q['b'][-1][1] <= q['f'][0] + 1) for q in r)
        chk('%dx%d: ▶が画面に収まり、マイクと重ならない(%d行・%d行)' % (w, h, len(r[0]['b']), len(r[1]['b'])), ok, r)
        x = p.st()
        if D.ROW['more'] in x['pick']['rows']:
            p.say('ほかの答え'); p.g.clock.run_for(1200); y = p.pick(); chk('%dx%d: 「ほかの答え」でめくれる' % (w, h), y['pick']['rows'][0] != x['pick']['rows'][0], y['pick'])
        p.say('いまは休み中'); x = p.pick(D.SAY['more']); chk('%dx%d: 画面に出ていない答えも、声で選べる' % (w, h), True); p.ctx.close()

    # --- 話せないモード・マイクが使えない・3回合わない ---
    p = P(br); p.silent(); p.start('room'); x = p.pick(); p.shot('silent-menu'); chk('話せないモード: 指で選ぶ・マイクは開かない', x['pick']['f'] and x['sr'] == 0, x)
    p.tap('旅行'); x = p.pick(T['trip']['ask']); p.tap('世界を一周中'); x = p.pick(D.SAY['more']); p.tap(D.ROW['done']); x = p.until(lambda s: s['cue']); p.shot('silent-cue'); sr = x['sr']
    for _ in range(200):
        x = p.st()
        if x['pick'] or x['end']: break
        p.g.evaluate("()=>{var n=[].filter.call(document.querySelectorAll('#panel .cue .w'),function(e){return !e.classList.contains('on')})[0];if(!n)return;var b=[].filter.call(document.querySelectorAll('.wchip'),function(e){return e.textContent===n.textContent&&!e.disabled&&e.offsetParent})[0];if(b)b.click()}"); p.g.clock.run_for(300)   # 本編の話せないモードと同じ: 語を順に押す
    chk('話せないモード: 声を出さずに、ノートの所まで行ける(マイク0回)', x['pick'] and D.SAY['save'] in x['msg'] and x['sr'] == 0 and x['tts'].count("I'm traveling around the world.") <= 1, x); p.tap(D.ROW['keep']); x = p.until(lambda s: s['end']); chk('話せないモード: 指で「書いておく」', "around" in (x['note'] or ''), x['note']); p.close()
    p = P(br); p.start('room'); p.pick(); p.say('DENY'); x = p.until(lambda s: s['pick'] and s['pick']['f']); chk('マイクが使えない時は、指で選べる', x['live'] == 0 and x['pick']['rows'], x); p.tap('旅行'); p.until(lambda s: T['trip']['ask'] in s['msg']); p.g.evaluate("()=>__T.ev('showMap()')"); p.g.clock.run_for(1000)
    p.start('room'); p.pick(); p.say('うーん'); p.until(lambda s: s['msg'] == D.SAY['again']); p.pick(D.OPEN); p.say('ええと', 'なんだろう'); x = p.until(lambda s: s['pick'] and s['pick']['f']); chk('聞き取れない時は一言聞き直し、3回目だけ指でも選べる', x['pick']['rows'], x)
    # --- 途中で離れる・裏へ回す ---
    p.g.evaluate("()=>__T.ev('showMap()')"); p.g.clock.run_for(1200); x = p.st(); chk('途中で離れる: マイクも紙も片づき、何も残らない', x['live'] == 0 and x['ov'] == 0 and not x['id'] and not x['note'] and not x['end'], x)
    p.start('room'); p.pick(); H = "h=>{Object.defineProperty(document,'hidden',{value:h,configurable:true});document.dispatchEvent(new Event('visibilitychange'))}"; p.g.evaluate(H, True); p.g.clock.run_for(3000); a = p.st()['live']; p.g.evaluate(H, False); x = p.pick(); chk('裏へ回すとマイクを閉じ、戻るとまた聞く', a == 0 and x['live'] == 1, (a, x['live']))
    p.g.evaluate("()=>{__T.ev('showMap()')}"); p.g.clock.run_for(600); v = p.g.evaluate("()=>__T.ev(\"[analyze('I live in Tokyo'.split(' '),'i leave in tokyo').okN,typeof clarCheck,SELFI.on()].join()\")"); chk('場面の外では、本編の判定は元のまま', v == '3,function,false', v)
    p.close()

    # --- 次の国: ノートの自己紹介を使う ---
    p = P(br, '/tour/doha/index.html'); p.g.evaluate(setnote, json.dumps(NOTE)); v = p.g.evaluate("()=>SELFI.note().map(function(x){return x.k+x.e})"); chk('ノートの、表に無い文(壊れた記録・よその文字)は使わない', len(v) == 6 and not [i for i in v if '<' in i], v)
    p.start('meet'); x = p.cue(0); p.shot('meet-0'); chk('次の国: 相手が聞いて、ノートの文がそのままカンペに出る', x['who'] == 'Khalid' and x['cue'] == "Hello, I'm Jun." and T['name']['q'] in x['msg'], x)
    out = run_lines(p, {'dog': ['i have a dock'], 'traveling': ['i like']}); x = p.st(); q = [o[0] for o in out]
    chk('次の国: ノートの話題を全部聞かれる', [c for c in ["Hello, I'm Jun.", "I'm from Japan.", 'I live in Tokyo.', 'I have a dog.', 'I like traveling.', "Let's be friends."] if c not in q] == [], out)
    chk('次の国: 作っていない話題も1つだけ聞かれ、英文を選べる', len(out) == 7, out)
    w = {o[0]: o[2:] for o in out}; chk('次の国: 伝わらなかった語だけ、相手が聞き直す', w['I have a dog.'] == ('?dog',) and w['I like traveling.'] == ('?traveling',) and not [o for o in out if len(o) > 3], out)
    t = x['tts']; chk('次の国: 相手の文は1度ずつ・返しがある・最後まで行く', x['end'] == 1 and T['pet']['opts'][0][3] in t and t.count(T['trip']['q']) == 1 and t[-1] == D.BYE and 'Good... no' not in t, t)
    p.g.evaluate("()=>SELFI.clear()"); p.start('meet'); out = run_lines(p); x = p.st(); chk('ノートが空でも、短い英文を声で選んで最後まで行ける', x['end'] == 1 and 4 <= len(out) <= 6 and not x['note'], (out, x['end']))
    p.silent(); p.start('meet'); x = p.pick(); sr = x['sr']; p.tap(x['pick']['rows'][0]); p.g.clock.run_for(4000); chk('次の国・話せないモード: 指で選べる(マイク0回)', x['pick']['f'] and p.st()['sr'] == 0 and p.st()['ph'] != '', x)
    p.close(); br.close()
rel = [u for u in outside if 'workers.dev' in u and not u.endswith('/token')]
print('外へ出ようとした通信(全部止めた): %d本 / 中継の会話・声の実呼び出し: 0回' % len(outside)); chk('この2つの場面から、中継へは1回も出ない(ページを開いた時の本編の合言葉取りは別に止めている)', not rel, rel)
print('\n%d項目 / 失敗 %d' % (n, len(bad))); srv.shutdown()
sys.exit(1 if bad else 0)

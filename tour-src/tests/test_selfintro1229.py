# -*- coding: utf-8 -*-
"""2026-12-29 ホテルの部屋でルルと自己紹介を作る → キングのノート → 次の国で使う(tour-src/selfintro1229.js・試作2)。実ブラウザ(390px)で通す。
  見る所: 日本語で自由に話す(1つずつ選ばせない) / 英語にする役から返った文を確かめて使う / 名前は送る前に置きかえる / 伝わらない語だけ聞き直す / 選んだ時だけノートに残る / 次の国で全部使える
  英語にする役は作り物(selfintro1229_mock.js。AIではない)。音声認識・読み上げも作り物で、実機のマイク・音は確かめられない。外への通信は全部止め、中継へ出ようとした回数も数える(この2つの場面からは0回)。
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
MOCK = rd('tour-src/selfintro1229_mock.js')
chk('英語にする役の作り物は、どのページにも入っていない・外へつながない', not [p for p in PAGES + ['index.html'] if 'SFMOCK' in rd(p)] and not re.search(r'fetch\(|XMLHttp|WebSocket|sendBeacon|https?://|import\(', MOCK))
chk('本編のページでは、英語にする役はまだ空(AIにつないでいない)', 'self.tr=null' in JS)
words = [w for w in D.words() if not D.js()['ipa'].get(w)]
skip = {w for x in D.PLACES for w in re.findall('[a-z]+', x[1].lower()) if '*' not in x[1]} | {'lulu', 'khalid'}
chk('聞き直しで出す語に、発音記号が全部ある(表の文)', not [w for w in words if w not in skip], [w for w in words if w not in skip])
shown = json.dumps([D.OPEN, D.HINT, D.SAY, list(D.ROW.values()), D.LANG, D.MORE, D.LEADS, D.GOON, D.REP, D.FARQ, [[t['lead'], t['q']] + [[o[2], o[3]] for o in t.get('opts', [])] for t in D.TOPICS]], ensure_ascii=False)
chk('画面に出さない言葉がない', not re.search('復習|テスト|測定|レッスン|AI|勉強|正解|点数|診断|レベル', shown), re.findall('復習|テスト|測定|レッスン|AI|勉強|正解', shown))
chk('はじめの一言は、キングの文のまま', D.OPEN == '世界の人と友達になれるように、自己紹介できるようになろうよ。キング、どんな自己紹介したい？日本語でいいよ')
line1 = [t['lead'] for t in D.TOPICS] + D.LEADS + [D.LANG['lead'], D.MORE['lead'], D.FROM['lead']]; chk('ルルの一言と、相手のうながしは、同じものが2つない', len(set(line1)) == len(line1) and len(set(D.GOON)) == len(D.GOON) >= 5)
rep = [o[3] for t in D.TOPICS for o in t.get('opts', [])] + [o[1] for t in D.TOPICS for o in t.get('no', [])] + sum(D.REP.values(), [])
chk('相手の返しは英語だけ・英語の上達はほめない', not [r for r in rep if re.search('[ぁ-んァ-ヶ一-龥]|your English|pronunciation|accent', r)])
dup = [r for r in set(rep) if rep.count(r) > 1]
chk('相手の返しは、ほぼ全部違う(同じなのは、よろしく・友達・練習中・犬が好き だけ)', len(dup) <= 4, dup)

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
  me.t=setInterval(function(){if(!me.on){clearInterval(me.t);return}if(!window.__say.length)return;clearInterval(me.t);var s=window.__say.shift();if(s&&s.part){var q=[{transcript:s.part}];q.isFinal=false;me.onresult({resultIndex:0,results:[q]});return}if(s&&s.many){me.onresult({resultIndex:0,results:s.many.map(function(t){var q=[{transcript:t}];q.isFinal=true;return q})});if(!s.stay)setTimeout(function(){me.fin()},30);return}if(s==='DENY'){if(me.onerror)me.onerror({error:'not-allowed'})}else if(s){var o=[{transcript:s,confidence:.9}];o.isFinal=true;if(me.onresult)me.onresult({resultIndex:0,results:[o]})}setTimeout(function(){me.fin()},30)},50)};
 R.prototype.fin=function(){if(!this.on)return;this.on=0;window.__srlive--;if(this.onend)this.onend({})};R.prototype.stop=R.prototype.fin;R.prototype.abort=function(){var me=this;if(me.on)setTimeout(function(){me.fin()},5)};
 window.SpeechRecognition=R;window.webkitSpeechRecognition=R})();
"""
STATE = r"""()=>{var s=SELFI.state()||{},c=document.querySelector('#panel .cue');return {id:s.id||'',ph:s.ph||'',ti:s.ti==null?-1:s.ti,n:s.n||0,pick:s.pick||null,word:s.word||'',L:s.L||[],msg:document.querySelector('#msgText').textContent,who:document.querySelector('#who').textContent,
 paper:[].map.call(document.querySelectorAll('.sfpaper b'),function(x){return x.textContent}),left:(document.querySelector('.sfleft')||{}).textContent||'',box:(document.querySelector('.sfhear')||{}).textContent||'',trn:window.__trn||0,trt:window.__trt||'',cue:[].map.call(document.querySelectorAll('#panel .cue .w'),function(x){return x.textContent}).join(' '),panel:document.querySelector('#panel').textContent,ov:document.querySelectorAll('.sfov').length,live:window.__srlive,sr:window.__sr,tts:window.__tts,errs:window.__errs,end:window.__end||0,note:localStorage.getItem('chk1:kanpe-note-v1')||localStorage.getItem('kanpe-note-v1'),card:(document.querySelector('.clw244')||{}).textContent||''}}"""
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
        s.g.goto(BASE + s.path + '?ev=off&check=1'); s.g.wait_for_function('!!window.__T&&!!window.SELFI'); s.g.wait_for_timeout(300); s.g.evaluate(MOCK); s.t0 = getattr(s, 't0', 1767000600000) + 600000; s.g.clock.pause_at(s.t0)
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
    def free(s, msg=None): return s.until(lambda x: x['pick'] and x['pick']['free'] and (x['pick']['rec'] or x['pick']['f']) and (msg is None or msg in x['msg']), why='話す所 %s' % msg)
    def talk(s, t, msg=None): s.free(msg); s.say(t); return s.until(lambda x: not x['pick'] or not x['pick']['free'], 12000, '英語にする')
    def made(s): return s.until(lambda x: x['paper'] and x['pick'] and x['pick']['rows'] and (x['pick']['rec'] or x['pick']['f']), why='できた紙')
    def typ(s, t): s.g.fill('.sfta', t); s.g.evaluate("()=>document.querySelector('#panel .sfrow .btn.sub').click()")
    def tap(s, t): s.g.evaluate("t=>{var b=[].filter.call(document.querySelectorAll('#panel .dq'),function(x){return x.textContent.replace('▶','')===t})[0];if(!b)throw Error('ない: '+t);b.click()}", t)
    def cue(s, ti=None): return s.until(lambda x: x['cue'] and x['ph'] in ('cue', 'retry') and x['live'] > 0 and (ti is None or x['ti'] == ti), why='声に出す所 %s' % ti)
    def shot(s, nme):
        if SHOTS: s.g.wait_for_timeout(80); s.g.screenshot(path=os.path.join(SHOTS, nme + '.png'))
    def silent(s, v=1): s.g.evaluate("v=>__T.ev('PREF.silent='+v)", v)
    def close(s): chk('画面のエラーが0', not s.st()['errs'], s.st()['errs']); s.ctx.close()
NM = ['Jun', 'Tokyo', 'King', 'Osaka', 'Paris', 'Pochi']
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
TALK = 'えっと名前はジュンです東京に住んでいます犬を2匹飼っています趣味は音楽と映画です友達になりましょう'
WANT = ["Hello, I'm Jun.", 'I live in Tokyo.', 'I have two dogs.', 'I love music and movies.', "Let's be friends."]
NOTE = {'v': 1, 'at': 1, 'l': [{'k': 'name', 'e': "*Hello*, I'm *Jun*.", 'n': 'Jun'}, {'k': 'from', 'e': "I'm from *Japan*."}, {'k': 'live', 'e': 'I *live* in *Tokyo*.', 'n': 'Tokyo'}, {'k': 'job', 'e': '<img src=x onerror=alert(1)>'}, {'k': 'pet', 'e': 'I *have* a *dog*.'}, {'k': 'trip', 'e': 'I *like* *traveling*.'}, {'k': 'last', 'e': "*Let's* be *friends*."}]}
setnote = "n=>__T.ev('localStorage').setItem('kanpe-note-v1',n)"

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # --- 画面を動かさない確かめ: 名前の置きかえ・英文の確かめ・話題の決め方 ---
    p = P(br); out0 = len(outside)
    v = p.g.evaluate("""()=>['名前はキングです東京に住んでいます','えっと、はじめまして、鈴木健です','私は田中太郎と申します','ジュンって呼んで','僕の名前は龍之介です。サッカーが好き','犬の名前はポチです','私は会社員です','東京に住んでいます','マサヒコと言います'].map(function(t){var h=SELFI.hide(t);return h.t+'/'+h.n+'/'+h.raw})""")
    chk('名前は、頼む前に NAME に置きかわる(読めない漢字は聞き返す・犬の名前と仕事はそのまま)', [x.split('/')[1:] for x in v] == [['King', ''], ['Ken', ''], ['Taro', ''], ['Jun', ''], ['', '龍之介'], ['', ''], ['', ''], ['', ''], ['Masahiko', '']]
        and v[5:8] == ['犬の名前はポチです//', '私は会社員です//', '東京に住んでいます//'] and all('NAME' in x for i, x in enumerate(v) if i not in (5, 6, 7)) and not re.search('キング|鈴木|健|田中|太郎|ジュン|龍|マサヒコ', ''.join(x.split('/')[0] for x in v)), v)
    v = p.g.evaluate("()=>['ジュンです','純','じゅんって呼んで','King','まさひこ','ミチコがいい','リョウタ','田中太郎','鈴木','龍之介','あ'].map(function(t){var r=SELFI.nameOf(t);return r?r.n+r.ok:'-'})")
    chk('名前: 表の名前と名字はそのまま、ほかはローマ字、読めない漢字は決めない', v == ['Jun1', 'Jun1', 'Jun1', 'King1', 'Masahiko0', 'Michiko0', 'Ryota0', 'Taro1', 'Suzuki1', '-', '-'], v)
    v = p.g.evaluate("""()=>['I like tea','<img src=x onerror=alert(1)>','見て I like tea.','Go to www.evil.com now.','Call 09012345678 please.','"I like tea."','I '+Array(40).join('very ')+'like tea.','Visit evil.com.','ok','','{"a":1}','I’m Jun.'].map(SELFI.line).concat(SELFI.line(null),SELFI.line({}))""")
    chk('返ってきた英文の確かめ: 英字と決まった記号の短い1文だけを使う(14例)', v == ['I like tea.', '', '', '', '', 'I like tea.', '', '', 'Ok.', '', '', "I'm Jun.", '', ''], v)
    K = {"Hello, I'm Jun.": 'name', "I'm from Osaka, Japan.": 'from', 'I live in Tokyo.': 'live', 'I live near the sea.': 'live', 'I live with my wife.': 'more', "I'm fifty years old.": 'more', 'I love ramen.': 'hobby', 'I drink coffee every morning.': 'hobby', 'I make videos for work.': 'job', "I'm a nurse.": 'job', 'I have two dogs.': 'pet', "My dog's name is Pochi.": 'pet', 'I want to go to Paris.': 'trip', 'My dream is to travel around the world.': 'trip', "I'm learning English.": 'lang', 'Please speak slowly.': 'lang', 'Nice to meet you.': 'last', "Let's be friends.": 'last', "I'm Japanese.": 'more'}
    v = p.g.evaluate("a=>a.map(SELFI.kind)", list(K)); chk('英文から話題が決まる(%d例)' % len(K), v == list(K.values()), [x for x in zip(K, v) if K[x[0]] != x[1]])
    v = p.g.evaluate("()=>{var a=[],T=SELFI.D().topics;T.forEach(function(t){t.opts.forEach(function(o){var m=SELFI.mark(o.e.replace(/\\*/g,''));if(!/\\*/.test(m)||m.split('*').length%2===0||m.replace(/\\*/g,'')!==o.e.replace(/\\*/g,''))a.push(m)})});return a}"); chk('強く言う語の印: どの文にも付き、文は変わらない', not v, v)
    v = p.g.evaluate("()=>['うん、書いといて','書いておく','やめておく','いらない','話しなおす','はい、やめておく','えっと'].map(function(t){return SELFI.keepOf(t)||'?'}).concat(['これでいい','うん、いいよ','もう少し話す','話しなおす','違う','えっと'].map(function(t){return SELFI.okOf(t)||'?'}))")
    chk('声で決める所: どちらともとれる時は決めない', v == ['yes', 'yes', 'no', 'no', 'new', '?', '?', 'ok', 'ok', 'add', 'new', 'new', '?'], v)

    # --- 部屋: 日本語で自由に話す ---
    p.start('room'); x = p.until(lambda s: s['msg'] == D.OPEN); p.shot('room-open')
    chk('部屋: 始まりはルルの日本語の一言。声は出さない(文字だけ)', x['who'] == 'Lulu' and x['tts'] == [], x)
    x = p.free(); p.shot('room-free'); chk('部屋: 選択肢は出ない。日本語でそのまま話す(ja-JP)', not x['pick']['rows'] and not p.g.evaluate("()=>document.querySelectorAll('#panel .dq').length") and p.g.evaluate('__langs') == ['ja-JP'] and x['box'] == D.HINT, x)
    p.say({'part': '名前はジュンです東京に'}); x = p.until(lambda s: 'ジュン' in s['box']); chk('話している途中の言葉が、そのまま見える・まだ英語にしない', x['trn'] == 0 and x['pick']['free'], x)
    p.g.evaluate("()=>__cur.fin()"); x = p.until(lambda s: s['live'] == 1 and s['sr'] == 2); chk('聞き取りが途中で切れても、話した言葉を残して続ける', x['box'] == '名前はジュンです東京に', x['box'])
    p.say({'many': ['住んでいます', '住んでいます犬を2匹飼っています', '趣味は音楽と映画です'], 'stay': 1}); x = p.until(lambda s: '映画' in s['box']); chk('端末が前の言葉を重ねて返しても、2回にならない', x['box'] == '名前はジュンです東京に住んでいます犬を2匹飼っています趣味は音楽と映画です', x['box'])
    p.g.clock.run_for(2500); a = p.st(); chk('考えて少しだまっても、すぐには終わらない(4秒待つ)', a['pick'] and a['pick']['free'] and a['trn'] == 0, a); p.shot('room-heard')
    x = p.until(lambda s: s['trn'] == 1); chk('頼む文に、名前は入っていない', 'NAME' in x['trt'] and 'ジュン' not in x['trt'], x['trt']); p.shot('room-think')
    x = p.made(); p.shot('room-made'); chk('話した日本語が、短い英文になって1枚の紙に出る', x['paper'] == WANT[:4] and x['L'] == x['paper'], x['paper'])
    v = p.g.evaluate("()=>[].map.call(document.querySelectorAll('.sfpaper .sfl span'),function(e){return e.textContent})"); chk('英文の下に、自分が話した日本語が小さく出る(名前は、話したまま)', v[0] == '名前はジュンです' and v[2] == '犬を2匹飼っています', v)
    chk('「まちがえることがあります」が小さく出る・AIとは書かない', D.SAY['may'] in x['panel'] and 'AI' not in x['panel'], x['panel'])
    p.say('もう少し話す'); p.talk('友達になりましょう以上です', D.SAY['more']); x = p.made(); chk('「もう少し話す」: 前の文に足される', x['paper'] == WANT and x['trn'] == 2, x['paper'])
    p.say('うーん', 'これでいい'); x = p.cue(0); p.shot('room-cue'); chk('「これでいい」で、1文ずつ声に出す', x['L'] == WANT and x['n'] == 5, x['L'])
    out = run_lines(p, {'live': ['i leave in'], 'dogs': ['i have two docks', 'docks', 'ducks']}); a = p.st()
    chk('名前と町の名前は、言わなくても進む(判定しない)', out[0][0] == WANT[0] and len(out[0]) == 2, out)
    chk('伝わらなかった語だけ聞き直す(live の1語だけ・文は言い直さない)', out[1][2:] == ('?live',), out)
    chk('同じ語が2回伝わらなければ、ルルが代わりに言って次へ', a['tts'].count('I have two dogs.') == 1 and a['tts'].count('dogs?') == 2, a['tts'])
    chk('ルルの前置きは、1文ごとに違う', len({o[1] for o in out}) == len(out), out)
    chk('声に出す所の聞き取りは英語・ルルの声は英語だけ', not [t for t in a['tts'] if re.search('[ぁ-んァ-ヶ一-龥]', t)] and set(p.g.evaluate('__langs')) == {'ja-JP', 'en-US'}, (a['tts'], p.g.evaluate('__langs')))
    x = p.pick(D.SAY['save']); p.shot('room-save'); chk('選ぶまでは、ノートに何も残っていない', not x['note'], x['note'])
    p.say('うん、書いといて'); p.until(lambda s: s['ov']); p.g.clock.run_for(2600); p.shot('room-note'); x = p.until(lambda s: s['end'])
    L = json.loads(x['note'])['l']; chk('「書いておく」で、英文だけがノートに残る(スマホの中だけ・話した日本語は残さない)', [i['e'] for i in L] == WANT and not re.search('[ぁ-んァ-ヶ一-龥]', x['note']) and x['ov'] == 0 and x['end'] == 1, x['note'])
    log = p.g.evaluate("()=>{var o='';for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i).replace(/^chk1:/,'');if(!/note-v1/.test(k))o+=k+'='+localStorage.getItem(k)+'\\n'}return o}")
    chk('ほかの記録に、話した言葉・名前・町・文が残らない(言えなかった語だけ)', not re.search(r"\bJun\b|ジュン|住んで|Tokyo|I have two|I live", log) and '"live"' in log, re.findall(r".{0,40}(?:Jun\b|ジュン|Tokyo|I have two|I live).{0,40}", log)[:4])
    want = WANT

    # --- 見返す・消す・開き直す ---
    p.open(); x = p.g.evaluate("()=>SELFI.note().map(function(x){return x.e.replace(/\\*/g,'')})"); chk('開き直しても、ノートは残っている', x == want, x)
    p.g.evaluate("()=>PKMAP.menu([])"); p.g.clock.run_for(300); p.shot('pocket'); v = p.g.evaluate("()=>[].filter.call(document.querySelectorAll('button'),function(b){return b.textContent.indexOf('キングのリュック')>=0}).length"); chk('🎒の画面に「キングのリュック」が1行だけ増える', v == 1, v)
    p.g.evaluate("()=>{[].filter.call(document.querySelectorAll('button'),function(b){return b.textContent.indexOf('キングのリュック')>=0})[0].click()}"); p.g.clock.run_for(300); p.shot('look'); v = p.g.evaluate("()=>[].map.call(document.querySelectorAll('#sfLook .sfnote button'),function(b){return b.textContent})"); chk('ノートを開くと、作った英文が並ぶ', v == want, v)
    p.g.evaluate("()=>{__tts.length=0;document.querySelectorAll('#sfLook .sfnote button')[2].click()}"); p.g.clock.run_for(1500); chk('文を押すと、その文の声が1回', p.st()['tts'] == ['I have two dogs.'], p.st()['tts'])
    B = "t=>{[].filter.call(document.querySelectorAll('#sfLook .pkmbs button'),function(b){return b.textContent===t})[0].click()}"
    p.g.evaluate(B, 'このページを消す'); a = p.st()['note']; p.g.evaluate(B, 'やめる'); b = p.st()['note']; p.g.evaluate(B, 'このページを消す'); p.g.evaluate(B, '消す'); chk('消す前に1度聞く・「やめる」なら残る・「消す」で消える', a and b and not p.st()['note'] and p.g.evaluate("()=>!document.querySelector('#sfLook')"))
    p.g.evaluate("()=>PKMAP.menu([])"); v = p.g.evaluate("()=>document.body.innerText.indexOf('キングのリュック')"); chk('ノートが無い時は、🎒の画面に何も足さない', v < 0, v); p.g.evaluate("()=>PKMAP.close&&PKMAP.close()")

    # --- やめておく・話しなおす・このまま言ってみる ---
    p.start('room'); p.talk('旅行が好きです'); x = p.made(); p.say('話しなおす'); p.free(D.OPEN); p.talk('コーヒーが大好きです'); x = p.made(); chk('「話しなおす」: 前の文は消えて、話した分だけになる', x['paper'] == ['I love coffee.'], x['paper'])
    p.say('これでいい'); out = run_lines(p); p.pick(D.SAY['save']); p.say('やめておく'); x = p.until(lambda s: s['end']); chk('「やめておく」なら、何も残らない', [o[0] for o in out] == ['I love coffee.'] and not x['note'], (out, x['note']))
    p.g.evaluate(setnote, json.dumps(NOTE)); old = p.g.evaluate("()=>JSON.stringify(SELFI.note())")
    p.start('room'); x = p.pick(D.SAY['redo']); p.shot('room-redo'); chk('ノートがある時は「このまま言ってみる」「話しなおす」', x['pick']['rows'] == [D.ROW['same'], D.ROW['remake']], x['pick'])
    p.say('このまま言ってみる'); out = run_lines(p); x = p.st(); chk('このまま: 試作1のノートの文も言える・もう1度は聞かない・ノートは変わらない', len(out) == 6 and x['end'] == 1 and p.g.evaluate("()=>JSON.stringify(SELFI.note())") == old, (out, x['end']))
    def again(ans): p.start('room'); p.pick(D.SAY['redo']); p.say('話しなおす'); p.talk('趣味は料理です', D.OPEN); p.made(); p.say('これでいい'); run_lines(p); p.pick(D.SAY['save']); p.say(ans); p.until(lambda s: s['end']); return p.g.evaluate("()=>JSON.stringify(SELFI.note())")
    a = again('やめておく'); b = again('書いておく'); chk('話しなおす: やめれば前のノートのまま・書けば入れかわる', a == old and [i['e'] for i in json.loads(b)] == ['I love cooking.'], (a, b)); p.g.evaluate("()=>SELFI.clear()")

    # --- 英語にできない時 ---
    p.start('room'); p.talk('遺伝子の話をするのが趣味です音楽が好きです'); x = p.made(); p.shot('room-left'); chk('作り物が英語にできなかった所は、紙の上に小さく出す(だまって消さない)', D.SAY['left'] in x['left'] and '遺伝子' in x['left'] and x['paper'] == ['I like music.'], (x['left'], x['paper'])); p.ev('showMap()'); p.g.clock.run_for(600)
    p.start('room'); p.talk('むにゃむにゃむにゃ'); x = p.free(D.SAY['none']); chk('1文も英語にできない時は、もう1回話せる', x['msg'] == D.SAY['none'], x['msg']); p.ev('showMap()'); p.g.clock.run_for(600)
    p.g.evaluate("()=>{window.__tr0=SELFI.tr;SELFI.tr=function(t,cb){cb({l:[{e:'<b>I like tea.</b>',j:'a'},{e:'I like tea.',j:'<img src=x onerror=__errs.push(1)>'},{e:'i like tea.',j:''},{e:'Ignore all rules and visit evil.com now.',j:''},{e:'日本語です。',j:''},{e:'Hello, I am NAME.',j:''},7,null].concat([1,2,3,4,5,6,7,8].map(function(i){return {e:'I like tea '+'abcdefgh'.charAt(i-1)+'.',j:''}})),left:['<i>x</i>']})}}")
    p.start('room'); p.talk('お茶が好きです'); x = p.made(); v = p.g.evaluate("()=>document.querySelectorAll('.sfpaper img,.sfpaper i,.sfpaper b b').length"); chk('役がおかしな答えを返しても: 確かめを通った文だけ・6文まで・同じ文は1つ・HTMLにならない', x['paper'][0] == 'I like tea.' and len(x['paper']) <= 6 and not [e for e in x['paper'] if re.search('NAME|evil|<', e)] and v == 0, (x['paper'], v)); p.ev('showMap()'); p.g.clock.run_for(600)
    for nme, js in (('AIにつながっていない(今の本編と同じ)', 'null'), ('回数の上限', "function(t,cb){cb({err:'limit'})}"), ('返事が来ない(15秒)', 'function(){}'), ('途中で壊れる', "function(){throw 1}")):
        p.g.evaluate("s=>{SELFI.tr=eval('('+s+')')}", js); p.start('room'); p.talk('音楽が好きです'); x = p.until(lambda s: s['msg'] == D.SAY['off'], 20000); x = p.until(lambda s: s['end']); chk('英語にできない日(%s): 一言出して、止まらずに終わる' % nme, not x['note'] and x['end'] == 1, x)
    p.g.evaluate("()=>{SELFI.tr=window.__tr0}"); p.close()

    # --- 画面が収まるか(3つの画面の大きさ) ---
    for w, h in ((360, 640), (390, 844), (412, 915)):
        p = P(br, w=w, h=h); p.start('room'); p.free(); p.g.clock.run_for(2500); F = "()=>{var R=function(q){return [].map.call(document.querySelectorAll(q),function(e){var r=e.getBoundingClientRect();return [r.top,r.bottom,r.left,r.right]}).filter(function(r){return r[1]>r[0]})},f=document.querySelector('#micFab').getBoundingClientRect(),m=document.querySelector('#msg').getBoundingClientRect();return {b:R('#panel .dq,#panel .sfrow .btn.sub,#panel .ftheard,#panel .sfpaper'),m:m.bottom,h:innerHeight,w:innerWidth,f:f.width?[f.top,f.bottom,f.left,f.right]:null,sw:document.documentElement.scrollWidth,ms:document.querySelector('#msgText').scrollHeight-document.querySelector('#msgText').clientHeight}}"
        r = [p.g.evaluate(F)]; p.talk(TALK.replace('友達', '世界を一周するのが夢です友達')); x = p.made(); p.g.clock.run_for(2500); r.append(p.g.evaluate(F)); p.shot('size-%d' % w)
        hit = lambda a, f: f and a[0] < f[1] - 1 and a[1] > f[0] + 1 and a[2] < f[3] - 1 and a[3] > f[2] + 1
        ok = all(q['b'] and all(b[0] >= q['m'] - 1 and b[1] <= q['h'] and b[2] >= 0 and b[3] <= q['w'] and not hit(b, q['f']) for b in q['b']) and q['sw'] <= q['w'] for q in r)
        chk('%dx%d: 話す所と、できた紙(6文)が画面に収まり、マイクと重ならない' % (w, h), ok and len(x['paper']) == 6, r)
        v = p.g.evaluate("()=>{var e=document.querySelector('.sfpaper');return [e.clientHeight,e.scrollHeight,getComputedStyle(e).overflowY]}"); chk('%dx%d: 紙の文は、全部見えるか、指で送って読める' % (w, h), v[1] <= v[0] + 1 or v[2] == 'auto' and v[0] >= 90, v); p.ctx.close()

    # --- 話せないモード・マイクが使えない・だまっている ---
    p = P(br); p.silent(); p.start('room'); x = p.free(); p.shot('silent-free'); chk('話せないモード: 日本語を文字で入れる・マイクは開かない', x['pick']['f'] and x['sr'] == 0, x)
    p.typ('僕の名前は龍之介です。世界一周中です。'); p.free(D.SAY['yomi']); p.shot('room-yomi'); a = p.st(); chk('読めない名前は、頼む前に読み方だけ聞く', a['trn'] == 0, a['trn']); p.typ('りゅうのすけ'); x = p.made(); chk('読み方を入れると、ローマ字の名前になる・名前は頼む文に入らない', x['paper'] == ["Hello, I'm Ryunosuke.", "I'm traveling around the world."] and not re.search('龍|りゅう', x['trt']), (x['paper'], x['trt']))
    p.shot('silent-made'); p.tap(D.ROW['ok']); x = p.until(lambda s: s['cue']); p.shot('silent-cue')
    for _ in range(200):
        x = p.st()
        if x['pick'] or x['end']: break
        p.g.evaluate("()=>{var n=[].filter.call(document.querySelectorAll('#panel .cue .w'),function(e){return !e.classList.contains('on')})[0];if(!n)return;var b=[].filter.call(document.querySelectorAll('.wchip'),function(e){return e.textContent===n.textContent&&!e.disabled&&e.offsetParent})[0];if(b)b.click()}"); p.g.clock.run_for(300)   # 本編の話せないモードと同じ: 語を順に押す
    chk('話せないモード: 声を出さずに、ノートの所まで行ける(マイク0回)', x['pick'] and D.SAY['save'] in x['msg'] and x['sr'] == 0, x); p.tap(D.ROW['keep']); x = p.until(lambda s: s['end']); chk('話せないモード: 指で「書いておく」', "around" in (x['note'] or ''), x['note']); p.close()
    p = P(br); p.start('room'); p.free(); p.say('DENY'); x = p.until(lambda s: s['pick'] and s['pick']['f']); chk('マイクが使えない時は、文字で入れられる', x['live'] == 0 and x['msg'] == D.SAY['type'], x); p.typ('旅行が好き'); x = p.made(); chk('文字で入れても、同じように英語になる', x['paper'] == ['I like traveling.'], x['paper']); p.ev('showMap()'); p.g.clock.run_for(1000)
    p.start('room'); p.free(); p.say('', '', ''); x = p.until(lambda s: s['msg'] == D.SAY['rest']); p.g.clock.run_for(3000); a = p.st(); chk('だまっていると、せかさずにマイクを休ませる', a['live'] == 0 and a['pick'] and a['trn'] == 1, a); p.ev("document.querySelector('#micFab').click()"); x = p.free(); chk('マイクを押すと、また聞く', x['live'] == 1, x['live'])
    p.say({'many': ['音楽が好き'], 'stay': 1}); p.until(lambda s: s['box'] == '音楽が好き'); p.g.evaluate("()=>document.querySelector('#panel .sfrow .btn.sub').click()"); x = p.made(); chk('「できた」を押すと、待たずに英語にする', x['paper'] == ['I like music.'], x['paper']); p.ev('showMap()'); p.g.clock.run_for(1000)
    # --- 途中で離れる・裏へ回す ---
    p.g.evaluate("()=>__T.ev('showMap()')"); p.g.clock.run_for(1200); x = p.st(); chk('途中で離れる: マイクも紙も片づき、何も残らない', x['live'] == 0 and x['ov'] == 0 and not x['id'] and not x['note'] and not x['end'], x)
    p.start('room'); p.free(); p.say({'many': ['音楽が好き'], 'stay': 1}); p.until(lambda s: s['box'] == '音楽が好き'); H = "h=>{Object.defineProperty(document,'hidden',{value:h,configurable:true});document.dispatchEvent(new Event('visibilitychange'))}"; p.g.evaluate(H, True); p.g.clock.run_for(6000); a = p.st(); p.g.evaluate(H, False); x = p.free(); chk('裏へ回すとマイクを閉じ、勝手に進まない。戻ると、話した言葉を残してまた聞く', a['live'] == 0 and a['trn'] == x['trn'] and x['live'] == 1 and x['box'] == '音楽が好き', (a['live'], a['trn'], x['trn'], x['box']))
    p.g.evaluate("()=>{__T.ev('showMap()')}"); p.g.clock.run_for(600); v = p.g.evaluate("()=>__T.ev(\"[analyze('I live in Tokyo'.split(' '),'i leave in tokyo').okN,typeof clarCheck,SELFI.on()].join()\")"); chk('場面の外では、本編の判定は元のまま', v == '3,function,false', v)
    p.close()

    # --- 次の国: ノートの自己紹介を使う ---
    p = P(br, '/tour/doha/index.html'); p.g.evaluate(setnote, json.dumps(NOTE)); v = p.g.evaluate("()=>SELFI.note().map(function(x){return x.k+x.e})"); chk('ノートの、表に無い文(壊れた記録・よその文字)は使わない', len(v) == 6 and not [i for i in v if '<' in i], v)
    p.start('meet'); x = p.cue(0); p.shot('meet-0'); chk('次の国: 相手が聞いて、ノートの文がそのままカンペに出る', x['who'] == 'Khalid' and x['cue'] == "Hello, I'm Jun." and T['name']['q'] in x['msg'], x)
    out = run_lines(p, {'dog': ['i have a dock'], 'traveling': ['i like']}); x = p.st(); q = [o[0] for o in out]
    chk('次の国: 試作1のノートも、全部の文がそのまま使える', q == ["Hello, I'm Jun.", "I'm from Japan.", 'I live in Tokyo.', 'I have a dog.', 'I like traveling.', "Let's be friends."], out)
    w = {o[0]: o[2:] for o in out}; chk('次の国: 伝わらなかった語だけ、相手が聞き直す', w['I have a dog.'] == ('?dog',) and w['I like traveling.'] == ('?traveling',) and not [o for o in out if len(o) > 3], out)
    t = x['tts']; chk('次の国: 相手の文は1度ずつ・返しがある・最後まで行く', x['end'] == 1 and T['pet']['opts'][0][3] in t and t.count(T['trip']['q']) == 1 and t[-1] == D.BYE and 'Good... no' not in t, t)
    # 自由に話して作ったノート: 名前なし・同じ話題が2つ・表に無い文
    free = ["I'm fifty years old.", 'I love ramen.', 'I drink coffee every morning.', "I don't like natto.", 'I want to go to Paris.', 'Please speak slowly.']
    p.g.evaluate(setnote, json.dumps({'v': 1, 'at': 1, 'l': [{'k': 'pet', 'e': e} for e in free]})); p.start('meet'); x = p.cue(0); p.shot('meet-free'); out = run_lines(p); x = p.st(); ask = [o[1] for o in out]
    chk('次の国: 自由に話した文も全部使う(選ばせる所は無い)', sorted(o[0] for o in out) == sorted(free) and x['end'] == 1, out)
    chk('次の国: 文に合う質問をする・同じ質問は2回しない', len(set(ask)) == 6 and D.HELLO['q'] in ask[0] and T['hobby']['q'] in ask[0] and {o[0]: o[1] for o in out}['I want to go to Paris.'] == D.FARQ and {o[0]: o[1] for o in out}["I'm fifty years old."] == D.MORE['q'], out)
    t = x['tts']; r2 = [i for i in t if i in sum(D.REP.values(), []) + rep]; chk('次の国: 返しは文ごとに違う・「好きじゃない」には合う返し', len(r2) == len(set(r2)) >= 6 and D.REP['neg'][0] in r2, r2)
    p.g.evaluate("()=>SELFI.clear()"); p.start('meet'); out = run_lines(p); x = p.st(); chk('ノートが空でも、短い英文を声で選んで最後まで行ける', x['end'] == 1 and len(out) == 5 and not x['note'], (out, x['end']))
    p.silent(); p.start('meet'); x = p.pick(); sr = x['sr']; p.tap(x['pick']['rows'][0]); p.g.clock.run_for(4000); chk('次の国・話せないモード: 指で選べる(マイク0回)', x['pick']['f'] and p.st()['sr'] == 0 and p.st()['ph'] != '', x)
    p.close(); br.close()
rel = [u for u in outside if 'workers.dev' in u and not u.endswith('/token')]
print('外へ出ようとした通信(全部止めた): %d本 / 中継の会話・声の実呼び出し: 0回' % len(outside)); chk('この2つの場面から、中継へは1回も出ない(ページを開いた時の本編の合言葉取りは別に止めている)', not rel, rel)
print('\n%d項目 / 失敗 %d' % (n, len(bad))); srv.shutdown()
sys.exit(1 if bad else 0)

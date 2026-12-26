# -*- coding: utf-8 -*-
"""2026-12-25 同意文v3(声と文字の行き先・年齢・合成の声)の恒常テスト。使い方: python3 tour-src/tests/test_consent1224.py [写真を置くフォルダ]
キングの条件(2026-12-25)ごとに見る。
  A 文: キングが確認した全文と1文字も違わない。選ぶボタンは「1 遊び方」→「2 宣言の声」(2は「声を使って遊ぶ」を選んだ人だけ)
  B 今までの旅の記録を消さない / C すでに答えた人にも1回だけ出す(開き直したら出ない・はじめての人には開いただけでは出ない)
  D 「こえを ださない モード」ではマイクを開かない(音声認識 0回・getUserMedia 0回。聞いている最中に切りかえたら止まる)
  E 宣言の声を Microsoft へ送らないときは、ブラウザの音声認識(Chrome なら Google)が聞き取る
  F あとから設定で変えられる / G 自由な会話の前に1回だけ「相手はAI」の一言 / H 小さい画面で横にはみ出さず、最後のボタンまで押せる
  I はじめての人は、同意の1枚より前にマイクが開かない
  J v2 の文に答えた人には、変わった所だけの1枚を1回だけ出す(「このまま」は前の答えのまま・「えらびなおす」は全文へ)
音声認識・マイク・Microsoft の部品は偽物。実機(Android)のマイクと、本当に Google が受け取ることは、ここでは分からない(未確認)。"""
import json, os, re, sys, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, HERE)
bad = []; cnt = [0]
def chk(n, ok, v=''):
    cnt[0] += 1; print(('OK  ' if ok else 'NG  ') + n, '' if ok and v == '' else v, flush=True)
    if not ok: bad.append(n)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
OUT = sys.argv[1] if len(sys.argv) > 1 else None
if OUT: os.makedirs(OUT, exist_ok=True)
CITIES = ['doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
PAGES = ['tour/index.html', 'tour/ending/index.html'] + ['tour/%s/index.html' % c for c in CITIES]
# キングが確認した全文(2026-12-25 9:01 に全文、12:55 に合成の声の1行を見せて、13:25「この文で決まり」)
TEXT = ['発音をチェックしてみよう！', 'はじめに発音を聞かせてね。旅のおわりに、どれだけ言えるようになったかを並べて見られるよ。',
        '13さい以上の人のゲームです。15さい以下の人は、おうちの人と一緒に読んで、いいと言われてから えらんでね。',
        '【声の行き先】', 'ふだんの発音：文字にするために、Googleへ送ります。', '旅のはじめと終わりの宣言：発音を調べるために、Microsoftへ送ります。送るかどうかは下で選べます。Microsoftにつながらないときは、ふだんの発音と同じやり方で聞き取ります。', '水晶の録音：このスマホの中だけに置きます。',
        '【文字の行き先】', '店員やルルの台詞、AIの返事、友だちの手紙、会話で直した英文：声を作るために、Microsoftへ送ります。', 'カフェ・英語スクール・街角の自由な会話：話したことを文字にして、AI（Cloudflare）へ送ります。会話の相手もAIです。', '友だちの手紙：AIが書きます。遊んだ記録の数と、つまずいた英文を2つまで送ります。',
        '店員やルル、話し相手の声は、合成した声です。',
        '「こえを ださない モード」では、マイクの声はどこへも送りません。台詞と手紙の文字は送ります。']
Q1 = ['1. 遊び方をえらんでね', '声を使って遊ぶ', 'こえを ださない モード']
Q2 = ['2. 宣言の声を、Microsoftへ送りますか？', '送ってOK', '送らない', '送らないときは、ふだんの発音と同じやり方で聞き取ります。']
LAST = ['あとから、せっていで変えられます。', 'くわしく：プライバシーポリシー']   # 2026-12-26: ポリシーの入口(キング OK)。確認ずみの文は変えていない
OTHER = 'ふだんの発音：文字にするために、お使いのブラウザの会社が処理します。声がその会社へ送られることがあります。'
DIFF = ['声と文字の行き先を、書き足しました', '送る会社は、前と同じです。足りなかった所だけ、お知らせします。',
        '宣言の声：「送ってOK」でも、Microsoftにつながらないときは、ふだんの発音と同じやり方で聞き取ります。', '自由な会話：カフェだけでなく、英語スクールと街角の会話も、文字にしてAI（Cloudflare）へ送ります。会話の相手もAIです。',
        '会話で直した英文：声を作るために、Microsoftへ送ります。', '店員やルル、話し相手の声は、合成した声です。', '年齢：13さい以上の人のゲームです。15さい以下の人は、おうちの人と一緒に読んでね。']
DBTN = ['このまま つづける', 'えらびなおす']
AI = 'ここから先の相手はAIです。話したことは文字にしてAIへ送り、返事と、直した英文の声はMicrosoftのサービスが作ります。名前や住所は話さないでね。'

# ---------------- 静的 ----------------
for pg in PAGES:
    s = rd(pg)
    chk('S1 %s: 音声認識を開く所は全部 micGate1224 を通る' % pg, s.count('var SR=micGate1224(') == 1 and s.count('micGate1224(') == len(re.findall(r'window\.SpeechRecognition', s)) + s.count('function micGate1224('), len(re.findall(r'window\.SpeechRecognition', s)))
    chk('S2 %s: 設定の切りかえで、開いているマイクを止める' % pg, "prefSave();if(PREF.silent)micStop1224();prefApply()" in s)
    chk('S3 %s: 同意の版は4・自由な会話の一言がある' % pg, 'CONSENT_VER=4;' in s and AI in s)
chk('S4 旅の終わりでは2の選択だけ', "consentCard(function(){clearPanel();e2b()},{end:1})" in rd('tour-src/ending.js'))
g = rd('guam/index.html')
chk('S5 グアム編も「こえを ださない モード」のときはマイクを使わない', "if(set.vmode==='mic'&&!silent1225()){" in g and g.count('new SR()') == 1)
v = rd('tour-src/voice.js'); i = v.index('function voiceSetConsent')
chk('S6 答えを残すときに触るのは同意の欄だけ', v[i:v.index('\n', i)] == "function voiceSetConsent(b){var v=vLoad();v.consent={az:!!b,at:Date.now(),ver:CONSENT_VER};vSave(v)}")

# ---------------- 動作 ----------------
from zurfra1217_lib import serve
from playwright.sync_api import sync_playwright
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={G:G,save:save,PBY:PBY,DLG:DLG,PREF:PREF,startVid:startVid,consentCard:consentCard,voiceConsent:voiceConsent,voiceAzureOn:voiceAzureOn,voiceNeedConsent:voiceNeedConsent,openSettings:openSettings,closeSettings:closeSettings,"
          "SR:SR,FT:(typeof FT!=='undefined'?FT:null),frSR:(typeof frSR==='function'?frSR:null),oathGo:(typeof oathGo1221==='function'?oathGo1221:null)};")
INIT = """
window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
window.__sr=0;window.__live=0;window.__gum=0;window.__stopped=0;
try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}
(function(){function R(){}
R.prototype.start=function(){var me=this;window.__sr++;window.__live++;me.__on=1;if(window.__hang)return;
 var c=[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ');
 setTimeout(function(){if(!me.__on)return;var rs=[{transcript:c||'hello',confidence:.9}];rs.isFinal=true;if(me.onresult)me.onresult({resultIndex:0,results:[rs]});setTimeout(function(){me.__end()},20)},120)};
R.prototype.__end=function(){if(!this.__on)return;this.__on=0;window.__live--;if(this.onend)this.onend({})};
R.prototype.stop=function(){var me=this;setTimeout(function(){me.__end()},5)};R.prototype.abort=function(){this.__end()};
window.SpeechRecognition=R;window.webkitSpeechRecognition=R;
try{navigator.mediaDevices.getUserMedia=function(){window.__gum++;return Promise.resolve({getTracks:function(){return [{stop:function(){window.__stopped++}}]},getAudioTracks:function(){return []}})}}catch(e){}
})();
try{if(!localStorage.getItem('kanpe-set-v1'))localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))}catch(e){}
"""
RELAY = re.compile(r'https?://(?!127\.0\.0\.1).*')
srv, base = serve()
def mk(br, seed=None, vp=(390, 844), page='tour/index.html', q='', ua=None):
    kw = {'viewport': {'width': vp[0], 'height': vp[1]}, 'device_scale_factor': 1}
    if ua: kw['user_agent'] = ua
    ctx = br.new_context(**kw); ctx.add_init_script(INIT)
    if seed: ctx.add_init_script("(function(){if(localStorage.getItem('__seed'))return;var o=%s;Object.keys(o).forEach(function(k){localStorage.setItem(k,typeof o[k]==='string'?o[k]:JSON.stringify(o[k]))});localStorage.setItem('__seed','1')})()" % json.dumps(seed, ensure_ascii=False))
    p = ctx.new_page(); p.errs = []; p.reqs = []
    p.on('pageerror', lambda e: p.errs.append(str(e)[:200]))
    def off(r): p.reqs.append(r.request.url); r.abort()
    p.route(RELAY, off)
    def hk(r):
        x = r.fetch(); t = x.text(); j = t.rindex(HOOK); r.fulfill(response=x, body=t[:j] + EXPOSE + t[j:])
    p.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
    p.goto(base + '/' + page + q); p.wait_for_function('!!window.__T'); p.wait_for_timeout(500); return p
def lines(p): return p.evaluate("()=>{var o=[];[].forEach.call(document.querySelectorAll('.cs1224 .vh,.cs1224 .csh,.cs1224 p,.cs1224 li,.cs1224 button'),function(e){o.push(e.textContent)});return o}")
def shown(p): return p.evaluate("()=>document.querySelectorAll('.cs1224').length")
def press(p, t): return p.evaluate("(t)=>{var b=[].filter.call(document.querySelectorAll('.cs1224 button,#panel button'),function(x){return x.textContent===t})[0];if(!b)return false;b.click();return true}", t)
def store(p, k): return p.evaluate("(k)=>localStorage.getItem(k)", k)
def voice(p): return json.loads(store(p, 'kanpe-voice-v1') or 'null')
def mic(p): return p.evaluate("()=>[window.__sr,window.__gum]")
def clean(p, n): chk(n + ' 画面のエラー0件', not p.errs and not p.evaluate("()=>window.__errs.length"), (p.errs[:2], p.evaluate("()=>window.__errs.slice(0,2)")))
FIT = """()=>{var c=document.querySelector('.cs1224 .vcons'),r=c.getBoundingClientRect(),W=innerWidth,H=innerHeight,o={over:c.scrollWidth-c.clientWidth,l:r.left,r:W-r.right,t:r.top,b:H-r.bottom,doc:document.documentElement.scrollWidth-W,btn:[]};
 [].forEach.call(document.querySelectorAll('.cs1224 button'),function(b){b.scrollIntoView({block:'nearest'});var q=b.getBoundingClientRect(),h=document.elementFromPoint((q.left+q.right)/2,(q.top+q.bottom)/2);o.btn.push([b.textContent,q.left>=r.left&&q.right<=r.right&&q.top>=r.top-1&&q.bottom<=r.bottom+1,b.scrollWidth<=b.clientWidth+1&&b.scrollHeight<=b.clientHeight+1,h===b||b.contains(h),Math.round(q.height)])});return o}"""
def shot(p, n):
    if OUT: p.screenshot(path=os.path.join(OUT, n + '.png'))
WORLD = {'v': 1, 'at': 'nairobi', 'seen': {'haneda': 1, 'nairobi': 1}, 'cleared': {'haneda': 1}}
SAVE = {'seen': {'sage_1': 1, 'nbo_visa1': 2, 'nbo_java1': 1}, 'ticket': 'star', 'help': 5, 'weak': ['thirty'], 'win': {'step': 0, 'm': {}, 'dd': 1, 'ver': 2, 'done': 1}}
TRIPS = [{'id': 1, 'ref': 'decl-v1', 'start': {'ts': 5, 'src': 'az', 'tot': 71, 'bits': '1101'}, 'end': None}]
def old(az, ver=2): return {'kanpe-world-v1': WORLD, 'kanpe-tour-save-v1': SAVE, 'kanpe-pron-v1': [{'ts': 5, 'v': 'sage_decl', 'tg': 'hello', 'hd': 'hello', 'ok': 1, 'n': 1}], 'kanpe-tour-memo-v1': '{"m":1}',
                            'kanpe-voice-v1': {'v': 1, 'consent': {'az': az, 'at': 1, 'ver': ver}, 'trips': TRIPS, 'next': {'k': 'th', 'w': 'three'}}}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    # ---- I はじめての人: 開いてから同意の1枚まで、マイクは開かない ----
    p = mk(br); chk('C0 はじめての人には、ページを開いただけでは出ない', shown(p) == 0)
    t0 = time.time()
    while time.time() - t0 < 100 and not shown(p):
        p.evaluate("()=>{var b=[].filter.call(document.querySelectorAll('.trip-ov,#panel button'),function(x){return x.getClientRects().length&&!x.disabled})[0];if(b)b.click();else document.getElementById('msg').click()}"); p.wait_for_timeout(250)
    chk('I1 はじめての人は、誓い(宣言)の前に同意の1枚が出る', shown(p) == 1, p.evaluate("()=>[__T.G.phase,__T.G.scene&&__T.G.scene.vid]"))
    chk('I2 そこまでにマイクは1回も開かない', mic(p) == [0, 0], mic(p))
    # ---- A 文と順番 ----
    chk('A1 文はキングが確認した全文と同じ(2の選択はまだ出ない)', lines(p) == TEXT + Q1 + LAST, lines(p))
    shot(p, 'new-390-top')
    chk('A2 「声を使って遊ぶ」で2の選択が出る', press(p, '声を使って遊ぶ') and lines(p) == TEXT + Q1 + Q2 + LAST, lines(p))
    p.wait_for_timeout(200); shot(p, 'new-390-choice'); chk('A3 選ぶまでは何も残らない', voice(p) is None or voice(p).get('consent') is None)
    f = p.evaluate(FIT); chk('H0 はじめての人の画面(賢者の広間)でも、台詞の箱などに隠れず4つのボタンが押せる', f['over'] <= 0 and len(f['btn']) == 4 and all(b[1] and b[2] and b[3] and b[4] >= 44 for b in f['btn']), f)
    # ---- E 送らない → ブラウザの音声認識が聞き取る ----
    press(p, '送らない'); p.wait_for_timeout(300)
    chk('E1 「送らない」が残り、紙が閉じる', shown(p) == 0 and voice(p)['consent']['az'] is False and voice(p)['consent']['ver'] == 4 and p.evaluate("()=>__T.PREF.silent") == 0, voice(p))
    t0 = time.time()
    while time.time() - t0 < 60 and mic(p)[0] == 0:
        p.evaluate("()=>{var b=document.querySelector('.btn.go');if(b)b.click()}"); p.wait_for_timeout(250)
    chk('E2 宣言は、ブラウザの音声認識(Chrome なら Google)が聞き取る', mic(p)[0] >= 1 and p.evaluate("()=>/^(sage|win)_decl$/.test(__T.G.scene.vid)") and not p.evaluate("()=>__T.voiceAzureOn()"), (mic(p), p.evaluate("()=>__T.G.scene.vid")))
    chk('E3 Microsoft の聞き取りの部品を取りに行くこともない', not p.evaluate("()=>typeof window.SpeechSDK!=='undefined'"))
    clean(p, 'E'); p.context.close()
    p = mk(br); p.evaluate("()=>__T.oathGo()"); p.wait_for_timeout(500); press(p, '声を使って遊ぶ'); press(p, '送ってOK'); p.wait_for_timeout(200)
    chk('E4 「送ってOK」なら宣言だけ Microsoft へ', voice(p)['consent']['az'] is True and p.evaluate("()=>__T.voiceAzureOn()"), voice(p)); p.context.close()
    # ---- D こえを ださない モード ----
    p = mk(br); p.evaluate("()=>__T.oathGo()"); p.wait_for_timeout(500); press(p, '声を使って遊ぶ'); press(p, 'こえを ださない モード'); p.wait_for_timeout(200)
    chk('D1 「こえを ださない モード」を選ぶと、2は聞かずに閉じて、設定に残る', shown(p) == 0 and json.loads(store(p, 'kd_prefs_v1'))['silent'] == 1 and voice(p)['consent']['az'] is False, (store(p, 'kd_prefs_v1'), voice(p)))
    t0 = time.time(); taps = 0
    while time.time() - t0 < 25:
        taps += p.evaluate("()=>{var b=document.querySelector('.btn.go');if(b){b.click();return 0}var c=[].filter.call(document.querySelectorAll('#panel button'),function(x){return x.getClientRects().length&&!x.disabled});if(__T.G.phase==='cue'&&c.length){c[Math.floor(Math.random()*c.length)].click();return 1}return 0}"); p.wait_for_timeout(120)
    chk('D2 宣言は単語のタップで進み、マイクは1回も開かない(タップ%d回)' % taps, taps > 3 and mic(p) == [0, 0], mic(p))
    r = p.evaluate("""async()=>{var T=__T,o={};try{new T.SR();o.sr='open'}catch(e){o.sr='no'}try{var C=T.frSR();new C();o.fr='open'}catch(e){o.fr='no'}
      try{await navigator.mediaDevices.getUserMedia({audio:true});o.gum='open'}catch(e){o.gum=e.name}return o}""")
    chk('D3 どこから開こうとしても断る(音声認識・スマホ画面のマイク・録音と Microsoft の聞き取り)', r == {'sr': 'no', 'fr': 'no', 'gum': 'NotAllowedError'} and mic(p) == [0, 0], (r, mic(p)))
    clean(p, 'D'); p.context.close()
    p = mk(br, old(False, 4)); p.evaluate("()=>{document.querySelectorAll('.trip-ov').forEach(function(o){o.remove()})}")
    r = p.evaluate("""async()=>{var T=__T,r=new T.SR();window.__hang=1;r.start();var st=await navigator.mediaDevices.getUserMedia({audio:true});var a=[__live,__stopped];
      T.openSettings();document.querySelector('#setBody button[aria-label="こえを ださない モード"]').click();return {before:a,after:[__live,__stopped],silent:T.PREF.silent}}""")
    chk('D4 聞いている最中に切りかえたら、その場で止まる', r == {'before': [1, 0], 'after': [0, 1], 'silent': 1}, r)
    # ---- F 設定で変えられる ----
    shot(p, 'settings-390')
    r = p.evaluate("""()=>{var b=document.querySelector('#setBody button[aria-label="こえを ださない モード"]'),m=document.querySelector('#setBody button[aria-label="声をMicrosoftに送る"]'),o=[b.getAttribute('aria-pressed'),m.getAttribute('aria-pressed')];
      b.click();m.click();o.push(__T.PREF.silent,__T.voiceConsent());m.click();o.push(__T.voiceConsent());return o}""")
    chk('F1 遊び方も、Microsoft へ送るかも、設定で何度でも変えられる', r == ['true', 'false', 0, True, False], r)
    t = p.evaluate("()=>document.getElementById('setView').innerText")
    chk('F2 設定の文: オフのときとつながらないとき・台詞の文字は Microsoft・AIの行き先・端末の中だけのもの', all(x in t for x in ['オフのときと、Microsoftにつながらないときは、ふだんの発音と同じやり方で聞き取ります', 'カフェ・英語スクール・街角の自由な会話', '声を作るためにMicrosoftへ送ります', 'Cloudflare', '水晶の録音']) and 'Groq' not in t)
    r = p.evaluate("()=>{var s=document.querySelector('.snote'),v=document.getElementById('setView');s.scrollIntoView();return [s.scrollWidth-s.clientWidth,v.scrollWidth-v.clientWidth]}"); chk('F3 設定の長い文が横にはみ出さない', max(r) <= 1, r); shot(p, 'settings-390-bottom')
    clean(p, 'F'); p.context.close()
    # ---- B・C すでに答えた人 ----
    for az in (True, False):
        for pg in ('tour/index.html', 'tour/london/index.html'):
            n = '%s(前の答え=%s)' % (pg, '送る' if az else '送らない'); seed = old(az); p = mk(br, seed, page=pg)
            chk('C1 %s: 開いたときに1枚だけ出る' % n, shown(p) == 1 and lines(p) == TEXT + Q1 + LAST, shown(p))
            keep = {k: (seed[k] if isinstance(seed[k], str) else json.dumps(seed[k])) for k in seed}
            same = lambda ks: [k for k in ks if json.loads(store(p, k) or 'null') != json.loads(keep[k])]
            chk('B1 %s: 紙が出ているあいだ、発音の記録・メモ・前の答えはそのまま' % n, same(['kanpe-pron-v1', 'kanpe-tour-memo-v1', 'kanpe-voice-v1']) == [], same(['kanpe-pron-v1', 'kanpe-tour-memo-v1', 'kanpe-voice-v1']))
            q = mk(br, old(az, 4), page=pg); ref = json.loads(store(q, 'kanpe-world-v1')); q.context.close(); now = json.loads(store(p, 'kanpe-world-v1'))   # 都市のページは、開くだけで今いる場所を書く。紙が出ない人と同じ中身かで見る
            chk('B3 %s: 世界地図の記録は、紙が出ない人とまったく同じ(行った所・終わった所も残る)' % n, now == ref and all(now['seen'].get(k) for k in WORLD['seen']) and now['cleared'].get('haneda') == 1, (now, ref))
            chk('C2 %s: 答え直すまで Microsoft へは送らない' % n, not p.evaluate("()=>__T.voiceAzureOn()"))
            if az and 'london' in pg: shot(p, 'old-390')
            press(p, '声を使って遊ぶ'); press(p, '送ってOK' if az else '送らない'); p.wait_for_timeout(500)
            w = json.loads(store(p, 'kanpe-tour-save-v1')); vv = voice(p)
            chk('B2 %s: 答えたあとも、見た場面・券・苦手な語・比べる記録・次の旅のメモが残る' % n, w['ticket'] == 'star' and all(w['seen'].get(k) == x for k, x in SAVE['seen'].items()) and w['weak'] == SAVE['weak'] and vv['trips'] == TRIPS and vv['next'] == {'k': 'th', 'w': 'three'} and same(['kanpe-pron-v1', 'kanpe-tour-memo-v1']) == [], (w, vv))
            chk('C3 %s: 紙が閉じて、新しい答えが残る' % n, shown(p) == 0 and vv['consent']['az'] is az and vv['consent']['ver'] == 4, vv)
            p.reload(); p.wait_for_function('!!window.__T'); p.wait_for_timeout(500); chk('C4 %s: 開き直したら、もう出ない' % n, shown(p) == 0); clean(p, 'C ' + n); p.context.close()
    p = mk(br, old(True, 4), page='tour/london/index.html'); chk('C5 新しい文に答えた人には出ない', shown(p) == 0 and p.evaluate("()=>__T.voiceAzureOn()")); p.context.close()
    # ---- 旅の終わり: 2だけ ----
    p = mk(br, old(False, 4)); p.evaluate("()=>{document.querySelectorAll('.trip-ov').forEach(function(o){o.remove()});window.__d=0;__T.consentCard(function(){window.__d++},{end:1,host:document.body})}")
    chk('A4 旅の終わりは宣言の声だけ聞く', lines(p) == TEXT + [Q2[0][3:]] + Q2[1:] + LAST, lines(p)); press(p, '送ってOK'); press(p, '送らない')
    chk('A5 押すのは1回だけ効く', p.evaluate("()=>window.__d") == 1 and voice(p)['consent']['az'] is True); p.context.close()
    # ---- Chrome ではないブラウザ ----
    p = mk(br, old(True), page='tour/london/index.html', ua='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1')
    press(p, '声を使って遊ぶ'); chk('A6 Safari では、ふだんの発音の1行だけ「お使いのブラウザの会社」と書く(Google とも Apple とも書かない)', lines(p) == [OTHER if x.startswith('ふだんの発音：') else x for x in TEXT + Q1 + Q2 + LAST] and not any('Apple' in x or 'Google' in x for x in lines(p)), lines(p)); p.context.close()
    # ---- J v2 の文に答えた人: 変わった所だけの1枚 ----
    for silent, az, now in ((0, True, '声を使って遊ぶ ／ 宣言の声は、Microsoftへ送る'), (0, False, '声を使って遊ぶ ／ 宣言の声は、Microsoftへ送らない'), (1, False, 'こえを ださない モード')):
        seed = dict(old(az, 3)); seed['kd_prefs_v1'] = {'silent': silent}
        for pg in ('tour/index.html', 'tour/athens/index.html'):
            n = '%s(今の選択=%s)' % (pg, now); p = mk(br, seed, page=pg); v0 = voice(p)
            chk('J1 %s: 変わった所だけの1枚が出て、今の選択がそのまま書いてある' % n, shown(p) == 1 and lines(p) == DIFF + ['今の選択：' + now] + DBTN + LAST, lines(p))
            chk('J2 %s: 答えるまで、前の答えも記録も書きかえず、Microsoft へも送らない' % n, v0 == seed['kanpe-voice-v1'] and not p.evaluate("()=>__T.voiceAzureOn()") and mic(p) == [0, 0], v0)
            if 'athens' in pg: shot(p, 'diff-390-%d%d' % (silent, az))
            press(p, 'このまま つづける'); p.wait_for_timeout(400); vv = voice(p); w = json.loads(store(p, 'kanpe-tour-save-v1'))
            chk('J3 %s: 「このまま」で前の答えのまま続く。旅の記録・比べる記録・声の設定は残る' % n, shown(p) == 0 and vv['consent']['az'] is az and vv['consent']['ver'] == 4 and vv['trips'] == TRIPS and vv['next'] == seed['kanpe-voice-v1']['next'] and w['ticket'] == 'star' and all(w['seen'].get(k) == x for k, x in SAVE['seen'].items()) and w['weak'] == SAVE['weak'] and p.evaluate("()=>__T.PREF.silent") == silent and p.evaluate("()=>__T.voiceAzureOn()") == az, (vv, w))
            p.reload(); p.wait_for_function('!!window.__T'); p.wait_for_timeout(500); chk('J4 %s: 開き直したら、もう出ない' % n, shown(p) == 0); clean(p, 'J ' + n); p.context.close()
    p = mk(br, old(True, 3)); press(p, 'えらびなおす'); p.wait_for_timeout(200)
    chk('J5 「えらびなおす」で全文の1枚へ。まだ何も書きかえない', shown(p) == 1 and lines(p) == TEXT + Q1 + LAST and voice(p)['consent'] == {'az': True, 'at': 1, 'ver': 3}, (lines(p), voice(p)))
    p.reload(); p.wait_for_function('!!window.__T'); p.wait_for_timeout(500); chk('J6 答えずに閉じた人には、次に開いたときもう一度出る', shown(p) == 1 and lines(p)[0] == DIFF[0])
    press(p, 'えらびなおす'); press(p, 'こえを ださない モード'); p.wait_for_timeout(300)
    chk('J7 えらびなおした答えが残る', shown(p) == 0 and voice(p)['consent']['az'] is False and voice(p)['consent']['ver'] == 4 and p.evaluate("()=>__T.PREF.silent") == 1 and voice(p)['trips'] == TRIPS, voice(p)); clean(p, 'J'); p.context.close()
    for w, h in ((320, 538), (360, 640), (390, 844), (412, 915), (844, 390)):
        p = mk(br, old(True, 3), vp=(w, h), page='tour/london/index.html'); shot(p, 'diff-%dx%d' % (w, h)); f = p.evaluate(FIT)
        chk('J8 %dx%d: 変わった所だけの1枚が横にはみ出さず、2つのボタンが押せる(高さ44px以上)' % (w, h), f['over'] <= 0 and f['doc'] <= 0 and min(f['l'], f['r'], f['t'], f['b']) >= 0 and len(f['btn']) == 2 and all(b[1] and b[2] and b[3] and b[4] >= 44 for b in f['btn']), f); p.context.close()
    # ---- G 自由な会話の前の一言 ----
    p = mk(br, old(False, 4)); p.evaluate("()=>{document.querySelectorAll('.trip-ov').forEach(function(o){o.remove()});var T=__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf('nbo_eikaiwa1')>=0)pl=T.PBY[k]});T.startVid(pl||T.PBY[Object.keys(T.PBY)[0]],'nbo_eikaiwa1','ev')}"); p.wait_for_timeout(500)
    m0 = mic(p); p.evaluate("()=>{window.__b=0;__T.FT.start(function(){window.__b++})}"); p.wait_for_timeout(300)
    a = p.evaluate("()=>[document.querySelector('#panel .vcons').textContent,[].map.call(document.querySelectorAll('#panel button'),function(b){return b.textContent}),!!__T.FT.state()]")
    chk('G1 はじめての自由な会話の前に、相手がAIだと知らせる(まだ始まらない・マイクも開かない)', a == [AI, ['はなす', 'やめておく'], False] and mic(p) == m0, (a, mic(p))); shot(p, 'ai-390')
    r = p.evaluate("()=>{var c=document.querySelector('#panel .vcons'),b=[].map.call(document.querySelectorAll('#panel button'),function(x){var q=x.getBoundingClientRect();return q.left>=0&&q.right<=innerWidth&&q.bottom<=innerHeight});return [c.scrollWidth-c.clientWidth,b]}"); chk('G2 横にはみ出さず、ボタンが画面の中', r == [0, [True, True]], r)
    press(p, 'やめておく'); p.wait_for_timeout(200); chk('G3 「やめておく」なら始まらず戻る。次もまた聞く', p.evaluate("()=>[window.__b,!!__T.FT.state()]") == [1, False] and not voice(p).get('ai'))
    p.evaluate("()=>__T.FT.start(function(){})"); p.wait_for_timeout(200); press(p, 'はなす'); p.wait_for_timeout(300); chk('G4 「はなす」で始まる', p.evaluate("()=>!!__T.FT.state()") and bool(voice(p).get('ai')) and voice(p)['trips'] == TRIPS)
    p.context.close()
    # ---- H 小さい画面 ----
    for w, h in ((320, 538), (360, 640), (390, 844), (412, 915), (844, 390)):
        p = mk(br, old(True), vp=(w, h), page='tour/london/index.html'); shot(p, 'size-%dx%d-1top' % (w, h)); press(p, '声を使って遊ぶ'); p.wait_for_timeout(250); shot(p, 'size-%dx%d-2choice' % (w, h))
        f = p.evaluate(FIT); chk('H1 %dx%d: 横にはみ出さない・紙は画面の中' % (w, h), f['over'] <= 0 and f['doc'] <= 0 and min(f['l'], f['r'], f['t'], f['b']) >= 0, f)
        chk('H2 %dx%d: 4つのボタンは、文字が切れず、押せて、高さ44px以上' % (w, h), len(f['btn']) == 4 and all(b[1] and b[2] and b[3] and b[4] >= 44 for b in f['btn']), f['btn']); p.context.close()
        p = mk(br, vp=(w, h)); p.evaluate("()=>__T.oathGo()"); p.wait_for_function("()=>!!document.querySelector('.cs1224')"); press(p, '声を使って遊ぶ'); p.wait_for_timeout(250); shot(p, 'first-%dx%d' % (w, h)); f = p.evaluate(FIT)
        chk('H3 %dx%d: はじめての人の画面でも同じ(台詞の箱に隠れない)' % (w, h), f['over'] <= 0 and len(f['btn']) == 4 and all(b[1] and b[2] and b[3] and b[4] >= 44 for b in f['btn']), f); p.context.close()
    br.close()
srv.shutdown()
print('\n%d 件中 %d 件 OK' % (cnt[0], cnt[0] - len(bad)))
if bad: print('NG %d 件' % len(bad), bad); sys.exit(1)

# -*- coding: utf-8 -*-
"""タスク171 常設テスト: ルルの声の決定値の「1か所」と、ルルが喋る全経路がそこを参照しているか(参照外れの検出)。
使い方: python3 -I tour-src/tests/test_voice171.py
決定値(正本 = tour-src/voice_data.py の LULU / AZ_OUT): 声 en-US-AnaNeural・ピッチ -6%・速さ 1.15(基準 .95=AZV.luStd で呼ばれた台詞。タスク170でルルの経路はこの基準で呼ぶ)・
出力形式 hi(48kHz/192kbps)・再生ゲイン 1.25。
(s1) 決定値は voice_data.py の1か所だけ。tour-src の JS(聞き比べページ check.js を除く)に声名・ピッチ・ゲイン・形式の数値の直書きがない。azvoice.js は AZV_MAP.dec だけを読む
(s2) 全15ページ(tour/ の14ページ＋ending)に、決定値と同じ dec が入っている
(r3) タスク173 相槌の経路(発音のあとの相槌 onPass → say(th,…)): ルルが話し相手(場面の話者がルル・合宿の中)のときは基準 .95 で呼ばれ、実際の合成は +15%(決定値 1.15)。人間のNPCは 1.0 のまま(rate 指定なし)。
     呼び出し側の直書き(sayNpc(th,1,)が残っていない・15ページ全部が AZV.ackRate を通る)。Understood. / Oh, close! の両方
(r1) 14ページそれぞれで: AZV.voiceOf('lulu')・AZV.luStd・AZV.rate が決定値どおり(基準 .95 → 1.15、口の実演 .85 などはそのまま)。形式 hi・ゲイン 1.25
(r2) ルルの台詞の実際の合成(偽の Azure SDK が受けた SSML): 本編の窓口・ロビーと部屋の聞くだけの場面・合宿ジム・口の形(161)・リズムタップ・カール・エンディング(カラオケ sin_ktv1 は曲の途中で話すので開くだけ)
     で、ルルの札の台詞が全部 Ana・-6%・48kHz で合成され、速さは +15%(口の実演だけ -15%)。ルルの札なのに Azure を通らない(端末の古い読み上げ)台詞が 0
実際の声・音質・音量の聞こえ方は確認できない(Azure と音声の再生は偽物)。"""
import os, re, sys, json, glob
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import voice_data as VD
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.join(HERE, 'flow025'))
from play import serve

bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)

DEC = {'lulu': {'v': VD.LULU['voice'], 'p': VD.LULU['pitch'], 'r': VD.LULU['rate'], 'base': VD.LULU['base']}, 'fmt': VD.AZ_OUT['fmt'], 'gain': VD.AZ_OUT['gain']}
chk('s0 決定値: Ana・-6%・1.15・基準 .95・hi・1.25', DEC == {'lulu': {'v': 'en-US-AnaNeural', 'p': '-6%', 'r': 1.15, 'base': 0.95}, 'fmt': 'hi', 'gain': 1.25}, DEC)

# ---- s1 直書きがない ----
def code_only(s):
    s = re.sub(r'/\*.*?\*/', '', s, flags=re.S)
    return '\n'.join(l.split('//')[0] if not re.search(r"['\"][^'\"]*//", l) else l for l in s.split('\n'))
hits = []
for f in sorted(glob.glob(os.path.join(ROOT, 'tour-src', '*.js'))):
    n = os.path.basename(f)
    if n == 'check.js': continue   # 点検モードの元。ルルの声の聞き比べページはタスク233で外した(外したままかは test_voicecmp136.py)
    c = code_only(open(f, encoding='utf-8').read())
    for pat in (r'AnaNeural', r'-6%', r'AZ_GAIN\s*=\s*[\d.]', r"\|\|\s*'hi'", r"'hi'\s*:", r'lulu\s*:\s*1\.15'):
        for m in re.finditer(pat, c): hits.append((n, pat, c[max(0, m.start() - 30):m.end() + 20].replace('\n', ' ')))
chk('s1 tour-src の JS に決定値の直書きなし(check.js を除く)', not hits, hits[:4])
az = open(os.path.join(ROOT, 'tour-src', 'azvoice.js'), encoding='utf-8').read()
chk('s1 azvoice.js は AZV_MAP.dec を読み、ルルは voiceOf(lulu)・rate() で決定値から', 'var DEC=AZV_MAP.dec' in az and "if(sp==='lulu'){var L=A.dec.lulu" in az and 'var AZ_GAIN=+A.dec.gain' in az and 'return m?m[1]:A.dec.fmt' in az)
bsrc = open(os.path.join(ROOT, 'tour-src', 'build.py'), encoding='utf-8').read()
chk('s1 build.py にも声名・ピッチの直書きなし', 'AnaNeural' not in code_only(bsrc) and "'-6%'" not in bsrc)

# ---- s2 ページの dec ----
pages = sorted(glob.glob(os.path.join(ROOT, 'tour', '**', 'index.html'), recursive=True))
decs = {}
for p in pages:
    m = re.search(r'var AZV_MAP=(\{.*?\});\n', open(p, encoding='utf-8').read())
    decs[os.path.relpath(p, ROOT)] = json.loads(m.group(1)).get('dec') if m else None
chk('s2 tour/ の15ページ(14＋ending)すべてに決定値と同じ dec', len(decs) == 15 and all(d == DEC for d in decs.values()), {k: (v == DEC) for k, v in decs.items() if v != DEC})

# ---- r: 実行時 ----
HOOK = "requestAnimationFrame(frame);\n})();"
CAMPJS = ("window.__campOpen=function(v){if(MODE!=='camp')setMode('camp');G.at='camp';showMap();G.evCont=null;startVid(PBY.camp,v||'camp_demo1',null)};"   # タスク202: 点検パネルの旧デモ入口を消したので、テストだけが合宿の場面・部品(カールの練習が使う)を直接開く
          "window.__rhyOpen=function(){rhyEnter(function(){window.__campOpen()})};window.__mthOpen=function(){mthEnter(function(){window.__campOpen()})};")
EXPOSE = r"""window.__T={get G(){return G},get AZV(){return AZV},get PBY(){return PBY},startVid:startVid,onPass:onPass};
window.__says=[];say=(function(o){return function(text,rate,pitch,done,who){try{var A=AZV,sp=A.who(text,pitch,who),w=document.getElementById('who');
 window.__says.push({t:String(text).slice(0,80),rate:rate,pitch:pitch,sp:sp,who:who===undefined?null:String(who),carl:!!document.querySelector('#carlEnc:not([hidden])'),lab:w?w.textContent:'',on:A.enabled()})}catch(e){}return o.apply(this,arguments)}})(say);"""
INIT = r"""
window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
window.__ssml=[];window.__fmt=[];
try{speechSynthesis.speak=function(u){setTimeout(function(){try{if(u.onstart)u.onstart({})}catch(e){}if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}
window.SpeechRecognition=undefined;window.webkitSpeechRecognition=undefined;
window.SpeechSDK={SpeechConfig:{fromAuthorizationToken:function(){var c={};return c}},
 SpeechSynthesisOutputFormat:{Audio24Khz48KBitRateMonoMp3:1,Audio24Khz160KBitRateMonoMp3:2,Audio48Khz192KBitRateMonoMp3:3},ResultReason:{SynthesizingAudioCompleted:9,Canceled:1},
 SpeechSynthesizer:function(cfg){this.speakSsmlAsync=function(ssml,ok,err){window.__ssml.push(ssml);window.__fmt.push(cfg&&cfg.speechSynthesisOutputFormat);setTimeout(function(){ok({reason:9,audioData:new ArrayBuffer(64)})},5)};this.close=function(){}}};
window.Audio=function(){var me=this;me.src='';me.volume=1;me.playbackRate=1;me.paused=true;me.currentTime=0;me.duration=.8;me.pause=function(){me.paused=true};
 me.play=function(){me.paused=false;var s=me.src;if(s.indexOf('data:')!==0)setTimeout(function(){me.currentTime=.8;me.paused=true;me.ended=true;if(me.onended)me.onended()},40);return Promise.resolve()}};
try{localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));if(!localStorage.getItem('kd_prefs_v1'))localStorage.setItem('kd_prefs_v1',JSON.stringify({bgm:0,beat:0,voice:100,rate:1,silent:1,big:0,pitch:1.6,mode:0,az:1}))}catch(e){}
"""
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
CITIES = ['', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
TOK = json.dumps({'token': 'MOCK', 'region': 'eastus', 'expiresInSec': 600})

def mk(br, path):
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
    def ext(route):
        u = route.request.url
        if u.endswith('/token'): return route.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=TOK)
        return route.abort()
    ctx.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), ext)
    ctx.route('**/assets/voice/manifest.json', lambda r: r.fulfill(status=404, body=''))
    def hk(route):
        r = route.fetch(); b = r.text(); route.fulfill(response=r, body=b.replace(HOOK, EXPOSE + CAMPJS + HOOK, 1) if HOOK in b else b)
    ctx.route(re.compile(r'.*127\.0\.0\.1.*/tour/(?:[a-z]+/)?(?:index\.html)?(?:\?.*)?$'), hk)
    p = ctx.new_page(); p.goto(base + path); p.wait_for_function('!!window.__T', timeout=20000); p.wait_for_timeout(600); p.mouse.click(4, 375); p.wait_for_timeout(200)
    return p

RCHK = r"""()=>{var A=__T.AZV,o={};var v=A.voiceOf('lulu');o.v=v&&v.v;o.p=v&&v.p;o.r={};[.9,.92,.95,1,.85,.75,.65].forEach(function(x){o.r[x]=A.rate(v,x)});
 o.std=A.luStd;o.fmt=A.fmt();o.gain=A.dec.gain;o.ssml=A.ssml(v,'Hi King.',A.rate(v,.95));o.prep=A.prep('Hi',.95,1.35);o.camp=(function(){var G=__T.G,c=G.camp;G.camp={};var w=A.who('x',1,undefined);G.camp=c;return w})();return o}"""
LUSSML = []   # (経路, ssml)
NATIVE = []   # ルルの札なのに Azure を通らなかった台詞
def harvest(p, tag):
    s = p.evaluate("()=>{var o={ssml:window.__ssml.slice(),fmt:window.__fmt.slice(),says:window.__says.slice()};window.__ssml=[];window.__fmt=[];window.__says=[];return o}")
    for x, f in zip(s['ssml'], s['fmt']):
        if 'AnaNeural' in x: LUSSML.append((tag, x, f))
    for y in s['says']:
        lab = (y.get('lab') or '')
        # ルルの札が出ている台詞で、話し手が分からず(sp なし)端末の読み上げになったもの。キング・お手本(demo)・カールの窓が出ている間(札は古いまま)は除く
        if ('Lulu' in lab or 'ルル' in lab or 'LULU' in lab) and not y.get('sp') and y.get('who') not in ('king', 'demo') and not y.get('carl'):
            NATIVE.append((tag, y))
    return s

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # ---- r1 14ページ ----
    for c in CITIES:
        p = mk(br, '/tour/%s' % (c + '/' if c else ''))
        o = p.evaluate(RCHK)
        ok = (o['v'] == DEC['lulu']['v'] and o['p'] == DEC['lulu']['p'] and o['r']['0.95'] == 1.15 and o['std'] == .95 and o['r']['0.9'] == .9
              and o['r']['0.85'] == .85 and o['r']['0.75'] == .75 and o['r']['0.65'] == .65 and o['fmt'] == 'hi' and o['gain'] == 1.25
              and 'rate="+15%"' in o['ssml'] and 'pitch="-6%"' in o['ssml'] and o['prep'] and o['prep']['rate'] == 1.15 and o['camp'] == 'lulu')
        chk('r1 %s: ルルの声=決定値(声・ピッチ・基準.95→1.15・口の実演はそのまま・hi・1.25・合宿の中はルル)' % (c or 'tour(羽田・ナイロビ)'), ok, '' if ok else o)
        p.context.close()
    # ---- r2 経路ごとの実際の合成 ----
    def run_rows(p, tag, labels, secs=7):
        p.evaluate("()=>{if(document.getElementById('chkPan').hidden)document.getElementById('chkBtn').click()}"); p.wait_for_timeout(150)
        DIRECT = {'camp_demo1': '__campOpen()', '【旧デモ】口の形 u-e(合宿)': '__mthOpen()', '【旧デモ】リズムタップ(合宿)': '__rhyOpen()'}   # タスク202: 合宿の部品は点検パネルから消えたので、テスト用の直接の呼び出しで開く(名前は経路のラベルとして残す)
        for lb in labels:
            p.evaluate("()=>{if(document.getElementById('chkPan').hidden)document.getElementById('chkBtn').click()}")
            if lb in DIRECT:
                p.evaluate("()=>{document.getElementById('chkPan').hidden=true;window.%s}" % DIRECT[lb]); okc = 3
            else: okc = p.evaluate("(lb)=>{document.querySelectorAll('#chkPan details').forEach(function(d){d.open=true});var r=[].slice.call(document.querySelectorAll('#chkPan .cix .rw')).filter(function(x){return x.dataset.v===lb})[0];if(r){r.querySelector('button').click();return 1}"
                             "var b=[].slice.call(document.querySelectorAll('#chkPan button')).filter(function(x){return x.textContent.trim()===lb})[0];if(b){b.click();return 2}return 0}", lb)
            if not okc: chk('r2 %s: 入口 %s がある' % (tag, lb), False); continue
            p.evaluate("()=>{var P=document.getElementById('chkPan');if(P)P.hidden=true}")
            for i in range(secs * 4):
                p.wait_for_timeout(250)
                p.evaluate("()=>{var b=[].slice.call(document.querySelectorAll('button')).filter(function(x){var t=x.textContent.trim();return x.offsetParent&&!x.disabled&&/^(GO|つぎへ|Sure|OK|▶ Sure)/.test(t)})[0];if(b)b.click();var o=document.querySelector('button.ceOpt[data-k=read]');if(o&&o.offsetParent&&!o.disabled)o.click()}")
            harvest(p, tag + ':' + lb)
            p.evaluate("()=>{try{__T.G.sid++}catch(e){}}")
    p = mk(br, '/tour/?check=1&mr=0')
    run_rows(p, 'nbo', ['win_decl', 'nbo_pool', 'nbo_show', 'nbo_room', 'camp_demo1', '【旧デモ】口の形 u-e(合宿)', '【旧デモ】リズムタップ(合宿)'], 9)
    run_rows(p, 'nbo', ['カール 1回目'], 22)
    p.context.close()
    p = mk(br, '/tour/singapore/?check=1&mr=0')
    run_rows(p, 'sin', [v for v in p.evaluate("()=>{document.getElementById('chkBtn').click();return [].slice.call(document.querySelectorAll('#chkPan .cix .rw')).map(function(x){return x.dataset.v}).filter(function(v){return /ktv|karaoke/.test(v)})}")][:2], 9)
    p.context.close()
    p = mk(br, '/tour/ending/?ed=1')
    for i in range(40):
        p.wait_for_timeout(250); p.evaluate("()=>{var b=[].slice.call(document.querySelectorAll('button')).filter(function(x){return x.offsetParent&&!x.disabled})[0];if(b&&/(つぎへ|OK|GO|送らない|ひらく|送ってOK)/.test(b.textContent))b.click()}")
    harvest(p, 'ending'); p.context.close()
    # r3 は同じブラウザで続ける
    # ---- r3 相槌(タスク173) ----
    def ack_probe(p, case):
        return p.evaluate("""(cs)=>{var T=__T,G=T.G,A=T.AZV,o={};window.__says=[];window.__ssml=[];
          var sc=G.scene,keep={sp:sc.lastSp,camp:G.camp};
          if(cs==='lulu'){sc.lastSp='lulu';G.camp=false}
          else if(cs==='camp'){sc.lastSp='x';G.camp={}}
          else{var ks=Object.keys(A.map.sp||{}).filter(function(k){return k!=='lulu'&&k.indexOf(':')<0})[0];sc.lastSp=ks;G.camp=false;o.npcSp=ks}
          G.ack=cs==='lulu'?'Oh, close!':'Understood.';
          try{T.onPass()}catch(e){o.err=String(e)}
          o.says=window.__says.slice();o.ssml=window.__ssml.slice();sc.lastSp=keep.sp;G.camp=keep.camp;o.ackRate=A.ackRate;return o}""", case)
    p = mk(br, '/tour/?check=1&mr=0')
    for lb in ('win_decl',):
        p.evaluate("()=>{if(document.getElementById('chkPan').hidden)document.getElementById('chkBtn').click()}"); p.wait_for_timeout(150)
        p.evaluate("(lb)=>{document.querySelectorAll('#chkPan details').forEach(function(d){d.open=true});var r=[].slice.call(document.querySelectorAll('#chkPan .cix .rw')).filter(function(x){return x.dataset.v===lb})[0];if(r)r.querySelector('button').click()}", lb)
        p.evaluate("()=>{var P=document.getElementById('chkPan');if(P)P.hidden=true}"); p.wait_for_timeout(2500)
    for case in ('lulu', 'camp', 'human'):
        o = ack_probe(p, case); p.wait_for_timeout(1500); o['ssml'] = p.evaluate('()=>window.__ssml.slice()')   # 合成(SSML)は非同期で届く
        sy = [y for y in o.get('says', []) if y['t'] in ('Oh, close!', 'Understood.')]
        ss = o.get('ssml', [])
        if case in ('lulu', 'camp'):
            chk('r3 相槌 ルルが話し相手(%s): 基準 .95 で呼ばれ(sayNpc(th))、合成は Ana・+15%%' % case, len(sy) == 1 and abs(sy[0]['rate'] - .95) < .001 and sy[0]['sp'] == 'lulu'
                and any('AnaNeural' in x and 'rate="+15%"' in x for x in ss), (sy, [x[-120:] for x in ss]))
        else:
            chk('r3 相槌 人間のNPC(%s): 速さ 1.0 のまま(rate 指定なし・Ana でない)' % o.get('npcSp'), len(sy) == 1 and sy[0]['rate'] == 1 and sy[0]['sp'] != 'lulu'
                and ss and all('AnaNeural' not in x and 'rate="' not in x for x in ss), (sy, [x[-120:] for x in ss]))
    p.context.close()
    bsrc2 = open(os.path.join(ROOT, 'tour-src', 'build.py'), encoding='utf-8').read()
    chk('r3 build.py の相槌の呼び出しは AZV.ackRate 経由(直書きの sayNpc(th,1, に戻っていない)', "sayNpc(th,(typeof AZV!=='undefined'&&AZV?AZV.ackRate(th,G.scene.pitch):1),G.scene.pitch,gd(" in bsrc2)
    chk('r3 azvoice.js の ackRate は決定値(A.luStd)を返し、数値の直書きがない', 'A.ackRate=function' in az and 'A.luStd:1' in az and not re.search(r'ackRate=function[^\n]*1\.15', az))
    pg = [open(f, encoding='utf-8').read() for f in pages]
    chk('r3 全15ページ: 相槌は AZV.ackRate 経由で、sayNpc(th,1, が残っていない', len(pg) == 15 and all('AZV.ackRate(th,' in t and 'sayNpc(th,1,' not in t for t in pg), [os.path.relpath(f, ROOT) for f, t in zip(pages, pg) if 'AZV.ackRate(th,' not in t or 'sayNpc(th,1,' in t])
    br.close()

tags = sorted(set(':'.join(t.split(':')[:2]) for t, _, _ in LUSSML))
print('     ルルの合成があった経路:', tags)
for want in ('nbo:win_decl', 'nbo:nbo_pool', 'nbo:camp_demo1', 'nbo:【旧デモ】口の形 u-e(合宿)', 'nbo:カール 1回目'):
    chk('r2 %s でルルが Azure の声で話した' % want, any(t.startswith(want) for t, _, _ in LUSSML))
allok = all('pitch="-6%"' in x and 'en-US-AnaNeural' in x and f == 3 for _, x, f in LUSSML)
chk('r2 ルルの合成は全部 Ana・ピッチ -6%%・48kHz/192kbps(%d件)' % len(LUSSML), bool(LUSSML) and allok, [(t, x[-160:], f) for t, x, f in LUSSML if not ('pitch="-6%"' in x and f == 3)][:3])
def rate_of(x):
    m = re.search(r'rate="([+-]\d+)%"', x); return int(m.group(1)) if m else 0
rs = {}
for t, x, f in LUSSML: rs.setdefault(rate_of(x), []).append(t)
print('     ルルの rate の内訳:', {k: len(v) for k, v in sorted(rs.items())})
chk('r2 ルルの rate は +15%(決定値)か、口の形の実演(-15%=.85)だけ', all(k == 15 or (k == -15 and all('口の形' in t for t in v)) for k, v in rs.items()), {k: v[:3] for k, v in rs.items() if k != 15})
chk('r2 ルルの札なのに Azure を通らない(古い読み上げ)台詞 0', not NATIVE, NATIVE[:4])
print('\n失敗', len(bad), bad)
sys.exit(1 if bad else 0)

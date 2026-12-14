# -*- coding: utf-8 -*-
"""タスク127「音声のAzure化」の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_azure127.py
Azure(トークン・Speech SDK・<audio>)は全部にせもの(モック)。実際の Azure との通信・端末の音・iOS の自動再生は確認できない(未確認)。
(1) 声の割り当て: 表(docs/voice-assignment.md)の声だけが対応表に入る。Maisie/Ava は無い。Ana=ルルだけ、Thomas=先生だけ。実在しない声名が無い
(2) 場面の話者: ナイロビの場面で、NPCの台詞が「その国の表の声」で合成される。キングのカンペ・おてほんは Azure に送らない(従来の読み上げ)
(3) ルル/先生: ルル=Ana + pitch -6%・先生=Thomas(ピッチ加工なし)・rate が SSML に入る
(4) 事前ファイル: manifest にある台詞は事前ファイルを使い、SDK を呼ばない
(5) 失敗: トークン503・SDKの失敗・合成の失敗・再生の拒否・時間切れ・オフライン・?azv=offで、静かに従来の読み上げへ。done が1回だけ呼ばれる・エラーが出ない・日本語/エラー文が画面に出ない
(6) 鍵: ページに鍵・Ocp-Apim・subscription key の文字が無い"""
import os, sys, re, json, hashlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, ROOT
from playwright.sync_api import sync_playwright

HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,PREF:PREF,DLG:DLG,say:say,sayAs:sayAs,sayLulu:sayLulu,sayNpc:sayNpc,AZV:AZV};"
INIT = """
window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
window.__spoken=[];window.__ssml=[];window.__azMode='ok';window.__played=[];window.__audioMode='ok';
try{speechSynthesis.speak=function(u){window.__spoken.push(u.text);setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}
window.SpeechSDK={SpeechConfig:{fromAuthorizationToken:function(){return {}}},SpeechSynthesisOutputFormat:{Audio24Khz48KBitRateMonoMp3:1},ResultReason:{SynthesizingAudioCompleted:9,Canceled:1},
 SpeechSynthesizer:function(){this.speakSsmlAsync=function(ssml,ok,err){window.__ssml.push(ssml);var m=window.__azMode;
  if(m==='hang')return;if(m==='err'){setTimeout(function(){err('boom')},5);return}
  setTimeout(function(){ok({reason:m==='fail'?1:9,audioData:new ArrayBuffer(m==='fail'?0:64)})},5)};this.close=function(){}}};
window.Audio=function(){var me=this;me.src='';me.volume=1;me.playbackRate=1;me.pause=function(){};
 me.play=function(){window.__played.push({src:me.src,vol:me.volume,rate:me.playbackRate});
  if(window.__audioMode==='deny')return Promise.reject({name:'NotAllowedError'});
  if(me.src.indexOf('data:')!==0)setTimeout(function(){if(me.onended)me.onended()},15);return Promise.resolve()}};
"""
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, EXPOSE + HOOK, 1))
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
TOKRE = re.compile(r'https://kanpe-speech-relay\..*/token$')
def tok_ok(route, req):
    route.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps({'token': 'MOCK', 'region': 'eastus', 'expiresInSec': 600}))
def tok_503(route, req):
    route.fulfill(status=503, headers={'access-control-allow-origin': '*'}, body='{"error":"not_configured"}')
def mk(br, tokh=tok_ok, query='?check=1', man=None, prefs=None, pre=''):
    ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT + pre)
    ctx.add_init_script("localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));" + ("localStorage.setItem('kd_prefs_v1',%s);" % json.dumps(json.dumps(prefs)) if prefs else ''))
    p = ctx.new_page(); p.route('**/tour/index.html*', hooked); p.route(TOKRE, tokh)
    p.route('**/tour/assets/voice/manifest.json', (lambda r, q: r.fulfill(status=200, content_type='application/json', body=json.dumps(man))) if man is not None else (lambda r, q: r.fulfill(status=404, body='')))
    p.goto(base + '/tour/index.html' + query); p.wait_for_timeout(1500); return p
def enter(p, vid):
    p.mouse.click(215, 450); p.wait_for_timeout(600)
    p.evaluate("()=>document.getElementById('chkBtn').click()"); p.wait_for_timeout(150)
    p.evaluate("(v)=>{[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent===v})[0].click()}", vid); p.wait_for_timeout(600)
    p.click('.btn.go')
def close(p):
    try: p.unroute_all(behavior='ignoreErrors')
    except Exception: pass
    p.context.close()
def ssml_voices(p): return p.evaluate("()=>window.__ssml.map(function(s){var m=/<voice name=\"([^\"]+)\"/.exec(s);return m?m[1]:''})")

# ---------- (1) 対応表 ----------
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import voice_data, data
payload, rep = voice_data.azv_payload(data.D)
vals = set(payload['sp'].values())
tbl = open(os.path.join(ROOT, 'docs', 'voice-assignment.md'), encoding='utf-8').read()
chk('1a Maisie/Ava が対応表にない', not any(('Maisie' in v or 'Ava' in v) for v in vals))
chk('1b Ana はルルだけ', [k for k, v in payload['sp'].items() if v == 'en-US-AnaNeural'] == ['lulu'], [k for k, v in payload['sp'].items() if v == 'en-US-AnaNeural'])
chk('1c Thomas は先生だけ', [k for k, v in payload['sp'].items() if v == 'en-GB-ThomasNeural'] == ['eikai_teacher'])
chk('1d 全部の声が表(正本)にある', all(v in tbl for v in vals), [v for v in vals if v not in tbl][:5])
nov = [x['key'] for x in rep if not x.get('voice')]   # タスク135: 友達(fr_<code>・fr_n_<host>)にも声がある
chk('1f 全部の国の話者に声がある(バンコクを含む。声なしは合宿と、固定キャラの商人(124)だけ。友達はタスク135で声あり・賢者はタスク134で声あり)', [k for k in nov if not k.endswith(':merchant')] == ['camp'] and any(k.startswith('bkk:') for k in payload['sp']), nov)
chk('1f3 賢者(134)は en-GB-AlfieNeural・先生(Thomas)とは別の声', payload['sp'].get('sage') == 'en-GB-AlfieNeural' and payload['sp'].get('sage') != payload['sp'].get('eikai_teacher'), payload['sp'].get('sage'))
chk('1f2 商人(124)は6都市とも声なし(固定キャラ。声はPM決定待ち)', len([k for k in nov if k.endswith(':merchant')]) == 6, nov)
chk('1e ルルのピッチ -6%', payload['pitch'].get('lulu') == '-6%')

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    # ---------- (3) ルル/先生 の声と SSML ----------
    p = mk(br); p.wait_for_function("()=>window.__T&&window.__T.AZV"); p.evaluate("()=>{window.__T.PREF.voice=100;window.__T.PREF.silent=0}")
    r = p.evaluate("()=>new Promise(function(res){var n=0;__T.sayLulu('Nice to meet you!',.9,1.35,function(){n++;setTimeout(function(){res(n)},100)})})")
    chk('3a ルル: 完了コールバックが1回', r == 1, r)
    s = p.evaluate("()=>window.__ssml.slice()")
    chk('3b ルル=Ana + pitch -6%', len(s) == 1 and 'en-US-AnaNeural' in s[0] and 'pitch="-6%"' in s[0], s[:1])
    chk('3c rate が入る(0.9→-10%)', len(s) == 1 and 'rate="-10%"' in s[0], s[:1])
    pl = p.evaluate("()=>window.__played.slice(-1)[0]"); chk('3d 音量・速度が設定どおり', pl and abs(pl['vol'] - 1) < .01 and abs(pl['rate'] - 1) < .01, pl)
    p.evaluate("()=>new Promise(function(res){__T.sayAs('eikai_teacher','Welcome to the cafe.',.95,1,function(){setTimeout(res,100)})})")
    s = p.evaluate("()=>window.__ssml.slice(-1)[0]")
    chk('3e 先生=Thomas・ピッチ加工なし', 'en-GB-ThomasNeural' in s and 'pitch=' not in s, s)
    n0 = len(p.evaluate("()=>window.__ssml"))
    p.evaluate("()=>new Promise(function(res){__T.say('Take your time.',.8,1,function(){setTimeout(res,100)},'king')})")
    chk('3f キング(who=king)は Azure にしない', len(p.evaluate("()=>window.__ssml")) == n0 and 'Take your time.' in p.evaluate("()=>window.__spoken"))
    p.evaluate("()=>new Promise(function(res){__T.say('Plain line.',.8,1,function(){setTimeout(res,100)})})")
    chk('3g 話者の指定なし・ルルの印なし → 従来の読み上げ', len(p.evaluate("()=>window.__ssml")) == n0 and 'Plain line.' in p.evaluate("()=>window.__spoken"))
    chk('3h エラーなし', p.evaluate("()=>window.__errs") == [], p.evaluate("()=>window.__errs"))
    close(p)
    # ---------- (2) 場面のNPC ----------
    p = mk(br); enter(p, 'nbo_java1'); p.wait_for_timeout(2500)
    info = p.evaluate("()=>({sp:__T.G.scene.lastSp,v:window.__ssml.map(function(s){return /<voice name=\"([^\"]+)\"/.exec(s)[1]}),txt:window.__ssml.map(function(s){return s.replace(/<[^>]+>/g,'')}),spoken:window.__spoken.slice(),trace:__T.AZV.trace.slice(),cue:(__T.G.scene.turns[0]||{}).cue,npc:(__T.G.scene.turns[0]||{}).npc})")
    exp = payload['sp'].get('nbo:' + str(info['sp']))
    chk('2a ナイロビのNPCの台詞が表の声で合成される', bool(info['v']) and exp and info['v'][0] == exp, info)
    chk('2b その声は Ana/Thomas ではない', info['v'] and info['v'][0] not in ('en-US-AnaNeural', 'en-GB-ThomasNeural'))
    chk('2c キングのカンペは Azure に送らない', not any(info['cue'] and (info['cue'].replace('*', '') in t) for t in info['txt']), info['txt'])
    chk('2d NPCの台詞の本文が合成された', any(info['npc'] and info['npc'][:20] in t for t in info['txt']))
    chk('2e エラーなし', p.evaluate("()=>window.__errs") == [])
    close(p)
    # ---------- (4) 事前ファイル ----------
    txt = 'Pre made line.'; vo = 'en-US-AnaNeural'
    h = hashlib.sha256(('%s|%s|%.2f|%s' % (vo, '-6%', .9, txt)).encode('utf-8')).hexdigest()[:20]
    p = mk(br, man={h: h + '.mp3'})
    p.route('**/tour/assets/voice/%s.mp3' % h, lambda r, q: r.fulfill(status=200, content_type='audio/mpeg', body=b'ID3' + b'\0' * 64))
    p.evaluate("()=>{window.__ssml=[];window.__played=[]}")
    p.evaluate("()=>new Promise(function(res){__T.sayLulu('Pre made line.',.9,1.35,function(){setTimeout(res,100)})})")
    chk('4a 事前ファイルがあれば SDK を呼ばない', p.evaluate("()=>window.__ssml.length") == 0 and p.evaluate("()=>window.__played.length") >= 1, p.evaluate("()=>window.__ssml.length"))
    chk('4b 事前ファイルで再生された(blob)', p.evaluate("()=>window.__played.slice(-1)[0].src.indexOf('blob:')===0"))
    close(p)
    # ---------- (5) 失敗 → 静かに従来の読み上げ ----------
    def fall(name, **kw):
        mode = kw.pop('mode', 'ok'); aud = kw.pop('aud', 'ok'); setup = kw.pop('setup', '')
        p = mk(br, **kw); p.wait_for_function("()=>window.__T&&window.__T.AZV")
        p.evaluate("(a)=>{window.__azMode=a[0];window.__audioMode=a[1];window.__T.AZV.START_MS=700;" + setup + "}", [mode, aud])
        r = p.evaluate("()=>new Promise(function(res){var n=0;__T.sayLulu('Fallback test line.',.9,1.35,function(){n++});setTimeout(function(){res(n)},2600)})")
        sp = p.evaluate("()=>window.__spoken.indexOf('Fallback test line.')>=0")
        body = p.evaluate("()=>document.body.innerText")
        chk('5 ' + name + ': 従来の読み上げに戻る・done は1回・エラーなし', sp and r == 1 and p.evaluate("()=>window.__errs") == [] and not re.search(r'error|エラー|503', body, re.I), (sp, r))
        close(p)
    fall('トークン503', tokh=tok_503)
    fall('合成の失敗(fail)', mode='fail')
    fall('合成の例外(err)', mode='err')
    fall('合成が返らない(時間切れ)', mode='hang')
    fall('再生の拒否', aud='deny')
    fall('?azv=off', query='?check=1&azv=off')
    # タスク148: PREF.silent は Azure の声を止めない(A.enabled に silent の条件なし)。確認は test_silent148.py (S6/H7)
    fall('オフライン', pre="Object.defineProperty(navigator,'onLine',{get:function(){return false}});")
    # 2回続けて失敗 → 60秒は試さない
    p = mk(br, tokh=tok_503); p.wait_for_function("()=>window.__T&&window.__T.AZV")
    p.evaluate("()=>new Promise(function(res){__T.sayLulu('A one.',.9,1.35);setTimeout(function(){__T.sayLulu('A two.',.9,1.35)},400);setTimeout(res,900)})")
    chk('5x 2回失敗したら60秒はトークンを取りにいかない', p.evaluate("()=>__T.AZV.downUntil>Date.now()"))
    close(p)
    br.close()
# ---------- (6) 鍵 ----------
bad_key = []
for f in os.listdir(os.path.join(ROOT, 'tour')) + []:
    pass
for root, _, fs in os.walk(ROOT):
    if '/.git' in root or 'node_modules' in root: continue
    for f in fs:
        if f.endswith('.html'):
            t = open(os.path.join(root, f), encoding='utf-8', errors='ignore').read()
            if re.search(r'Ocp-Apim-Subscription-Key|fromSubscription\(', t): bad_key.append(os.path.join(root, f))
chk('6 ページに鍵の取り込み(fromSubscription / Subscription-Key)がない', not bad_key, bad_key[:3])
print('\nNG: %d' % len(bad) if bad else '\nALL OK'); sys.exit(1 if bad else 0)

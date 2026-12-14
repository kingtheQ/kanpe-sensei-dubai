# -*- coding: utf-8 -*-
"""タスク153「Azure声の既定フォーマットを hi に・再生側に小さなゲイン」の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_azgain153.py
Azure・Speech SDK・<audio>・AudioContext は全部にせもの(モック)。実際の音の聞こえ方(こもり・音量・歪み)は実機でしか分からない(未確認)。
(1) 既定の出力フォーマットが hi(Audio48Khz192KBitRateMonoMp3)。?azfmt=mid / ?azfmt=cur は従来どおり効く
(2) ゲイン: AudioContext が動いていれば <audio> を GainNode(1.25)経由にする。audio.volume は従来どおり(上限1.0・VOLX)
(3) フォールバック: AudioContext が止まったまま／無い場合は <audio> をつながない(従来どおり素のまま鳴る)。つなぐのは1回だけ
(4) 端末TTS側(お手本・カンペ)は変更なし: キングの読み上げは Azure も GainNode も通らない"""
import os, sys, re, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, ROOT
from playwright.sync_api import sync_playwright

HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,PREF:PREF,say:say,sayLulu:sayLulu,AZV:AZV};"
INIT = """
window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
window.__spoken=[];window.__fmts=[];window.__played=[];window.__gain=[];window.__src=[];window.__ctxMode='running';
try{speechSynthesis.speak=function(u){window.__spoken.push(u.text);setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}
window.SpeechSDK={SpeechConfig:{fromAuthorizationToken:function(){var c={};return c}},
 SpeechSynthesisOutputFormat:{Audio24Khz48KBitRateMonoMp3:1,Audio24Khz160KBitRateMonoMp3:2,Audio48Khz192KBitRateMonoMp3:3},ResultReason:{SynthesizingAudioCompleted:9,Canceled:1},
 SpeechSynthesizer:function(cfg){window.__fmts.push(cfg.speechSynthesisOutputFormat);this.speakSsmlAsync=function(ssml,ok,err){setTimeout(function(){ok({reason:9,audioData:new ArrayBuffer(64)})},5)};this.close=function(){}}};
window.Audio=function(){var me=this;me.src='';me.volume=1;me.playbackRate=1;me.pause=function(){};
 me.play=function(){window.__played.push({src:me.src,vol:me.volume});if(me.src.indexOf('data:')!==0)setTimeout(function(){if(me.onended)me.onended()},15);return Promise.resolve()}};
window.AudioContext=function(){var me=this;me.state=window.__ctxMode;me.destination={};me.resume=function(){return Promise.resolve()};
 me.createMediaElementSource=function(a){window.__src.push(1);return {connect:function(n){}}};
 me.createGain=function(){var g={gain:{value:1},connect:function(){}};window.__gain.push(g);return g}};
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
def mk(br, query='?check=1', pre=''):
    ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT + pre)
    ctx.add_init_script("localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
    p = ctx.new_page(); p.route('**/tour/index.html*', hooked); p.route(TOKRE, tok_ok)
    p.route('**/tour/assets/voice/manifest.json', lambda r, q: r.fulfill(status=404, body='{}'))
    p.goto(base + '/tour/index.html' + query); p.wait_for_timeout(1500)
    p.wait_for_function("()=>window.__T&&window.__T.AZV"); p.evaluate("()=>{window.__T.PREF.voice=100;window.__T.PREF.silent=0}"); return p
def lulu(p, t='Nice to meet you!'):
    p.evaluate("(t)=>new Promise(function(res){__T.sayLulu(t,1,1,function(){setTimeout(res,100)})})", t)
def close(p):
    try: p.unroute_all(behavior='ignoreErrors')
    except Exception: pass
    p.context.close()

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    # (1) フォーマット
    for q, exp, nm in (('?check=1', 3, '既定=hi'), ('?check=1&azfmt=hi', 3, '?azfmt=hi'), ('?check=1&azfmt=mid', 2, '?azfmt=mid は 24kHz/160kbps'), ('?check=1&azfmt=cur', 1, '?azfmt=cur は 24kHz/48kbps')):
        p = mk(br, q); lulu(p); f = p.evaluate("()=>window.__fmts.slice()")
        chk('1 ' + nm, f == [exp], f); close(p)
    # (2) ゲイン(動いている AudioContext)
    p = mk(br); lulu(p); lulu(p, 'Second line.')
    chk('2a GainNode は1個だけ・値は 1.25', p.evaluate("()=>window.__gain.map(function(g){return g.gain.value})") == [1.25], p.evaluate("()=>window.__gain.length"))
    chk('2b <audio> をつなぐのは1回だけ(2回話しても)', p.evaluate("()=>window.__src.length") == 1)
    pl = [x for x in p.evaluate("()=>window.__played") if not x['src'].startswith('data:')]
    chk('2c audio.volume は従来どおり(1.0を超えない)', pl and all(0 <= x['vol'] <= 1 for x in pl), pl)
    chk('2d エラーなし', p.evaluate("()=>window.__errs") == [], p.evaluate("()=>window.__errs")); close(p)
    # (3) 止まったまま
    p = mk(br, pre="window.__ctxMode='suspended';"); lulu(p)
    chk('3a AudioContext が止まったまま → つながない(無音事故を避ける)', p.evaluate("()=>window.__src.length") == 0 and p.evaluate("()=>window.__gain.length") == 0)
    chk('3b それでも声は鳴る(再生は呼ばれる)', any(not x['src'].startswith('data:') for x in p.evaluate("()=>window.__played")))
    close(p)
    p = mk(br, pre="window.AudioContext=undefined;window.webkitAudioContext=undefined;"); lulu(p)
    chk('3c AudioContext が無い → 従来どおり鳴る・エラーなし', any(not x['src'].startswith('data:') for x in p.evaluate("()=>window.__played")) and p.evaluate("()=>window.__errs") == [])
    close(p)
    # (4) 端末TTS側
    p = mk(br); n0 = p.evaluate("()=>window.__gain.length")
    p.evaluate("()=>new Promise(function(res){__T.say('Take your time.',.8,1,function(){setTimeout(res,100)},'king')})")
    chk('4 キングの読み上げは端末TTSのまま(Azure・ゲインを通らない)', 'Take your time.' in p.evaluate("()=>window.__spoken") and p.evaluate("()=>window.__fmts.length") == 0 and p.evaluate("()=>window.__gain.length") == n0)
    close(p)
    br.close()
print('\n' + ('全部OK' if not bad else '失敗: %s' % bad)); sys.exit(1 if bad else 0)

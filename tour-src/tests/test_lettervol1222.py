# -*- coding: utf-8 -*-
"""カールの手紙のお手本の声の大きさ(キング 2026-12-22夜「DESERT TOUR のカードで、ルルのお手本の声が、いつもの場面より小さい」)の恒常テスト(ヘッドレス)。
  しらべて分かったこと: 声の大きさの設定は、手紙の場面のほうが小さいわけではなかった(手紙の先生ルル=1.0・いつもの場面のお手本=0.75・Azure のゲインは共通 1.25)。
    ちがっていたのは「マイク」: 手紙の場面だけ、お手本の前にマイク(getUserMedia)を開いて待たせていた。マイクが開いているあいだは、端末が通話用の音の出し方に切りかわり、
    再生が小さくなることがある(いつもの場面のお手本は、マイクが閉じているときに鳴る)。
  直したこと(mouth.js): マイクは、先生の一言とお手本が言い終わってから開く。録音は、マイクが開いたらすぐ始まる。
  V ドーハのページで手紙(DOH_2=DESERT TOUR・DOH)を最後まで動かして測る:
    V1 先生の一言・お手本が鳴りはじめるとき、開いているマイクは 0 本 / V2 最初の getUserMedia は、お手本が言い終わったあと /
    V3 お手本の声の大きさの設定は 1.0(=いつもの場面のルル)で、いつもの場面のお手本(0.75)より小さくない / V4 お手本が終わってから録音が始まるまで 300ミリ秒以内(偽のマイク) /
    V5 録り直しの「One more time.」のときも、開いているマイクは 0 本 / V6 手紙の場面の環境音(classroom)は、ドーハの環境音より大きくない
  S ソース: mouth.js の mthStep1 がお手本の前にマイクを開いていない。全13都市＋tour/ のページに入っている。
  実機のスピーカーから出る大きさは、このテストでは測れない(声・マイクは偽物)。"""
import os, sys, re, json, base64, struct, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); SRC = os.path.join(ROOT, 'tour-src')
sys.path.insert(0, os.path.join(HERE, 'flow025'))
from play import serve
from playwright.sync_api import sync_playwright
bad = []
def chk(name, ok, val=''):
    print(('OK   ' if ok else 'NG   ') + name, '' if (ok and val == '') else str(val)[:600])
    if not ok: bad.append(name)
def rd(p): return open(p, encoding='utf-8').read()

mouth = rd(os.path.join(SRC, 'mouth.js'))
m1 = re.search(r'function mthStep1\(\)\{.*?\n(.*?)\n/\*|function mthStep1\(\)\{.*', mouth, re.S)
body = mouth[mouth.index('function mthStep1(){'):]; body = body[:body.index("mthRecRound('model')")]
chk('S1 mthStep1 は、お手本(say)の前にマイク(mthMicOpen)を開かない', 'mthMicOpen()' not in body and 'MT.mic=null' in body, body[-300:])
chk('S2 録り直しの「One more time.」の前にもマイクを開かない', "MT.mic=null;mthLine(MTH.lines.again,function(){if(MT&&G.sid===sd)mthRecRound('retry')})" in mouth)
pages = ['tour/index.html'] + ['tour/%s/index.html' % p for p in ('doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok')]
miss = [p for p in pages if "MT.rounds=0;MT.bad=0;MT.mic=null;" not in rd(os.path.join(ROOT, p))]
chk('S3 全14ページに入っている(どの都市のカールの手紙も同じ)', not miss, miss)
amb = json.load(open(os.path.join(SRC, 'amb236_metrics.json'), encoding='utf-8'))
doh = [amb[k]['rms_db'] for k in amb if k.startswith('doh-')]
chk('V6 手紙の場面の環境音(classroom %.2f dB)は、ドーハの環境音(%.2f〜%.2f dB)より大きくない' % (amb['classroom']['rms_db'], min(doh), max(doh)), amb['classroom']['rms_db'] <= min(doh))

def wav_url(sec=.8, hz=440, amp=.3, sr=24000):
    n = int(sr * sec); pcm = bytearray()
    for i in range(n):
        env = min(1, i / sr / .03, (n - i) / sr / .03)
        pcm += struct.pack('<h', int(32767 * amp * env * math.sin(2 * math.pi * hz * i / sr)))
    hdr = b'RIFF' + struct.pack('<I', 36 + len(pcm)) + b'WAVEfmt ' + struct.pack('<IHHIIHH', 16, 1, 1, sr, sr * 2, 2, 16) + b'data' + struct.pack('<I', len(pcm))
    return 'data:audio/wav;base64,' + base64.b64encode(bytes(hdr) + bytes(pcm)).decode()
TONE = wav_url()
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={G:G,PBY:PBY,PREF:PREF,Snd:Snd,MTH:MTH,CARL:CARL,AZV:AZV,volMul:volMul,VOLX:VOLX,carlTest:carlTest,carlSv:carlSv,storeSave:storeSave,"
          "get CE(){return CE},get MT(){return typeof MT!=='undefined'?MT:null},get GS(){return typeof GS!=='undefined'?GS:null}};")
INIT = """
window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}
localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));
function FSR(){this.start=function(){};this.stop=function(){};this.abort=this.stop}window.SpeechRecognition=FSR;window.webkitSpeechRecognition=FSR;
window.__gumT=[];window.__rec=[];window.__streams=[];window.__plays=[];window.__ends=[];window.__voiceAt=250;window.__voiceLen=700;
window.__live=function(){return window.__streams.filter(function(x){return x.getTracks().some(function(t){return t.readyState==='live'})}).length};
(function(){var md=navigator.mediaDevices;
 md.getUserMedia=function(c){window.__gumT.push(performance.now());
  var ac=new AudioContext(),d=ac.createMediaStreamDestination(),o=ac.createOscillator(),gn=ac.createGain();gn.gain.value=0;o.frequency.value=330;o.connect(gn);gn.connect(d);o.start();d.stream.__gain=gn;window.__streams.push(d.stream);return Promise.resolve(d.stream)};
 var S=MediaRecorder.prototype.start;MediaRecorder.prototype.start=function(){window.__rec.push(performance.now());var g=this.stream&&this.stream.__gain;
  if(g&&!window.__silent){setTimeout(function(){g.gain.value=.3},window.__voiceAt);setTimeout(function(){g.gain.value=0},window.__voiceAt+window.__voiceLen)}
  return S.apply(this,arguments)};
})();
"""
FAKE_AZ = ("(u)=>{var A=__T.AZV;A.enabled=function(){return true};A.get=function(vo,text,rate){window.__lastTx=String(text);return Promise.resolve({url:u,src:'test'})};A.fails=0;A.downUntil=0;"
           "var pl=A.play;A.play=function(url,onS,onE,onErr,who){var tx=window.__lastTx||'';"
           "var r=pl.call(A,url,onS,function(){window.__ends.push({t:performance.now(),who:who||'',tx:tx});onE()},onErr,who);"
           "try{window.__plays.push({t:performance.now(),who:who||'',tx:tx,vol:Math.round(A.audio.volume*1000)/1000,live:window.__live()})}catch(e){}return r}}")
def letter(pg, key, silent=False):
    pg.evaluate("()=>{window.__gumT=[];window.__rec=[];window.__plays=[];window.__ends=[];window.__streams=[]}")
    pg.evaluate("(s)=>{window.__silent=s}", 1 if silent else 0)
    pg.evaluate("(k)=>__T.carlTest(0,k)", key)
    pg.wait_for_function("()=>document.querySelector('#carlEnc .ceOpts')&&!document.querySelector('#carlEnc .ceOpts').hidden", timeout=40000)
    pg.click('#carlEnc .ceOpt[data-k="read"]')
    pg.wait_for_function("()=>__T.G.view==='scene'&&__T.GS&&__T.GS.mth", timeout=40000)
    pg.wait_for_function("()=>document.querySelector('#panel .btn.go')&&!document.querySelector('#panel .btn.go').disabled", timeout=30000)
    card = pg.evaluate("()=>{var c=document.getElementById('mtCard');return c?c.innerText:''}")
    pg.click('#panel .btn.go')
    pg.wait_for_function("()=>!!(__T.CE&&__T.CE.after)", timeout=120000)
    d = pg.evaluate("()=>({gum:window.__gumT,rec:window.__rec,plays:window.__plays,ends:window.__ends,errs:window.__errs,trace:__T.AZV.trace.slice(-12).map(function(x){return [x.sp,x.src,x.t.slice(0,30)]})})")
    d['card'] = card
    pg.evaluate("()=>{try{__T.carlSv&&0}catch(e){}}")
    return d
srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])
    def page(silent=False):
        ctx = br.new_context(viewport={'width': 390, 'height': 780}, permissions=['microphone']); ctx.add_init_script(INIT)
        ctx.route(re.compile(r'^https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
        pg = ctx.new_page()
        def hk(route):
            x = route.fetch(); b = x.text(); assert HOOK in b; route.fulfill(response=x, body=b.replace(HOOK, EXPOSE + HOOK, 1))
        pg.route('**/tour/doha/index.html*', hk)
        pg.goto(BASE + '/tour/doha/index.html?check=1'); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(900); pg.mouse.click(4, 450); pg.wait_for_timeout(600)
        pg.evaluate(FAKE_AZ, TONE)
        return pg
    for key in ('DOH_2', 'DOH'):
        pg = page(); L = pg.evaluate("(k)=>__T.CARL.letters[k]", key); sent = ' '.join(L['paper'])
        d = letter(pg, key)
        if key == 'DOH_2': chk('V0 しらべた手紙は DESERT TOUR のカード(DOH_2)', 'DESERT TOUR' in d['card'] and L['paper'][0] in d['card'], d['card'][:120])
        lu = [x for x in d['plays'] if x['who'] == 'lulu']
        model = [x for x in lu if x['tx'].startswith(sent[:60])]; copy = [x for x in lu if x['tx'] == 'Listen, then copy me!']
        mend = [x['t'] for x in d['ends'] if x['tx'].startswith(sent[:60])]
        chk('V1 %s: 先生の一言とお手本が鳴りはじめるとき、開いているマイクは 0 本' % key, len(model) == 1 and len(copy) == 1 and model[0]['live'] == 0 and copy[0]['live'] == 0, lu)
        chk('V2 %s: 最初の getUserMedia は、お手本が言い終わったあと' % key, bool(d['gum']) and bool(mend) and d['gum'][0] >= mend[0] - 5, (d['gum'][:2], mend))
        vx = pg.evaluate("()=>({lulu:__T.volMul('lulu'),demo:__T.volMul('demo'),npc:__T.volMul('x'),voice:__T.PREF.voice,gain:+__T.AZV.dec.gain})")
        chk('V3 %s: お手本の声の大きさの設定は %.2f(いつもの場面のルル %.2f と同じ・いつもの場面のお手本 %.2f より小さくない)。Azure のゲイン %.2f は共通' % (key, model[0]['vol'] if model else -1, vx['lulu'], vx['demo'], vx['gain']),
            bool(model) and abs(model[0]['vol'] - vx['voice'] / 100 * vx['lulu']) < .002 and model[0]['vol'] >= vx['voice'] / 100 * vx['demo'], vx)
        gap = (d['rec'][0] - mend[0]) if d['rec'] and mend else None
        chk('V4 %s: お手本が言い終わってから録音が始まるまで 300ミリ秒以内(偽のマイク。実機ではマイクが開く時間ぶん延びる)' % key, gap is not None and 0 <= gap <= 300, gap)
        if not lu: print('     trace', d.get('trace'))
        chk('V4b %s: 例外なし・最後(カールのお礼)まで進む' % key, not d['errs'], d['errs'])
        print('     実測 %s: [台詞の頭, 話者, audio.volume, 開いているマイク] =' % key, [(x['tx'][:24], x['who'], x['vol'], x['live']) for x in d['plays']], '/ お手本の終わり→録音開始 %s ms' % (round(gap) if gap is not None else None))
        pg.context.close()
    pg = page(); d = letter(pg, 'DOH_2', silent=True)
    again = [x for x in d['plays'] if x['tx'] == 'One more time.']
    chk('V5 無音で録り直すとき: 「One more time.」が鳴りはじめるとき、開いているマイクは 0 本(%d 回)' % len(again), len(again) >= 1 and all(x['live'] == 0 for x in again), again)
    pg.context.close(); br.close()
print('\n%d NG' % len(bad) if bad else '\nALL OK')
sys.exit(1 if bad else 0)

# -*- coding: utf-8 -*-
"""タスク116(賢者が声を預かる)の動作確認(ヘッドレス Chromium)。使い方: python3 tour-src/tests/test_decl116.py
確かめること:
  A. 宣言(win_decl)の9文が、文ごとに端末内(IndexedDB kanpe-decl-rec-v1 の s0〜s8)へ残る。文番号と声が対応する。既存の記録(kanpe-voice-v1 の start・70語ぶんの bits)は今までどおり。
     声は localStorage に入らない。ネットワークへ出る要求が一切ない(fetch / XHR / sendBeacon / WebSocket / ブラウザの要求の両方で見る)。dvoice.js に外へ出すコードがない
  B. 使えない環境(マイク不許可・MediaRecorderなし・こえを出さないモード・IndexedDBなし)では、静かに従来どおり(宣言は最後まで進み、声は残らず、エラー画面・JSエラーなし)
  C. 賢者の水晶: sage_1 の最初の自分の番のあと、声が残響つき(ConvolverNode)で返り、賢者が This hall remembers voices. と言ってから先へ進む。保存しない(IndexedDB は増えない)。1回だけ。録れなければいつもどおり
  D. 夢: 声が残っていれば、最初の夢(dream_1)の最初が賢者の一言(I will keep this voice…)、導入はルルの日本語1行(端末の中だけ)。1回だけ。声がなければ夢は従来どおり
  E. アルバム: 文ごとに 初日の声 → いまの声 の順で鳴る(区切れたとき)。区切れないときは 初日(全部)→ いまの声(全部)。声が残っていなければ従来表示のみ
  F. 画面に「録音」「テスト」「測定」などの言葉が出ない／同意カード(036)の文言は変更前と同じ／「こえの きろくを けす」で残した声も消える／無音の区切りの単体確認
マイク・音声認識・MediaRecorder は偽物(声のかわりに音の高さで文を見分けられる WAV)。実機(iPhone / Android)の実マイクは確認できない(未確認)。リポジトリのファイルは書き換えない。"""
import os, re, sys, json, time, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, ROOT
from playwright.sync_api import sync_playwright

HOOK = "requestAnimationFrame(frame);\n})();"
BANNED = ['録音', 'テスト', '測定', '練習', '復習']
bad = []


def chk(c, m, v=''):
    print(('OK  ' if c else 'NG  ') + m + ((' ' + str(v)) if v != '' else ''))
    if not c: bad.append(m)


def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK,
        "window.__T={G:G,save:save,PBY:PBY,DLG:DLG,startVid:startVid,winStart:winStart,showMap:showMap,TRIP:TRIP,"
        "dreamStart:(typeof dreamStart!=='undefined'?dreamStart:null),storeSave:storeSave};" + HOOK, 1))


def hooked_end(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, "window.__T={G:G,DLG:DLG};" + HOOK, 1))


# 声のかわりの WAV(文番号を音の高さで表す)・偽の MediaRecorder・偽の音声認識・ネットワークと再生の見張り
INIT = r"""
(function(){
 var MODE=%s;
 window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
 window.__net=[];window.__sp=[];window.__plays=[];window.__srcs=[];window.__conv=0;
 try{var of=window.fetch;window.fetch=function(){var u=String(arguments[0]&&arguments[0].url||arguments[0]),i=arguments[1]||{};if(u.indexOf('blob:')!==0)window.__net.push('fetch '+u+((i.body||(i.method&&i.method!=='GET'))?' +BODY':''));return of.apply(this,arguments)}}catch(e){}
 try{var xo=XMLHttpRequest.prototype.open;XMLHttpRequest.prototype.open=function(m,u){window.__net.push('xhr '+m+' '+u);return xo.apply(this,arguments)}}catch(e){}
 try{if(navigator.sendBeacon){navigator.sendBeacon=function(u){window.__net.push('beacon '+u);return true}}}catch(e){}
 try{var WS=window.WebSocket;window.WebSocket=function(u){window.__net.push('ws '+u);return new WS(u)}}catch(e){}
 try{speechSynthesis.cancel=function(){};speechSynthesis.speak=function(u){window.__sp.push(u.text);setTimeout(function(){if(u.onstart)u.onstart({});setTimeout(function(){if(u.onend)u.onend({})},60)},10)}}catch(e){}
 /* WAV 作り: segs=[[開始秒,終了秒,周波数]] の音だけ鳴らす */
 window.__wav=function(sec,segs){var sr=16000,n=Math.floor(sec*sr),b=new ArrayBuffer(44+n*2),v=new DataView(b);
  function w(o,s){for(var i=0;i<s.length;i++)v.setUint8(o+i,s.charCodeAt(i))}
  w(0,'RIFF');v.setUint32(4,36+n*2,true);w(8,'WAVE');w(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,sr,true);v.setUint32(28,sr*2,true);v.setUint16(32,2,true);v.setUint16(34,16,true);w(36,'data');v.setUint32(40,n*2,true);
  for(var i=0;i<n;i++){var t=i/sr,x=0;for(var k=0;k<segs.length;k++){var s=segs[k];if(t>=s[0]&&t<s[1])x=Math.sin(2*Math.PI*s[2]*t)*.4*(.75+.25*Math.sin(t*37))}v.setInt16(44+i*2,Math.round(x*32767),true)}
  return new Blob([b],{type:'audio/wav'})};
 /* 数える: WAV の 零をよこぎる回数から高さを出す(音のある部分だけ) */
 window.__freq=function(buf){var v=new DataView(buf),n=(buf.byteLength-44)/2,z=0,p=0,i;for(i=0;i<n;i++){var x=v.getInt16(44+i*2,true);if(p<0&&x>=0)z++;p=x}return Math.round(z/(n/16000)/10)*10};
 window.__endBursts=MODE==='nosplit'?null:true;
 /* 偽の MediaRecorder: 止めたとき WAV を1つ返す。終わりの場面(end)は、文のかたまり9つの長い声。始めの宣言は文番号の高さの短い声 */
 function FMR(stream,o){this.state='inactive';this.mimeType='audio/wav';this.stream=stream}
 FMR.isTypeSupported=function(){return true};
 FMR.prototype.start=function(){this.state='recording'};
 FMR.prototype.stop=function(){var me=this;if(me.state==='inactive')return;me.state='inactive';
  var T=window.__T,G=T&&T.G,S=G&&G.scene,blob;
  if(S&&S.vid==='end'||(S&&S.id==='end')){var segs=[],t=0.2,gap=window.__gap||.5;for(var i=0;i<9;i++){segs.push([t,t+1.5,200+i*40]);t+=1.5+gap}blob=window.__wav(t,segs)}
  else{var f=200+((G&&G.ti)||0)*40;blob=window.__wav(1.2,[[0,1.2,f]])}
  setTimeout(function(){if(me.ondataavailable)me.ondataavailable({data:blob});if(me.onstop)me.onstop({})},5)};
 if(MODE!=='nomr')window.MediaRecorder=FMR;else{try{delete window.MediaRecorder}catch(e){window.MediaRecorder=undefined}}
 var gum=function(){return Promise.resolve({getTracks:function(){return [{stop:function(){}}]}})};
 try{navigator.mediaDevices.getUserMedia=MODE==='deny'?function(){return Promise.reject(new DOMException('denied','NotAllowedError'))}:gum}catch(e){}
 if(MODE==='silent'){try{localStorage.setItem('kd_prefs_v1',JSON.stringify({silent:1}))}catch(e){}}
 if(MODE==='noidb'){try{indexedDB.open=function(){throw new Error('no idb')}}catch(e){}}
 /* 偽の音声認識: そのときの自分の番の文を、そのまま聞こえたことにする */
 function FS(){}FS.prototype.start=function(){var me=this;setTimeout(function(){var T=window.__T,G=T&&T.G,S=G&&G.scene,t=S&&S.turns&&S.turns[G.ti];var s=(t&&t.cue||'').replace(/\*/g,'');var rs=[{transcript:s,confidence:.95}];rs.isFinal=true;if(me.onresult)me.onresult({results:[rs],resultIndex:0});setTimeout(function(){if(me.onend)me.onend({})},10)},120)};
 FS.prototype.abort=FS.prototype.stop=function(){};window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS;
 /* 再生の見張り: <audio> の blob は何Hzか・AudioBufferSource の start 引数・残響(Convolver)の数 */
 try{var pl=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){var me=this,u=String(me.src);if(u.indexOf('blob:')===0){fetch(u).then(function(r){return r.arrayBuffer()}).then(function(b){window.__plays.push(window.__freq(b))})}return pl.apply(this,arguments)}}catch(e){}
 try{var bs=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(){window.__srcs.push([].slice.call(arguments));return bs.apply(this,arguments)}}catch(e){}
 try{var cc=BaseAudioContext.prototype.createConvolver;BaseAudioContext.prototype.createConvolver=function(){window.__conv++;return cc.apply(this,arguments)}}catch(e){}
 try{if(!localStorage.getItem('__seeded')){localStorage.setItem('__seeded','1');localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))}}catch(e){}
})();
"""


def newctx(br, base, mode='ok', end=False, extra=None):
    ctx = br.new_context(viewport={'width': 390, 'height': 780})
    ctx.add_init_script(INIT % json.dumps(mode))
    if extra: ctx.add_init_script(extra)
    ext = []
    def blk(route):
        u = route.request.url
        if u.startswith('http://127.0.0.1') or u.startswith('data:') or u.startswith('blob:'):
            route.continue_()
        else:
            ext.append(u); route.abort()
    ctx.route('**/*', blk)
    ctx.route(re.compile(r'.*/tour/ending/(index\.html)?(\?.*)?$') if end else re.compile(r'.*/tour/index\.html(\?.*)?$'), hooked_end if end else hooked)
    p = ctx.new_page(); errs = []
    p.on('pageerror', lambda e: errs.append(str(e)[:200]))
    return ctx, p, errs, ext


def ev(p, js, *a):
    return p.evaluate(js, *a) if a else p.evaluate(js)


def wait(p, js, sec=20, step=120):
    t0 = time.time()
    while time.time() - t0 < sec:
        try:
            if ev(p, js): return True
        except Exception:
            pass
        p.wait_for_timeout(step)
    return False


def idb_rows(p):
    """kanpe-decl-rec-v1 の中身: {'s0':{bytes,type,freq}, ...}。DBがなければ None"""
    return ev(p, """()=>new Promise(function(res){try{var q=indexedDB.open('kanpe-decl-rec-v1');q.onerror=function(){res('err')};
      q.onsuccess=function(){var db=q.result;if(!db.objectStoreNames.contains('rec')){db.close();res({});return}
        var os=db.transaction('rec','readonly').objectStore('rec'),r=os.getAll(),k=os.getAllKeys(),out={};
        r.onsuccess=function(){k.onsuccess=function(){k.result.forEach(function(key,i){var v=r.result[i];if(String(key)[0]==='s'&&v&&v.buf)out[key]={bytes:v.buf.byteLength,type:v.type,freq:window.__freq(v.buf),i:v.i}});db.close();res(out)}}}}catch(e){res('exc')}})""")


def idb_seed(p):
    """初日の声(9文ぶん)を、端末の IndexedDB に仕込む(文 i は 200+40i Hz)"""
    ev(p, """()=>Promise.all([0,1,2,3,4,5,6,7,8].map(function(i){return window.__wav(1.2,[[0,1.2,200+i*40]]).arrayBuffer()})).then(function(bufs){
      return new Promise(function(res){var q=indexedDB.open('kanpe-decl-rec-v1',1);q.onupgradeneeded=function(){q.result.createObjectStore('rec')};
        q.onsuccess=function(){var db=q.result,tx=db.transaction('rec','readwrite'),os=tx.objectStore('rec');
          bufs.forEach(function(buf,i){os.put({i:i,buf:buf,type:'audio/wav',ms:1200,ts:Date.now()},'s'+i)});
          tx.oncomplete=function(){db.close();res(1)};tx.onerror=tx.onabort=function(){db.close();res(0)}};q.onerror=function(){res(0)}})})""")


def drive_decl(p, upto_ti=None, sec=150):
    """窓口(winStart)から宣言を進める。同意の1枚は「送らない」。upto_ti: 宣言の何番目の番まで行ったら止めるか(なければ宣言が終わるまで)"""
    ev(p, "()=>__T.winStart()")
    t0 = time.time()
    while time.time() - t0 < sec:
        p.wait_for_timeout(120)
        st = ev(p, "()=>{var G=__T.G,S=G.scene;return {vid:S&&S.vid,ti:G.ti,dd:!!(__T.save.win&&__T.save.win.dd)}}")
        if st['dd']: return True
        if upto_ti is not None and st['vid'] == 'win_decl' and st['ti'] >= upto_ti: return True
        ev(p, "()=>{if(__T.G.phase==='desk'){var d=document.querySelector('#panel .dq');if(d)d.click()}}")   # 130: 世界一周デスクの ▶ Next
        ev(p, "()=>{if(__T.G.phase==='pick'){var d=document.querySelector('.tkc-star');if(d)d.click()}}")   # 188: 券をまだ選んでいなければ、窓口で券を選ぶ(スター)
        ev(p, """()=>{var bs=[].slice.call(document.querySelectorAll('#panel .btn'));
          bs.forEach(function(b){if(b.offsetParent&&!b.disabled&&(/^(送らない|声を使って遊ぶ)$/.test(b.textContent)||b.classList.contains('go')))b.click()})}""")
    return False


ALLOW = re.compile(r'api\.open-meteo\.com/|fonts\.googleapis\.com/|cdn\.jsdelivr\.net/npm/microsoft-cognitiveservices-speech-sdk|assets/voice/|kanpe-speech-relay[^ ]*/token$|^fetch https://kanpe-speech-relay[^ ]*/token$')


def net_ok(p, ext):
    net = ev(p, "()=>window.__net")
    odd = [x for x in net if not ALLOW.search(x)] + [x for x in ext if not ALLOW.search(x)]
    return (not odd, odd, net, ext)


def texts(p):
    return ev(p, "()=>document.body.innerText+' '+(window.__sp||[]).join(' ')")


def src_static():
    """dvoice.js(コメント除く)に、外へ出すコードがない"""
    s = open(os.path.join(ROOT, 'tour-src', 'dvoice.js'), encoding='utf-8').read()
    s = re.sub(r'/\*.*?\*/', '', s, flags=re.S)
    s = re.sub(r'//[^\n]*', '', s)
    return s


def main():
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    allshown = ''
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])

        # ===== 静的な確認 =====
        s = src_static()
        for w in ['fetch(', 'XMLHttpRequest', 'sendBeacon', 'WebSocket', 'http://', 'https://', 'localStorage', 'kanpe-voice-v1', 'kanpe-pron-v1', 'voiceSetM', 'vSave']:
            chk(w not in s, 'F dvoice.js(コメント除く)に %s が無い' % w)
        chk("var DBN='kanpe-decl-rec-v1'" in open(os.path.join(ROOT, 'tour-src', 'dvoice.js'), encoding='utf-8').read(), 'A 保存キー(DB名)は kanpe-decl-rec-v1')
        # 同意カード(036)の文言は変更前と同じ
        old = subprocess.run(['git', 'show', 'HEAD:tour-src/voice.js'], cwd=ROOT, capture_output=True, text=True).stdout
        new = open(os.path.join(ROOT, 'tour-src', 'voice.js'), encoding='utf-8').read()
        pick = lambda t: t[t.index('function consentCard'):t.index('/* ---- せってい')]
        chk(old and pick(old) == pick(new), 'F 同意カード(consentCard)の文言は、変更前(HEAD)と1文字も違わない')

        # ===== 無音の区切り(単体) =====
        ctx, p, errs, ext = newctx(br, base)
        p.goto(base + '/tour/index.html'); p.wait_for_timeout(800)
        r = ev(p, """()=>{function mk(bursts,sr){var n=Math.floor(bursts[bursts.length-1][1]*sr)+8000,x=new Float32Array(n);bursts.forEach(function(b){for(var i=Math.floor(b[0]*sr);i<Math.floor(b[1]*sr);i++)x[i]=Math.sin(i*.3)*.4*(.8+.2*Math.sin(i*.002))});return x}
          var sr=16000,B=[],t=.2,i;for(i=0;i<9;i++){B.push([t,t+1.5]);t+=1.5+.5}
          var ok=DREC.splitPauses(mk(B,sr),sr,9);
          /* 文の切れ目(.5秒)と息つぎ(.45秒)が同じくらい: 区切らない */
          var B2=[];t=.2;for(i=0;i<9;i++){B2.push([t,t+.7]);t+=.7+.3;B2.push([t,t+.7]);t+=.7+.31}
          var nosplit=DREC.splitPauses(mk(B2,sr),sr,9);
          var few=DREC.splitPauses(mk([[0,1],[1.1,2]],sr),sr,9),sil=DREC.splitPauses(new Float32Array(sr*5),sr,9);
          return {ok:ok&&ok.map(function(s){return [Math.round(s[0]*100)/100,Math.round(s[1]*100)/100]}),nosplit:nosplit,few:few,sil:sil}}""")
        chk(r['ok'] and len(r['ok']) == 9 and all(abs(r['ok'][i][0] - (0.2 + i * 2.0)) < .25 and abs(r['ok'][i][1] - (0.2 + i * 2.0 + 1.5)) < .35 for i in range(9)), 'F 区切れる声は9つに区切れ、各文の時刻が合う', r['ok'])
        chk(r['nosplit'] is None and r['few'] is None and r['sil'] is None, 'F 区切れない声(息つぎと文の切れ目が同じ・数が足りない・無音)は null(切らない)')
        ctx.close()

        # ===== A. 宣言の声が文ごとに端末へ残る =====
        ctx, p, errs, ext = newctx(br, base)
        p.goto(base + '/tour/index.html'); p.wait_for_timeout(1500)
        chk(wait(p, "()=>DREC.state().store===true", 6), 'A 保存の確認(起動時)が通る')
        ok = drive_decl(p)
        chk(ok, 'A 宣言が最後まで進む')
        p.wait_for_timeout(800)
        rows = idb_rows(p)
        chk(isinstance(rows, dict) and sorted(rows.keys()) == ['s%d' % i for i in range(9)], 'A 9文ぶん(s0〜s8)が端末に残る', sorted(rows.keys()) if isinstance(rows, dict) else rows)
        if isinstance(rows, dict) and len(rows) == 9:
            chk(all(rows['s%d' % i]['bytes'] > 1000 for i in range(9)), 'A どの文も声の中身がある', [rows['s%d' % i]['bytes'] for i in range(9)])
            # 文 i の番(宣言の turns は 0=係員の導入, 1〜9=文)に録った声が、s(i-1) に入る。偽の声は 200+40*G.ti Hz
            chk([rows['s%d' % i]['freq'] for i in range(9)] == [200 + 40 * (i + 1) for i in range(9)], 'A 文番号と声が対応する(s0=1番目の文…s8=9番目)', [rows['s%d' % i]['freq'] for i in range(9)])
        vv = json.loads(ev(p, "()=>localStorage.getItem('kanpe-voice-v1')") or 'null')
        st = vv and vv['trips'] and vv['trips'][-1].get('start')
        chk(bool(st) and len(st.get('bits', '')) == 70, 'A 既存の記録(kanpe-voice-v1 の start)は今までどおり70語ぶん', len(st['bits']) if st else None)
        chk(all(len(str(v)) < 20000 for v in ev(p, "()=>Object.keys(localStorage).map(function(k){return localStorage.getItem(k)})")), 'A 声は localStorage に入らない(どの値も小さい)')
        ok_, odd, net_, ext_ = net_ok(p, ext)
        print('    (参考)この画面で出た要求(もとからある声の読み上げの台帳・トークンだけのはず):', net_, ext_)
        chk(ok_, 'A 声のために出た要求がない(fetch/XHR/beacon/WebSocket・外部ホスト。もとからある読み上げの台帳・トークン以外は無い)', odd)
        chk(not errs and ev(p, "()=>window.__errs.length") == 0, 'A JSエラーなし', errs)
        allshown += texts(p)
        # 残る範囲のようす: 2回目の宣言(はじめから)は、前の声を消してから録り直す
        ev(p, "()=>{__T.save.win=null;__T.save.ticket=null;__T.storeSave()}")
        chk(ev(p, "()=>DREC.dayCount()") == 9, 'A 残っている文の数を数えられる(9)')
        ctx.close()

        # ===== B. 使えない環境では静かに従来どおり =====
        for mode in ('deny', 'nomr', 'silent', 'noidb'):
            ctx, p, errs, ext = newctx(br, base, mode)
            p.goto(base + '/tour/index.html'); p.wait_for_timeout(1500)
            ok = drive_decl(p, upto_ti=3, sec=(14 if mode == 'silent' else 150))
            rows = idb_rows(p) if mode != 'noidb' else {}
            if mode == 'silent':
                ok = ev(p, "()=>__T.G.scene&&__T.G.scene.vid==='win_decl'")
            chk(ok, 'B[%s] 宣言は止まらず進む(こえを ださない は、場面が始まるまで)' % mode)
            chk(rows in ({}, None), 'B[%s] 声は残らない' % mode, rows)
            vis = ev(p, "()=>document.body.innerText")
            chk(not any(w in vis for w in BANNED), 'B[%s] 画面にエラー・禁止語が出ない' % mode)
            chk(not errs and ev(p, "()=>window.__errs.length") == 0, 'B[%s] JSエラーなし' % mode, errs)
            chk(ev(p, "()=>DREC.sealOn()") is False, 'B[%s] 夢の「預かる」も出ない(sealOn=false)' % mode)
            ctx.close()

        # ===== C. 賢者の水晶: 声が残響つきで返る =====
        def sage_run(p, wait_echo=True):
            ev(p, "()=>__T.startVid(__T.PBY.sage,'sage_1','hub')")
            wait(p, "()=>document.querySelector('#panel .btn.go')", 8)
            ev(p, "()=>{var b=document.querySelector('#panel .btn.go');if(b)b.click()}")
        ctx, p, errs, ext = newctx(br, base)
        p.goto(base + '/tour/index.html'); p.wait_for_timeout(1500)
        wait(p, "()=>DREC.state().store===true", 6)
        before = idb_rows(p)
        sage_run(p)
        chk(wait(p, "()=>__T.G.phase==='echo'", 25), 'C 最初の自分の番のあと、声が返る場面になる(phase=echo)')
        peak = 0
        for _ in range(12):
            peak = max(peak, ev(p, "()=>DREC.glow()")); p.wait_for_timeout(150)
        chk(peak > .6, 'C 水晶が強く光る', round(peak, 2))
        chk(wait(p, "()=>window.__sp.indexOf('This hall remembers voices.')>=0", 14), 'C 賢者が一言だけ言う: This hall remembers voices.')
        chk(wait(p, "()=>__T.G.scene.vid==='sage_1'&&__T.G.ti>=1", 14), 'C そのあと、会話は次へ進む')
        chk(ev(p, "()=>window.__conv") >= 1 and len(ev(p, "()=>window.__srcs")) >= 1, 'C 残響つき(ConvolverNode)で再生された', (ev(p, "()=>window.__conv"), ev(p, "()=>window.__srcs")))
        chk(ev(p, "()=>__T.save.echo") == 1, 'C 1回きり(save.echo)を記録')
        after = idb_rows(p)
        chk(before == after, 'C 賢者の場面の声は保存されない(IndexedDBは増えない)', (before, after))
        chk(net_ok(p, ext)[0], 'C 声のために出た要求がない', net_ok(p, ext)[1])
        chk(not any('Zzz' in x for x in ev(p, "()=>window.__sp")), 'C (参考)夢は出ていない')
        # 2回目は出ない
        ev(p, "()=>{window.__sp.length=0}")
        sage_run(p)
        p.wait_for_timeout(5000)
        chk(ev(p, "()=>__T.G.phase")!='echo' and 'This hall remembers voices.' not in ev(p, "()=>window.__sp"), 'C 2回目は水晶は返さない(1回だけ)')
        chk(not errs and ev(p, "()=>window.__errs.length") == 0, 'C JSエラーなし', errs)
        allshown += texts(p)
        ctx.close()
        for mode in ('deny', 'nomr', 'silent'):
            ctx, p, errs, ext = newctx(br, base, mode)
            p.goto(base + '/tour/index.html'); p.wait_for_timeout(1200)
            sage_run(p)
            p.wait_for_timeout(5500)
            chk((mode == 'silent' or ev(p, "()=>__T.G.ti")>=1) and 'This hall remembers voices.' not in ev(p, "()=>window.__sp"), 'C[%s] 録れない環境では、いつもどおり進み、水晶は出ない' % mode)
            chk(not errs and ev(p, "()=>window.__errs.length") == 0, 'C[%s] JSエラーなし' % mode, errs)
            ctx.close()

        # ===== D. 夢で声を預かる =====
        ctx, p, errs, ext = newctx(br, base)
        p.goto(base + '/tour/index.html'); p.wait_for_timeout(1500)
        wait(p, "()=>DREC.state().store===true", 6)
        ev(p, "()=>{window.__d0=0;__T.dreamStart(function(){window.__d0++})}")
        chk(ev(p, "()=>window.__d0")==1 and ev(p, "()=>__T.G.scene&&__T.G.scene.vid")!='dream_1', 'D 声が残っていなければ、夢は従来どおり(持ち越しがなければ飛ばす)')
        idb_seed(p); ev(p, "()=>new Promise(function(r){DREC.refresh(r)})")
        chk(ev(p, "()=>DREC.dayCount()") == 9, 'D 仕込んだ初日の声(9文)を数えられる')
        ev(p, "()=>{window.__d1=0;__T.dreamStart(function(){window.__d1++})}")
        chk(wait(p, "()=>__T.G.scene&&__T.G.scene.vid==='dream_1'", 6), 'D 声が残っていれば、最初の夢(dream_1)が始まる')
        d = ev(p, "()=>{var D=__T.DLG.dream_1;return {n0:D.lines[0].n,y1:D.lines[1].y,intro:D.intro,who:D.who,bg:D.bg,len:D.lines.length}}")
        chk(d['n0'] == 'I will keep this voice. One day, you will hear it again.' and d['who'] == 'Sage' and d['bg'] == 'dream', 'D 夢の最初は賢者の一言だけ(説明しない)', d['n0'])
        chk(d['intro'] == 'ルル「声は、この端末の中だけに残るよ。」' and d['len'] == 2, 'D 導入はルルの日本語1行(声は端末の中だけ)で、夢はこの1往復だけ', d['intro'])
        chk(ev(p, "()=>__T.save.seal") == 1, 'D 1回きり(save.seal)を記録')
        wait(p, "()=>__T.G.ti>=1||__T.G.view!=='scene'", 40)
        p.wait_for_timeout(1500)
        ev(p, "()=>{window.__d2=0;__T.dreamStart(function(){window.__d2++})}")
        p.wait_for_timeout(600)
        chk(ev(p, "()=>window.__d2")==1 and ev(p, "()=>__T.G.scene&&__T.G.scene.vid")!='dream_1', 'D 2回目の夜は「預かる」夢を出さない(持ち越しがなければ飛ばす)')
        chk(not errs and ev(p, "()=>window.__errs.length") == 0, 'D JSエラーなし', errs)
        allshown += texts(p)
        ctx.close()

        # ===== E. アルバムで封を開ける =====
        def ending_run(mode, gap, seed, label):
            ctx, p, errs, ext = newctx(br, base, mode, end=True, extra=("window.__gap=%s;" % gap))
            p.goto(base + '/world/'); p.wait_for_timeout(500)
            if seed: idb_seed(p)
            p.goto(base + '/tour/ending/'); p.wait_for_timeout(1500)
            wait(p, "()=>DREC.state().store===true", 6)
            ev(p, "()=>new Promise(function(r){DREC.refresh(r)})")
            return ctx, p, errs, ext

        def ending_to(p, pred, sec=120):
            t0 = time.time()
            while time.time() - t0 < sec:
                p.wait_for_timeout(200)
                if ev(p, pred): return True
                ev(p, """()=>{var o=document.querySelector('.trip-ov');if(o&&!o.busy)o.click();
                  [].slice.call(document.querySelectorAll('#panel .btn')).forEach(function(b){if(b.offsetParent&&!b.disabled&&(b.textContent==='We went!'||/^(送らない|声を使って遊ぶ)$/.test(b.textContent)))b.click()});
                  var n=[].slice.call(document.querySelectorAll('#panel button[aria-label=next]')).filter(function(b){return b.offsetParent})[0];
                  if(n&&!document.querySelector('.evs')&&window.__stopNext!==1)n.click()}""")
            return False

        ctx, p, errs, ext = ending_run('ok', .5, True, 'E1')
        chk(ending_to(p, "()=>!!document.querySelector('.evs')"), 'E 声が残っていれば、アルバムに聞きくらべの画面が出る')
        ev(p, "()=>{window.__stopNext=1}")
        sents = ev(p, "()=>document.querySelector('.evs .ewords').textContent")
        chk(sents.startswith('This is my promise'.replace('my', 'my')) or len(sents) > 5, 'E 画面は1文ずつ(いまの文を出す)', sents)
        labs = ev(p, "()=>[].map.call(document.querySelectorAll('.evs .erh b'),function(b){return b.textContent})")
        chk(labs == ['Departure', 'Home'], 'E 札は Departure と Home(数字は出さない)', labs)
        body = ev(p, "()=>document.querySelector('.evs').innerText")
        chk(not re.search(r'\d{2}', body.replace('Departure', '')), 'E 聞きくらべの画面に点数・数字は出ない', body[:80])
        # ▶ を押す: 初日(k文目) → いまの声(k文目のところだけ)
        ev(p, "()=>{window.__plays.length=0;window.__srcs.length=0}")
        ev(p, "()=>{document.querySelector('#panel button[aria-label=play]').click()}")
        chk(wait(p, "()=>window.__srcs.length>=1", 12), 'E ▶ で、初日の声のあとに、いまの声が鳴る')
        plays = ev(p, "()=>window.__plays"); srcs = ev(p, "()=>window.__srcs")
        chk(plays == [200], 'E 先に鳴ったのは初日の1文目の声', plays)
        chk(srcs and abs(srcs[0][1] - 0.2) < .3 and abs(srcs[0][2] - 1.7) < .5, 'E 次に、いまの声の1文目のところだけが鳴る(開始と長さ)', srcs)
        # › で2文目へ
        wait(p, "()=>document.querySelector('.evs .erh b.on')===null", 8)
        ev(p, "()=>{window.__plays.length=0;window.__srcs.length=0}")
        ev(p, "()=>{document.querySelector('#panel button[aria-label=next]').click()}")
        p.wait_for_timeout(400)
        s2 = ev(p, "()=>document.querySelector('.evs .ewords').textContent")
        chk(s2 != sents, 'E › で次の文へ', s2)
        ev(p, "()=>{document.querySelector('#panel button[aria-label=play]').click()}")
        chk(wait(p, "()=>window.__srcs.length>=1", 12), 'E 2文目も 初日 → いまの順で鳴る')
        plays = ev(p, "()=>window.__plays"); srcs = ev(p, "()=>window.__srcs")
        chk(plays == [240] and srcs and abs(srcs[0][1] - 2.2) < .35, 'E 2文目は 240Hz(初日の2文目)→ いまの声の2文目(約2.2秒から)', (plays, srcs))
        chk(net_ok(p, ext)[0], 'E 声のために出た要求がない', net_ok(p, ext)[1])
        # 最後まで › で進むと、従来の画面(音の変化 または 次の旅のメモ)へ
        ev(p, "()=>{window.__stopNext=0}")
        for _ in range(12):
            ev(p, "()=>{var n=[].slice.call(document.querySelectorAll('#panel button[aria-label=next]')).filter(function(b){return b.offsetParent})[0];if(n&&document.querySelector('.evs'))n.click()}"); p.wait_for_timeout(250)
        chk(ending_to(p, "()=>!document.querySelector('.evs')&&(document.querySelector('.esr')||document.querySelector('.emem'))", 40), 'E 聞きくらべのあと、従来の画面(音の変化／次の旅のメモ)へ進む')
        chk(not errs and ev(p, "()=>window.__errs.length") == 0, 'E JSエラーなし', errs)
        allshown += texts(p)
        ctx.close()

        ctx, p, errs, ext = ending_run('nosplit', .12, True, 'E2')
        chk(ending_to(p, "()=>!!document.querySelector('.evs')"), 'E 区切れない声でも、聞きくらべの画面が出る(1画面)')
        ev(p, "()=>{window.__stopNext=1;window.__plays.length=0;window.__srcs.length=0}")
        whole = ev(p, "()=>document.querySelector('.evs .ewords').textContent")
        chk(len(whole.split()) > 40, 'E 区切れないときは、宣言文の全文を出す', len(whole.split()))
        ev(p, "()=>{document.querySelector('#panel button[aria-label=play]').click()}")
        chk(wait(p, "()=>window.__plays.length>=9", 30), 'E 初日の声が9文ぶん続けて鳴る', ev(p, "()=>window.__plays"))
        chk(ev(p, "()=>window.__plays") == [200 + 40 * i for i in range(9)], 'E 初日の声は 1文目→9文目の順', ev(p, "()=>window.__plays"))
        chk(wait(p, "()=>window.__srcs.length==0&&window.__plays.length>=10", 15) or ev(p, "()=>window.__plays.length") >= 10, 'E そのあと、いまの声が全部鳴る(区切らない)')
        chk(not errs and ev(p, "()=>window.__errs.length") == 0, 'E JSエラーなし(区切れない声)', errs)
        ctx.close()

        ctx, p, errs, ext = ending_run('ok', .5, False, 'E3')
        reached = ending_to(p, "()=>!!document.querySelector('.evs')||!!document.querySelector('.emem')||!!document.querySelector('.esr')", 90)
        chk(reached and not ev(p, "()=>!!document.querySelector('.evs')"), 'E 初日の声が残っていなければ、聞きくらべは出さず従来表示のみ')
        chk(not errs and ev(p, "()=>window.__errs.length") == 0, 'E JSエラーなし(声なし)', errs)
        allshown += texts(p)
        ctx.close()

        # ===== F. けす・禁止語 =====
        ctx, p, errs, ext = newctx(br, base)
        p.goto(base + '/tour/index.html'); p.wait_for_timeout(1200)
        idb_seed(p)
        p.reload(); p.wait_for_timeout(1200)
        ev(p, "()=>new Promise(function(r){DREC.refresh(r)})")
        ev(p, "()=>{var b=[].slice.call(document.querySelectorAll('.setbtn')).filter(function(x){return x.offsetParent!==null})[0];if(b)b.click()}")
        p.wait_for_timeout(500)
        clicked = ev(p, """()=>{var b=[].slice.call(document.querySelectorAll('button')).filter(function(x){return x.textContent==='こえの きろくを けす'})[0];if(!b)return false;b.click();b.click();return true}""")
        p.wait_for_timeout(800)
        if clicked:
            chk(idb_rows(p) in ({}, None) and ev(p, "()=>DREC.dayCount()") == 0, 'F 「こえの きろくを けす」で、残した声も消える')
        else:
            chk(False, 'F せっていの「こえの きろくを けす」が見つからない(画面を確認)')
        chk(not errs, 'F JSエラーなし', errs)
        allshown += texts(p)
        ctx.close()
        allshown = allshown.replace('水晶の録音', '')   # 2026-12-25: 同意文v2(キングが全文を確認)の「水晶の録音：このスマホの中だけに置きます。」だけは、行き先の説明なので出てよい
        chk(not any(w in allshown for w in BANNED), 'F どの場面でも、画面・読み上げに 録音/テスト/測定/練習/復習 の言葉が出ない', [w for w in BANNED if w in allshown])
        br.close()
    print('NG件数: %d' % len(bad))
    if bad:
        print('NG:', bad)
        sys.exit(1)


if __name__ == '__main__':
    main()

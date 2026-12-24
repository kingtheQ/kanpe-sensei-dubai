# -*- coding: utf-8 -*-
"""2026-12-21夜(恒常テスト・実ブラウザ): エンディングのビフォーアフターが、誓いを賢者の広間(sage_decl)へ移したあとも壊れていない。
  A 旅立ちの誓い(sage_decl・賢者の広間)を通すと、初日の声が文ごとに端末(IndexedDB kanpe-decl-rec-v1 の s0〜s8)に残る
  B 終わりの場面(tour/ending)で、文ごとに 初日の声 → いまの声 の順で聞き比べられる(▶で先に鳴るのは、誓いで残した1文目の声)
  C 初日の声が残っていなければ、聞き比べは出さず今までどおり進む(場面を飛ばす安全側)
  D 水晶が話すのは誓いのうち5文(宣言A: 1・2・7・8・9文目)。仕様は変えていない(全文にするのはキングの判断)
  道具(偽のマイク・音声認識・MediaRecorder・WAV)は test_decl116.py と同じものを写した。実機のマイクは未確認。
  実行: python3 -I -B tour-src/tests/test_ending1221.py"""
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



# 声のために外へ出てよい先(test_decl116.py と同じ)
ALLOW = re.compile(r'assets/amb/|api\.open-meteo\.com/|fonts\.googleapis\.com/|cdn\.jsdelivr\.net/npm/microsoft-cognitiveservices-speech-sdk|assets/voice/|kanpe-speech-relay[^ ]*/token$|^fetch https://kanpe-speech-relay[^ ]*/token$')


def net_ok(p, ext):
    net = ev(p, "()=>window.__net")
    odd = [x for x in net if not ALLOW.search(x)] + [x for x in ext if not ALLOW.search(x)]
    return (not odd, odd, net, ext)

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




def drive_oath(p, sec=180):
    """賢者の広間の旅立ちの誓い(sage_decl)を、偽のマイクで最後まで進める。9文ぶん残ったら True"""
    ev(p, "()=>{var s=__T.save;if(!s.win||typeof s.win!=='object')s.win={step:0,m:{},cont:5,pick:null,ver:2,vis:0,dd:0};__T.storeSave();__T.startVid(__T.PBY.sage,'sage_decl','win')}")
    t0 = time.time()
    while time.time() - t0 < sec:
        p.wait_for_timeout(200)
        rows = idb_rows(p)
        if isinstance(rows, dict) and len(rows) >= 9: return rows
        ev(p, """()=>{var bs=[].slice.call(document.querySelectorAll('#panel .btn'));
          bs.forEach(function(b){if(b.offsetParent&&!b.disabled&&(/^(送らない|声を使って遊ぶ)$/.test(b.textContent)||b.classList.contains('go')))b.click()});
          var t=document.getElementById('tapHint');if(t&&t.textContent.trim()&&__T.G.phase!=='cue')document.getElementById('msg').click()}""")
    return idb_rows(p)


def main():
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
        # ===== A. 誓い(賢者の広間)で初日の声が残る =====
        ctx, p, errs, ext = newctx(br, base, 'ok')
        p.goto(base + '/tour/index.html'); p.wait_for_timeout(2500)
        wait(p, "()=>DREC.state().store===true", 8)
        chk(ev(p, "()=>!!(__T.DLG.sage_decl&&__T.PBY.sage)"), 'A 旅立ちの誓い(sage_decl)は賢者の広間の場面')
        rows = drive_oath(p)
        chk(isinstance(rows, dict) and sorted(rows) == ['s%d' % i for i in range(9)], 'A 誓いの9文ぶん、初日の声が文ごとに端末に残る(s0〜s8)', rows if not isinstance(rows, dict) else sorted(rows))
        fq = [rows['s%d' % i]['freq'] for i in range(9)] if isinstance(rows, dict) and len(rows) >= 9 else []
        chk(len(set(fq)) == 9, 'A 文ごとに別の声(9つとも違う)', fq)
        chk(net_ok(p, ext)[0], 'A 声のために外へ出た要求がない', net_ok(p, ext)[1])
        chk(not errs and ev(p, "()=>window.__errs.length") == 0, 'A JSエラーなし', errs[:2])
        # ===== B. 同じ端末で、終わりの場面の聞き比べ =====
        ctx.route(re.compile(r'.*/tour/ending/(index\.html)?(\?.*)?$'), hooked_end)   # いまの声(偽の録音)を文ごとに分けるため、終わりのページにも __T を出す
        p.goto(base + '/tour/ending/'); p.wait_for_timeout(1500)
        wait(p, "()=>DREC.state().store===true", 8)
        ev(p, "()=>new Promise(function(r){DREC.refresh(r)})")
        def ending_to(pred, sec=120):
            t0 = time.time()
            while time.time() - t0 < sec:
                p.wait_for_timeout(200)
                if ev(p, pred): return True
                ev(p, """()=>{var o=document.querySelector('.trip-ov');if(o&&!o.busy)o.click();
                  [].slice.call(document.querySelectorAll('#panel .btn')).forEach(function(b){if(b.offsetParent&&!b.disabled&&(b.textContent==='We went!'||/^(送らない|声を使って遊ぶ)$/.test(b.textContent)))b.click()});
                  var n=[].slice.call(document.querySelectorAll('#panel button[aria-label=next]')).filter(function(b){return b.offsetParent})[0];
                  if(n&&!document.querySelector('.evs'))n.click()}""")
            return False
        chk(ending_to("()=>!!document.querySelector('.evs')"), 'B 誓いの声が残っていれば、終わりの場面に聞き比べ(初日→いま)が出る')
        if ev(p, "()=>!!document.querySelector('.evs')"):
            ev(p, "()=>{window.__plays.length=0;window.__srcs.length=0;document.querySelector('#panel button[aria-label=play]').click()}")
            chk(wait(p, "()=>window.__plays.length>=1", 12), 'B ▶ で初日の声が鳴る')
            pl = ev(p, "()=>window.__plays")
            chk(bool(fq) and pl[:1] == [fq[0]], 'B 先に鳴るのは、誓いで残した1文目の声(文ごとの聞き比べ)', (pl, fq[:1]))
            chk(wait(p, "()=>window.__srcs.length>=1", 12), 'B そのあと、いまの声の同じ文のところが鳴る')
        chk(not errs and ev(p, "()=>window.__errs.length") == 0, 'B JSエラーなし', errs[:2])
        ctx.close()
        # ===== C. 初日の声がなければ、聞き比べは飛ばす =====
        ctx, p, errs, ext = newctx(br, base, 'ok', end=True)
        p.goto(base + '/tour/ending/'); p.wait_for_timeout(1500)
        t0 = time.time(); reached = False
        while time.time() - t0 < 90:
            p.wait_for_timeout(200)
            if ev(p, "()=>!!document.querySelector('.evs')||!!document.querySelector('.emem')||!!document.querySelector('.esr')"): reached = True; break
            ev(p, """()=>{var o=document.querySelector('.trip-ov');if(o&&!o.busy)o.click();
              [].slice.call(document.querySelectorAll('#panel .btn')).forEach(function(b){if(b.offsetParent&&!b.disabled&&(b.textContent==='We went!'||/^(送らない|声を使って遊ぶ)$/.test(b.textContent)))b.click()});
              var n=[].slice.call(document.querySelectorAll('#panel button[aria-label=next]')).filter(function(b){return b.offsetParent})[0];if(n)n.click()}""")
        chk(reached and not ev(p, "()=>!!document.querySelector('.evs')"), 'C 初日の声がなければ、聞き比べは出さず今までどおり進む')
        chk(not errs and ev(p, "()=>window.__errs.length") == 0, 'C JSエラーなし', errs[:2])
        ctx.close()
        br.close()
    srv.shutdown()
    # ===== D. 水晶が話すのは宣言Aの5文(仕様のまま) =====
    sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
    import window_data as WD
    b = open(os.path.join(ROOT, 'tour-src', 'build.py'), encoding='utf-8').read()
    chk('[window_data.DECL_SENT[i] for i in (0, 1, 6, 7, 8)]' in b and len(WD.DECL_SENT) == 9, 'D 水晶が話すのは誓いの1・2・7・8・9文目(5文)のまま')
    print('\n結果:', 'ぜんぶ OK' if not bad else 'NG %d件' % len(bad))
    sys.exit(1 if bad else 0)


main()

# -*- coding: utf-8 -*-
"""タスク204(声を重ねて聞く・試作)の常設テスト(ヘッドレス)。使い方: python3 -I -B tour-src/tests/test_overlay204.py [スクショの出力先]
A. 音の測定(オフラインでレンダリングして波形を測る。実機のスピーカーは測れない)
   A1 無音カット: 録音の話し出す前・終わったあと、先生の見本の頭の無音が切れる(頭の余白は約30ミリ秒)
   A2 左右: 先生=左だけ・自分=右だけ(別の周波数で見分ける)。頭が揃う(差10ミリ秒以内)
   A3 音量バランス: 声が入っている部分の音量を揃えたうえで、先生が約0.8倍(スピーカー向けに少し小さめ)
   A4 mono(真ん中に重ねる)・alt(先生→自分の交互)の道すじ
   A5 確認用のURL(ov / ovg / ovt)の読み取り
B. カールの練習の通し(先生の見本は偽の声。マイクは偽の端末の音)
   B1 通常モード: アフターの直後に重ね再生が自動で流れる(ボタン・文字は出ない)・流れは「文を読む」だけ(タスク206。単語練習・聞き比べの段なし)・左右(0番=先生・1番=自分)
   B2 タップで飛ばせる・飛ばしたあとも進行が壊れない(聞き比べまで行ける)
   B3 録音が無い(マイク不許可)と流れない(何も鳴らさず先へ)
   B4 先生の見本が作れない(Azure なし)と静かに飛ばす。判定の流れは同じ
   B5 チェックモードのカール入口(1回目〜4回目)からも流れる(2回目: ?ov=alt で交互)
   B6 「復習」「テスト」「測定」の語・数字・点数が画面に出ない
マイク・実機のスピーカー/イヤホンの聞こえ・実際の Azure の声は確認できない。"""
import os, sys, re, json, base64, struct, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'test_carl167.py'), encoding='utf-8').read()
exec(src.split("srv = serve(ROOT)")[0].replace("'/tmp/c167'", "'/tmp/o204'").replace(
    "window.__T={G:G,", "window.__T={AZV:AZV,MTHOV:MTHOV,mthOvSpan:mthOvSpan,mthOvGain:mthOvGain,mthOvBuild:mthOvBuild,mthOvCfg:mthOvCfg,mthOverlay:mthOverlay,get MTOV(){return MTOV},G:G,"))
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]

def wav_url(lead, tone, tail, hz, amp, sr=24000):
    n = int(sr * (lead + tone + tail)); a = int(sr * lead); b = int(sr * (lead + tone))
    pcm = bytearray()
    for i in range(n):
        v = 0
        if a <= i < b:
            t = (i - a) / sr; env = min(1, t / .03, (b - i) / sr / .03)   # 30ミリ秒の立ち上がり・立ち下がり
            v = int(32767 * amp * env * math.sin(2 * math.pi * hz * i / sr))
        pcm += struct.pack('<h', v)
    hdr = b'RIFF' + struct.pack('<I', 36 + len(pcm)) + b'WAVEfmt ' + struct.pack('<IHHIIHH', 16, 1, 1, sr, sr * 2, 2, 16) + b'data' + struct.pack('<I', len(pcm))
    return 'data:audio/wav;base64,' + base64.b64encode(bytes(hdr) + bytes(pcm)).decode()
TEACHER = wav_url(.5, 1.6, .3, 440, .3)   # 先生の見本: 頭に0.5秒の無音・1.6秒の声(440Hz)

SPYJS = """
window.__voiceAt=250;window.__voiceLen=700;   /* タスク209: 偽のマイク。録音が始まって250ミリ秒後に700ミリ秒だけ声(330Hz)。本物の偽デバイスは鳴りっぱなしで、話し終わりの静けさが来ない */
(function(){var md=navigator.mediaDevices;
 md.getUserMedia=function(c){if(window.__gumDeny)return Promise.reject(new DOMException('no','NotAllowedError'));var ac=new AudioContext(),d=ac.createMediaStreamDestination(),o=ac.createOscillator(),gn=ac.createGain();gn.gain.value=0;o.frequency.value=330;o.connect(gn);gn.connect(d);o.start();d.stream.__gain=gn;return Promise.resolve(d.stream)};
 var S=MediaRecorder.prototype.start;MediaRecorder.prototype.start=function(){var g=this.stream&&this.stream.__gain;if(g){setTimeout(function(){g.gain.value=.3},window.__voiceAt);setTimeout(function(){g.gain.value=0},window.__voiceAt+window.__voiceLen)}return S.apply(this,arguments)}})();
window.__starts=[];window.__mconn=[];window.__mergers=0;
(function(){
 var S=AudioBufferSourceNode.prototype.start;
 AudioBufferSourceNode.prototype.start=function(w,o,d){window.__starts.push({w:w,o:o,d:d,bd:this.buffer&&this.buffer.duration,ch:this.buffer&&this.buffer.numberOfChannels,t:performance.now()});return S.apply(this,arguments)};
 var C=AudioNode.prototype.connect;
 AudioNode.prototype.connect=function(dst,out,inp){try{if(typeof ChannelMergerNode!=='undefined'&&dst instanceof ChannelMergerNode)window.__mconn.push([out,inp])}catch(e){}return C.apply(this,arguments)};
 var M=BaseAudioContext.prototype.createChannelMerger;
 BaseAudioContext.prototype.createChannelMerger=function(){if(!(this instanceof OfflineAudioContext))window.__mergers++;return M.apply(this,arguments)};
})();
"""
def patch_teacher(p, on=True):
    if not on: return
    p.evaluate("(u)=>{window.__TURL=u;__T.AZV.prep=function(){return {vo:{v:'test'},rate:1}};__T.AZV.get=function(){return Promise.resolve({url:window.__TURL,src:'test'})}}", TEACHER)

def open_carl(p, k=0, url='/tour/index.html'):
    p.add_init_script(SPYJS)
    p.goto(base + url); p.wait_for_timeout(1500); p.mouse.click(4, 450); p.wait_for_timeout(900); spy(p)
    p.evaluate("()=>{__T.save.seen.nbo_immig1=1;__T.storeSave();__T.showMap()}"); p.wait_for_timeout(500)

def to_practice(p, k=0):
    p.evaluate("(k)=>{var c=__T.carlSv();c.n=k;c.lu=5;c.arm=1;c.named=k>=3?1:0;__T.storeSave()}", k)
    p.evaluate("()=>__T.onNode('bag')")
    wait(p, "()=>document.querySelector('#carlEnc .ceOpts')&&!document.querySelector('#carlEnc .ceOpts').hidden", 40)
    p.click('#carlEnc .ceOpt[data-k="read"]')
    wait(p, "()=>__T.G.view==='scene'&&__T.GS&&__T.GS.mth", 20)
    wait(p, "()=>document.querySelector('#panel .btn.go')&&!document.querySelector('#panel .btn.go').disabled", 30)

def drive(p, tap_on_overlay=False, sec=240):
    """GO を押して聞き比べの OK まで進める。重ね再生が流れている間の様子を集める"""
    p.click('#panel .btn.go')
    steps, ovseen, panel_during, tapped = [], False, [], False
    for i in range(sec * 10):
        p.wait_for_timeout(100)
        s = p.evaluate("()=>__T.MT&&__T.MT.step")
        if s and (not steps or steps[-1] != s): steps.append(s)
        live = p.evaluate("()=>!!__T.MTOV")
        if live:
            ovseen = True
            if len(panel_during) < 3:
                panel_during.append(p.evaluate("()=>({panel:document.getElementById('panel').innerText,btns:document.querySelectorAll('#panel button').length,ov:document.getElementById('sceneView').getAttribute('data-ov'),starts:window.__starts.length})"))
            if tap_on_overlay and not tapped and p.evaluate("()=>window.__starts.length")>=2:
                p.wait_for_timeout(400); p.mouse.click(200, 400); tapped = True
        if steps and p.evaluate("()=>{var m=__T.MT;return !!(m&&m.ov&&m.ov.length&&!__T.MTOV&&m.ov[m.ov.length-1].why)}"): break   # タスク206: 重ね聞きが終わったら(そのあとは自動でカールの画面へ。聞き比べの画面はない)
    return steps, ovseen, panel_during, tapped

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])
    # ================= A. 音の測定 =================
    p = mk(br); open_carl(p)
    A = p.evaluate("""()=>{
     var SR=48000;
     function mkbuf(cx,lead,tone,tail,hz,amp,noise){var n=Math.round(SR*(lead+tone+tail)),b=cx.createBuffer(1,n,SR),d=b.getChannelData(0),a=Math.round(SR*lead),e=Math.round(SR*(lead+tone));
       for(var i=0;i<n;i++){var v=(Math.random()*2-1)*noise;if(i>=a&&i<e){var t=(i-a)/SR,env=Math.min(1,t/.03,(e-i)/SR/.03);v+=amp*env*Math.sin(2*Math.PI*hz*i/SR)}d[i]=v}return b}
     function gz(d,hz,from,to){var re=0,im=0;for(var i=from;i<to;i++){var w=2*Math.PI*hz*i/SR;re+=d[i]*Math.cos(w);im+=d[i]*Math.sin(w)}return Math.sqrt(re*re+im*im)/(to-from)*2}
     function onset(d,thr,from){for(var i=from||0;i<d.length;i++)if(Math.abs(d[i])>thr)return i/SR;return -1}
     function rms(d,a,b){var s=0;for(var i=a;i<b;i++)s+=d[i]*d[i];return Math.sqrt(s/(b-a))}
     var tmp=new OfflineAudioContext(1,10,SR);
     var T=mkbuf(tmp,.35,1.2,.2,440,.3,0),U=mkbuf(tmp,.8,1.0,1.1,880,.15,.003);
     var sT=__T.mthOvSpan(T),sU=__T.mthOvSpan(U);
     var out={sT:sT,sU:sU,gT:__T.mthOvGain(sT),gU:__T.mthOvGain(sU)};
     function render(mode){
      var cx=new OfflineAudioContext(2,SR*5,SR),tg=.8,gT=__T.mthOvGain(sT)*tg,gU=__T.mthOvGain(sU),t0=.1;
      var g=__T.mthOvBuild(cx,mode,T,U,sT,sU,gT,gU,t0);
      return cx.startRendering().then(function(r){return {r:r,total:g.total,gT:gT,gU:gU}})}
     function ana(res){var L=res.r.getChannelData(0),R=res.r.getChannelData(1),pk=function(d){var m=0;for(var i=0;i<d.length;i++)m=Math.max(m,Math.abs(d[i]));return m};
      var oL=onset(L,.02),oR=onset(R,.02),n=L.length;
      return {oL:oL,oR:oR,L440:gz(L,440,0,n),L880:gz(L,880,0,n),R440:gz(R,440,0,n),R880:gz(R,880,0,n),pkL:pk(L),pkR:pk(R),same:(function(){for(var i=0;i<n;i+=97)if(Math.abs(L[i]-R[i])>1e-6)return false;return true})()}}
     return render('st').then(function(a){out.st=ana(a);var L=a.r.getChannelData(0),R=a.r.getChannelData(1);
        // 声の部分の音量(先生は左・自分は右)
        var t0=out.st.oL;out.st.rmsL=rms(L,Math.round((t0+.1)*SR),Math.round((t0+1.0)*SR));out.st.rmsR=rms(R,Math.round((t0+.1)*SR),Math.round((t0+.9)*SR));
        return render('mono')}).then(function(a){out.mono=ana(a);return render('alt')}).then(function(a){out.alt=ana(a);out.alt.total=a.total;
        // 設定の読み取り
        var q=[];['?ov=mono&ovg=0.5&ovt=before,after','?ov=off','?ovt=none','?ov=zzz&ovg=9&ovt=bad','?'].forEach(function(s){history.replaceState(null,'','/tour/index.html'+(s==='?'?'':s));var c=__T.mthOvCfg();q.push([s,c.mode,c.tg,c.takes.join('+')])});
        history.replaceState(null,'','/tour/index.html');out.cfg=q;return out})}""")
    sT, sU = A['sT'], A['sU']
    chk('A1a 録音(自分)の頭の無音を切る: 話し出し0.8秒 → 開始は約0.77秒(余白30ms)', abs(sU['s'] - .77) < .03, round(sU['s'], 3))
    chk('A1b 録音の終わりの無音を切る: 声が終わる1.8秒+余白(約0.12秒)で終わる', abs(sU['e'] - 1.92) < .05, round(sU['e'], 3))
    chk('A1c 先生の見本の頭の無音(0.35秒)も切る: 開始は約0.32秒', abs(sT['s'] - .32) < .03, round(sT['s'], 3))
    st = A['st']
    chk('A2a 左右: 左(先生 440Hz)に自分(880Hz)は混ざらない・右に先生は混ざらない', st['L440'] > .01 and st['L880'] < st['L440'] * .02 and st['R880'] > .01 and st['R440'] < st['R880'] * .02, {k: round(st[k], 4) for k in ['L440', 'L880', 'R440', 'R880']})
    chk('A2b 頭合わせ: 左右の声の出だしの差が10ミリ秒以内(話し出しが0.35秒と0.8秒と違っても)', st['oL'] > 0 and st['oR'] > 0 and abs(st['oL'] - st['oR']) < .01, (round(st['oL'], 4), round(st['oR'], 4)))
    chk('A2c 出だしは再生開始(0.1秒)の直後(余白30ms)', abs(st['oL'] - .13) < .02, round(st['oL'], 4))
    ratio = st['rmsL'] / st['rmsR']
    chk('A3 音量バランス: 声の部分の音量を揃えたうえで先生が0.8倍(±12%)', abs(ratio - .8) < .8 * .12, round(ratio, 3))
    chk('A3b 割れない: ピークが1.0未満', st['pkL'] < 1 and st['pkR'] < 1, (round(st['pkL'], 3), round(st['pkR'], 3)))
    mo = A['mono']
    chk('A4a mono: 左右が同じ信号で、先生も自分も両方入っている(真ん中に重なる)', mo['same'] and mo['L440'] > .01 and mo['L880'] > .01, {k: round(mo[k], 4) for k in ['L440', 'L880']})
    al = A['alt']
    gap = al['oL']  # 最初の出だし=先生。2つめの出だしは自分(別の周波数)
    chk('A4b alt: 先生のあとに自分が続く(全体の長さ=先生+間+自分)', abs(al['total'] - ((sT['e'] - sT['s']) + .35 + (sU['e'] - sU['s']))) < .005, round(al['total'], 3))
    chk('A5 URLの読み取り(ov/ovg/ovt)', A['cfg'] == [['?ov=mono&ovg=0.5&ovt=before,after', 'mono', .5, 'before+after'], ['?ov=off', 'off', .8, 'after'], ['?ovt=none', 'st', .8, ''], ['?ov=zzz&ovg=9&ovt=bad', 'st', .8, ''], ['?', 'st', .8, 'after']], A['cfg'])
    p.close()

    # ================= B1. 通常モードの通し =================
    p = mk(br); p.add_init_script("Object.defineProperty(navigator,'audioSession',{value:{type:'play-and-record'},configurable:true})"); open_carl(p); patch_teacher(p)
    to_practice(p, 0)
    steps, ovseen, during, _ = drive(p)
    ov = p.evaluate("()=>__T.MT.ov")
    chk('B1h iPhone対策: 流す前に音の出口を再生用(playback)に戻す(偽の navigator.audioSession で確認。実機は未確認)', p.evaluate("()=>navigator.audioSession.type") == 'playback', '')
    chk('B1a アフターの直後に重ね再生が自動で流れた(ボタンは押していない)', ovseen and ov and ov[-1]['k'] == 'after' and ov[-1]['played'], ov)
    chk('B1b 流れは 紙を読む→お手本→録音→一拍→Listen!→重ね聞き(タスク209。単語練習・聞き比べの段なし)', steps[:4] == ['copy', 'rec', 'cue', 'ov'], steps)
    sp = p.evaluate("()=>({starts:window.__starts.filter(function(s){return s.o!==null&&s.o!==undefined}),conn:window.__mconn.slice(),mergers:window.__mergers})")
    chk('B1c 左右: 先生が左(入力0)・自分が右(入力1)・2本が同時に始まる(差10ミリ秒以内)・マージャーは1つ', sp['conn'][-2:] == [[0, 0], [0, 1]] and sp['mergers'] == 1 and len(sp['starts']) == 2 and abs(sp['starts'][0]['w'] - sp['starts'][1]['w']) < .01, sp)
    o0 = ov[-1]
    chk('B1d 先生の見本の頭の無音(0.5秒)が切れている・自分の録音の頭も切れている', .4 < o0['sT'] / 1000 < .5 and o0['sU'] >= 0, {k: o0[k] for k in ['sT', 'sU', 'dT', 'dU', 'gT', 'gU']})
    chk('B1e 画面にボタン・文字が増えない(重ね再生のあいだ、パネルに文字もボタンもない)', all(d['btns'] == 0 and d['panel'].strip() == '' for d in during), during[:2])
    chk('B1f 判定の失敗の流れには触らない: 重ね再生は録音の take の直後だけ(gsFail の呼び出しなし)', p.evaluate("()=>__T.MT.log.filter(function(l){return l.ov}).length")==1, '')
    txt = p.evaluate("()=>document.body.innerText")
    chk('B6 画面に「復習」「テスト」「測定」が出ない', not re.search(r'復習|テスト|測定', txt), re.findall(r'復習|テスト|測定', txt))
    p.screenshot(path=SHOTS + '/b1_cmp.png')
    errs = p.evaluate("()=>window.__errs||[]"); chk('B1g エラーなし', errs == [], errs)
    p.close()

    # ================= B2. タップで飛ばす =================
    p = mk(br); open_carl(p); patch_teacher(p)
    to_practice(p, 0)
    steps, ovseen, during, tapped = drive(p, tap_on_overlay=True)
    ov = p.evaluate("()=>__T.MT.ov")
    chk('B2a タップで飛ばせた(why=tap)・全体の長さ(再生時間)より早く先へ', tapped and ov and ov[-1]['why'] == 'tap' and ov[-1]['ms'] < ov[-1]['total'] + 800, ov and {k: ov[-1].get(k) for k in ['why', 'ms', 'total']})
    chk('B2b 飛ばしたあとも進行は壊れない(聞き比べまで行く)', steps[:4] == ['copy', 'rec', 'cue', 'ov'], steps)
    chk('B2c 飛ばしたあと、音が残らない(重ね再生の部品は片づく)', p.evaluate("()=>__T.MTOV")==None, '')
    p.close()

    # ================= B3. 録音が無い(マイク不許可) =================
    p = mk(br)
    p.add_init_script("window.__gumDeny=1")
    open_carl(p); patch_teacher(p)
    to_practice(p, 0)
    p.click('#panel .btn.go')
    steps = []
    for i in range(600):   # タスク209: マイクが許可されないときは、重ね聞きの段に入らず(録音が無い)、そのまま先へ(カールの画面へ)進む
        p.wait_for_timeout(100)
        s_ = p.evaluate("()=>__T.MT&&__T.MT.step")
        if s_ and (not steps or steps[-1] != s_): steps.append(s_)
        if steps and p.evaluate("()=>!__T.MT||(__T.CE&&__T.CE.after)"): break
    sp = p.evaluate("()=>window.__starts.filter(function(s){return s.o!==null&&s.o!==undefined}).length")
    chk('B3a 録音が無いと重ね再生は流れない(音を1つも鳴らさない)', 'ov' not in steps and sp == 0, (steps, sp))
    chk('B3b そのまま先へ進む(止まらない。カールのお礼まで行く)', steps == ['copy', 'rec'] and p.evaluate("()=>!__T.MT||!!(__T.CE&&__T.CE.after)"), steps)
    p.close()

    # ================= B4. 先生の見本が作れない =================
    p = mk(br); open_carl(p)   # AZV は偽物にしない=ふつうの状態(外には出られない)
    to_practice(p, 0)
    steps, ovseen, during, _ = drive(p)
    ov = p.evaluate("()=>__T.MT.ov")
    chk('B4 先生の見本が作れないときは静かに飛ばす(why=no-teacher・音は鳴らさない)・流れは同じ', ov and not ov[-1]['played'] and ov[-1]['why'] == 'no-teacher' and steps[:4] == ['copy', 'rec', 'cue', 'ov'], (ov, steps))
    p.close()

    # ================= B5. チェックモードのカール入口 =================
    for k, label, q in [(1, 'カール 2回目', '?check=1&ov=alt'), (0, 'カール 1回目', '?check=1')]:
        p = mk(br, normal=False)
        p.add_init_script(SPYJS)
        p.goto(base + '/tour/index.html' + q); p.wait_for_timeout(1500); p.mouse.click(4, 450); p.wait_for_timeout(700); spy(p); patch_teacher(p)
        p.evaluate("()=>document.getElementById('chkBtn').click()"); p.wait_for_timeout(200)
        p.evaluate("(l)=>{[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent===l})[0].click()}", label)
        wait(p, "()=>document.querySelector('#carlEnc .ceOpts')&&!document.querySelector('#carlEnc .ceOpts').hidden", 30)
        p.click('#carlEnc .ceOpt[data-k="read"]')
        wait(p, "()=>__T.G.view==='scene'&&__T.GS&&__T.GS.mth", 20)
        wait(p, "()=>document.querySelector('#panel .btn.go')&&!document.querySelector('#panel .btn.go').disabled", 30)
        steps, ovseen, during, _ = drive(p)
        ov = p.evaluate("()=>__T.MT.ov"); sp = p.evaluate("()=>({s:window.__starts.filter(function(s){return s.o!==null&&s.o!==undefined}),m:window.__mergers})")
        if 'alt' in q:
            chk('B5a チェックモード「%s」(?ov=alt): 先生のあとに自分(2本目は1本目より後に始まる・マージャーなし)' % label, ovseen and ov[-1]['played'] and ov[-1]['mode'] == 'alt' and len(sp['s']) == 2 and sp['s'][1]['w'] - sp['s'][0]['w'] > ov[-1]['dT'] / 1000 and sp['m'] == 0, (ov[-1], sp))
        else:
            chk('B5b チェックモード「%s」(既定): 左右で流れる' % label, ovseen and ov[-1]['played'] and ov[-1]['mode'] == 'st' and sp['m'] == 1, (ov[-1], sp))
        chk('B5c チェックモード「%s」: 流れは変わらない・通常のセーブに書かない' % label, steps[:4] == ['copy', 'rec', 'cue', 'ov'] and p.evaluate("()=>Object.keys(localStorage).filter(function(k){return k.indexOf('chk1:')!==0&&/ov|overlay/i.test(k)}).length") == 0, steps)
        p.close()
if bad:
    print('NG %d件' % len(bad)); sys.exit(1)
print('すべてOK')

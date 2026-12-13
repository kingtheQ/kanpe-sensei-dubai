# -*- coding: utf-8 -*-
"""タスク206(カール練習のシンプル化)の常設テスト(ヘッドレス)。使い方: python3 -I -B tour-src/tests/test_carl206.py [スクショの出力先]
V. カールの声(Azure): 対応表に carl がある(男声・先生/賢者/ルルと別・禁止の声でない)・say(..,'carl') が Azure の声の経路に入り端末の読み上げに落ちない。
   遭遇の台詞がすべてカールの声・橋渡しのルルの台詞だけルルの声(Ana)
F. 流れ: 手紙の文を読む(録音1回)→重ね聞き(204)→おわり。単語カード・口のパネル・口の実演・聞き比べの段が出ない。マイクは録音の1回だけ
B. 場面つなぎ: カールの画面の背景は練習の画面と同じ黒板の教室(黒い背景ではない)・カールが手紙を渡す→ルルが出てくる(チャイム1回・札はルル・ルルの声)・
   「読む」を選んだ直後に練習の画面が重なって見える(カールの画面は少しのあいだ残ってから消える)・同じ背景の絵
M. マイク: 録音が実際に始まった瞬間に表示(きいてます…)と短い合図(1音)が同時。マイクが遅れて開く(2.5秒)あいだは表示も合図も出ない(旧: 1.5秒で見かけだけ始まっていた)
J. 判定・失敗の流れは壊さない: 無音のときは「One more time.」で録り直し(上限3回=2回やり直し)→先へ・マイクが許可されないと止まらず先へ・画面に復習/テスト/測定の語が出ない
マイク・実機のスピーカー・実際の Azure の声は確認できない(テストの音声認識・マイク・声は偽物)。"""
import os, sys, re, json, base64, struct, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'test_carl167.py'), encoding='utf-8').read()
exec(src.split("srv = serve(ROOT)")[0].replace("'/tmp/c167'", "'/tmp/c206'").replace(
    "window.__T={G:G,", "window.__T={AZV:AZV,MTHOV:MTHOV,get MTOV(){return MTOV},get CARL_RUN(){return CARL_RUN},G:G,").replace("get theme(){return carlTheme.last}", "get theme(){return carlTheme.last},get chime(){return carlTeachChime.last}"))
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]

def wav_url(sec=.8, hz=440, amp=.3, sr=24000):
    n = int(sr * sec); pcm = bytearray()
    for i in range(n):
        env = min(1, i / sr / .03, (n - i) / sr / .03)
        pcm += struct.pack('<h', int(32767 * amp * env * math.sin(2 * math.pi * hz * i / sr)))
    hdr = b'RIFF' + struct.pack('<I', 36 + len(pcm)) + b'WAVEfmt ' + struct.pack('<IHHIIHH', 16, 1, 1, sr, sr * 2, 2, 16) + b'data' + struct.pack('<I', len(pcm))
    return 'data:audio/wav;base64,' + base64.b64encode(bytes(hdr) + bytes(pcm)).decode()
TONE = wav_url()

# マイク・録音・合図の記録(偽物)。window.__gumDelay=ms でマイクが開くのを遅らせる・window.__silent=1 で無音・window.__gumDeny=1 で不許可
SPYJS = """
window.__gum=0;window.__rec=[];window.__beep=[];window.__texts2=[];window.__notesT=[];window.__act=[];
(function(){var md=navigator.mediaDevices,g=md.getUserMedia.bind(md);
 md.getUserMedia=function(c){window.__gum++;
  if(window.__gumDeny)return Promise.reject(new DOMException('no','NotAllowedError'));
  var mk=function(){if(window.__silent){var ac=new AudioContext(),d=ac.createMediaStreamDestination(),o=ac.createOscillator(),gn=ac.createGain();gn.gain.value=0;o.connect(gn);gn.connect(d);o.start();return Promise.resolve(d.stream)}return g(c)};
  if(window.__gumDelay)return new Promise(function(res){setTimeout(function(){mk().then(res)},window.__gumDelay)});
  return mk()};
 var S=MediaRecorder.prototype.start;MediaRecorder.prototype.start=function(){window.__rec.push(performance.now());return S.apply(this,arguments)};
})();
setInterval(function(){try{var a=document.querySelector('#panel .act,#panel .mic,#panel button.big');var b=document.querySelector('#panel .cue');window.__texts2.push(document.body.innerText)}catch(e){}},200);
"""
def spy2(p):
    p.evaluate("()=>{var n=__T.Snd.notes;__T.Snd.notes=function(L){window.__notesT.push([L.length,performance.now()]);return n.apply(this,arguments)}}")

def fake_az(p):
    """Azure の声の経路を偽物で通す(声名は本物の対応表から引く。音だけテスト用)"""
    p.evaluate("(u)=>{var A=__T.AZV;A.enabled=function(){return true};window.__az=[];A.get=function(vo,text,rate){window.__az.push([text,vo.v,vo.p,rate]);return Promise.resolve({url:u,src:'test'})};"
               "A.fails=0;A.downUntil=0}", TONE)

def open_carl(p):
    p.add_init_script(SPYJS); p.add_init_script("window.__holdSR=1")
    p.goto(base + '/tour/index.html'); p.wait_for_timeout(1500); p.mouse.click(4, 450); p.wait_for_timeout(900); spy(p); spy2(p)
    p.evaluate("()=>{__T.save.seen.nbo_immig1=1;__T.storeSave();__T.showMap()}"); p.wait_for_timeout(500)
def to_choice(p, k=0):
    p.evaluate("(k)=>{var c=__T.carlSv();c.n=k;c.lu=5;c.named=k>=3?1:0;__T.storeSave()}", k)
    p.evaluate("()=>__T.onNode('bag')")
    wait(p, "()=>document.querySelector('#carlEnc .ceOpts')&&!document.querySelector('#carlEnc .ceOpts').hidden", 40)
def drive(p, sec=90):
    """読む → GO → 録音 → 重ね聞き → おわり。各段の様子を集める"""
    steps = []
    p.click('#carlEnc .ceOpt[data-k="read"]')
    wait(p, "()=>__T.G.view==='scene'&&__T.GS&&__T.GS.mth", 40)
    wait(p, "()=>document.querySelector('#panel .btn.go')&&!document.querySelector('#panel .btn.go').disabled", 30)
    p.click('#panel .btn.go')
    snap = None
    for i in range(sec * 10):
        p.wait_for_timeout(100)
        s = p.evaluate("()=>__T.MT&&__T.MT.step")
        if s and (not steps or steps[-1] != s): steps.append(s)
        if steps and snap is None and p.evaluate("()=>{var m=__T.MT;return !!(m&&m.ov&&m.ov.length)}"):
            snap = p.evaluate("()=>({rec:Object.keys(__T.MT.rec),ov:__T.MT.ov.map(function(o){return o.why||'live'}),mtm:!!document.querySelector('.mtM'),word:!!document.querySelector('#mtCard.word'),btn:document.querySelectorAll('#panel button').length})")
        if steps and p.evaluate("()=>!__T.MT||(__T.CE&&__T.CE.after)"): break
    return steps, snap

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])

    # ================= V. カールの声 =================
    p = mk(br); open_carl(p)
    v = p.evaluate("""()=>{var A=__T.AZV,m=A.map;return {sp:m.sp.carl,pt:m.pitch.carl,lulu:A.voiceOf('lulu')&&A.voiceOf('lulu').v,voc:A.voiceOf('carl'),
      teacher:m.sp.eikai_teacher||null,sage:m.sp.sage||null,who:A.who('Hello',.7,'carl'),
      ssml:A.ssml(A.voiceOf('carl'),'Hello',.85)}}""")
    chk('V1a 対応表に carl がある: en-US-ChristopherNeural・ピッチ −8%(年配の男声・先生/賢者/ルルと別の声)', v['sp'] == 'en-US-ChristopherNeural' and v['pt'] == '-8%' and v['sp'] not in (v['lulu'], v['teacher'], v['sage']) and v['voc'] and v['voc']['v'] == v['sp'], v)
    chk('V1b say(..., "carl") の話者は carl・SSML に声名とピッチが入る', v['who'] == 'carl' and 'name="en-US-ChristopherNeural"' in v['ssml'] and 'pitch="-8%"' in v['ssml'], v['ssml'])
    pyv = open(os.path.join(ROOT, 'tour-src/voice_data.py'), encoding='utf-8').read()
    chk('V1c 声の決定は voice_data.py の CARL の1か所(carl.js に声名の直書きなし)', "CARL = {'voice': 'en-US-ChristopherNeural'" in pyv and not re.search(r'Neural', open(os.path.join(ROOT, 'tour-src/carl.js'), encoding='utf-8').read()))
    chk('V1d 禁止の声(Maisie・Ava)でも専用の声(Ana・Thomas)でもない', not re.search(r'Maisie|AvaNeural|AnaNeural|ThomasNeural', v['sp']), v['sp'])
    fake_az(p)
    to_choice(p, 0)
    p.wait_for_timeout(300)
    # 遭遇の台詞(meet 3本)が、端末の読み上げに落ちず carl の声で
    tr = p.evaluate("()=>__T.AZV.trace.filter(function(t){return t.sp==='carl'}).map(function(t){return [t.v,t.src,t.t]})")
    chk('V2a 遭遇の台詞はすべて Azure の carl の声(端末の読み上げ=native/fallback に落ちない・%d本)' % len(tr), len(tr) >= 3 and all(t[0] == 'en-US-ChristopherNeural' and t[1] == 'test' for t in tr), tr)
    p.click('#carlEnc .ceOpt[data-k="read"]')
    wait(p, "()=>__T.CE&&__T.CE.lulu", 30); p.wait_for_timeout(1500)
    tr2 = p.evaluate("()=>__T.AZV.trace.filter(function(t){return /read it together/.test(t.t)}).map(function(t){return [t.sp,t.v,t.src]})")
    chk('V2b 橋渡しのルルの台詞だけルルの声(Ana)', tr2 and tr2[0][0] == 'lulu' and tr2[0][1] == 'en-US-AnaNeural' and tr2[0][2] == 'test', tr2)
    az = p.evaluate("()=>window.__az.map(function(a){return [a[0],a[1],a[2],a[3]]})")
    carl_calls = [a for a in az if a[1] == 'en-US-ChristopherNeural']
    chk('V2c Azure への依頼: カールは速さ .85(おじいさんらしくゆっくり)・ピッチ −8%', carl_calls and all(abs(a[3] - .85) < 1e-6 and a[2] == '-8%' for a in carl_calls), carl_calls[:3])
    p.close()

    # ================= F・B. 通しと場面つなぎ =================
    p = mk(br); open_carl(p); fake_az(p)
    to_choice(p, 0)
    txt0 = p.evaluate("()=>document.body.innerText")
    p.click('#carlEnc .ceOpt[data-k="read"]')
    wait(p, "()=>__T.CE&&__T.CE.lulu", 30); p.wait_for_timeout(300)
    b = p.evaluate("""()=>{var r=function(s){var e=document.querySelector(s);if(!e)return null;var b=e.getBoundingClientRect();return [Math.round(b.left),Math.round(b.top),Math.round(b.width),Math.round(b.height)]};
      var cs=getComputedStyle(document.querySelector('#carlEnc .ceWin'));
      return {bg:!!document.querySelector('#carlEnc .ceWin svg.ceBg'),bgR:r('#carlEnc .ceBg'),win:r('#carlEnc .ceWin'),lu:document.querySelector('#carlEnc .ceLu').classList.contains('on'),luR:r('#carlEnc .ceLu'),
        fig:r('#carlEnc .ceFig'),log:__T.CE.log.map(function(l){return [l.sp,l.who,l.t]}),notes:window.__notesT.map(function(x){return x[0]}),chimeCalls:window.__notesT.filter(function(x){return x[0]===3}).length,
        carlOn:document.getElementById('carlEnc').classList.contains('on')}}""")
    chk('B1 カールの画面に背景の絵(練習の画面と同じ黒板の教室 svg)があり、枠いっぱいに敷かれている(黒い背景ではない)', b['bg'] and b['bgR'] and b['win'] and b['bgR'][2] >= b['win'][2] - 12 and b['bgR'][3] >= b['win'][3] - 12, (b['bgR'], b['win']))
    chk('B2 橋渡し: カールが手紙を渡す(Thank you! Here you are.)→ルルが「Let\'s read it together!」(札は「ルル」)', [x[0] for x in b['log'][-2:]] == ['carl', 'lulu'] and b['log'][-2][2] == 'Thank you! Here you are.' and b['log'][-1][1] == 'ルル' and b['log'][-1][2] == "Let's read it together!", b['log'][-2:])
    chk('B3 ルルがその場に出てくる(画面の中・カールと重ならない)', b['lu'] and b['luR'][0] >= b['win'][0] and b['luR'][0] + b['luR'][2] <= b['fig'][0] + b['fig'][2] * .35 + b['luR'][2] and b['luR'][0] + b['luR'][2] <= b['fig'][0] + 60, (b['luR'], b['fig']))
    chk('B4 先生ルルが出るときの合図のチャイム(3音)は、ルルが出てきたこのとき1回だけ(カール登場のテーマ11音とは別)', b['chimeCalls'] == 1, b['notes'])
    p.screenshot(path=SHOTS + '/b_bridge.png')
    # 読む → 練習の画面が下に出て、カールの画面が少し残ってから消える(同じ背景)
    wait(p, "()=>__T.G.view==='scene'&&__T.GS&&__T.GS.mth", 40); p.wait_for_timeout(80)
    f = p.evaluate("""()=>{var o=document.getElementById('carlEnc'),mb=document.getElementById('mtBg'),cb=o&&o.querySelector('.ceBg');
      return {carl:!!o,out:!!o&&o.classList.contains('out'),mtBg:!!mb,same:!!(mb&&cb&&mb.innerHTML===cb.innerHTML),run:!!(__T.CARL_RUN&&__T.CARL_RUN.chimed)}}""")
    chk('B5 「読む」のあと練習の画面ができるあいだ、カールの画面が残って消えていく(一瞬で別の場所に飛ばない)・背景の絵が練習の画面と同じ', f['carl'] and f['out'] and f['mtBg'] and f['same'], f)
    p.screenshot(path=SHOTS + '/b_fade.png')
    wait(p, "()=>!document.getElementById('carlEnc')", 10)
    p.screenshot(path=SHOTS + '/b_go.png')
    chk('B6 練習の画面では先生ルルのチャイムをもう鳴らさない(合図は1回だけ)', p.evaluate("()=>window.__notesT.filter(function(x){return x[0]===3}).length") == 1, p.evaluate("()=>window.__notesT.map(function(x){return x[0]})"))
    txt1 = p.evaluate("()=>document.body.innerText")
    p.click('#panel .btn.go')
    steps = []; snap = None
    for i in range(900):
        p.wait_for_timeout(100)
        s = p.evaluate("()=>__T.MT&&__T.MT.step")
        if s and (not steps or steps[-1] != s): steps.append(s)
        if steps and snap is None and p.evaluate("()=>{var m=__T.MT;return !!(m&&m.ov&&m.ov.length)}"):
            snap = p.evaluate("()=>({rec:Object.keys(__T.MT.rec),ov:__T.MT.ov.map(function(o){return o.why||'live'}),mtm:!!document.querySelector('.mtM'),word:!!document.querySelector('#mtCard.word'),card:(document.querySelector('#mtCard .lt')||{}).textContent})")
        if steps and p.evaluate("()=>!__T.MT||(__T.CE&&__T.CE.after)"): break
    g = p.evaluate("()=>({gum:window.__gum,rec:window.__rec.length,words:document.querySelectorAll('.mtM').length})")
    chk('F1 流れは「文を読む」だけ(口の実演・you・1語ずつ・聞き比べの段が無い)', steps == ['read'], steps)
    chk('F2 録音は文の1回だけ(マイクを開いたのは1回・単語の録音/認識なし)・声は after だけ', g['gum'] == 1 and g['rec'] == 1 and snap and snap['rec'] == ['after'], (g, snap))
    chk('F3 単語カード・口のパネルが一度も出ない・文のカードは手紙の文', snap and not snap['mtm'] and not snap['word'] and snap['card'] == 'Thank you for the tea. See you soon.', snap)
    chk('F4 録った直後に重ね聞き(204)が流れる(先生の見本=偽の声)', snap and snap['ov'] and snap['ov'][0] in ('live', 'end', 'wait', 'timeout'), snap)
    wait(p, "()=>__T.CE&&__T.CE.after", 30); p.wait_for_timeout(500)
    th = p.evaluate("()=>({lu:document.querySelector('#carlEnc .ceLu').classList.contains('on'),bg:!!document.querySelector('#carlEnc svg.ceBg'),log:__T.CE.log.map(function(l){return l.f})})")
    chk('F5 読み終わり: カールの画面でも同じ教室・ルルはその場にいる・カールが喜ぶ', th['lu'] and th['bg'] and th['log'][0] == 'smile', th)
    p.screenshot(path=SHOTS + '/f_thanks.png')
    wait(p, "()=>!document.getElementById('carlEnc')", 30)
    cs = p.evaluate("()=>__T.carlSv()")
    chk('F6 数えは今までどおり(n=1・lu=0)', cs['n'] == 1 and cs['lu'] == 0, cs)
    allt = '\n'.join([txt0, txt1] + p.evaluate("()=>window.__texts2.slice(-60)"))
    chk('J1 画面に「復習」「テスト」「測定」が出ない', not re.search(r'復習|テスト|測定', allt), re.findall(r'復習|テスト|測定', allt))
    p.close()

    # ================= M. マイク開始の合図 =================
    p = mk(br); open_carl(p); fake_az(p)
    p.evaluate("()=>{window.__gumDelay=2500}")
    to_choice(p, 0)
    p.click('#carlEnc .ceOpt[data-k="read"]')
    wait(p, "()=>__T.G.view==='scene'&&__T.GS&&__T.GS.mth", 40)
    wait(p, "()=>document.querySelector('#panel .btn.go')&&!document.querySelector('#panel .btn.go').disabled", 30)
    p.evaluate("()=>{window.__notesT=[]}")
    p.click('#panel .btn.go')
    wait(p, "()=>window.__gum>=1", 60)
    t_gum = p.evaluate("()=>performance.now()")
    p.wait_for_timeout(2000)   # マイクが開くまでの間(旧: 1.5秒でここは「きいてます…」を出していた)
    mid = p.evaluate("()=>{var a=document.querySelector('#panel .mic,#panel .act,#panel button.down,#panel button.prep');var all=[].map.call(document.querySelectorAll('#panel button'),function(b){return [b.className,b.textContent]});return {all:all,beeps:window.__notesT.filter(function(x){return x[0]===1}).length,rec:window.__rec.length}}")
    chk('M1 マイクが開くまで(開き始めて2秒)は「きいてます…」を出さず・合図も鳴らさない・録音も始まっていない', mid['beeps'] == 0 and mid['rec'] == 0 and not any('きいてます' in x[1] for x in mid['all']), mid)
    wait(p, "()=>window.__rec.length>=1", 20); p.wait_for_timeout(250)
    aft = p.evaluate("""()=>{var bt=window.__notesT.filter(function(x){return x[0]===1}),all=[].map.call(document.querySelectorAll('#panel button'),function(b){return [b.className,b.textContent]});
      return {beeps:bt.map(function(x){return x[1]}),rec:window.__rec[0],all:all}}""")
    chk('M2 録音が実際に始まった直後に、合図が1音だけ鳴る(録音開始から200ミリ秒以内)', len(aft['beeps']) == 1 and 0 <= aft['beeps'][0] - aft['rec'] <= 200, aft)
    chk('M3 合図と同時に「きいてます…」の表示になる', any('きいてます' in x[1] for x in aft['all']), aft['all'])
    wait(p, "()=>!__T.MT||(__T.CE&&__T.CE.after)", 90)
    p.close()

    # ================= J. 判定・失敗の流れ =================
    # 無音: 録り直し(One more time.)→上限で先へ
    p = mk(br); open_carl(p)
    p.evaluate("()=>{window.__silent=1}")
    to_choice(p, 0)
    steps, snap = drive(p, 120)
    r = p.evaluate("()=>({done:!__T.MT||!!(__T.CE&&__T.CE.after),txt:window.__texts2.join('\\n')})")
    chk('J2 無音のとき: 「One more time.」で録り直し(2回)・上限で先へ進む(止まらない)', steps == ['read'] and r['txt'].count('One more time.') >= 1 and p.evaluate("()=>window.__gum") == 3, (steps, p.evaluate("()=>window.__gum")))
    wait(p, "()=>!document.getElementById('carlEnc')", 30)
    chk('J3 録り直しの末も、カールの画面(喜ぶ)→元の行き先へ戻る・カウントは進む', p.evaluate("()=>__T.carlSv().n") == 1, p.evaluate("()=>__T.carlSv()"))
    p.close()
    # 不許可: 止まらず先へ
    p = mk(br); open_carl(p)
    p.evaluate("()=>{window.__gumDeny=1}")
    to_choice(p, 0)
    steps, snap = drive(p, 120)
    wait(p, "()=>!document.getElementById('carlEnc')", 40)
    chk('J4 マイクが許可されないときも止まらず先へ(重ね聞きは飛ばす)', steps == ['read'] and snap and snap['ov'] == ['no-rec'], (steps, snap))
    p.close()
    # ?ov=off でも流れは同じ
    p = mk(br); open_carl(p)
    p.goto(base + '/tour/index.html?ov=off'); p.wait_for_timeout(1500); p.mouse.click(4, 450); p.wait_for_timeout(900); spy(p)
    p.evaluate("()=>{__T.save.seen.nbo_immig1=1;__T.storeSave();__T.showMap()}"); p.wait_for_timeout(500)
    to_choice(p, 1)
    steps, snap = drive(p, 120)
    wait(p, "()=>!document.getElementById('carlEnc')", 40)
    chk('J5 2回目(チケット)・?ov=off でも「文を読む」→おわり', steps == ['read'], steps)
    p.close()

    errs = []
if bad:
    print('NG %d件' % len(bad)); sys.exit(1)
print('すべてOK')

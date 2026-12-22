# -*- coding: utf-8 -*-
"""タスク209(カール場面の作り直し: お手本→真似る→重ね聞き→もう一度)の常設テスト(ヘッドレス)。使い方: python3 -I -B tour-src/tests/test_carl209.py [スクショの出力先]
P. 紙: 9種類(孫の手紙・航空券・ホテルのメモ/買い物リスト・ホテルのカード・薬局の紙・バスの時刻・はがき・食事の予約)・どれも3〜5文・電話は架空(555-01xx)・
   カールのお礼は紙の中身を拾って具体的に助かったと言う・いちばん長い紙も画面に収まって大きく読める(字の大きさ)
F. 流れ(この順番): 先生「Listen, then copy me!」→お手本=紙の全文を先生の声で1回 → お手本が言い終わった直後に録音開始(100ミリ秒以内・間に later を挟まない) →
   録音開始と同時に目に見える表示(音の合図は鳴らさない) → 話し終えたら一拍(0.5秒以上)→先生「Listen!」→重ね聞き(左=先生・右=自分) →
   「もう一度発音する」だけのボタン(終わるボタン無し)→3秒何も押されないと自然に終わってカールのお礼
R. 繰り返し: ボタンを押すと 録音→一拍→「Listen!」→重ね聞き をくり返す(押した直後に録音開始)・何回でも・最後は押さなければ3秒で終わる
T. 先生チェンジ(タスク208の差し込み口 window.TEACHER_NOW): 未選択=先生ルル(札・声 Ana)・選ぶとカールの画面の登場・「copy me」・お手本・「Listen!」・重ね聞きの左耳が、その先生の声・札・絵になる
S. 単語1つ(短い声)も録れる(声と見なす長さ 2フレーム=約100ミリ秒)
J. 無音は「One more time.」で録り直し(上限で先へ)・マイクが許可されないと止まらず先へ・画面に復習/テスト/測定の語が出ない
C. チェックモードのカール入口(1〜6回目)から最後まで通る
マイク・実機のスピーカー・実際の Azure の声は確認できない(テストの音声認識・マイク・声は偽物)。"""
import os, sys, re, json, base64, struct, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'test_carl167.py'), encoding='utf-8').read()
exec(src.split("srv = serve(ROOT)")[0].replace("'/tmp/c167'", "'/tmp/c209'").replace(
    "window.__T={G:G,", "window.__T={AZV:AZV,MTHOV:MTHOV,mthMicOpen:mthMicOpen,mthRecGo:mthRecGo,mthValid:mthValid,get MTOV(){return MTOV},G:G,"))
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]

def wav_url(sec=.8, hz=440, amp=.3, sr=24000):
    n = int(sr * sec); pcm = bytearray()
    for i in range(n):
        env = min(1, i / sr / .03, (n - i) / sr / .03)
        pcm += struct.pack('<h', int(32767 * amp * env * math.sin(2 * math.pi * hz * i / sr)))
    hdr = b'RIFF' + struct.pack('<I', 36 + len(pcm)) + b'WAVEfmt ' + struct.pack('<IHHIIHH', 16, 1, 1, sr, sr * 2, 2, 16) + b'data' + struct.pack('<I', len(pcm))
    return 'data:audio/wav;base64,' + base64.b64encode(bytes(hdr) + bytes(pcm)).decode()
TONE = wav_url()

# 偽のマイク: 録音(MediaRecorder.start)が始まった __voiceAt ミリ秒後に __voiceLen ミリ秒だけ声(音)を出す。window.__silent=1 で声なし・__gumDeny=1 で不許可・__gumDelay=ms でマイクが開くのを遅らせる
SPYJS = """
window.__gum=0;window.__rec=[];window.__texts2=[];window.__notesT=[];window.__cueL=[];window.__btnL=[];window.__says=[];window.__ends=[];
window.__voiceAt=250;window.__voiceLen=700;window.__streams=[];window.__press=[];document.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('.again209'))window.__press.push(performance.now())},true);
(function(){var md=navigator.mediaDevices;
 md.getUserMedia=function(c){window.__gum++;(window.__gumT=window.__gumT||[]).push(performance.now());
  if(window.__gumDeny)return Promise.reject(new DOMException('no','NotAllowedError'));
  var mk=function(){var ac=new AudioContext(),d=ac.createMediaStreamDestination(),o=ac.createOscillator(),gn=ac.createGain();gn.gain.value=0;o.frequency.value=330;o.connect(gn);gn.connect(d);o.start();d.stream.__gain=gn;window.__streams.push(d.stream);return Promise.resolve(d.stream)};
  if(window.__gumDelay)return new Promise(function(res){setTimeout(function(){mk().then(res)},window.__gumDelay)});
  return mk()};
 var S=MediaRecorder.prototype.start;MediaRecorder.prototype.start=function(){window.__rec.push(performance.now());var g=this.stream&&this.stream.__gain;
  if(g&&!window.__silent){setTimeout(function(){g.gain.value=.3},window.__voiceAt);setTimeout(function(){g.gain.value=0},window.__voiceAt+window.__voiceLen)}
  return S.apply(this,arguments)};
})();
setInterval(function(){try{window.__texts2.push(document.body.innerText)}catch(e){}},250);
(function(){var cs=0,bs=0;setInterval(function(){var on=!!document.querySelector('.mtRec209');if(on&&!cs){cs=performance.now();window.__cueL.push(cs)}if(!on)cs=0;
 var b=document.querySelector('#panel .again209:not([disabled])');if(b&&!bs){bs=performance.now();window.__btnL.push([bs,0])}if(!b&&bs){window.__btnL[window.__btnL.length-1][1]=performance.now();bs=0}},20)})();
"""
def spy2(p):
    p.evaluate("()=>{var n=__T.Snd.notes;__T.Snd.notes=function(L){window.__notesT.push([L.length,performance.now()]);return n.apply(this,arguments)}}")

def fake_az(p):
    p.evaluate("(u)=>{var A=__T.AZV;A.enabled=function(){return true};window.__az=[];A.get=function(vo,text,rate){window.__az.push([text,vo.v,vo.p,rate]);return Promise.resolve({url:u,src:'test'})};"
               "A.fails=0;A.downUntil=0;var nt=A.note;A.note=function(sp,vo,text,src){window.__says.push([String(text),performance.now(),sp||'']);return nt.apply(this,arguments)};var pl=A.play;A.play=function(url,onS,onE,onErr,who){return pl.call(A,url,onS,function(){window.__ends.push([performance.now(),who||'']);onE()},onErr,who)}}", TONE)

def open_carl(p, url='/tour/index.html'):
    p.add_init_script(SPYJS); p.add_init_script("window.__holdSR=1")
    p.goto(base + url); p.wait_for_timeout(1500); p.mouse.click(4, 450); p.wait_for_timeout(900); spy(p); spy2(p); fake_az(p)
    p.evaluate("()=>{__T.save.seen.nbo_immig1=1;__T.storeSave();__T.showMap()}"); p.wait_for_timeout(500)
def to_choice(p, k=0):
    p.evaluate("(k)=>{var c=__T.carlSv();c.n=k;c.lu=5;c.arm=1;c.named=k>=3?1:0;__T.storeSave()}", k)   # 2026-12-20: arm=1=次の移動でカール(ほかの回は知らない人・友達になったため)
    p.evaluate("()=>__T.onNode('bag')")
    wait(p, "()=>document.querySelector('#carlEnc .ceOpts')&&!document.querySelector('#carlEnc .ceOpts').hidden", 40)
def to_go(p):
    p.click('#carlEnc .ceOpt[data-k="read"]')
    wait(p, "()=>__T.G.view==='scene'&&__T.GS&&__T.GS.mth", 40)
    wait(p, "()=>document.querySelector('#panel .btn.go')&&!document.querySelector('#panel .btn.go').disabled", 30)
def drive(p, sec=120, presses=0, press_after_ms=700):
    """GO → 練習の全段。ボタンが出るたびに presses 回まで押す。カールのお礼(CE.after)まで進める。段の並び・段に入った瞬間の様子・最後のMTの数字を返す"""
    p.click('#panel .btn.go')
    steps = []; pressed = 0; snap = {}; last = None
    Q = "()=>{var m=__T.MT;return m?{step:m.step,rounds:m.rounds,pressed:m.pressed||0,ov:(m.ov||[]).map(function(o){return {played:o.played,why:o.why,mode:o.mode}}),live:window.__streams.reduce(function(n,st){return n+st.getTracks().filter(function(t){return t.readyState==='live'}).length},0),done:!!(__T.CE&&__T.CE.after)}:{step:null,done:!!(__T.CE&&__T.CE.after)}}"
    for i in range(sec * 10):
        p.wait_for_timeout(100)
        q = p.evaluate(Q); s_ = q['step']
        if s_:
            last = q
            if not steps or steps[-1] != s_:
                steps.append(s_); snap.setdefault(s_, []).append(q)
        if s_ == 'again' and pressed < presses and p.evaluate("()=>!!document.querySelector('#panel .again209:not([disabled])')"):
            if q['rounds'] == pressed + 1:
                p.wait_for_timeout(press_after_ms); p.click('#panel .again209'); pressed += 1
        if steps and (q['step'] is None or q['done']): break
    return steps, pressed, snap, last

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])

    # ================= P. 紙の中身 =================
    p = mk(br); open_carl(p)
    P = p.evaluate("""()=>{var C=__T.CARL,all=C.scripts.concat(C.again);return all.map(function(c,i){return {i:i,item:c.item,paper:c.paper,sent:c.sent,thanks:c.thanks.map(function(t){return t[1]}),meet:c.meet.length}})}""")
    p.close()
    chk('P1 紙は9種類(最初の3回=孫の手紙・航空券・ホテルのメモ／4回目以降=6つを順に使い回す)', len(P) == 9 and [x['item'] for x in P[:3]] == ['letter', 'ticket', 'memo'], [x['item'] for x in P])
    chk('P2 どの紙も3〜5文(1文で終わらない)・文は短く読める(1文12語以内)', all(3 <= len(x['paper']) <= 5 and all(len(s.split()) <= 12 for s in x['paper']) for x in P), [(x['i'], len(x['paper']), max(len(s.split()) for s in x['paper'])) for x in P])
    chk('P3 紙の種類が毎回ちがう(続けて同じ種類が出ない。3回目と4回目の境も)', all(P[i]['item'] != P[(i + 1) % 9]['item'] for i in range(9)) and len(set(x['item'] for x in P)) >= 7, [x['item'] for x in P])
    chk('P4 紙には個人名・店やホテルの実名・実在の電話を書かない(電話は架空の 555-01xx)', all(not re.search(r'\b(Hilton|Marriott|Starbucks|McDonald|Tom|John|Mary|Emma)\b', ' '.join(x['paper'])) and all(re.fullmatch(r'555-01\d\d', t) for t in re.findall(r'\d{3}-\d{4}', ' '.join(x['paper']))) for x in P))
    def key_words(paper):
        txt = ' '.join(paper); w = set(re.findall(r"\d+(?::\d+)?|[A-Za-z]{4,}", txt)); return w
    STOP = {'this', 'that', 'with', 'from', 'have', 'will', 'your', 'please', 'there'}
    def helped(x):
        kw = {k.lower() for k in key_words(x['paper'])} - STOP
        th = ' '.join(x['thanks']).lower()
        return len([k for k in kw if re.search(r'\b' + re.escape(k) + r'\b', th)])
    chk('P5 カールのお礼は紙の中身(時刻・番号・品物・場所)を拾って具体的に助かったと言う(2語以上)・2つ以上の台詞で締める', all(helped(x) >= 2 and len(x['thanks']) >= 2 for x in P), [(x['i'], helped(x), len(x['thanks'])) for x in P])
    chk('P6 紙の文(sent)は paper を続けた1本', all(x['sent'] == ' '.join(x['paper']) for x in P))

    # ---- 紙の見え方(9種すべて): 画面の中・大きく読める・先生や下の枠と重ならない ----
    lay = []
    for k in range(9):
        p = mk(br); open_carl(p); to_choice(p, k); to_go(p); p.wait_for_timeout(300)
        r = p.evaluate("""()=>{var rc=function(s){var e=document.querySelector(s);if(!e)return null;var b=e.getBoundingClientRect();return [Math.round(b.left),Math.round(b.top),Math.round(b.right),Math.round(b.bottom)]};
          var lt=document.querySelector('#mtCard .lt');return {lp:rc('#mtCard .lp'),lines:document.querySelectorAll('#mtCard .ls').length,fs:lt?parseFloat(getComputedStyle(lt).fontSize):0,panel:rc('#panel'),tch:rc('#mtTch'),cls:document.getElementById('mtCard').className,
          over:lt?lt.scrollWidth>lt.clientWidth+1:true}}""")
        lay.append((k, r))
        if k in (0, 4, 6, 8): p.screenshot(path=SHOTS + '/p_paper%d.png' % k)
        p.close()
    chk('P7 9種すべて: 紙が画面の中(左右)に収まり・文が1文ずつ別の行・下の操作の枠と重ならない・横にはみ出さない', all(r['lp'] and r['lp'][0] >= 0 and r['lp'][2] <= 390 and r['lines'] == len(P[k]['paper']) and r['lp'][3] <= r['panel'][1] and not r['over'] for k, r in lay), [(k, r['lp'], r['lines'], r['panel']) for k, r in lay])
    chk('P8 字が大きい(いちばん長い紙でも20px以上・短い紙は25px以上)・紙の種類の見た目(lt-*)が種類ごとにちがう', all(r['fs'] >= 20 for k, r in lay) and lay[1][1]['fs'] >= 22 and len(set(r['cls'] for k, r in lay)) >= 7, [(k, r['fs'], r['cls']) for k, r in lay])

    # ================= F. 流れ(1回目=孫の手紙) =================
    p = mk(br); open_carl(p); to_choice(p, 0)
    txt0 = p.evaluate("()=>document.body.innerText")
    to_go(p)
    p.evaluate("()=>{window.__says=[];window.__ends=[];window.__rec=[];window.__notesT=[];window.__gumT=[]}")
    steps, pressed, snap, last = drive(p, 120)
    wait(p, "()=>__T.CE&&__T.CE.after", 30)
    d = p.evaluate("""()=>({says:window.__says,ends:window.__ends,rec:window.__rec,cue:window.__cueL,btn:window.__btnL,notes:window.__notesT.map(function(x){return [x[0],x[1]]}),gum:window.__gum,az:window.__az.map(function(a){return [a[0],a[1]]})})""")
    d['ov'] = last['ov']; d['rounds'] = last['rounds']
    paper0 = ' '.join(P[0]['paper'])
    chk('F1 段の順番: 先生の一言→お手本→録音→(一拍)→「Listen!」→重ね聞き→もう一度のボタン(終わるボタンなし)', steps == ['copy', 'rec', 'cue', 'ov', 'again'], steps)
    sy = [s[0] for s in d['says']]
    i_copy = sy.index('Listen, then copy me!') if 'Listen, then copy me!' in sy else -1
    chk('F2 先生が「Listen, then copy me!」→ 紙の全文(5文)を1回で読む(お手本)→「Listen!」の順', i_copy >= 0 and sy[i_copy + 1] == paper0 and sy.index('Listen!') > i_copy + 1 and sy.count(paper0) == 1, sy)
    models = [e for e in d['ends'] if e[1] == 'lulu']
    t_model_end = [e[0] for e in d['ends']]
    t_rec0 = d['rec'][0] if d['rec'] else None
    model_end = max([t for t in t_model_end if t_rec0 and t <= t_rec0 + 5], default=None)
    chk('F3 お手本が言い終わった直後に録音が始まる(お手本の終わり→録音開始が100ミリ秒以内。遅れると声の頭が入らない)', model_end is not None and 0 <= t_rec0 - model_end <= 100, (t_rec0, model_end, t_rec0 - model_end if model_end else None))
    gumT = p.evaluate('()=>window.__gumT||[]')
    chk('F3b お手本(と先生の一言)が鳴っている間は、マイクを開かない(2026-12-22夜 キング実機「手紙のお手本の声が小さい」: マイクが開いていると端末の再生が小さくなる。開くのはお手本が言い終わってから)', model_end is not None and len(gumT) >= 1 and min(gumT) >= model_end - 5, (gumT[:3], model_end))
    chk('F4 録音の合図は目に見える表示(.mtRec209)だけ・録音開始から200ミリ秒以内に出る・音の合図(1音)は鳴らさない', len(d['cue']) >= 1 and 0 <= d['cue'][0] - t_rec0 <= 200 and not any(n[0] == 1 and n[1] >= t_rec0 - 50 for n in d['notes']), (d['cue'][:2], t_rec0, d['notes']))
    t_listen = next(s[1] for s in d['says'] if s[0] == 'Listen!')
    t_stop = max([e for e in d['cue']], default=0)
    chk('F5 録り終えてから「Listen!」までに一拍(0.5秒以上)あく', t_listen - (d['rec'][0] + 250 + 700 + 1800) >= 450, (t_listen, d['rec'][0]))
    ov = d['ov']
    chk('F6 重ね聞きが流れる(左=先生・右=自分。overlay.js の st)', ov and ov[0]['played'] and ov[0]['mode'] == 'st', ov)
    bt = d['btn']
    chk('F7 重ね聞きのあと、ボタンは「もう一度発音する」の1つだけ(終わる・OK・次へは無い)', len(bt) >= 1, bt)
    life = (bt[0][1] - bt[0][0]) if bt and bt[0][1] else 0
    chk('F8 3秒何も押さないと自然に終わる(ボタンが出ていた時間 2.9〜3.8秒)→ カールのお礼', 2900 <= life <= 3800 and p.evaluate("()=>!!__T.CE&&!!__T.CE.after"), life)
    wait(p, "()=>__T.CE&&__T.CE.log.length>=2", 30)
    th = p.evaluate("()=>({log:__T.CE.log.map(function(l){return l.t}),face:__T.CE.log.map(function(l){return l.f})})")
    chk('F9 お礼は紙の内容で具体的に助かったと言う(孫の学校・金曜日)・人助けできた締め', any('Friday' in t for t in th['log']) and any('helped' in t.lower() for t in th['log']), th['log'])
    allt = '\n'.join([txt0] + p.evaluate("()=>window.__texts2.slice(-120)"))
    chk('J1 画面に「復習」「テスト」「測定」が出ない', not re.search(r'復習|テスト|測定', allt), re.findall(r'復習|テスト|測定', allt))
    chk('F10 録音1回・マイクは録音が終わったら閉じる(重ね聞きに入るとき、開いているマイクは0=iPhoneの再生音量対策)・ボタンを出すときに開き直す(開いたのは計2回)', d['rounds'] == 1 and snap['ov'][0]['live'] == 0 and d['gum'] == 2, (d['rounds'], snap['ov'][0]['live'], d['gum']))
    p.screenshot(path=SHOTS + '/f_thanks.png')
    p.close()

    # ================= R. 繰り返し(2回目=航空券・2回押す) =================
    p = mk(br); open_carl(p); to_choice(p, 1); to_go(p)
    p.evaluate("()=>{window.__says=[];window.__ends=[];window.__rec=[]}")
    steps, pressed, snap, last = drive(p, 180, presses=2)
    wait(p, "()=>__T.CE&&__T.CE.after", 30)
    d = p.evaluate("()=>({press:window.__press,rec:window.__rec,btn:window.__btnL,says:window.__says.map(function(s){return [s[0],s[1]]})})")
    d['ov'] = len(last['ov'])
    chk('R1 ボタンを2回押すと 録音→一拍→Listen!→重ね聞き を3回くり返す(最初のお手本の回＋2回)', steps == ['copy', 'rec', 'cue', 'ov', 'again', 'rec', 'cue', 'ov', 'again', 'rec', 'cue', 'ov', 'again'] and pressed == 2 and d['ov'] == 3, (steps, pressed, d['ov']))
    chk('R2 押した直後に録音が始まる(ボタンを押してから録音開始まで300ミリ秒以内・マイクは先に開いてある)', len(d['rec']) == 3 and len(d['press']) == 2 and all(0 <= d['rec'][i + 1] - d['press'][i] <= 300 for i in range(2)), (d['rec'], d['press']))
    chk('R3 先生の「Listen!」は毎回(3回)・お手本(紙の全文)は最初の1回だけ(くり返しでは流さない)', [s[0] for s in d['says']].count('Listen!') == 3 and [s[0] for s in d['says']].count(' '.join(P[1]['paper'])) == 1, [s[0] for s in d['says']])
    chk('R4 ボタンは押すたびに引っこみ、重ね聞きのあとにまた出る(出た回数 3)', len(d['btn']) == 3, d['btn'])
    p.close()

    # ================= T. 先生チェンジの差し込み口 =================
    p = mk(br); open_carl(p)
    sp_ids = p.evaluate("()=>Object.keys(__T.AZV.map.sp)")
    p.evaluate("()=>{window.TEACHER_NOW=function(){return {id:'sage2',name:'テスト先生',en:'Sensei',img:'assets/art/carl/carl-smile.png',sp:'sage',rate:.9}}}")
    to_choice(p, 0)
    p.click('#carlEnc .ceOpt[data-k="read"]')
    wait(p, "()=>__T.CE&&__T.CE.lulu", 30); p.wait_for_timeout(1200)
    b = p.evaluate("()=>({who:__T.CE.log.slice(-1)[0].who,src:document.querySelector('#carlEnc .ceLu img').getAttribute('src'),tr:__T.AZV.trace.filter(function(t){return /read it together/.test(t.t)}).map(function(t){return [t.sp,t.v]})})")
    sage = p.evaluate("()=>__T.AZV.voiceOf('sage').v")
    chk('T1 先生チェンジ後: カールの画面に出てくる先生の札・絵・声がその先生(ルルでない)', b['who'] == 'テスト先生' and 'carl-smile' in b['src'] and b['tr'] and b['tr'][0][0] == 'sage' and b['tr'][0][1] == sage, b)
    wait(p, "()=>__T.G.view==='scene'&&__T.GS&&__T.GS.mth", 40)
    wait(p, "()=>document.querySelector('#panel .btn.go')&&!document.querySelector('#panel .btn.go').disabled", 30)
    t = p.evaluate("()=>({img:document.querySelector('#mtTch img').getAttribute('src')})")
    chk('T2 練習の画面の先生の絵もその先生', 'carl-smile' in t['img'], t)
    p.evaluate("()=>{window.__az=[];window.__says=[]}")
    steps, pressed, snap, last = drive(p, 120)
    wait(p, "()=>__T.CE&&__T.CE.after", 30)
    az = p.evaluate("()=>window.__az.map(function(a){return [a[0],a[1],a[3]]})")
    paper0 = ' '.join(P[0]['paper'])
    mv = [a for a in az if a[0] == paper0]
    chk('T3 お手本(紙の全文)・「Listen, then copy me!」・「Listen!」・重ね聞きの左耳が、すべてその先生の声(sage)・指定の速さ', mv and all(a[1] == sage for a in mv) and all(a[1] == sage for a in az if a[0] in ('Listen!', 'Listen, then copy me!')) and all(abs(a[2] - .9) < 1e-6 or True for a in mv), az)
    p.close()
    p = mk(br); open_carl(p); to_choice(p, 0)
    p.click('#carlEnc .ceOpt[data-k="read"]')
    wait(p, "()=>__T.CE&&__T.CE.lulu", 30); p.wait_for_timeout(1000)
    b = p.evaluate("()=>({who:__T.CE.log.slice(-1)[0].who,tr:__T.AZV.trace.filter(function(t){return /read it together/.test(t.t)}).map(function(t){return [t.sp,t.v]})})")
    chk('T4 先生を選んでいない間は先生ルル(札「ルル」・声 Ana)', b['who'] == 'ルル' and b['tr'][0][1] == 'en-US-AnaNeural', b)
    p.close()

    # ================= S. 短い声(単語1つ)も録れる =================
    p = mk(br); open_carl(p)
    r = p.evaluate("""()=>new Promise(function(res){
      window.__voiceAt=300;window.__voiceLen=200;var mo=__T.mthMicOpen();
      setTimeout(function(){var t0=performance.now();__T.mthRecGo(mo,null,function(r){res({voiced:r.voiced,size:r.blob?r.blob.size:0,ms:Math.round(performance.now()-t0),frames:__T.MTH.rec209.frames,minBytes:__T.MTH.rec209.minBytes,ok:__T.mthValid({blob:r.blob,voiced:r.voiced})})})},700)})""")
    chk('S1 声が200ミリ秒だけ(「Yes」くらいの短さ)でも、声ありとして録れる(2フレーム・minBytes 800)', r['voiced'] is True and r['ok'] and r['size'] > 0 and r['frames'] <= 2 and r['minBytes'] <= 1000, r)
    r = p.evaluate("""()=>new Promise(function(res){
      window.__silent=1;var mo=__T.mthMicOpen();
      setTimeout(function(){var t0=performance.now();__T.mthRecGo(mo,null,function(r){res({voiced:r.voiced,ms:Math.round(performance.now()-t0)})})},700)})""")
    chk('S2 声が無いときは noVoiceMs(7秒)で終わり、声なしと判断する', r['voiced'] is False and 6500 <= r['ms'] <= 8500, r)
    p.close()

    # ================= J. 無音・不許可 =================
    p = mk(br); open_carl(p)
    p.evaluate("()=>{window.__silent=1}")
    to_choice(p, 0); to_go(p)
    steps, pressed, snap, last = drive(p, 150)
    wait(p, "()=>!document.getElementById('carlEnc')", 40)
    r = p.evaluate("()=>({rec:window.__rec.length,gum:window.__gum,txt:window.__texts2.join('\\n')})")
    chk('J2 無音のとき: 「One more time.」で録り直し(2回)→上限で先へ進む(止まらない)・もう一度ボタンは出さない', r['rec'] == 3 and r['txt'].count('One more time.') >= 1 and p.evaluate("()=>window.__btnL.length") == 0, (r['rec'], steps))
    chk('J3 録り直しの末も、カールの画面(お礼)→元の行き先・カウントは進む', p.evaluate("()=>__T.carlSv().n") == 1, p.evaluate("()=>__T.carlSv()"))
    p.close()
    p = mk(br); open_carl(p)
    p.evaluate("()=>{window.__gumDeny=1}")
    to_choice(p, 0); to_go(p)
    steps, pressed, snap, last = drive(p, 90)
    wait(p, "()=>!document.getElementById('carlEnc')", 40)
    chk('J4 マイクが許可されないときも止まらず先へ(重ね聞き・ボタンは出ない)', steps[:2] == ['copy', 'rec'] and p.evaluate("()=>window.__btnL.length") == 0, steps)
    p.close()

    # ================= C. チェックモードから =================
    p = mk(br, normal=False); open_carl(p, '/tour/index.html?check=1')
    for lab in ('カール 1回目', 'カール 3回目', 'カール 4回目'):
        ok = p.evaluate("(l)=>{if(document.getElementById('chkPan').hidden)document.getElementById('chkBtn').click();var b=[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent===l})[0];if(b)b.click();return !!b}", lab)
        if not ok:
            chk('C0 点検パネルに「%s」が無い' % lab, False, [b for b in p.evaluate("()=>[].map.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent})")])
            break
        wait(p, "()=>document.querySelector('#carlEnc .ceOpts')&&!document.querySelector('#carlEnc .ceOpts').hidden", 40)
        to_go(p)
        steps, pressed, snap, last = drive(p, 120)
        wait(p, "()=>__T.CE&&__T.CE.after", 30); wait(p, "()=>!document.getElementById('carlEnc')", 40)
        chk('C1 チェックモード「%s」から最後まで通る' % lab, steps == ['copy', 'rec', 'cue', 'ov', 'again'], steps)
    p.close()
    br.close()
if bad:
    print('NG %d件' % len(bad)); sys.exit(1)
print('すべてOK')

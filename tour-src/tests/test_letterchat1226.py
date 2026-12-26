# -*- coding: utf-8 -*-
"""2026-12-26 キング実機の直し3つ(恒常テスト・ブラウザ)。使い方: python3 tour-src/tests/test_letterchat1226.py
 S 静的: 14ページと世界マップに新しい便箋・チャット・放送の声が入っている。放送の声は、ルル・先生(30人)・賢者・カールと別で、放送の出る国(ナイロビ・ドーハ・羽田)の話し手とも別
 L 手紙: 英語は前の2倍(都市からの手紙 14→28px・友だちの手紙 18→36px)、日本語は13pxのまま。切手・消印・折り目・罫線がある。390/360/320px で横にはみ出さない。
   長い手紙(700字)も、押すと下へ進み、最後まで読んでから閉じる。スマホの手紙入れも同じ便箋
 P 放送: 5つの場面で、放送の声(Nancy・Darren・その係員・羽田は Nanami)が放送の音の道を通り、お手本と同じ端末の読み上げは使わない。Azure が使えなくても端末の声に落ちず字幕で進む。
   ふつうの会話は放送の音を通らない。音の測定(OfflineAudioContext): こもり・反響・大きさ・聞き取りやすさ(STOI)
 C チャット: 自分は右・相手は左・時刻つき。閉じて開き直しても、ページを開き直しても、自分の文が残る。前の版の記録(返事の印だけ)は壊さず、もう一度返事ができる。文字は HTML として読まない。
   長い1語でもはみ出さない。通信は増えない
 声・音は偽物(Azure)と計算。スマホのスピーカーでの聞こえ方は確認できない(未確認)。"""
import os, sys, re, json, base64
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'flow025')); sys.path.insert(0, os.path.dirname(HERE))
from play import serve, ROOT
from playwright.sync_api import sync_playwright
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
CITY = 'doha rovaniemi athens rome zurich frankfurt london lisbon newyork honolulu sydney singapore bangkok'.split()
PAGES = ['tour/index.html'] + ['tour/%s/index.html' % c for c in CITY]

# ---------- S 静的 ----------
import voice_data, data, ja223
pay, _ = voice_data.azv_payload(data.D); PV = pay['pa']; sp = pay['sp']
for k, who in (('ann', '館内放送'), ('cap', '機長')):
    v = PV[k]['v']
    chk('S1 %s(%s)は、ルル・先生30人・賢者・カール・サンタと別の声' % (who, v), v not in [x['v'] for x in pay['tch'].values()] + [voice_data.LULU['voice'], voice_data.TEACHER['voice'], voice_data.SAGE['voice'], voice_data.CARL['voice'], voice_data.SANTA['voice']])
    chk('S2 %s は、放送の出る国(ナイロビ・ドーハ・羽田)の話し手と別の声' % who, not [s for s, x in sp.items() if x == v and s.split(':')[0] in ('nbo', 'doh', 'hnd', 'fr_nbo', 'fr_doh')])
    chk('S3 %s の声は、確認ずみの声の表(voice-assignment.md)にある' % who, v in rd('docs/voice-assignment.md'))
chk('S4 館内放送と機長は別の声', PV['ann']['v'] != PV['cap']['v'])
b = rd('tour-src/build.py'); q = b[b.index('function paSay('):]; q = q[:q.index('"""')]
chk('S5 放送(paSay)は端末の読み上げを使わない', 'speechSynthesis' not in q and 'SpeechSynthesisUtterance' not in q)
for p in PAGES:
    h = rd(p); chk('S6 %s: 便箋・スマホの枠・放送の音の道・放送の声が入っている' % p, all(x in h for x in ('function paper(o)', 'class="frst"', 'A.paGraph=function', '"pa":{"ann"')))
chk('S7 世界マップの手紙も同じ便箋', 'function paper(o)' in rd('world/index.html'))
c = rd('tour-src/chat.js'); chk('S8 チャットに実在アプリの名前・送信先を足していない', not re.search(r'\bLINE\b|WhatsApp|既読|fetch\(|XMLHttpRequest|sendBeacon', c.split('var FRD=')[1]))

# ---------- ブラウザ ----------
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,PREF:PREF,PBY:PBY,startVid:startVid,say:say,sayNpc:sayNpc,AZV:AZV,TRIP:TRIP,showMap:showMap,ov:ltOverlay,stopSay:stopSay};"
INIT = r"""
window.__CARDALL=1;window.__GAP213OLD=1;window.__spoken=[];window.__ssml=[];window.__az='ok';window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
try{speechSynthesis.speak=function(u){window.__spoken.push(u.text);setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}
window.SpeechSDK={SpeechConfig:{fromAuthorizationToken:function(){return {}}},SpeechSynthesisOutputFormat:{Audio24Khz48KBitRateMonoMp3:1},ResultReason:{SynthesizingAudioCompleted:9},
 SpeechSynthesizer:function(){this.speakSsmlAsync=function(s,ok){window.__ssml.push(s);setTimeout(function(){ok({reason:window.__az==='ok'?9:1,audioData:new ArrayBuffer(window.__az==='ok'?64:0)})},5)};this.close=function(){}}};
window.Audio=function(){var me=this;me.src='';me.volume=1;me.playbackRate=1;me.pause=function(){};me.play=function(){if(me.src.indexOf('data:')!==0)setTimeout(function(){if(me.onended)me.onended()},60);return Promise.resolve()}};
"""
TOK = re.compile(r'https://kanpe-speech-relay\..*/token$')
def mk(br, path, w=390, h=780, ls=None, hook=True, qs='?fr=quiet&ev=off', net=None):
    ctx = br.new_context(viewport={'width': w, 'height': h}); ctx.add_init_script(INIT)
    d = {'kanpe-set-v1': {'v': 1, 'vmode': 'pick'}}; d.update(ls or {})
    ctx.add_init_script("try{if(!sessionStorage.getItem('__sd')){sessionStorage.setItem('__sd','1');var d=%s;for(var k in d)localStorage.setItem(k,JSON.stringify(d[k]))}}catch(e){}" % json.dumps(d))
    def tok(r): r.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps({'token': 'MOCK', 'region': 'eastus', 'expiresInSec': 600}))
    ctx.route(re.compile(r'https://.*'), lambda r: (net.append(r.request.url) if net is not None else None, r.abort())[1]); ctx.route(TOK, tok)
    if hook:
        def hk(r):
            x = r.fetch(); t = x.text(); assert HOOK in t; r.fulfill(response=x, body=t.replace(HOOK, EXPOSE + HOOK, 1))
        ctx.route(re.compile(r'http://127.*/index\.html(\?.*)?$'), hk)
    p = ctx.new_page(); p.goto(base + path + 'index.html' + qs); p.wait_for_function("()=>window.__T&&__T.TRIP"); p.wait_for_timeout(300); return ctx, p
OVER = "(s)=>{var r=document.querySelector(s),b=r.getBoundingClientRect(),m=0;r.querySelectorAll('*').forEach(function(e){if(getComputedStyle(e).position!=='absolute'&&!e.closest('.lp26-air'))m=Math.max(m,e.getBoundingClientRect().right-b.right,b.left-e.getBoundingClientRect().left)});return [Math.round(m),b.left>=-0.5&&b.right<=innerWidth+.5]}"
LONG = ("Hello from Rovaniemi, my dear friend! I hope the wonderful trip is going well. The snow here is soft and quiet today, and I thought about our conversation by the lanterns. "
        "Congratulations on speaking so bravely! Please say hello to the neighborhood cafe for me. " * 4)[:690] + ' Aino END'

def stoi(x, y, fs):
    """聞き取りやすさ(STOI。0〜1。Taal ほか 2011 の式の簡単な実装)。x=もとの声 y=放送の音"""
    from scipy.signal import resample_poly
    x, y = resample_poly(x, 10000, fs), resample_poly(y, 10000, fs); N, H, K = 256, 128, 512; w = np.hanning(N + 2)[1:-1]
    F = lambda s: np.array([np.fft.rfft(w * s[i:i + N], K) for i in range(0, len(s) - N, H)])
    X, Y = F(x), F(y); e = 20 * np.log10(np.linalg.norm(X, axis=1) + 1e-9); k = e > e.max() - 40; X, Y = X[k], Y[k]
    f = np.fft.rfftfreq(K, 1e-4); cf = 150 * 2 ** (np.arange(15) / 3.); B = np.array([(f >= c * 2 ** (-1 / 6.)) & (f < c * 2 ** (1 / 6.)) for c in cf], float)
    X, Y = np.sqrt(B @ (abs(X.T) ** 2)), np.sqrt(B @ (abs(Y.T) ** 2)); d = []
    for m in range(30, X.shape[1] + 1):
        a, b = X[:, m - 30:m], Y[:, m - 30:m]; b = b * (np.linalg.norm(a, axis=1) / (np.linalg.norm(b, axis=1) + 1e-9))[:, None]; b = np.minimum(b, a * (1 + 10 ** (15 / 20.)))
        a, b = a - a.mean(1, keepdims=True), b - b.mean(1, keepdims=True); d.append(((a * b).sum(1) / (np.linalg.norm(a, axis=1) * np.linalg.norm(b, axis=1) + 1e-9)).mean())
    return float(np.mean(d))

with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # ---------- L 手紙 ----------
    for w in (390, 360, 320):
        ctx, p = mk(br, '/tour/doha/', w); low = []; px = []
        for code in ['NBO', 'DOH', 'RVN', 'ATH', 'FCO', 'ZRH', 'FRA', 'LON', 'LIS', 'JFK', 'HNL', 'SYD', 'SIN', 'BKK']:
            p.evaluate("(c)=>{window.__done=0;__T.TRIP.letter212(c,function(){window.__done=1},true)}", code); p.click('.trip-l212ov', position={'x': 5, 'y': 5})
            r = p.evaluate("""()=>{var q=function(s){return document.querySelector('.trip-l212ov '+s)},n=q('.lp26'),c=q('canvas'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data,f=0,i;for(i=3;i<d.length;i+=4)if(d[i])f++;
              return {en:parseFloat(getComputedStyle(q('.lp26-en')).fontSize),ja:parseFloat(getComputedStyle(q('.jp')).fontSize),ink:f,fold:document.querySelectorAll('.trip-l212ov .lp26-fold').length,h:n.getBoundingClientRect().height,bot:n.getBoundingClientRect().bottom,bg:getComputedStyle(n).backgroundColor}}""")
            o = p.evaluate(OVER, '.trip-l212ov .lp26'); px.append(r['en'])
            if o[0] > 0 or not o[1] or r['ja'] != 13 or r['ink'] < 800 or r['fold'] != 2 or r['bot'] > 780 or r['bg'] != 'rgb(255, 254, 249)': low.append((code, r, o))
            n = 0; end = False
            while n < 12:
                end = p.evaluate("()=>{var s=document.querySelector('.trip-l212ov .lp26-sc');return !s||s.scrollHeight-s.clientHeight-s.scrollTop<=8}"); p.click('.trip-l212ov', position={'x': 5, 'y': 5}); n += 1
                if p.evaluate("()=>window.__done"): break
            if not (p.evaluate("()=>window.__done") and end): low.append((code, 'close', n, end))
        chk('L1 %dpx: 14都市の手紙 英語%s〜%spx(前は14px)・日本語13px・切手と消印・折り目2本・はみ出しなし・最後まで読んでから閉じる' % (w, min(px), max(px)), not low and min(px) >= (28 if w >= 360 else 24), low[:2])
        for t, nm in ((LONG, '700字'), ('Hi King!\nCome soon.\nLena', '短い')):
            p.evaluate("(t)=>{window.__done=0;__T.ov({c:'rvn',text:t,fb:1},function(){window.__done=1})}", t); r = p.evaluate("()=>[parseFloat(getComputedStyle(document.querySelector('.ltv .lp26-en')).fontSize),document.querySelector('.ltv .lp26-ad').textContent,document.querySelector('.ltv .ltp').getBoundingClientRect().bottom]")
            o = p.evaluate(OVER, '.ltv .lp26'); n = 0
            while n < 20 and p.evaluate("()=>{var s=document.querySelector('.ltv .lp26-sc');return s.scrollHeight-s.clientHeight-s.scrollTop>8}"): p.click('.ltv .lp26-sc'); n += 1
            endv = p.evaluate("()=>{var e=document.querySelectorAll('.ltv .lp26-ln'),l=e[e.length-1],s=document.querySelector('.ltv .lp26-sc').getBoundingClientRect(),R=document.createRange();R.selectNodeContents(l);var q=R.getClientRects();return q[q.length-1].bottom<=s.bottom+1}")
            p.click('.ltv .ltx')
            chk('L2 %dpx 友だちの手紙(%s): 英語%gpx(前は18px)・差出人・はみ出しなし・押すと下へ(%d回)・最後の行まで見える・✕で閉じる' % (w, nm, r[0], n), r[0] >= ((36 if nm == '短い' else 34) if w >= 390 else 28) and 'Aino, Rovaniemi' in r[1] and r[2] <= 780 and o[0] <= 0 and o[1] and endv and p.evaluate("()=>window.__done") == 1, (r, o, endv))
        chk('L3 %dpx エラーなし' % w, not p.evaluate("()=>__errs"), p.evaluate("()=>__errs")); ctx.close()
    ctx, p = mk(br, '/tour/athens/', ls={'kanpe-friends-v1': {'met': {'rvn': 1}, 'read': {'rvn': 1}, 'rep': {}, 'fu': []}, 'kanpe-letters-v1': {'gen': {'rvn': 1}, 'try': {}, 'list': [{'c': 'rvn', 'at': 5, 'read': 0, 'ts': 5, 'text': LONG}]}})
    p.evaluate("()=>{FR.btn(1);document.querySelector('.frb').click()}"); p.wait_for_timeout(300)
    chk('L4 スマホの手紙入れ: 封筒の形の1行・未読の印', p.evaluate("()=>[document.querySelectorAll('.ltenv').length,document.querySelector('.ltenv').textContent]") == [1, '✉Aino●'], p.evaluate("()=>document.querySelector('.frl').textContent"))
    p.click('.ltenv'); r = p.evaluate("()=>[parseFloat(getComputedStyle(document.querySelector('.frl .lp26-en')).fontSize),document.querySelector('.frl .lp26-en').textContent.length,FR&&LT.unread()]"); o = p.evaluate(OVER, '.frl .lp26')
    chk('L5 開くと同じ便箋(英語%gpx。前は17px)・全文・はみ出しなし・未読が消える' % r[0], r[0] >= 30 and r[1] == len(LONG) and o[0] <= 0 and r[2] == 0, (r, o)); ctx.close()

    # ---------- P 放送 ----------
    SCN = [('/tour/', 'nbo_ev_e_gate', 'Attention, please. Qatar', PV['ann']['v'], 'hall'), ('/tour/', 'nbo_ev_f_captain', 'Ladies and gentlemen', PV['cap']['v'], 'cabin'), ('/tour/doha/', 'doh_ev_i_board', 'Attention, please. Passengers', PV['ann']['v'], 'hall'),
           ('/tour/', 'nbo_gate2', 'Attention please. Flight', sp['nbo:gate_agent2'], 'hall'), ('/tour/', 'hnd_board_ow', 'ご案内いたします', ja223.JA_VOICE_CA['f'], 'hall')]
    GO = "()=>{var b=[].slice.call(document.querySelectorAll('#panel button')).filter(function(x){return x.offsetParent&&!x.disabled&&/^GO/.test(x.textContent)})[0];if(b)b.click()}"
    WRAP = "()=>{var P=__T.AZV.play;window.__pl=[];__T.AZV.play=function(u,a,b,c,w,fx){window.__pl.push([w,fx||'']);return P.apply(this,arguments)};__T.PREF.voice=100}"
    def scene(path, vid, mode='ok', off=False):
        ctx, p = mk(br, path, ls={'kanpe-tour-save-v1': {'ticket': 'ow', 'seen': {}}}); p.mouse.click(5, 5); p.evaluate(WRAP); p.evaluate("(m)=>{window.__az=m;window.__ssml=[];window.__spoken=[]}", mode)
        if off: p.evaluate("()=>localStorage.setItem('kd_snd','off')")
        p.evaluate("(v)=>{var P=__T.PBY;__T.startVid(P[Object.keys(P)[0]],v,'ev')}", vid)
        for _ in range(240 if mode == 'fail' else 60):   # 字幕だけのときは、読む時間(文字数ぶん)だけ待ってから進む
            p.evaluate(GO); p.wait_for_timeout(150)
            if p.evaluate("()=>['opts','cue','sample','listen','pick'].indexOf(__T.G.phase)>=0"): break
        return ctx, p
    for path, vid, head, voice, kind in SCN:
        ctx, p = scene(path, vid); L = p.evaluate("()=>[__ssml,__pl,__spoken,__T.G.phase]"); m = [s for s in L[0] if head in s]
        vv = re.search(r'<voice name="([^"]+)"', m[0]).group(1) if m else ''
        chk('P1 %s: 放送は %s・放送の音(%s)・端末の声なし・次へ進む' % (vid, vv, kind), vv == voice and L[1] and L[1][0][1] == kind and not [t for t in L[2] if head in t] and L[3] != 'npc', L[1:]); ctx.close()
    ctx, p = scene('/tour/', 'nbo_ev_a_dropped'); chk('P2 ふつうの会話は放送の音を通らない', p.evaluate("()=>__pl.length>0&&__pl.every(function(x){return !x[1]})"), p.evaluate("()=>__pl")); ctx.close()
    ctx, p = scene('/tour/doha/', 'doh_ev_i_board', 'fail'); r = p.evaluate("()=>[__T.G.phase,__spoken,document.querySelector('#msg .pa')]"); chk('P3 Azure が使えないとき: 端末の声(お手本と同じ声)に落とさず、字幕で進む', r[0] != 'npc' and not r[1] and not r[2], r); ctx.close()
    ctx, p = scene('/tour/doha/', 'doh_ev_i_board', off=True); r = p.evaluate("()=>[__T.G.phase,__ssml.filter(function(s){return /Attention/.test(s)}).length,__spoken.length]"); chk('P4 音の設定がオフ: 声なしで進む', r[0] != 'npc' and r[1:] == [0, 0], r); ctx.close()
    # 音の測定
    import pa_tts
    x = pa_tts.synth('en-us', 'Attention, please. Your gate has changed. Please go to gate fourteen.', 150, 50); x = x / np.sqrt((x ** 2).mean()) * .1; fs = 22050
    ctx, p = mk(br, '/tour/doha/'); b64 = base64.b64encode(x.astype('<f4').tobytes()).decode(); D = {}
    for kind in ('hall', 'cabin'):
        s = p.evaluate("""async([b,k])=>{var u=Uint8Array.from(atob(b),function(c){return c.charCodeAt(0)}),x=new Float32Array(u.buffer),n=x.length+22050*2,c=new OfflineAudioContext(1,n,22050),f=c.createBuffer(1,x.length,22050);f.copyToChannel(x,0);
          var s=c.createBufferSource(),P=__T.AZV.paGraph(c,k);s.buffer=f;s.connect(P.i);P.o.connect(c.destination);s.start();var o=await c.startRendering(),d=new Uint8Array(o.getChannelData(0).buffer),t='';for(var i=0;i<d.length;i+=8192)t+=String.fromCharCode.apply(null,d.subarray(i,i+8192));return btoa(t)}""", [b64, kind])
        y = np.frombuffer(base64.b64decode(s), '<f4').astype(float); n = len(x); f = np.fft.rfftfreq(n, 1. / fs); X, Y = abs(np.fft.rfft(x)) ** 2, abs(np.fft.rfft(y[:n])) ** 2
        bd = lambda a, b_: 10 * np.log10(Y[(f >= a) & (f < b_)].sum() / X[(f >= a) & (f < b_)].sum()); rms = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9); e = np.nonzero(abs(x) > .01)[0][-1]
        D[kind] = dict(low=bd(60, 200) - bd(600, 2500), high=bd(5000, 9000) - bd(600, 2500), loud=rms(y[:n]) - rms(x), peak=float(abs(y).max() / abs(x).max()), tail=rms(y[e + int(.25 * fs):e + int(.55 * fs)]) - rms(y[:n]), stoi=stoi(x, y[:n], fs))
        print('NUM %s' % kind, {k: round(v, 2) for k, v in D[kind].items()})
    h, c_ = D['hall'], D['cabin']
    chk('P5 こもり: 低い音(200Hz以下)と高い音(5kHz以上)が、まん中より15dB以上小さい', all(d['low'] < -15 and d['high'] < -15 for d in D.values()))
    chk('P6 反響: ロビーは声が止まって0.25〜0.55秒後も -36dB より大きく残る・機内はそれより短い', h['tail'] > -36 and c_['tail'] < h['tail'] - 10, (h['tail'], c_['tail']))
    chk('P7 大きさは、ふつうの声と±3dB以内・割れない(山が1.6倍まで)', all(abs(d['loud']) <= 3 and d['peak'] < 1.6 for d in D.values()))
    chk('P8 聞き取りやすさ(STOI)が 0.70 以上', h['stoi'] >= .70 and c_['stoi'] >= .70, (h['stoi'], c_['stoi'])); ctx.close()

    # ---------- C チャット ----------
    # 朝のカード(DAY 1。チャットを閉じると地図に出る。前からの動き)は、写らないようにどけてから押す
    def ck(p, q): p.evaluate("(q)=>{document.querySelectorAll('.trip-ov').forEach(function(e){e.remove()});document.querySelector(q).click()}", q)
    MSG = "()=>[].map.call(document.querySelectorAll('.frl .frm:not(.t)'),function(x){return [x.classList.contains('p')?'me':'fr',x.textContent.replace('🔊','')]})"
    OPEN = "()=>{FR.btn(1);document.querySelector('.frb').click()}"; SD = {'kanpe-friends-v1': {'met': {'doh': 1}, 'read': {}, 'rep': {}, 'fu': []}}
    for w in (390, 360, 320):
        net = []; ctx, p = mk(br, '/tour/rovaniemi/', w, ls=SD, qs='?mr=0&fr=quiet&ev=off', net=net); p.evaluate(OPEN); p.wait_for_function("()=>!document.querySelector('.frr').hidden", timeout=15000)
        cand = p.evaluate("()=>document.querySelectorAll('.frc button')[1].textContent"); ck(p, '.frc button:nth-child(2)'); p.wait_for_function("()=>document.querySelectorAll('.frm.f:not(.t)').length>=5", timeout=9000)
        L1 = p.evaluate(MSG); g = p.evaluate("""()=>{var l=document.querySelector('.frl').getBoundingClientRect();return {me:[].map.call(document.querySelectorAll('.frm.p'),function(e){var r=e.getBoundingClientRect();return [Math.round(r.left-l.left),Math.round(l.right-r.right)]}),
          fr:[].map.call(document.querySelectorAll('.frm.f'),function(e){var r=e.getBoundingClientRect();return [Math.round(r.left-l.left),Math.round(l.right-r.right)]}),tm:document.querySelectorAll('.frw time').length,ov:document.querySelector('.frl').scrollWidth-document.querySelector('.frl').clientWidth,ck:document.querySelector('.frck').textContent,av:document.querySelectorAll('.frw.f .fri').length}}""")
        chk('C1 %dpx: 自分は右・相手は左・全部に時刻・上に時計・横はみ出しなし' % w, g['me'][0][1] < 20 < g['me'][0][0] and all(a[0] < 70 and a[1] > 40 for a in g['fr']) and g['tm'] == len(L1) and re.match(r'\d+:\d\d', g['ck']) and g['ov'] <= 0, g)
        ck(p, '.frx'); ck(p, '.frb'); p.wait_for_timeout(200); L2 = p.evaluate(MSG)
        chk('C2 %dpx: 閉じて左下のスマホから開き直しても、自分の文(%s)も友達の文も同じ順で残る' % (w, cand), L2 == L1 and ['me', cand] in L2 and len(L2) == 6 and p.evaluate("()=>document.querySelector('.frr').hidden"), L2)
        if w == 390:
            p.reload(); p.wait_for_function("()=>window.__T&&window.FR"); p.evaluate(OPEN); p.wait_for_timeout(200); chk('C3 ページを開き直しても残る', p.evaluate(MSG) == L1, p.evaluate(MSG))
            # つづきの一言が、前のやりとりの下に届く。返す前に閉じても、開き直せば返せる
            ck(p, '.frx'); p.evaluate("()=>FR.S.fu.push({c:'doh',k:'T'})"); p.evaluate(OPEN); p.wait_for_function("()=>!document.querySelector('.frr').hidden", timeout=9000); L3 = p.evaluate(MSG)
            chk('C4 つづきの一言は、前のやりとりの下に出る', L3[:6] == L1 and len(L3) == 7 and L3[6][0] == 'fr', L3)
            ck(p, '.frx'); p.evaluate(OPEN); p.wait_for_timeout(200); chk('C5 返す前に閉じても、開き直せば候補が出る', p.evaluate(MSG) == L3 and p.evaluate("()=>document.querySelectorAll('.frc button').length") == 3)
            ck(p, '.frc button'); ck(p, '.frx'); p.evaluate(OPEN); p.wait_for_timeout(200); L4 = p.evaluate(MSG)
            chk('C6 返してすぐ閉じても、自分の文と友達の返事が残る', L4[:7] == L3 and [x[0] for x in L4[7:]] == ['me', 'fr'], L4[7:])
            chk('C7 記録は端末の kanpe-friends-v1 の中だけ・外への通信に自分の文が無い', cand in p.evaluate("()=>localStorage.getItem('kanpe-friends-v1')") and not [u for u in net if cand.split()[0].lower() in u.lower()], net[:3])
        chk('C8 %dpx エラーなし' % w, not p.evaluate("()=>__errs"), p.evaluate("()=>__errs")); ctx.close()
    # 前の版の記録(返事の印だけ)・こわれた記録・HTML の文字・長い1語
    OLD = {'met': {'doh': 1, 'rvn': 1}, 'read': {'doh': 1}, 'rep': {'doh': 1}, 'fu': [{'c': 'rvn', 'k': 'T'}]}
    ctx, p = mk(br, '/tour/rovaniemi/', ls={'kanpe-friends-v1': OLD}, qs='?mr=0&fr=quiet&ev=off'); p.evaluate("()=>{FR.S.fu=[]}"); p.evaluate(OPEN); p.wait_for_timeout(200); L = p.evaluate(MSG)
    chk('C9 前の版の記録: 友達の誘いが出て、作り物の自分の文は出さない・もう一度返事ができる', len(L) == 3 and all(x[0] == 'fr' for x in L) and p.evaluate("()=>document.querySelectorAll('.frc button').length") == 3, L)
    ck(p, '.frc button'); s = p.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-friends-v1'))"); chk('C10 前の版の記録の印(met・read・rep)はそのまま', s['met'] == OLD['met'] and s['read'] == OLD['read'] and s['rep'] == OLD['rep'], s)
    ck(p, '.frx'); p.evaluate(OPEN); p.wait_for_timeout(200); chk('C11 返したあとは、自分の文が残る', [x[0] for x in p.evaluate(MSG)] == ['fr', 'fr', 'fr', 'me', 'fr', 'fr'], p.evaluate(MSG)); ctx.close()
    EV = {'met': {'doh': 1}, 'read': {'doh': 1}, 'rep': {'doh': 1}, 'fu': [], 'at': {'doh': 'x'}, 'lg': {'doh': [{'p': 1, 't': '<img src=x onerror=window.__x=1>', 's': 1, 'k': 'C'}, {'t': 'W' * 90, 's': 2}, None, 5, {'t': 7}], 'zzz': [{'t': 'a'}], 'rvn': 'bad'}}
    ctx, p = mk(br, '/tour/rovaniemi/', 320, ls={'kanpe-friends-v1': EV}, qs='?mr=0&fr=quiet&ev=off'); p.evaluate(OPEN); p.wait_for_timeout(400); L = p.evaluate(MSG)
    chk('C12 こわれた記録は捨てる・文字は HTML として読まない・長い1語も320pxに収まる', L[3:] == [['me', '<img src=x onerror=window.__x=1>'], ['fr', 'W' * 90]] and not p.evaluate("()=>window.__x") and p.evaluate("()=>document.querySelector('.frl').scrollWidth<=document.querySelector('.frl').clientWidth") and not p.evaluate("()=>__errs"), L[3:]); ctx.close()
    br.close()
print('\n%d 失敗' % len(bad), bad); sys.exit(1 if bad else 0)

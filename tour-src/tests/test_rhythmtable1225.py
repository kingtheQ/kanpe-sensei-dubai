# -*- coding: utf-8 -*-
"""リズムのテーブル(2026-12-25・試作)の確かめ。使い方: python3 tour-src/tests/test_rhythmtable1225.py
 A 数え方・一致・拍の判定(部品だけ)   B 入口はナイロビの英会話カフェに1つだけ   C 声あり: 入店→拍→単語→短い文→終わり→メニュー
 D 届かなかった単語だけが端末の1つのキーに残り、設定の1行で消える。ほかの記録はそのまま   E 声なし: 音声認識・マイク0回、タップで遊べる・叩かなくても止まらない
 F 画面に点数・割合・「復習」などの言葉が出ない・外への通信0   G 途中で出たら全部片づく   H 拍の印の大小・はみ出し(3つの画面の大きさ)   L 切り離した1ページ(lab/rhythm-table)
 音声認識・声は偽物。実機のマイク・手拍子の聞こえ方・速さの感じは、ここでは分からない(未確認)。
 SHOT64=1 で、390px の画面を SHOT64|名前|番号|base64 でログに出す(確認用の枝だけ)。"""
import os, sys, re, json, base64
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'flow025'))
from play import serve, INIT as FAKE, ROOT
from playwright.sync_api import sync_playwright
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else ''); sys.stdout.flush()
    if not ok: bad.append(n)
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()
SHOT = os.environ.get('SHOT64') == '1'
def shot(p, name):
    if not SHOT: return
    b = base64.b64encode(p.screenshot(type='jpeg', quality=88)).decode()
    for i in range(0, len(b), 30000): print('SHOT64|%s|%03d|%s' % (name, i // 30000, b[i:i + 30000]))
    sys.stdout.flush()

FORBID = ['復習', 'テスト', '測定', 'レッスン', '点数', '正解', '失敗', 'スコア', '苦手', '弱点', 'Score', 'score', 'Lesson', 'lesson', 'PERFECT', 'MISS', 'Test', 'test', 'Review', 'review', '%', '％']
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={G:G,save:save,PBY:PBY,DLG:DLG,PREF:PREF,CAF242:CAF242,RTABLE:RTABLE,sv:startVid,map:showMap,set:openSettings,cset:closeSettings};")
# 偽物の音声認識: いまの段(RTABLE の状態)を見て、__sr.mode の決まりで返す。作られた数・始めた数を数える
SRJS = """
window.__rawget=Storage.prototype.getItem;window.__sr={made:0,start:0,mode:'ok',gum:0};window.__net=[];
(function(){function R(){window.__sr.made++}
 R.prototype.start=function(){var me=this;window.__sr.start++;me.live=1;setTimeout(function(){if(me.live&&me.onaudiostart)me.onaudiostart()},20);
  var res=[],said='';me.iv=setInterval(function(){
   if(!me.live)return;var T=window.RTABLE||(window.__T&&window.__T.RTABLE),c=T&&T.cur();if(!c)return;var s=c.state();if(!s.king)return;
   var it=T.ITEMS.filter(function(x){return x.w===s.it})[0],w=s.ph==='word'?s.it:T._t.sent(it),m=window.__sr.mode;
   if(m==='mute')return;if(m==='bad:'+s.it&&s.ph==='sent')w='I saw the light over there';
   if(s.ph==='sent'&&said)return;if(s.ph==='word'&&res.length>=4)return;said=w;
   var r=[{transcript:w,confidence:.8}];r.isFinal=true;res.push(r);if(me.onresult)me.onresult({resultIndex:res.length-1,results:res})},35)};
 R.prototype.stop=function(){var me=this;clearInterval(me.iv);if(!me.live)return;me.live=0;setTimeout(function(){if(me.onend)me.onend({})},15)};
 R.prototype.abort=function(){this.live=0;clearInterval(this.iv)};window.SpeechRecognition=R;window.webkitSpeechRecognition=R;
 try{var md=navigator.mediaDevices;if(md){var g=md.getUserMedia.bind(md);md.getUserMedia=function(c){window.__sr.gum++;return g(c)}}}catch(e){}})();
window.__txt=[];window.__phs=[];
setInterval(function(){try{var T=window.RTABLE||(window.__T&&window.__T.RTABLE),c=T&&T.cur();if(!c)return;var s=c.state(),k=s.ph+':'+s.it;if(window.__phs[window.__phs.length-1]!==k)window.__phs.push(k);
 var a=document.querySelectorAll('.rt,.rt-box,.rt-wall,#msg,#who,#msgText,#win');[].forEach.call(a,function(e){var t=e.innerText||'';if(t&&window.__txt.indexOf(t)<0)window.__txt.push(t)})}catch(e){}},15);
window.__fast=function(T){T.CFG.units=[260,230,200];T.CFG.tail=160;T.CFG.gap=90;T.CFG.ready=300;T.CFG.lead=60};
window.__all=function(){var o={},g=window.__rawget;for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);o[k]=g.call(localStorage,k)}return JSON.stringify(o)};
window.__tapper=function(on){clearInterval(window.__ti);if(!on)return;var seen={};window.__ti=setInterval(function(){var T=window.RTABLE||window.__T.RTABLE,c=T.cur();if(!c)return;var s=c.state();if(!s.king)return;
 s.strong.forEach(function(d){var k=Math.round((performance.now()+d)/20);if(d<=6&&d>-60&&!seen[k]&&!seen[k-1]&&!seen[k+1]){seen[k]=1;var p=document.querySelector('.rt-pad');if(p)p.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true}))}})},4)};
"""
def ctxpage(br, vp=(390, 844), seed=None):
    c = br.new_context(viewport={'width': vp[0], 'height': vp[1]}, device_scale_factor=2 if SHOT else 1)
    c.add_init_script(FAKE); c.add_init_script(SRJS)
    if seed: c.add_init_script("(function(){if(sessionStorage.__sd)return;sessionStorage.__sd=1;var s=%s;Object.keys(s).forEach(function(k){Storage.prototype.setItem.call(localStorage,k,s[k])})})();" % json.dumps(seed))
    p = c.new_page(); p.ext = []
    def route(r):
        if re.match(r'https?://127\.0\.0\.1', r.request.url): r.continue_()
        else: p.ext.append(r.request.url); r.abort()
    c.route(re.compile(r'^https?://.*'), route); p.errs = []; p.on('pageerror', lambda e: p.errs.append(str(e)[:160])); return p
def hooked(r):
    f = r.fetch(); b = f.text(); assert HOOK in b; r.fulfill(response=f, body=b.replace(HOOK, EXPOSE + HOOK, 1))
def cafe(p, base):
    p.route('**/tour/index.html*', hooked); p.goto(base + '/tour/index.html?check=1'); p.wait_for_timeout(1300)
    p.evaluate("()=>{var c=document.getElementById('chkPan');if(c)c.hidden=true;__T.sv(__T.PBY.eikai,'nbo_eikaiwa1',null)}"); p.wait_for_timeout(700)
    p.evaluate("()=>__T.CAF242.menu()"); p.wait_for_selector('[data-k242=rhythm]', timeout=15000)
def st(p): return p.evaluate("()=>{var T=window.RTABLE||__T.RTABLE,c=T.cur();return c?c.state():null}")
def until(p, ph, sec=60, it=None):
    p.wait_for_function("([a,i])=>{var T=window.RTABLE||__T.RTABLE,c=T.cur();if(!c)return false;var s=c.state();return s.ph===a&&(!i||s.it===i)}", arg=[ph, it], timeout=sec * 1000, polling=20)
PLAN = ['warm', 'listen', 'word', 'all', 'sent-listen', 'sent', 'cheer', 'chain', 'end']
def order(p): return p.evaluate("()=>window.__phs")
def clean(p, tag):
    tx = '\n'.join(p.evaluate("()=>window.__txt")); hit = [w for w in FORBID if w in tx]
    chk(tag + ' 遊んでいる間の文字に、点数・割合・禁止の言葉がない', not hit and len(tx) > 60, hit)
    chk(tag + ' 遊んでいる間の文字に数字がない', not re.search(r'[0-9０-９]', tx), re.findall(r'.*[0-9０-９].*', tx)[:3])
    chk(tag + ' 台詞と画面は英語だけ', not re.search(r'[぀-ヿ一-鿿]', tx), re.findall(r'.*[぀-ヿ一-鿿].*', tx)[:3])
def layout(p, tag):
    r = p.evaluate("""()=>{var q=function(s){var e=document.querySelector(s);if(!e)return null;var r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom].map(Math.round)};
      var ms=[].slice.call(document.querySelectorAll('.rt-m')).map(function(m){var r=m.getBoundingClientRect(),i=m.querySelector('i');return [Math.round(r.left),Math.round(r.right),i.offsetWidth,m.classList.contains('s')?1:0]});
      return {card:q('.rt-card'),pad:q('.rt-pad'),lane:q('.rt-l'),w:q('.rt-w'),ms:ms,W:innerWidth,H:innerHeight,sw:document.documentElement.scrollWidth}}""")
    c, d = r['card'], r['pad']; ms = r['ms']
    inside = c[0] >= 0 and c[2] <= r['W'] and c[1] >= 0 and d[3] <= r['H'] and c[3] <= d[1] + 1 and r['sw'] <= r['W']
    fit = all(m[0] >= c[0] and m[1] <= c[2] for m in ms) and r['lane'][3] <= c[3] and (not r['w'] or (r['w'][1] >= c[1] and r['w'][3] <= r['lane'][1] + 2 and r['w'][0] >= c[0] and r['w'][2] <= c[2]))
    apart = all(ms[i][1] <= ms[i + 1][0] + 1 for i in range(len(ms) - 1))
    s = [m[2] for m in ms if m[3]]; k = [m[2] for m in ms if not m[3]]
    chk(tag + ' カード・印・パッドが画面の中におさまり、重ならない', inside and fit and apart, '' if inside and fit and apart else r)
    if s and k: chk(tag + ' 強い拍の印は、弱い拍の印の2.5倍より大きい', min(s) >= 2.5 * max(k), (s[0], k[0]))

# ---------- 部品・ファイル ----------
js, gm = rd('tour-src/rhythmtable.js'), rd('tour-src/rhythmtable_game.js'); lab = rd('lab/rhythm-table/index.html')
chk('L1 切り離した1ページの部品は、ゲームの部品と同じ', js == rd('lab/rhythm-table/rhythmtable.js'))
chk('L2 1ページは検索に出にくい指定つき', '<meta name="robots" content="noindex' in lab)
relay = re.findall(r'https://[A-Za-z0-9.-]+', rd('tour-src/relay-url.txt'))
chk('L3 1ページと部品に、外の住所・中継・連絡先・鍵がない', not re.search(r'https?://(?!www\.w3\.org/2000/svg)', lab + js + gm) and not any(h in lab + js for h in relay) and '@' not in re.sub(r'@(media|keyframes)', '', lab + js) and not re.search(r'workers\.dev|api[_-]?key|token', lab + js, re.I))
chk('L4 部品の中に、送る・外から読む道がない(手拍子の音を読む1か所だけ)', len(re.findall(r'\bfetch\(', js)) == 1 and 'fetch(o.clap)' in js and not re.search(r'XMLHttpRequest|sendBeacon|WebSocket|getUserMedia|MediaRecorder|indexedDB', js + gm + lab))
chk('L5 1ページの文字に、禁止の言葉がない', not [w for w in ['復習', 'テスト', '測定', 'レッスン', '点数', '採点'] if w in lab])
menu_src = rd('tour-src/cafe242_data.py')
chk('B0 ほかの都市と共通のメニューの表は変えていない', "MENU = [('free'" in menu_src and 'rhythm' not in menu_src)

srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
SEED = {'chk1:kanpe-pron-v1': json.dumps([{'ts': 5, 'v': 'x', 'tg': 'that', 'hd': 'dat', 'ok': 0, 'n': 1, 'miss': [{'t': 'that', 'h': 'dat', 'k': 'sub'}]}]), 'kanpe-pron-v1': json.dumps([{'ts': 6, 'v': 'y'}]),
        'kanpe-tour-save-v1': json.dumps({'v': 1, 'seen': {'nbo_java1': 2}}), 'kanpe-world-v1': json.dumps({'ticket': 'star'}), 'chk1:kanpe-rtable-v1': json.dumps({'v': 1, 'w': {'then': [2, '2026-12-24']}})}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # ---------- B・C・H ゲームの中(声あり) ----------
    p = ctxpage(br, seed=SEED); cafe(p, base)
    rows = p.evaluate("()=>[].map.call(document.querySelectorAll('[data-k242]'),function(b){return [b.getAttribute('data-k242'),b.textContent.replace('▶','')]})")
    chk('B1 英会話カフェのメニューに入口が1つ(帰るの上)', [r[0] for r in rows] == ['free', 'lesson', 'rhythm', 'home'] and rows[2][1] == "Let's play at the rhythm table.", rows)
    chk('B2 入口はナイロビの英会話カフェだけ', p.evaluate("()=>[__T.RTABLE.want({vid:'nbo_eikaiwa1'}),__T.RTABLE.want({vid:'doh_sch_f01'}),__T.RTABLE.want(null)]") == [True, False, False])
    p.wait_for_timeout(300); shot(p, '1-入店')
    t = p.evaluate("""()=>{var t=__T.RTABLE._t,I=__T.RTABLE.ITEMS;return {n:t.count(I[0],"that that That’s, that"),a:t.ratio(I[0],'is that all'),b:t.ratio(I[2],'tank you so much'),c:t.ratio(I[1],'den'),j:t.join(['that','that that','that that that that']),k:t.join(['that that','that']),
      o:t.onBeat([0,760,1490,2260],[0,750,1500,2250],750),x:t.onBeat([300,1100],[0,750,1500,2250],750),e:t.onBeat([0,370,750,1120,1500,1870,2250],[0,750,1500,2250],750),ids:I.map(function(i){return i.id}),ws:I.map(function(i){return i.w})}}""")
    chk('A1 数え方: 同じ単語4回・似た綴り・重ねて返る文字', t['n'] == 4 and t['a'] == 1 and t['b'] == 1 and t['c'] == .5 and t['j'] == 'that that that that' and t['k'] == 'that that that', t)
    chk('A2 拍の判定: 合う・合わない・ひざの所も叩いても合う', t['o'] and not t['x'] and t['e'])
    chk('A3 音は that・then・th・fl の4つだけ', t['ids'] == ['that', 'then', 'th', 'fl'], t['ws'])
    p.evaluate("()=>__fast(__T.RTABLE)") if not SHOT else None
    before = json.loads(p.evaluate("()=>__all()"))
    p.click('[data-k242=rhythm]'); until(p, 'warm', 20)
    p.wait_for_function("()=>document.querySelector('.rt-m.s.on')", timeout=20000, polling=10); shot(p, '2-拍を刻む'); layout(p, 'H 390x844 拍')
    chk('C1 前に引っかかった単語があれば、それが先に出る', st(p)['seq'] == ['then', 'that', 'thank', 'flight'], st(p)['seq'])
    until(p, 'word', 60); p.wait_for_function("()=>__T.RTABLE.cur().state().king&&document.querySelector('.rt-m.s.on')", timeout=20000, polling=10); shot(p, '3-単語を言う'); layout(p, 'H 390x844 単語')
    until(p, 'sent', 60); p.wait_for_function("()=>__T.RTABLE.cur().state().king&&document.querySelector('.rt-m.s.on')", timeout=20000, polling=10); shot(p, '4-短い文'); layout(p, 'H 390x844 文')
    until(p, 'sent', 90, 'flight'); p.wait_for_function("()=>__T.RTABLE.cur().state().king", timeout=20000, polling=10); shot(p, '4b-短い文-flight'); layout(p, 'H 390x844 flight')
    ic = [st(p)['icon']]; until(p, 'chain', 90); ic.append(st(p)['icon']); chk('H3 マイクの印は、聞いている間だけ(つなげて言う所では手の印)', ic == ['m', 'h'], ic); p.wait_for_timeout(500); shot(p, '4c-つなげて言う'); layout(p, 'H 390x844 つなげて')
    until(p, 'end', 60); p.wait_for_timeout(900); shot(p, '5-終わり')
    ph = order(p); seq = [x.split(':')[0] for x in ph]
    chk('C2 入店→拍→単語→短い文→終わりまで止まらず進む', all(k in seq for k in PLAN) and [seq.index(k) for k in PLAN] == sorted(seq.index(k) for k in PLAN) and seq.count('cheer') == 4, seq)
    chk('C3 終わりに4枚のカードが壁に並ぶ・音声認識を使った', st(p)['wall'] == 4 and p.evaluate("()=>__sr.start") >= 8, (st(p)['wall'], p.evaluate("()=>__sr")))
    clean(p, 'F 声あり')
    p.click('.rt-box button:nth-child(2)'); p.wait_for_function("()=>__T.G.phase==='menu242'&&document.querySelector('[data-k242=home]')", timeout=20000)
    chk('C4 終わると先生のメニューへ戻り、テーブルの絵は片づく', p.evaluate("()=>!__T.RTABLE.cur()&&!document.querySelector('.rt-stage,.rt,.rt-box')"))
    after = json.loads(p.evaluate("()=>__all()"))
    chk('D1 届いた単語は記録から外れ、ほかの記録はそのまま', set(before) - set(after) == {'chk1:kanpe-rtable-v1'} and all(after[k] == before[k] for k in after), [k for k in set(after) | set(before) if after.get(k) != before.get(k)])
    # ---------- D 届かなかった単語 ----------
    p.evaluate("()=>{__fast(__T.RTABLE);__sr.mode='bad:flight'}"); b2 = json.loads(p.evaluate("()=>__all()"))
    p.click('[data-k242=rhythm]'); until(p, 'slow', 90, 'flight'); until(p, 'end', 60)
    a2 = json.loads(p.evaluate("()=>__all()")); dif = [k for k in set(a2) | set(b2) if a2.get(k) != b2.get(k)]; v = json.loads(a2[dif[0]]) if len(dif) == 1 else None
    chk('D2 届かなかった単語だけが、端末の1つのキーに残る(回数と日付だけ。声・聞こえた文字は無い)', len(dif) == 1 and dif[0].endswith('kanpe-rtable-v1') and list(v['w']) == ['flight'] and re.match(r'^\d{4}-\d\d-\d\d$', v['w']['flight'][1]) and 'light over' not in a2[dif[0]], (dif, v))
    clean(p, 'F 届かないとき')
    p.click('.rt-box button:nth-child(1)'); until(p, 'listen', 30)
    chk('D3 もう一度遊ぶと、引っかかった単語が先に出る', st(p)['seq'][0] == 'flight', st(p)['seq'])
    # ---------- G 途中で出る・設定で止まる ----------
    p.evaluate("()=>__T.set()"); p.wait_for_timeout(400); n1 = p.evaluate("()=>__sr.start"); p.wait_for_timeout(1500)
    chk('G1 設定を開いている間は止まる(音声認識も始めない)', p.evaluate("()=>__sr.start") == n1 and st(p)['ear'] is False)
    b3 = json.loads(p.evaluate("()=>__all()")); r = p.evaluate("()=>{var x=document.getElementById('rtClear');return x?[x.textContent,x.nextElementSibling.textContent,document.querySelectorAll('#rtClear').length]:null}")
    chk('D4 設定に消す1行がある', r and r[2] == 1 and r[0] == 'リズムの きろくを けす' and '旅の記録' in r[1], r)
    p.evaluate("()=>document.getElementById('rtClear').scrollIntoView({block:'center'})"); p.wait_for_timeout(200); shot(p, '6-設定の1行')
    p.click('#rtClear'); mid = json.loads(p.evaluate("()=>__all()")); p.click('#rtClear'); a3 = json.loads(p.evaluate("()=>__all()"))
    chk('D5 1回押しただけでは消えない・2回めで、その記録だけが消える', mid == b3 and set(b3) - set(a3) == {dif[0]} and all(a3[k] == b3[k] for k in a3), sorted(set(b3) - set(a3)))
    p.evaluate("()=>__T.cset()"); p.wait_for_timeout(900); chk('G2 設定を閉じると続きから動く', st(p)['on'] == 1 and st(p)['ph'] != '')
    p.evaluate("()=>__T.map()"); p.wait_for_timeout(500); n2 = p.evaluate("()=>__sr.start"); p.wait_for_timeout(900)
    chk('G3 途中で地図へ出ると全部片づき、音声認識も残らない', p.evaluate("()=>!__T.RTABLE.cur()&&!document.querySelector('.rt-stage,.rt')") and p.evaluate("()=>__sr.start") == n2)
    chk('F 声あり: ページの失敗0', not p.errs, p.errs[:3])
    chk('F 声あり: テーブルのあいだ、外への通信は天気・中継・フォントのほかに無い', not [u for u in p.ext if not re.search(r'workers\.dev|open-meteo|fonts\.g|jsdelivr', u)], sorted(set(re.sub(r'\?.*', '', u) for u in p.ext))[:6])
    p.context.close()
    # ---------- E 声なし ----------
    for tap in (True, False):
        p = ctxpage(br); cafe(p, base); p.evaluate("()=>{__T.PREF.silent=1;__T.CAF242.menu()}"); p.wait_for_timeout(300); p.wait_for_selector('[data-k242=rhythm]', timeout=15000)
        if not (SHOT and tap): p.evaluate("()=>__fast(__T.RTABLE)")
        p.evaluate("()=>{__sr.made=__sr.start=__sr.gum=0}"); net0 = len(p.ext); p.click('[data-k242=rhythm]'); p.evaluate("(t)=>__tapper(t)", tap)
        until(p, 'word', 60)
        if tap: p.wait_for_function("()=>__T.RTABLE.cur().state().king&&document.querySelector('.rt-m.s.on')", timeout=20000, polling=10); shot(p, '7-声なし-単語'); until(p, 'sent', 60); p.wait_for_function("()=>__T.RTABLE.cur().state().king&&document.querySelector('.rt-m.s.on')", timeout=20000, polling=10); shot(p, '8-声なし-文')
        until(p, 'end', 150); p.wait_for_timeout(120); ph = [x.split(':')[0] for x in order(p)]; tag = 'E 声なし・' + ('拍に合わせて叩く' if tap else '1回も叩かない')
        chk(tag + ': 終わりまで進む', 'end' in ph and (('slow' not in ph and ph.count('cheer') == 4) if tap else ph.count('slow') == 4), ph)
        chk(tag + ': 音声認識0・マイク0・記録0', p.evaluate("()=>[__sr.made,__sr.start,__sr.gum]") == [0, 0, 0] and 'rtable' not in p.evaluate("()=>__all()"), p.evaluate("()=>__sr"))
        clean(p, tag); chk(tag + ': ページの失敗0', not p.errs, p.errs[:3]); p.context.close()
    # ---------- H 小さい画面 ----------
    for vp in ((360, 640), (320, 568)):
        p = ctxpage(br, vp); cafe(p, base); p.evaluate("()=>__fast(__T.RTABLE)"); p.click('[data-k242=rhythm]'); until(p, 'word', 60); layout(p, 'H %dx%d 単語' % vp); shot(p, '9-小さい画面-%d' % vp[0]); until(p, 'sent', 60, 'flight'); layout(p, 'H %dx%d 文' % vp); until(p, 'chain', 60); layout(p, 'H %dx%d つなげて' % vp); p.context.close()
    # ---------- L 切り離した1ページ ----------
    for mode in ('bVoice', 'bTap'):
        p = ctxpage(br, seed=SEED); p.goto(base + '/lab/rhythm-table/index.html'); p.wait_for_timeout(400); p.evaluate("()=>{var d=document.querySelector('details');if(d)d.open=true}"); b4 = json.loads(p.evaluate("()=>__all()")); tag = 'L ' + ('声あり' if mode == 'bVoice' else '声なし')
        if mode == 'bVoice': shot(p, 'a-1ページの入口')
        p.evaluate("()=>{__fast(RTABLE)}"); p.click('#' + mode); p.wait_for_timeout(120); shot(p, 'b-入店-' + mode); p.wait_for_selector('.rt-box button', timeout=15000); shot(p, 'c-入口-' + mode)
        if mode == 'bVoice': p.evaluate("()=>{__sr.mode='bad:thank'}")
        else: p.evaluate("()=>__tapper(true)")
        p.click('.rt-box button:nth-child(1)'); until(p, 'word', 60); layout(p, tag + ' 390x844'); shot(p, 'd-単語-' + mode); until(p, 'end', 120); p.wait_for_timeout(120)
        ph = [x.split(':')[0] for x in order(p)]; chk(tag + ': 入店から終わりまで進む', all(k in ph for k in PLAN), ph); clean(p, tag); shot(p, 'e-終わり-' + mode)
        a4 = json.loads(p.evaluate("()=>__all()")); new = sorted(k for k in set(a4) | set(b4) if a4.get(k) != b4.get(k))
        chk(tag + ': ゲームの記録は1文字も変わらない(書くのはこのページの2つのキーだけ)', set(new) <= {'kanpe-lab-rtable-v1', 'kanpe-lab-rtable-memo-v1'} and all(a4[k] == b4[k] for k in b4) and (mode == 'bTap') == (not new), new)
        if mode == 'bTap': chk(tag + ': 音声認識0', p.evaluate("()=>[__sr.made,__sr.gum]") == [0, 0])
        else:
            chk(tag + ': 引っかかった単語だけが残る', list(json.loads(a4['kanpe-lab-rtable-v1'])['w']) == ['thank'], a4.get('kanpe-lab-rtable-v1'))
            p.click('.rt-box button:nth-child(2)'); p.wait_for_timeout(1800); p.wait_for_selector('.rt-box button', timeout=15000); p.click('.rt-box button:nth-child(2)'); p.wait_for_selector('#start:not([hidden])', timeout=15000)
            p.click('#bChk'); p.wait_for_timeout(200); p.evaluate("()=>{__sr.mode='ok'}"); p.click('#cGo'); p.wait_for_selector('#cRes:not([hidden])', timeout=30000)
            now = p.inner_text('#cNow'); chk('L たしかめ: 1回ごとに、返った回数と文字が出る', '返ったのは 4 回' in now and 'that that that that' in now, now)
            p.click('#sF button:nth-child(1)'); p.wait_for_timeout(150); chk('L たしかめ: 3つの表に出る', '4' in p.inner_text('#t1') and 'that that' in p.inner_text('#t2') and 'ちょうどいい' in p.inner_text('#t3'), (p.inner_text('#t1'), p.inner_text('#t3')))
            if SHOT:
                p.evaluate("()=>window.scrollTo(0,0)"); shot(p, 'f-たしかめ-上'); p.evaluate("()=>document.getElementById('cGo').scrollIntoView({block:'start'})"); p.wait_for_timeout(200); shot(p, 'g-たしかめ-結果')
            chk('L たしかめ: 横にはみ出さない', p.evaluate("()=>document.documentElement.scrollWidth<=innerWidth"))
            p.click('#cDel'); p.click('#cDel'); a5 = json.loads(p.evaluate("()=>__all()")); chk('L 消すボタンは、このページの記録だけを消す', a5 == b4, sorted(set(a5) ^ set(b4)))
        chk(tag + ': 外への通信0・ページの失敗0', not p.ext and not p.errs, (p.ext[:3], p.errs[:3])); p.context.close()
    br.close()
print('\n%d NG' % len(bad), bad if bad else ''); sys.exit(1 if bad else 0)

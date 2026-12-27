# -*- coding: utf-8 -*-
"""リズムのテーブル 都市の曲(1都市3曲。lab/rhythm-table・ゲームには入れていない)の確かめ。使い方: python3 tour-src/tests/test_rhythmtour1227.py [都市…](なければ全部)
 A 時刻表・音のファイル・場面の絵   B 始まりから終わりまで進む・場所へ入る・もう一度・もどる   C 音の頭と時刻表が合う(ずれ30ミリ秒より小さい)
 D 390・360・320px で、全部のカードがはみ出さない   E マイク0・音声認識0・記録0・外への通信0・禁止の言葉0
 声の自然さ・乗れるか・スマホでの音の遅れは、ここでは分からない(未確認)。SHOT64=1 で画面をログに出す(確認用の枝だけ)。"""
import os, sys, re, json, base64
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'flow025'))
from play import serve, ROOT
from playwright.sync_api import sync_playwright
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else ''); sys.stdout.flush()
    if not ok: bad.append(n)
SHOT = os.environ.get('SHOT64') == '1'
def shot(p, name):
    if not SHOT: return
    b = base64.b64encode(p.screenshot(type='jpeg', quality=80)).decode()
    for i in range(0, len(b), 30000): print('SHOT64|%s|%03d|%s' % (name, i // 30000, b[i:i + 30000]))
    sys.stdout.flush()
L = os.path.join(ROOT, 'lab/rhythm-table'); ART = os.path.join(ROOT, 'tour/assets/art')
TOURS = json.loads(re.search(r'TOURS=(.*);', open(os.path.join(L, 'cities/list.js'), encoding='utf-8').read(), re.S).group(1)); CS = [t for t in TOURS if 'songs' in t and (len(sys.argv) < 2 or t['id'] in sys.argv[1:])]
FORBID = ['復習', 'テスト', '測定', 'レッスン', '点数', '正解', '失敗', 'スコア', '苦手', '弱点', 'Score', 'Lesson', 'PERFECT', 'MISS', 'Review', '%', '％']
norm = lambda l: ''.join(('' if len(x) > 3 or i == 0 else ' ') + x[0].lower().strip(',.!?') for i, x in enumerate(l['s']))   # 4つめの印=前の字とつながる音節
chk('A0 都市がある・ナイロビもある', CS and any(t['id'] == 'nairobi' for t in TOURS), [t['id'] for t in CS])
chk('A0 一覧の文字に、禁止の言葉がない', not [x for x in FORBID if x in json.dumps(CS, ensure_ascii=False)])
DD = {}
for t in CS:
    c = t['id']; D = DD[c] = json.load(open(os.path.join(L, 'cities', c + '.json'), encoding='utf-8')); chk('A1 %s: 3曲' % c, list(D) == [s[0] for s in t['songs']] == [c + '1', c + '2', c + '3'])
    seen = []
    for k, d in D.items():
        f = os.path.join(L, 'audio', d['file']); chk('A2 %s: 音は350〜620KB・長さは74〜92秒' % k, os.path.exists(f) and 350000 < os.path.getsize(f) < 620000 and 74 < d['len'] < 92, (os.path.getsize(f), d['len']))
        g = [b[0] - a[0] for a, b in zip(d['beats'], d['beats'][1:])]; use = {i for q in d['cards'] for i in q['r'] + ([q['h']] if 'h' in q else [])}; ca = [d['lines'][q.get('h', q['r'][0])]['a'] for q in d['cards']]
        chk('A3 %s: 拍は途切れない・カードは全部の行・時間の順' % k, max(g) < 1.7 and use == set(range(len(d['lines']))) and ca == sorted(ca), round(max(g), 2))
        tx = ' '.join(norm(l) for l in d['lines']); chk('A4 %s: 英語だけ・数字なし・4つの言葉が、言葉の部にも歌にも出る' % k, not re.search(r'[^\x20-\x7e]|[0-9]', tx) and len(set(d['hd'])) == 4 and all(sum(w.rstrip('s')[:4] in norm(l) for l in d['lines']) >= 3 for w in d['hd']), d['hd'])
        gap = min(b[2] - a[2] for l in d['lines'] for a, b in zip(l['s'], l['s'][1:])); chk('A8 %s: 字の時刻は順番どおり・速すぎない(次の字まで0.06秒より長い)' % k, gap > .06, round(gap, 3))
        cl = [(d['lines'][q.get('h', q['r'][0])]['s'][0][2], d['lines'][q.get('h', q['r'][-1])]['s'][-1][2]) for q in d['cards']]; w = [round(b[0] - a[1], 2) for a, b in zip(cl, cl[1:])]; chk('A9 %s: 前の番の最後の字から、次の番の最初の字まで0.2秒より長い' % k, min(w) > .2, min(w))
        ev = [e[1] for e in d['ev']]; chk('A5 %s: 場面の動きの名前と絵' % k, ev.count('place') == 1 and ev.count('sing') == 1 and all(re.match(r'^(place|sing|stand|run|end|C|\d+(,\d+)?)$', e) for e in ev) and all(os.path.exists(os.path.join(ART, x + '.png')) for x in (d['sc']['a'][0], d['sc']['b'][0], 'npc/' + d['sc']['g'][0], *[q[0] for q in d['sc'].get('p', [])])), d['sc']['b'][0])
        seen.append({norm(l) for l in d['lines'] if len(set(norm(l).split())) > 1})   # 同じ言葉だけの行(plane, plane)はのぞく
    chk('A6 %s: 3曲の台詞は、1つも同じものがない' % c, not (seen[0] & seen[1] or seen[0] & seen[2] or seen[1] & seen[2]), (seen[0] & seen[1], seen[0] & seen[2], seen[1] & seen[2]))
if len(sys.argv) < 2: al = [norm(l) for D in DD.values() for d in D.values() for l in {norm(l): l for l in d['lines'] if len(l['s']) > 3}.values()]; chk('A7 全都市で、長い行の使い回しがない', len(al) == len(set(al)), sorted({x for x in al if al.count(x) > 1}))
INIT = """window.__c={sr:0,gum:0};(function(){function R(){window.__c.sr++}window.SpeechRecognition=R;window.webkitSpeechRecognition=R;try{var m=navigator.mediaDevices;if(m)m.getUserMedia=function(){window.__c.gum++;return Promise.reject(1)}}catch(e){}})();"""
srv = serve(ROOT); base = 'http://127.0.0.1:%d/' % srv.server_address[1]
def page(br, vp):
    c = br.new_context(viewport={'width': vp[0], 'height': vp[1]}); c.add_init_script(INIT); p = c.new_page(); p.ext, p.errs, p.miss = [], [], []
    def route(r):
        if r.request.url.startswith(base): r.continue_()
        else: p.ext.append(r.request.url); r.abort()
    c.route(re.compile(r'^https?://.*'), route); p.on('pageerror', lambda e: p.errs.append(str(e)[:200])); p.on('response', lambda r: p.miss.append(r.url) if r.status >= 400 and 'favicon' not in r.url else None); p.goto(base + 'lab/rhythm-table/index.html'); p.wait_for_timeout(300); return p
st = lambda p: p.evaluate("()=>{var c=GROOVE.cur();return c?c.state():null}")
def begin(p, c, k): p.click('[data-city=%s]' % c); p.click('[data-kind=%s]' % k); p.wait_for_function("()=>GROOVE.cur()&&GROOVE.cur().state().ph==='play'", timeout=20000)
FIT_ = """()=>{var o=[],W=innerWidth,H=innerHeight;[].forEach.call(document.querySelectorAll('.gv-r'),function(r){var a=r.getBoundingClientRect();if(a.left<0||a.right>W||a.bottom>H)o.push('row');
  var px=-1;[].forEach.call(r.querySelectorAll('.gv-m'),function(m){var b=m.getBoundingClientRect();if(b.left<a.left||b.right>a.right+1||b.top<a.top-1||b.bottom>a.bottom+1)o.push('mark '+m.textContent+[a.left,a.right,b.left,b.right,a.top,a.bottom,b.top,b.bottom].map(Math.round));if(b.left<px-1)o.push('lap '+m.textContent);px=b.right})});
  var w=document.querySelector('.gv-who');if(w.offsetWidth&&w.scrollWidth>w.clientWidth+1)o.push('who');var q=document.querySelector('.gv .rt-pad').getBoundingClientRect(),c=document.querySelector('.gv-card').getBoundingClientRect();if(q.bottom>H||q.height<56||c.bottom>q.top+1)o.push('pad '+[c.bottom,q.top,q.bottom].map(Math.round));if(document.documentElement.scrollWidth>W)o.push('wide');return o}"""
LOOK = "(z)=>new Promise(function(ok){GROOVE.cur()._go(Math.max(0,z-.05));var n=0;(function f(){if(n++<3||GROOVE.cur().state().t<z+.02){requestAnimationFrame(f);return}ok({on:[].map.call(document.querySelectorAll('.gv-m.on span,.gv-who .w.on'),function(x){return x.textContent}),me:GROOVE.cur().state().me&&document.querySelector('.rt-stage .mk').classList.contains('on'),fit:(" + FIT_ + ")()})})()})"
def go(p, t): p.evaluate("(t)=>GROOVE.cur()._go(t)", t); p.wait_for_function("(t)=>GROOVE.cur().state().t>=t", arg=t, timeout=8000, polling=20)
OFF = """async([u,b])=>{var a=new OfflineAudioContext(1,48000,48000),r=await (await fetch(u)).arrayBuffer(),x=await a.decodeAudioData(r),v=x.getChannelData(0),R=x.sampleRate,o=[];
  b.forEach(function(t){var i=Math.round((t-.06)*R),n=Math.round(.14*R),h=Math.round(.002*R),e=[],k,j;for(k=0;k*h<n;k++){var s=0;for(j=0;j<h;j++){var q=(v[i+k*h+j]||0)-(v[i+k*h+j-1]||0);s+=q*q}e.push(Math.sqrt(s/h))}var m=0,at=0;for(k=3;k<e.length;k++){var g=e[k]-(e[k-1]+e[k-2]+e[k-3])/3;if(g>m){m=g;at=k}}o.push(Math.round((at*.002-.06)*1000))});o.sort(function(a,b){return a-b});return {med:o[o.length>>1],lo:o[Math.floor(o.length*.15)],hi:o[Math.floor(o.length*.85)],len:x.duration}}"""
SCN = """()=>{var s=document.querySelector('.stage').getBoundingClientRect(),i=document.querySelector('.gv-tw.b img').getBoundingClientRect(),v=function(q){var r=document.querySelector(q).getBoundingClientRect();return r.right>s.left+4&&r.left<s.right-4&&r.top<s.bottom-30};
  return {cover:i.top<=s.top+1&&i.bottom>=s.bottom-1&&i.left<=s.left+1&&i.right>=s.right-1,g:v('.gst'),te:v('.te'),ki:v('.ki'),lu:v('.lu'),load:[].every.call(document.querySelectorAll('.rt-stage img'),function(e){return e.complete&&e.naturalWidth>0})}}"""
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required']); p = page(br, (390, 844)); keys = p.evaluate("()=>JSON.stringify(localStorage)"); shot(p, '0-入口')
    for t in CS:
        c = t['id']; D = DD[c]; p.click('[data-city=%s]' % c); p.wait_for_function("()=>{var b=document.querySelector('#songs .btn');return b&&!b.disabled}"); shot(p, c + '-0-入口')
        chk('D %s 入口: 3曲・横にはみ出さない' % c, p.evaluate("()=>[document.querySelectorAll('#songs .btn').length,document.documentElement.scrollWidth<=innerWidth,[].every.call(document.querySelectorAll('#cities .btn'),function(b){return b.scrollWidth<=b.clientWidth+1})]") == [3, True, True])
        for k, d in D.items():
            off = p.evaluate(OFF, ['audio/' + d['file'], [b[0] for b in d['beats'] if b[1]]]); chk('C %s: 音の中の手拍子と時刻表のずれが30ミリ秒より小さい' % k, abs(off['med']) < 30 and off['len'] >= d['len'] + .9, off)
            begin(p, c, k); s0 = p.evaluate(SCN); nf = []; no = []; tx = ''; me = []; n = len(d['cards']); hi = next(i for i, q in enumerate(d['cards']) if 'h' in q); pl = next(e[0] for e in d['ev'] if e[1] == 'place'); sh = {0: 'あ', 2: 'い', hi - 3: 'う', hi: 'え', hi + 1: 'お', n - 1: 'か'}; q4 = next(i for i in range(hi + 1, n) if d['lines'][d['cards'][i]['r'][0]]['w'] == 'K' or i == n - 2); sh[q4] = 'き'
            chk('B %s 始まり: 前の場所に先生・その場所の人はまだいない' % k, s0['te'] and not s0['g'] and s0['load'] and not st(p)['at']['in'], s0)
            for i, q in enumerate(d['cards']):
                l = d['lines'][q['h']] if 'h' in q else d['lines'][q['r'][-1] if len(q['r']) < 4 else q['r'][i % 4]]; z = l['s'][-1 if i % 2 else 0]; u = p.evaluate(LOOK, z[2]); f = u['fit']
                if f: nf.append((i, f))
                on = u['on']
                if on != [z[0]]: no.append((i, z[0], on))
                if l['w'] in 'KA' and 'h' not in q and not u['me']: me.append(i)
                if i == hi: v = p.evaluate("()=>[].filter.call(document.querySelectorAll('.gv-m'),function(m){return getComputedStyle(m).visibility==='visible'}).map(function(m){return (m.classList.contains('sy')?'+':'')+m.textContent.trim().toLowerCase().replace(/[,.!?]/g,'')}).join('|').replace(/\\|\\+/g,'').split('|')"); chk('B %s つなぎ: 4行の頭の言葉だけが見える' % k, v == d['hd'], v)
                tx += p.inner_text('#panel') + '\n'
                if i in sh and SHOT: p.wait_for_timeout(600); shot(p, '%s-%s' % (k, sh[i]))
                if i == 2: p.wait_for_timeout(650); s1 = p.evaluate(SCN); chk('B %s: その場所に入り、その場所の人がいる・先生は見送る' % k, st(p)['at']['in'] and s1['g'] and s1['ki'] and s1['lu'] and not s1['te'] and s1['cover'], s1)
            chk('D 390 %s: 全部のカードではみ出し・重なりなし' % k, not nf, nf[:3]); chk('B %s: いまの字だけが光る・キングの番の印' % k, not no and not me, (no[:3], me[:3]))
            h0 = st(p); p.dispatch_event('.rt-pad', 'pointerdown'); chk('B %s: 手の印を叩ける' % k, st(p)['taps'] == h0['taps'] + 1)
            go(p, d['len'] - .3); p.wait_for_function("()=>GROOVE.cur().state().ph==='end'", timeout=8000); s2 = p.evaluate(SCN); chk('B %s: 終わりまで進み、2つの選択が出る' % k, p.evaluate("()=>[].map.call(document.querySelectorAll('.rt-box button'),function(b){return b.textContent})") == ['One more round!', "That was fun. Let's go."] and p.evaluate("()=>GROOVE.cur().state().ci+1===GROOVE.cur().state().n") and s2['cover'], s2); tx += p.inner_text('#panel')
            p.click('.rt-box button:nth-child(1)'); p.wait_for_function("()=>GROOVE.cur().state().ph==='play'&&GROOVE.cur().state().t>.2&&GROOVE.cur().state().t<9", timeout=8000); p.wait_for_timeout(80); s3 = p.evaluate(SCN); chk('B %s: もう一度あそべる(始めの場所に戻る)' % k, s3['te'] and not st(p)['sing'], s3); p.click('#bX'); p.wait_for_selector('#start:not([hidden])'); chk('B %s: 途中で もどると片づく' % k, p.evaluate("()=>!GROOVE.cur()&&!document.querySelector('.rt-stage,.gv')"))
            chk('E %s: 遊んでいる間の文字に、日本語・数字・禁止の言葉がない' % k, not re.search(r'[0-9぀-ヿ一-鿿]', tx) and not [x for x in FORBID if x in tx])
    chk('E マイク0・音声認識0・記録0・外への通信0・ページの失敗0・読めないファイル0', p.evaluate("()=>[__c.sr,__c.gum]") == [0, 0] and p.evaluate("()=>JSON.stringify(localStorage)") == keys and not p.ext and not p.errs and not p.miss, (p.ext[:3], p.errs[:3], p.miss[:3])); p.context.close()
    for vp in ((360, 640), (320, 568)):
        p = page(br, vp)
        for t in CS:
            for k, d in DD[t['id']].items():
                begin(p, t['id'], k); nf = []
                for i, q in enumerate(d['cards']):
                    go(p, d['lines'][q.get('h', q['r'][0])]['a'] + .02); f = p.evaluate(FIT_)
                    if f: nf.append((i, f))
                chk('D %dx%d %s: 全部のカードではみ出し・重なりなし' % (vp[0], vp[1], k), not nf, nf[:3])
                if k[-1] == '1': shot(p, 'z%d-%s' % (vp[0], k))
                p.click('#bX'); p.wait_for_selector('#start:not([hidden])')
        p.context.close()
    br.close()
print('\n%d NG' % len(bad), bad if bad else ''); sys.exit(1 if bad else 0)

# -*- coding: utf-8 -*-
"""リズムのテーブル ナイロビの3曲と、比べる用の3つの型(lab/rhythm-table の遊び比べ・ゲームには入れていない)の確かめ。使い方: python3 tour-src/tests/test_rhythmgroove1225.py
 A 時刻表と音のファイル   B 3つとも、始まりから終わりまで進む・もう一度・もどる   C 音の頭と時刻表が合う(ずれ30ミリ秒より小さい)
 D 390・360・320px ではみ出さない・印の大小   E マイク0・音声認識0・記録0・外への通信0・禁止の言葉0
 声の自然さ・乗れるか・スマホでの音の遅れは、ここでは分からない(未確認)。SHOT64=1 で画面を SHOT64|名前|番号|base64 でログに出す(確認用の枝だけ)。"""
import os, sys, re, json, base64
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'flow025'))
from play import serve, ROOT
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
L = 'lab/rhythm-table/'
gj, pg = rd(L + 'groove.js'), rd(L + 'index.html'); D = json.loads(re.search(r'GROOVE_DATA=(.*);', rd(L + 'groove-data.js'), re.S).group(1))
M = D['mix']; MC = M['cut']
FORBID = ['復習', 'テスト', '測定', 'レッスン', '点数', '正解', '失敗', 'スコア', '苦手', '弱点', 'Score', 'Lesson', 'PERFECT', 'MISS', 'Review', '%', '％']
chk('A1 3曲と3つの型がそろう・音のファイルがある・600KB(1曲めは900KB)より小さい', list(D) == ['mix', 'safari', 'market', 'nonstop', 'talk', 'song'] and all(10000 < os.path.getsize(os.path.join(ROOT, L, 'audio', D[k]['file'])) < (900000 if k == 'mix' else 600000) for k in D))
TRIO = ('mix', 'safari', 'market')
chk('A2 長さは35〜50秒・3曲は75〜85秒', all((75 < D[k]['len'] < 85) if k in TRIO else 35 < D[k]['len'] < 50 for k in D), {k: D[k]['len'] for k in D})
chk('A3 拍は途切れない(次の拍まで1秒より短い)', all(b[0] - a[0] < 1 for k in D for a, b in zip(D[k]['beats'], D[k]['beats'][1:])))
w = ' '.join(x[0].lower() for k in D for l in D[k]['lines'] for x in l['s']); HEAD = {'mix': ('that', 'then', 'thank', 'flight'), 'safari': ('look', 'left', 'right', 'run'), 'market': ('can i', 'is it', 'got it', 'love it')}
chk('A4 その曲の4つの言葉が出る', all(all(any(q in x[0].lower() for l in D[k]['lines'] for x in l['s']) for q in HEAD.get(k, HEAD['mix'])) for k in D))
chk('A5 台詞は英語だけ・数字なし', not re.search(r'[^\x20-\x7e]|[0-9]', w))
chk('A6 部品に、マイク・音声認識・保存・送る道がない', not re.search(r'SpeechRecognition|getUserMedia|MediaRecorder|localStorage|sessionStorage|indexedDB|XMLHttpRequest|sendBeacon|WebSocket|https?://(?!www\.w3\.org/2000/svg)', gj) and len(re.findall(r'\bfetch\(', gj)) == 1)
chk('A7 つなげた形: 速さは止まらない型のまま歌へ入り、遅くならない', all(b[0] - a[0] <= .668 for a, b in zip(M['beats'], M['beats'][1:])) and all(b[0] - a[0] < .545 for a, b in zip(M['beats'], M['beats'][1:]) if a[0] > M['lines'][MC]['a'] - 5))
chk('A8 つなげた形: 直前の4つの単語が、歌の4行の頭になる', [x[0] for x in M['lines'][MC - 1]['s']] == ['that', 'then', 'thank', 'flight'] == [l['s'][0][0].lower() for l in M['lines'][MC + 1:MC + 5]])
chk('A9 つなげた形: 台詞は、止まらない型と歌の型と同じ', [[l['w']] + [x[0] for x in l['s']] for l in M['lines']] == [[l['w']] + [x[0] for x in l['s']] for l in D['nonstop']['lines'] + D['song']['lines']])
for k in ('safari', 'market'):
    d = D[k]; use = [i for c in d['cards'] for i in c['r'] + ([c['h']] if 'h' in c else [])]; hd = next(c for c in d['cards'] if 'h' in c)
    chk('A10 %s: 全部の行が画面に出る・歌の4行の頭が、その曲の4つの言葉・速さは遅くならない' % k, set(use) == set(range(len(d['lines']))) and [d['lines'][i]['s'][0][0].lower().strip(',') for i in hd['r']] == list(HEAD[k]) and max(b[0] - a[0] for a, b in zip(d['beats'], d['beats'][1:])) < .69)
    ca = [d['lines'][c.get('h', c['r'][0])]['a'] for c in d['cards']]; chk('A13 %s: カードは時間の順' % k, ca == sorted(ca))
    chk('A11 %s: 場面の動きの名前' % k, {e[1] for e in d['ev']} <= {'place', 'L', 'R', 'C', 'run', 'sing', 'stand'} and sum(e[1] == 'place' for e in d['ev']) == 1)
T3 = [{' '.join(x[0].lower().strip(',.!?') for x in l['s']) for l in D[k]['lines']} for k in TRIO]; chk('A12 3曲の台詞は、1つも同じものがない', not (T3[0] & T3[1] or T3[0] & T3[2] or T3[1] & T3[2]))
INIT = """window.__c={sr:0,gum:0};(function(){function R(){window.__c.sr++}window.SpeechRecognition=R;window.webkitSpeechRecognition=R;try{var m=navigator.mediaDevices;if(m)m.getUserMedia=function(){window.__c.gum++;return Promise.reject(1)}}catch(e){}})();"""
srv = serve(ROOT); base = 'http://127.0.0.1:%d/' % srv.server_address[1]
def page(br, vp):
    c = br.new_context(viewport={'width': vp[0], 'height': vp[1]}, device_scale_factor=2 if SHOT else 1); c.add_init_script(INIT); p = c.new_page(); p.ext, p.errs = [], []
    def route(r):
        if r.request.url.startswith(base): r.continue_()
        else: p.ext.append(r.request.url); r.abort()
    c.route(re.compile(r'^https?://.*'), route); p.on('pageerror', lambda e: p.errs.append(str(e)[:200])); p.goto(base + L + 'index.html'); p.wait_for_timeout(300); return p
st = lambda p: p.evaluate("()=>{var c=GROOVE.cur();return c?c.state():null}")
def begin(p, k): p.click('[data-city=nairobi]'); p.evaluate("()=>{document.querySelector('details').open=true}"); p.click('[data-kind=%s]' % k); p.wait_for_function("()=>GROOVE.cur()&&GROOVE.cur().state().ph==='play'", timeout=20000)
def go(p, t): p.evaluate("(t)=>GROOVE.cur()._go(t)", t); p.wait_for_function("(t)=>GROOVE.cur().state().t>=t", arg=t, timeout=8000, polling=20)
def fit(p):
    return p.evaluate("""()=>{var o=[],W=innerWidth,H=innerHeight;[].forEach.call(document.querySelectorAll('.gv-r'),function(r){var a=r.getBoundingClientRect();if(a.left<0||a.right>W||a.bottom>H)o.push('row');
      var px=-1;[].forEach.call(r.querySelectorAll('.gv-m'),function(m){var b=m.getBoundingClientRect();if(b.left<a.left||b.right>a.right+1||b.top<a.top-1||b.bottom>a.bottom+1)o.push('mark '+m.textContent+[a.top,a.bottom,b.top,b.bottom].map(Math.round));if(b.left<px-1)o.push('lap '+m.textContent);px=b.right})});
      var q=document.querySelector('.gv .rt-pad').getBoundingClientRect(),c=document.querySelector('.gv-card').getBoundingClientRect();if(q.bottom>H||q.height<56||c.bottom>q.top+1)o.push('pad '+[c.bottom,q.top,q.bottom].map(Math.round));if(document.documentElement.scrollWidth>W)o.push('wide');return o}""")
at = lambda k, w, tx, j=0, n=0: [l for l in D[k]['lines'] if l['w'] == w and ' '.join(x[0] for x in l['s']).startswith(tx)][n]['s'][j][2] + .05
hd = lambda k: D[k]['lines'][next(c['h'] for c in D[k]['cards'] if 'h' in c)]['s'][-1][2] + .05
AT = {'safari': [('始まり', .3), ('ルル見て', at('safari', 'L', 'look look', 1)), ('キング左', at('safari', 'K', 'On the left', 2)), ('ルル右', at('safari', 'L', 'right right', 1)), ('キング走る', at('safari', 'K', 'Run with', 2)), ('キング左左右', at('safari', 'K', 'left left right', 2)), ('みんな', at('safari', 'A', 'look left', 3)), ('つなぎ', hd('safari')), ('歌ライオン', at('safari', 'L', 'Left, a', 2)), ('歌サイ', at('safari', 'A', 'Right, a', 5)), ('歌キング', at('safari', 'K', 'Look,', 0)), ('最後', at('safari', 'A', 'Run, run', 3, 1))],
      'market': [('始まり', .3), ('ルルばらばら', at('market', 'L', 'Can I', 1) + .1), ('キングくっつく', at('market', 'K', 'Can I Can', 1)), ('歌2行', at('market', 'L', 'Is it, is', 2)), ('キング文', at('market', 'K', 'Yes, I', 2)), ('みんな2行', at('market', 'A', 'Love it, love', 4)), ('つなぎ', hd('market')), ('歌キング', at('market', 'K', 'Got it, got', 2)), ('最後', at('market', 'A', 'Love it, love', 4, 1))],
      'mix': [('ルル', M['lines'][2]['s'][0][2] + .05), ('キング文', M['lines'][MC - 3]['s'][1][2] + .05), ('みんな', M['lines'][MC - 1]['s'][1][2] + .05), ('つなぎ', M['lines'][MC]['s'][2][2] + .05), ('歌ルル', M['lines'][MC + 1]['s'][2][2] + .05), ('歌キング', M['lines'][MC + 11]['s'][0][2] + .05), ('最後', M['lines'][-1]['s'][3][2] + .05)],
      'nonstop': [('拍', .35), ('ルル', D['nonstop']['lines'][2]['s'][0][2] + .05), ('キング', D['nonstop']['lines'][3]['s'][0][2] + .05), ('キング文', next(l for l in D['nonstop']['lines'] if l['w'] == 'K' and len(l['s']) > 3 and l['s'][-1][0] == 'flight?')['s'][1][2] + .05), ('みんな', D['nonstop']['lines'][-1]['s'][1][2] + .05)],
      'talk': [('始まり', D['talk']['lines'][0]['s'][1][2] + .05), ('ルル', D['talk']['lines'][1]['s'][0][2] + .05), ('キング', D['talk']['lines'][2]['s'][1][2] + .05), ('キング長い', next(l for l in D['talk']['lines'] if l['s'][0][0] == 'Yes,')['s'][1][2] + .05), ('2周め', D['talk']['lines'][-3]['s'][1][2] + .05), ('着く', D['talk']['lines'][-1]['s'][-1][2] + .05)],
      'song': [('始まり', D['song']['lines'][0]['s'][1][2] + .05), ('ルル', D['song']['lines'][1]['s'][2][2] + .05), ('みんな', D['song']['lines'][7]['s'][2][2] + .05), ('キング', D['song']['lines'][11]['s'][0][2] + .05), ('最後', D['song']['lines'][16]['s'][3][2] + .05)]}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    p = page(br, (390, 844)); shot(p, '0-入口'); keys = p.evaluate("()=>JSON.stringify(localStorage)")
    chk('D 入口は横にはみ出さない', p.evaluate("()=>document.documentElement.scrollWidth<=innerWidth"))
    for k in D:
        d = D[k]
        off = p.evaluate("""async([u,b])=>{var a=new OfflineAudioContext(1,48000,48000),r=await (await fetch(u)).arrayBuffer(),x=await a.decodeAudioData(r),v=x.getChannelData(0),R=x.sampleRate,o=[];
          b.forEach(function(t){var i=Math.round((t-.06)*R),n=Math.round(.14*R),h=Math.round(.002*R),e=[],k,j;for(k=0;k*h<n;k++){var s=0;for(j=0;j<h;j++){var q=(v[i+k*h+j]||0)-(v[i+k*h+j-1]||0);s+=q*q}e.push(Math.sqrt(s/h))}var m=0,at=0;for(k=3;k<e.length;k++){var g=e[k]-(e[k-1]+e[k-2]+e[k-3])/3;if(g>m){m=g;at=k}}o.push(Math.round((at*.002-.06)*1000))});o.sort(function(a,b){return a-b});return {med:o[o.length>>1],lo:o[Math.floor(o.length*.15)],hi:o[Math.floor(o.length*.85)],len:x.duration}}""", ['audio/' + d['file'], [b[0] for b in d['beats'] if b[1]]])
        chk('C %s: 音の中の手拍子と時刻表のずれが30ミリ秒より小さい' % k, abs(off['med']) < 30 and off['len'] >= d['len'] + .9, off)
        begin(p, k); tx = ''
        for name, t in AT[k]:
            go(p, t); s = st(p); f = fit(p); tx += p.inner_text('#panel') + '\n'; on = p.evaluate("()=>[].map.call(document.querySelectorAll('.gv-m.on span,.gv-who .w.on'),function(x){return x.textContent})")
            if k not in ('safari', 'market') or name in ('始まり', 'つなぎ'): shot(p, '%s-%s' % (k, name))
            chk('D 390 %s %s: はみ出し・重なりなし・いまの字が光る' % (k, name), not f and len(on) == 1, (f, on))
            if 'キング' in name or name in ('みんな', '2周め', '最後'): chk('B %s %s: キングの番の印が出る' % (k, name), s['me'] and p.evaluate("()=>document.querySelector('.rt-stage .mk').classList.contains('on')"))
            if k == 'mix':
                fr = p.evaluate("()=>[].map.call(document.querySelectorAll('.rt-stage .ki img'),function(i){return i.hidden})"); song = name in ('つなぎ', '歌ルル', '歌キング', '最後'); chk('B mix %s: 立ち位置と向き(歌ではキングが前を向く)' % name, s['sing'] == song and fr == [song, not song], (s['sing'], fr))
            if k in ('safari', 'market'):
                v = p.evaluate("()=>{var w=document.querySelector('.gv-pl'),s=document.querySelector('.stage').getBoundingClientRect(),x=w.getBoundingClientRect();return {in:w.classList.contains('in'),pr:[].map.call(w.querySelectorAll('.pr.on'),function(e){return e.getAttribute('src').split('-').pop()}),gap:[].filter.call(document.querySelectorAll('.gv-wd img'),function(e){return !e.classList.contains('pr')}).map(function(e){var r=e.getBoundingClientRect();return r.top<=s.top+1&&r.bottom>=s.bottom-1})[0]}}"); lion = '左' in name[:4] or 'ライオン' in name
                chk('B %s %s: 場所・動物・走る' % (k, name), v['in'] == (name != '始まり') and v['gap'] and (k == 'market' or name in ('キング左左右',) or (v['pr'] == (['lion.png'] if lion else ['rhino.png'] if name in ('ルル右', '歌サイ') else []) and s['run'] == (name in ('キング走る', 'みんな', '最後')))), (v, s['run']))
            if k in ('safari', 'market') and name not in ('始まり', 'つなぎ') and SHOT: p.wait_for_timeout(650); shot(p, '%s-%s' % (k, name))   # 場面が動き終わった絵
            if k in TRIO and name == 'つなぎ': chk('B %s つなぎ: 4行の頭の単語だけが見える' % k, p.evaluate("()=>[].filter.call(document.querySelectorAll('.gv-m'),function(m){return getComputedStyle(m).visibility==='visible'}).map(function(m){return m.textContent.trim()})") == {'mix': ['That', 'Then', 'Thank', 'Flight'], 'safari': ['Look,', 'Left,', 'Right,', 'Run,'], 'market': ['Can I,', 'Is it,', 'Got it,', 'Love it,']}[k])
        sz = p.evaluate("()=>{var a=[],b=[];document.querySelectorAll('.gv-m').forEach(function(m){(m.classList.contains('s')?a:b).push(m.querySelector('i').offsetWidth)});return [Math.min.apply(0,a),b.length?Math.max.apply(0,b):1]}"); chk('D %s: 強い印は弱い印の2.5倍より大きい' % k, sz[0] >= 2.5 * sz[1], sz)
        h0 = st(p); b0 = p.evaluate("(t)=>GROOVE_DATA[t].beats.map(function(b){return b[0]})", k); p.wait_for_function("(b)=>{var t=GROOVE.cur().state().t;return b.some(function(x){return t>=x&&t<x+.05})}", arg=b0, polling=10, timeout=5000) if b0[-1] > h0['t'] else None
        p.dispatch_event('.rt-pad', 'pointerdown'); h1 = st(p); chk('B %s: 手の印を叩ける' % k, h1['taps'] == h0['taps'] + 1, h1)
        go(p, d['len'] - .4); p.wait_for_function("()=>GROOVE.cur().state().ph==='end'", timeout=8000); shot(p, k + '-終わり'); tx += p.inner_text('#panel'); hid = p.evaluate("()=>{var s=document.querySelector('.stage').getBoundingClientRect();return [].map.call(document.querySelectorAll('.rt-stage .a'),function(a){var r=a.getBoundingClientRect();return Math.round(r.bottom-s.bottom)})}"); chk('D %s: 終わりの絵で、足もとが切れない' % k, max(hid) <= 8, hid)
        chk('B %s: 終わりまで進み、2つの選択が出る' % k, p.evaluate("()=>[].map.call(document.querySelectorAll('.rt-box button'),function(b){return b.textContent})") == ['One more round!', "That was fun. Let's go."] and p.evaluate("()=>GROOVE.cur().state().ci+1===GROOVE.cur().state().n"))
        p.click('.rt-box button:nth-child(1)'); p.wait_for_function("()=>GROOVE.cur().state().ph==='play'&&GROOVE.cur().state().t>.4&&GROOVE.cur().state().t<9", timeout=8000); p.wait_for_timeout(200); chk('B %s: もう一度あそべる(立ち位置も始めに戻る)' % k, st(p)['sing'] == (k == 'song') and (k != 'mix' or p.evaluate("()=>[].map.call(document.querySelectorAll('.rt-stage .ki img'),function(i){return i.hidden})") == [False, True]))
        p.click('#bX'); p.wait_for_selector('#start:not([hidden])'); chk('B %s: 途中で もどると片づく' % k, p.evaluate("()=>!GROOVE.cur()&&!document.querySelector('.rt-stage,.gv')"))
        chk('E %s: 遊んでいる間の文字に、日本語・数字・禁止の言葉がない' % k, not re.search(r'[0-9぀-ヿ一-鿿]', tx) and not [x for x in FORBID if x in tx], re.findall(r'[0-9぀-ヿ一-鿿]+', tx)[:5])
    chk('E マイク0・音声認識0・記録0・外への通信0・ページの失敗0', p.evaluate("()=>[__c.sr,__c.gum]") == [0, 0] and p.evaluate("()=>JSON.stringify(localStorage)") == keys and not p.ext and not p.errs, (p.ext[:3], p.errs[:3]))
    p.evaluate("()=>{document.querySelector('details').open=true}"); p.click('#bTap'); p.wait_for_selector('.rt-box button', timeout=15000); chk('B 最初の形も、そのまま開ける', p.evaluate("()=>!document.getElementById('win').hidden")); p.context.close()
    p = page(br, (390, 844)); p.route('**/audio/*.mp3', lambda r: r.abort()); p.click('[data-city=nairobi]'); p.click('[data-kind=safari]'); p.wait_for_function("()=>GROOVE.cur().state().ph==='fail'", timeout=8000); p.click('#bX'); chk('B 音が読めないときは、知らせて もどれる', p.evaluate("()=>!document.getElementById('start').hidden")); p.context.close()
    for vp in ((360, 640), (320, 568)):
        p = page(br, vp)
        for k in D:
            begin(p, k)
            for name, t in AT[k]:
                go(p, t); f = fit(p)
                if f: break
            chk('D %dx%d %s: はみ出し・重なりなし' % (vp[0], vp[1], k), not f, (name, f)); shot(p, 'z%d-%s' % (vp[0], k)); p.click('#bX'); p.wait_for_selector('#start:not([hidden])')
        p.context.close()
    br.close()
print('\n%d NG' % len(bad), bad if bad else ''); sys.exit(1 if bad else 0)

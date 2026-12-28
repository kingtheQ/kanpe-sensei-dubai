# -*- coding: utf-8 -*-
"""タスク213(実機フィードバック・キング 2026-12-14)の恒常テスト・ブラウザ版。使い方: python3 -I -B tour-src/tests/test_task213b.py
  (A=ブラウザなし。B〜E=ヘッドレス。ブラウザが無い環境では A だけ回して、B〜E は「未実行」と出して終わる。ブラウザ不要の決まりの検査は test_task213.py)
見るもの:
 (A) キング追加(2026-12-14「マイクは少し小さめの固定サイズにし、右下に置く。文字量に合わせて大きさが変わるのは気持ち悪いので固定。上にあると発音する番だと気づきにくい」)の決まり:
     全15ページでマイクの置き場は fix213 が先(いつも画面の右下)・64px・光る間も大きさを変えない・テスト用の「前の間合い」の合図がページの中で立っていない
 (B) マイク: 4場面×2画面(390×844・360×640)。話す番ごとに 64×64・画面の右下・場面の絵より下・カンペ/ヘルプ/吹き出しと重ならない・番が変わっても同じ場所と大きさ。
     長いカンペ(窓口の読み上げ 200文字)・ヘルプの無い番でも同じ。追加の前は 約66px(光る間は 65〜67 に伸び縮み)・カンペのカードの中の右下(長いカンペの番だけ画面の右下=場所が2通り)だった
 (C) 先生との会話の選択: カードでも▶でも、読み上げなし・押したらすぐ先生の返事(見本の音声なし・カンペなし・マイクなし)。先生以外の場面は今までどおり(見本→カンペ)
 (D) 間合い: 相手が言い終えてからマイクが聞き始めるまで 300ms 以内(213より前に同じ測り方で 753〜856ms)。言えたあと次の相手の声まで 300ms 以内(前は 350〜815ms)
 (E) 先生えらびの画面: 絵は 1536:960 のまま(拡大しない)・▶の枠は絵の下・先生は場面と同じ大きさで床に立つ・英語だけ・禁止語なし
マイクの実際の聞こえ・実機の見え方・本物の声での間合いは、このテストでは分からない(声と音声認識は偽物)。"""
import os, re, sys, json, glob
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, os.path.join(HERE, 'flow025')); sys.path.insert(0, SRC)
import teacher_data as TD

bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '', flush=True)
    if not ok: bad.append(name)
def rd(rel): return open(os.path.join(ROOT, rel), encoding='utf-8').read()
JP = re.compile(u'[\u3040-\u30ff\u3400-\u9fff]')
BANNED = ['復習', 'テスト', '測定']
PAGES = sorted(os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, 'tour', '**', 'index.html'), recursive=True) if '/maptest/' not in p)
MIC = 64

# ============ (A) 決まり ============
css = rd('tour-src/ui213.css'); sj = rd('tour-src/school208.js'); bp = rd('tour-src/build.py')
chk('A1 15ページ(ナイロビ・羽田の入るハブ＋13都市＋終わりの場面)', len(PAGES) == 15, len(PAGES))
nofix = [p for p in PAGES if "function place(t,b){if(fix213(b))return;" not in rd(p) or 'body.micfix #micFab{' not in rd(p) or "bd.add('micfix')" not in rd(p)]
chk('A2 全ページ: マイクの置き場は fix213 が先(いつも画面の右下)・micfix の CSS が入っている', not nofix, nofix[:3])
mm = re.search(r'body\.micfix #micFab\{([^}]*)\}', css); rule = mm.group(1) if mm else ''
chk('A3 マイクは bottom と right で置く・left/top は使わない・大きさは 64px のまま', 'bottom:' in rule and 'right:' in rule and 'left:auto!important' in rule and 'top:auto!important' in rule and '#micFab{width:64px;height:64px}' in css, rule[:110])
kf = re.search(r'@keyframes mic213live\{(.*?\})\}', css, re.S)
chk('A4 光っている間も大きさは変えない(動きに scale/width/height を使わない)', bool(kf) and not re.search(r'scale|width|height', kf.group(1)) and 'body.micfix #micFab.live{animation:mic213live' in css, kf.group(1)[:60] if kf else '')
chk('A5 テスト用の「前の間合い」(__GAP213OLD)は build.py に1か所・ページの中で立てていない(ふつうの遊びでは立たない)', bp.count('if(window.__GAP213OLD)GAP213={};') == 1 and not any('__GAP213OLD=1' in rd(p) for p in PAGES))
chk('A6 213で足した CSS の画面に出る文字に「復習/テスト/測定」がない(コメントをのぞく)', not any(w in re.sub(r'/\*.*?\*/', '', css, flags=re.S) for w in BANNED))
m = re.search(r"lulu:\{n:'hall-lulu-back',x:(\d+),by:(\d+),w:(\d+),h:(\d+)[^}]*\},king:\{n:'hall-king-back',x:(\d+),by:(\d+),w:(\d+),h:(\d+)[^}]*\},\s*people:\[\{n:'@'\+T\.a,x:(\d+),by:(\d+),z:T\.z", sj)
Lx, Lby, Lw, Lh, Kx, Kby, Kw, Kh, Tx, Tby = [int(x) for x in m.groups()] if m else [0] * 10
FOOT = Kby
DFOOT = int(re.search(r'var AT1228=\{.*?\bdoh:\{by:(\d+)', sj, re.S).group(1))   # 2026-12-28: 教室ごとの床の線(机と椅子の脚より手前)。画面で見るのはドーハ
chk('A7 先生の場面の人物の置き場を school208.js から読めた(キング %d×%d・足もと %d)' % (Kw, Kh, FOOT), bool(m) and Lby == Kby == Tby and Kh > 300, (Lby, Kby, Tby))

# ============ (B)〜(E) ヘッドレス ============
try:
    from play import serve, INIT
    from playwright.sync_api import sync_playwright
    HAVE = True
except Exception as e:
    HAVE = False; print('ブラウザのテスト(B〜E)は未実行:', str(e)[:80])

HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,save:save,PBY:PBY,MODES:MODES,ART:ART,startVid:startVid,SCH208:SCH208,DLG:DLG,GAP:GAP213};"
# 声と音声認識の偽物。時刻を記録する(say=声の始まり / end=声の終わり / sr=マイクが聞き始めた)。__HOLD=1 のあいだ、マイクは聞いたまま止まり、__rel() で言えたことにして進む
TRACE = r"""
window.__CARDALL=1;window.__ev=[];window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
function __now(){return Math.round(performance.now())}
try{speechSynthesis.speak=function(u){window.__lastSay=u.text;window.__ev.push({k:'say',t:__now(),x:String(u.text)});setTimeout(function(){window.__ev.push({k:'end',t:__now(),x:String(u.text)});if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}
(function(){function FS(){}
FS.prototype.start=function(){var me=this;window.__ev.push({k:'sr',t:__now()});
 function fire(){var t=[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ');var rs=[{transcript:t,confidence:.9}];rs.isFinal=true;
  try{if(!t.trim()&&window.__lastSay)rs[0].transcript=String(window.__lastSay)}catch(e){}
  if(me.onresult)me.onresult({results:[rs]});setTimeout(function(){if(me.onend)me.onend({})},20)}
 setTimeout(function(){if(me.onaudiostart)me.onaudiostart({})},10);
 if(window.__HOLD){window.__rel=function(){window.__rel=null;fire()};return}
 setTimeout(fire,60)};
FS.prototype.abort=FS.prototype.stop=function(){};window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS})();
"""
GEO = r"""()=>{
 function R(e){if(!e)return null;var r=e.getBoundingClientRect();if(r.width<1||r.height<1)return null;return [Math.round(r.left*10)/10,Math.round(r.top*10)/10,Math.round(r.right*10)/10,Math.round(r.bottom*10)/10]}
 function ov(a,b){return a&&b&&Math.min(a[2],b[2])-Math.max(a[0],b[0])>1&&Math.min(a[3],b[3])-Math.max(a[1],b[1])>1}
 var b=document.getElementById('micFab'),m=R(b),o={mic:m,on:!!b&&b.classList.contains('on'),vw:innerWidth,vh:innerHeight,hit:[],body:document.body.className};
 var st=R(document.querySelector('#sceneView .stage'));o.stage=st;
 var list=[['stage',st],['msg',R(document.getElementById('msg'))]];
 [].forEach.call(document.querySelectorAll('#panel>.cue,#panel .btn,#panel .jcards,#panel .dqbox,#panel .wchip'),function(e){if(e.offsetParent===null||getComputedStyle(e).visibility==='hidden'||e.getBoundingClientRect().width<2)return;list.push([e.className.split(' ').slice(0,2).join('.'),R(e)])});
 list.forEach(function(q){if(ov(m,q[1]))o.hit.push(q[0])});
 o.help=!!document.querySelector('#panel>.btn.help');o.ovf=!!document.querySelector('#panel>.cue.ovf');o.n=[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ').length;
 var el=document.elementFromPoint((m[0]+m[2])/2,(m[1]+m[3])/2);o.top=!!el&&(el===b||b.contains(el));
 return o}"""

def run_browser():
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    def hooked(route):
        r = route.fetch(); body = r.text()
        if HOOK in body: body = body.replace(HOOK, EXPOSE + HOOK, 1)
        route.fulfill(response=r, body=body)
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
        def mk(vw=390, vh=844, hold=False, cardall=True, ck=None):
            ctx = br.new_context(viewport={'width': vw, 'height': vh}); ctx.add_init_script(TRACE)
            sv = {'seen': {}, 'ticket': 'star'}
            if ck: sv['ck'] = ck
            ctx.add_init_script("window.__HOLD=%d;window.__CARDALL=%d;localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));if(!localStorage.getItem('kanpe-tour-save-v1'))localStorage.setItem('kanpe-tour-save-v1',%s);"
                                % (1 if hold else 0, 1 if cardall else 0, json.dumps(json.dumps(sv))))
            p = ctx.new_page(); p.errs = []; p.on('pageerror', lambda e, p=p: p.errs.append(str(e)[:160]))
            p.route('**/*', lambda r: r.abort() if '127.0.0.1' not in r.request.url else (hooked(r) if re.search(r'/index\.html$|/$', r.request.url.split('?')[0]) else r.continue_()))
            return p
        def goto(p, page):
            p.goto(base + ('/tour/index.html' if page == 'tour' else '/tour/%s/index.html' % page) + '?ev=off'); p.wait_for_timeout(1500)
            p.evaluate("()=>{document.querySelectorAll('.trip-ov,.sr-ov').forEach(function(o){o.remove()})}")
        def start(p, vid):
            p.evaluate("(v)=>{var T=__T,pl=null;for(var k in T.PBY){var q=T.PBY[k];if(q&&q.v&&q.v.indexOf(v)>=0){pl=q;break}}if(!pl)pl=T.PBY[Object.keys(T.PBY)[0]];window.__SCH_OFF=1;window.__ev.length=0;T.startVid(pl,v,'ev')}", vid)
        def st(p): return p.evaluate("()=>({v:__T.G.view,ph:__T.G.phase,ti:__T.G.ti,vid:__T.G.scene&&__T.G.scene.vid,rel:!!window.__rel,jc:document.querySelectorAll('.jcard').length,dq:document.querySelectorAll('.dq').length,go:!!document.querySelector('.btn.go')&&document.querySelector('.btn.go').offsetParent!==null})")
        def walk(p, vid, on_cue=None, cap=500, pick=0):
            """場面を最後まで。話す番(マイクが聞いて止まっている)ごとに on_cue を呼ぶ。返り値: 話す番の数"""
            n = 0
            for _ in range(cap):
                p.wait_for_timeout(50); s = st(p)
                if s['vid'] != vid or s['v'] != 'scene': return n
                if s['go']: p.evaluate("()=>document.querySelector('.btn.go').click()"); continue
                if s['ph'] == 'opts' and (s['jc'] or s['dq']):
                    p.wait_for_timeout(120); p.evaluate("(i)=>{var b=document.querySelectorAll('.jcard,.dq');b[Math.min(i,b.length-1)].click()}", pick); continue
                if s['rel'] and s['ph'] in ('cue', 'retry', 'assist'):
                    p.wait_for_timeout(350); n += 1
                    if on_cue: on_cue(p)
                    p.evaluate("()=>{if(window.__rel)window.__rel()}")
            return n

        # ---------- (B) マイクの場所と大きさ ----------
        tid_d = TD.CITY_TEACHERS['doh'][0]; tid_l = TD.CITY_TEACHERS['lon'][1]
        JOBS = [('doha', TD.sid('doh', tid_d)), ('london', TD.sid('lon', tid_l)), ('tour', 'nbo_java1'), ('tour', 'win_rb_star')]
        for vw, vh in ((390, 844), (360, 640)):
            allr = []
            for page, vid in JOBS:
                p = mk(vw, vh, hold=True); goto(p, page)
                if not p.evaluate("(v)=>!!__T.DLG[v]", vid): chk('B0 %s に場面 %s がある' % (page, vid), False); continue
                got = []
                start(p, vid); n = walk(p, vid, lambda q: got.append(q.evaluate(GEO)))
                tag = '%s/%s %dx%d' % (page, vid, vw, vh)
                okn = n >= (1 if vid == 'win_rb_star' else 2) and len(got) == n
                size = all(g['mic'] and abs(g['mic'][2] - g['mic'][0] - MIC) < .6 and abs(g['mic'][3] - g['mic'][1] - MIC) < .6 for g in got)
                low = all(g['mic'] and g['vh'] - g['mic'][3] <= 14 and g['vw'] - g['mic'][2] <= max(14, (g['vw'] - 480) / 2 + 14) and g['mic'][1] >= g['stage'][3] for g in got)
                same = len(set(tuple(g['mic']) for g in got if g['mic'])) == 1
                hit = [(i, g['hit']) for i, g in enumerate(got) if g['hit']]
                top = all(g['top'] and g['on'] and 'micfix' in g['body'] and 'micstage' not in g['body'] and 'micin' not in g['body'] for g in got)
                chk('B1 %s: 話す番 %d回・マイクは 64×64' % (tag, n), okn and size, [g['mic'] for g in got][:2])
                chk('B2 %s: マイクは画面の右下(下と右のすきま 14px 以内)・場面の絵より下' % tag, okn and low, [(g['vh'] - g['mic'][3], g['vw'] - g['mic'][2]) for g in got][:2])
                chk('B3 %s: 番が変わっても(文字数 %s)同じ場所・同じ大きさ' % (tag, sorted(set(g['n'] for g in got))[:6]), okn and same, sorted(set(tuple(g['mic']) for g in got if g['mic']))[:3])
                chk('B4 %s: カンペ・ヘルプ・ボタン・吹き出し・場面の絵と重ならない・押せる(いちばん上)' % tag, okn and not hit and top, hit[:3])
                if vid != 'win_rb_star': chk('B5 %s: JSエラーなし' % tag, not p.errs, p.errs[:2])   # 窓口の読み返し(win_rb_star)は、窓口の流れの途中の場面をテストが直に開くので、213より前から「step」のエラーが1つ出る(遊びでは起きない)。ここでは長いカンペの番のマイクの場所だけを見る
                allr += [tuple(g['mic']) for g in got if g['mic']]
                if vid == 'win_rb_star': chk('B6 %s: 長いカンペ(スクロールする番)がある場面でも同じ' % tag, any(g['ovf'] or g['n'] > 120 for g in got) and same, max(g['n'] for g in got) if got else 0)
                p.context.close()
            chk('B7 %dx%d: 4場面・全部の番でマイクの場所と大きさが同じ(1通り)' % (vw, vh), len(set(allr)) == 1, sorted(set(allr))[:3])
        # ヘルプの無い番: パネルの下をあけて、カンペと重ねない
        p = mk(390, 844, hold=True); goto(p, 'doha')
        vid = TD.sid('doh', tid_d); start(p, vid); got = []
        def nohelp(q):
            q.evaluate("()=>{var h=document.querySelector('#panel>.btn.help');if(h)h.remove()}"); q.wait_for_timeout(450); got.append(q.evaluate(GEO))
        walk(p, vid, nohelp)
        chk('B8 ヘルプの無い番: マイクはカンペと重ならない(パネルの下があく)・場所は同じ', len(got) >= 2 and all(not g['hit'] and not g['help'] for g in got) and len(set(tuple(g['mic']) for g in got)) == 1, [(g['hit'], g['mic']) for g in got][:2])
        p.context.close()

        # ---------- (C) 先生との会話の選択 ----------
        for mode, cardall, ck in (('カード', True, None), ('▶', False, {'chat': 1})):
            p = mk(390, 844, hold=False, cardall=cardall, ck=ck); goto(p, 'doha'); vid = TD.sid('doh', tid_d); start(p, vid)
            seen_opts = False
            for _ in range(200):
                p.wait_for_timeout(50); s = st(p)
                if s['go']: p.evaluate("()=>document.querySelector('.btn.go').click()"); continue
                if s['ph'] == 'opts' and (s['jc'] or s['dq']): seen_opts = True; break
            kind = 'jc' if s.get('jc') else 'dq'
            chk('C1 %s: 先生の場面で選択が出る(%s)' % (mode, '.jcard' if cardall else '.dq'), seen_opts and (s['jc'] if cardall else s['dq']) == 2, s)
            opts = p.evaluate("()=>__T.G.scene.turns[__T.G.ti].opts.map(function(o){return String(o.y).replace(/[*_]/g,'')})") if seen_opts else []
            p.evaluate("()=>{window.__ev.length=0}"); p.wait_for_timeout(900)
            ev = p.evaluate("()=>window.__ev.slice()")
            chk('C2 %s: 選択肢を読み上げない(出ている間、声なし)' % mode, seen_opts and not [e for e in ev if e['k'] == 'say'], [e['x'][:30] for e in ev if e['k'] == 'say'][:2])
            ti0 = s['ti']; p.evaluate("()=>{window.__ev.length=0;document.querySelector('.jcard,.dq').click()}")
            s1 = st(p); p.wait_for_timeout(700); ev = p.evaluate("()=>window.__ev.slice()"); s2 = st(p)
            says = [e['x'] for e in ev if e['k'] == 'say']
            chk('C3 %s: 押した直後に先生の返事へ(phase=rep。見本の音声 sample・カンペ cue を通らない)' % mode, s1['ph'] == 'rep', s1['ph'])
            chk('C4 %s: 最初の声は先生の返事(Japan! …)。選んだ文の見本は流れない' % mode, bool(says) and says[0].startswith('Japan!') and not any(x.strip() in [o.strip() for o in opts] for x in says), says[:2])
            first_sr = [e['t'] for e in ev if e['k'] == 'sr']; rep_end = [e['t'] for e in ev if e['k'] == 'end']
            chk('C5 %s: 返事の声が終わるまでマイクは開かない・その後は先の番へ進む(ti %d→%d)' % (mode, ti0, s2['ti']), bool(rep_end) and (not first_sr or first_sr[0] > rep_end[0]) and s2['ti'] >= ti0 + 1, (first_sr[:1], rep_end[:1]))
            # 最後まで終わる
            done = False
            for _ in range(300):
                p.wait_for_timeout(50)
                if st(p)['vid'] != vid or st(p)['v'] != 'scene': done = True; break
            chk('C6 %s: 場面が最後まで終わる・JSエラーなし' % mode, done and not p.errs, p.errs[:2])
            p.context.close()
        # 先生以外は今までどおり(選ぶ→見本の音声→カンペ)
        p = mk(390, 844, hold=True); goto(p, 'tour'); start(p, 'nbo_java1')
        for _ in range(300):
            p.wait_for_timeout(50); s = st(p)
            if s['go']: p.evaluate("()=>document.querySelector('.btn.go').click()"); continue
            if s['rel'] and s['ph'] == 'cue': p.wait_for_timeout(100); p.evaluate("()=>{if(window.__rel)window.__rel()}"); continue
            if s['ph'] == 'opts' and s['jc']: break
        p.wait_for_timeout(150); p.evaluate("()=>{window.__ev.length=0;document.querySelector('.jcard').click()}"); s1 = st(p); p.wait_for_timeout(600); s2 = st(p)
        chk('C7 先生以外の場面(Java House): 選ぶ→見本の音声(sample)→カンペ(cue)。今までどおり声に出す', s1['ph'] == 'sample' and s2['ph'] == 'cue' and s2['rel'], (s1['ph'], s2['ph']))
        p.context.close()

        # ---------- (D) 間合い ----------
        for page, vid in (('doha', TD.sid('doh', tid_d)), ('tour', 'nbo_java1')):
            p = mk(390, 844, hold=False); goto(p, page); start(p, vid); walk(p, vid, cap=400)
            ev = p.evaluate("()=>window.__ev.slice()")
            g1 = []; g2 = []
            for i, e in enumerate(ev):
                if e['k'] == 'sr':
                    ends = [x['t'] for x in ev[:i] if x['k'] == 'end']
                    if ends: g1.append(e['t'] - ends[-1])
                    # 言えたあと: 認識の結果(+60ms)から、その次の相手の声の始まりまで。あいだの相槌(Okay. など)の声 8ms を含む
                    nxt = [x for x in ev[i + 1:] if x['k'] in ('say', 'sr')]
                    sy = [x for x in nxt if x['k'] == 'say']
                    if len(sy) >= 2 and nxt[0]['k'] == 'say':
                        e0 = [x['t'] for x in ev[i + 1:] if x['k'] == 'end' and x['x'] == sy[0]['x']]
                        if e0 and sy[1]['t'] - e0[0] < 2500: g2.append(sy[1]['t'] - e0[0])   # 支払いの演出(約2.9秒。Java House)をはさむ番は、間合いではないので数えない
            chk('D1 %s/%s: 相手が言い終えてからマイクが聞き始めるまで、どの番も 300ms 以内(213より前に同じ測り方で 753〜856ms)' % (page, vid), len(g1) >= 2 and max(g1) <= 300, g1[:8])
            chk('D2 %s/%s: 言えたあとの一言(相槌・返事)が終わってから次の声まで 300ms 以内(213より前に同じ測り方で 350〜815ms)' % (page, vid), len(g2) >= 1 and max(g2) <= 300, g2[:8])
            p.context.close()
        p = mk(390, 844); goto(p, 'doha')
        g = p.evaluate("()=>__T.GAP")
        chk('D3 ページの間合いの表(GAP213): 相手が言い終えてからマイクまで(cue+mic)が 200ms 以下(213より前は 750ms)', g.get('cue', 999) + g.get('mic', 999) <= 200, g)

        # ---------- (E) 先生えらびの画面 ----------
        for vw, vh in ((390, 844), (360, 640)):
            p = mk(vw, vh); goto(p, 'doha')
            p.evaluate("()=>{var pl=__T.PBY.dohschool;__T.SCH208.open(pl)}"); p.wait_for_timeout(900)
            o = p.evaluate(r"""()=>{function R(e){var r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]}
              var r=document.getElementById('sch208'),w=r.querySelector('.sw'),op=r.querySelector('.opt'),q=r.querySelector('.q');
              return {txt:r.innerText,sw:R(w),opt:R(op),q:R(q),bg:getComputedStyle(w).backgroundSize,vw:innerWidth,vh:innerHeight,
               im:[].map.call(r.querySelectorAll('img.st8'),function(i){return {r:R(i),nh:i.naturalHeight,src:i.getAttribute('src')}}),rows:[].map.call(op.querySelectorAll('button'),function(b){return b.textContent})}}""")
            sw = o['sw']; W = sw[2] - sw[0]; H = sw[3] - sw[1]; tag = '%dx%d' % (vw, vh)
            chk('E1 %s: 絵は 1536:960 のまま・横いっぱい(拡大なし=background-size 100%% 100%%)' % tag, abs(W / H - 1.6) < .01 and abs(W - min(vw, 480)) < 1.5 and o['bg'] == '100% 100%', (round(W), round(H), o['bg']))
            chk('E2 %s: ▶の枠は絵の下(重ならない)・画面の中' % tag, o['opt'][1] >= sw[3] and o['opt'][3] <= vh and o['opt'][0] >= 0 and o['opt'][2] <= vw, (o['opt'], sw))
            zs = [TD.zoom(t) for t in TD.CITY_TEACHERS['doh']]
            ok = len(o['im']) == 2
            for i, im in enumerate(o['im']):
                h = im['r'][3] - im['r'][1]; want = im['nh'] * zs[i] / 960.0 * H; foot = (im['r'][3] - sw[1]) / H * 960
                if abs(h - want) > 1.5 or abs(foot - DFOOT) > 3 or im['r'][1] < sw[1]: ok = False
            chk('E3 %s: 先生2人は場面と同じ大きさ(素材の高さ×倍率)・足もとが床(y=%d)・絵からはみ出さない' % (tag, DFOOT), ok, [(round(im['r'][3] - im['r'][1]), round((im['r'][3] - sw[1]) / H * 960)) for im in o['im']])
            chk('E4 %s: 問いは絵の中・英語だけ・「復習/テスト/測定」なし・Back がある' % tag, o['q'][1] >= sw[1] and o['q'][3] <= sw[3] and not JP.search(o['txt']) and not any(w in o['txt'] for w in BANNED) and o['rows'][-1].startswith('Back'), o['txt'][:60])
            p.context.close()
        # 場面の絵の置き場(ART)と、画面に出る文字
        p = mk(390, 844, hold=True); goto(p, 'doha'); vid = TD.sid('doh', tid_d)
        a = p.evaluate("(v)=>{var d=__T.ART['sch_'+v].dep;return {k:d.king,l:d.lulu,t:d.people[0]}}", vid)
        chk('E5 場面の絵: キング %d×%d・ルル %d×%d・先生は倍率 %.3f・ふたりの足もと %d・先生はその6px奥' % (Kw, Kh, Lw, Lh, TD.zoom(tid_d), DFOOT),
            a['k']['w'] == Kw and a['k']['h'] == Kh and a['l']['w'] == Lw and a['l']['h'] == Lh and abs(a['t']['z'] - TD.zoom(tid_d)) < 1e-9 and a['k']['by'] == a['l']['by'] == a['t']['by'] + 6 == DFOOT, a)
        txt = []
        start(p, vid); walk(p, vid, lambda q: txt.append(q.evaluate("()=>document.getElementById('app').innerText")))
        chk('E6 先生の場面の画面に「復習/テスト/測定」が出ない', bool(txt) and not any(w in t for w in BANNED for t in txt))
        p.context.close()
        br.close()

if HAVE:
    try: run_browser()
    except Exception as e:
        if 'Executable doesn' in str(e) or 'playwright install' in str(e): print('ブラウザのテスト(B〜E)は未実行: ブラウザが無い')
        else: raise
print('\n' + ('ALL OK' if not bad else 'NG %d: %s' % (len(bad), bad)))
sys.exit(1 if bad else 0)

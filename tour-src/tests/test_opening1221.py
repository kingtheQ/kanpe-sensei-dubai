# -*- coding: utf-8 -*-
"""恒常テスト(ブラウザ): 2026-12-21 キング決定の冒頭の流れと、賢者の広間の縦長・全画面。
使い方: python3 -I tour-src/tests/test_opening1221.py   (SHOT_DIR=フォルダ を付けると、確認用のスクリーンショットをそこに残す)
(1) 通常モード・はじめから: 賢者の心得(5行) → 賢者「今からこの広間で英語を話してみてくれ。…」 → ルル(日本語)「キング、私のあとに続いて…」
    → 気持ちの選択肢3つ(断る選択肢なし) → 旅立ちの誓い(sage_decl・賢者の広間・9文) → チケットセンター(win_explain) → 「どっちにしますか？」で券を選ぶ
    → 窓口(ルート数え・券の中身の確認・名前・発券。値段だけの往復 win_price はない) → 世界マップを渡す → 飛行機 → DAY 1 → 羽田(hdep)
(2) DAY 1 は賢者の前に出ない。羽田の前(飛行機のあと)に1回だけ出る
(3) 賢者の広間(sage_rev・sage_decl)は縦長の背景で画面いっぱい: body.pt1221・#spt1221 が画面を覆う・台詞の箱は画面の一番下・下に黒い空白がない・最初の会話の間は ◀(#exitBtn) を出さない
(4) ルルの日本語は、羽田より前の案内の文だけ(Aoi)。旧案の賢者・ルルの言葉は出ない。誓いは二重にならない(win_decl を通らない)。誓いの記録(dd)は残る
(5) 選んだ券が save.ticket・旅の表・羽田のチェックインになる。券の費用は1回だけ。エラーなし。スターと oneworld の両方
マイク・実機の声は確かめられない(ヘッドレス)。"""
import os, sys, re, json, threading, http.server, socketserver, time
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
import window_data as WD
SHOT = os.environ.get('SHOT_DIR', '')
if SHOT: os.makedirs(SHOT, exist_ok=True)
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
def serve(d):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=d, **k)
        def log_message(s, *a): pass
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, "window.__T={G:G,save:save,onPass:onPass,DLG:DLG,PBY:PBY,getMode:function(){return MODE}};" + HOOK, 1))
INIT = ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "window.__said=[];try{speechSynthesis.speak=function(u){window.__said.push(String(u.text));setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))")
SNAP = ("()=>{var G=__T.G,S=G.scene;return {vid:S&&S.vid,ph:G.phase,view:G.view,msg:document.getElementById('msgText').textContent,who:document.getElementById('who').textContent,"
        "tk:__T.save.ticket||null,dq:[].map.call(document.querySelectorAll('#panel .dq'),function(b){return b.textContent}),tkc:document.querySelectorAll('.tkc').length,"
        "ov:[].map.call(document.querySelectorAll('.trip-ov'),function(o){return o.textContent}).join(' | '),pk:!!document.getElementById('pkmOv'),pt:document.body.classList.contains('pt1221'),mode:__T.getMode()}}")
GEOM = ("()=>{function R(e){if(!e)return null;var r=e.getBoundingClientRect();return {x:Math.round(r.left),y:Math.round(r.top),w:Math.round(r.width),h:Math.round(r.height),b:Math.round(r.bottom),vis:getComputedStyle(e).display!=='none'&&getComputedStyle(e).visibility!=='hidden'&&r.width>0}}"
        "var c=document.getElementById('spt1221'),m=document.getElementById('msg'),p=document.getElementById('panel'),x=document.getElementById('exitBtn'),f=document.getElementById('micFab'),cue=document.querySelector('#panel .cue');"
        "return {vw:innerWidth,vh:innerHeight,cv:R(c),msg:R(m),panel:R(p),exit:R(x),mic:R(f),cue:R(cue),feet:(window.SPT&&SPT.feet)||0,mics:document.querySelectorAll('#micFab').length+document.querySelectorAll('[id*=mic][id$=x1221]').length,"
        "render:c?getComputedStyle(c).imageRendering:'',fit:c?getComputedStyle(c).objectFit:'',scroll:cue?getComputedStyle(cue,'::before').content:''}}")
n = [0]
def shot(pg, name):
    if not SHOT: return
    n[0] += 1; pg.screenshot(path=os.path.join(SHOT, '%02d-%s.png' % (n[0], name)))

srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
    br = pw.chromium.launch(executable_path=exe, args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    for tk, W in (('star', 390), ('ow', 430)):
        ctx = br.new_context(viewport={'width': W, 'height': 844 if W == 390 else 932}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.route(re.compile(r'/tour/index\.html'), hooked)
        pg.route(re.compile(r'workers\.dev'), lambda r: r.abort())   # 本物の中継には行かない(2026-12-21)
        pg.goto(base + '/tour/index.html'); pg.wait_for_timeout(2500)
        st = pg.evaluate(SNAP)
        chk('(2)[%s] はじめから: 最初は賢者の広間(sage_rev)。DAY 1 の1枚は出ない' % tk, st['vid'] == 'sage_rev' and 'DAY' not in st['ov'], st)
        pg.wait_for_timeout(800)
        g = pg.evaluate(GEOM)
        chk('(3)[%s] 賢者の広間は縦長の背景で画面いっぱい(pt1221・キャンバスが画面の幅と高さを覆う)' % tk,
            st['pt'] and g['cv'] and g['cv']['vis'] and g['cv']['h'] >= g['vh'] - 2 and g['cv']['w'] >= min(g['vw'], 512) - 2, g['cv'])
        chk('(3)[%s] ぼかさない(image-rendering: pixelated)・object-fit: cover' % tk, g['render'] in ('pixelated', 'crisp-edges') and g['fit'] == 'cover', (g['render'], g['fit']))
        chk('(3)[%s] 台詞の箱は画面の一番下(下の空白 24px 以下)' % tk, g['msg'] and g['vh'] - g['msg']['b'] <= 24 and (not g['panel'] or g['panel']['b'] <= g['msg']['y'] + 1), (g['vh'], g['msg'], g['panel']))
        chk('(3)[%s] 最初の会話の間は ◀(#exitBtn) を出さない' % tk, not (g['exit'] and g['exit']['vis']), g['exit'])
        fs = pg.evaluate("()=>{var c=document.getElementById('spt1221').getBoundingClientRect(),s=Math.max(c.width/864,c.height/1536);return c.top+c.height-(1536-SPT.feet)*s}") if g['feet'] else -1
        chk('(3)[%s] キングとルルの足もとは台詞の箱のすぐ上(箱の上端から 0〜60px 上)' % tk, 1000 <= g['feet'] <= 1500 and 0 <= g['msg']['y'] - fs <= 60, (g['feet'], round(fs), g['msg']['y']))
        shot(pg, '%s-sage-first-line' % tk)
        seen = []; t0 = time.time()
        while time.time() - t0 < 120:
            st = pg.evaluate(SNAP)
            if st['ph'] != 'rev': break
            if not seen or seen[-1] != st['msg']: seen.append(st['msg'])
            pg.click('#msg'); pg.wait_for_timeout(350)
        chk('(1)[%s] 賢者の心得5行のあと、賢者「%s」' % (tk, WD.SAGE1221['jp'][:12]), len(seen) >= 6 and seen[5] == WD.SAGE1221['jp'] and seen[4] == WD.SAGE_REV[4]['jp'], seen)
        st = pg.evaluate(SNAP)
        chk('(1)[%s] 次にルルが日本語で「%s…」' % (tk, WD.LULU1221[:10]), st['ph'] == 'oath1221' and st['msg'] == WD.LULU1221 and st['who'] == 'Lulu', st)
        shot(pg, '%s-lulu-ja' % tk)
        pg.click('#msg'); pg.wait_for_timeout(500)
        st = pg.evaluate(SNAP)
        chk('(1)[%s] 気持ちの選択肢は3つ(断る選択肢なし・文字だけ)' % tk, st['ph'] == 'oathfeel' and [d.replace('▶', '') for d in st['dq']] == WD.FEEL1221, st['dq'])
        lead = pg.evaluate("()=>{var e=document.getElementById('lead1221');return e?e.textContent:''}")
        chk('(1)[%s] 誓いの前に「キングの使命…意味がわからなくても大丈夫…」(文字だけ)' % tk, lead == WD.OATH_LEAD, lead)
        shot(pg, '%s-feelings' % tk)
        said0 = len(pg.evaluate("()=>window.__said"))
        pg.click('#panel .dq >> nth=%d' % (1 if tk == 'ow' else 0)); pg.wait_for_timeout(700)
        seq = ['sage_rev']; last = 'sage_rev'; idle = 0; shots = set(); t0 = time.time()
        while time.time() - t0 < 360:
            pg.wait_for_timeout(120)
            st = pg.evaluate(SNAP)
            if st['vid'] and st['vid'] != last:
                last = st['vid']; seq.append(st['vid'])
            if st['mode'] == 'hdep' and not st['ov'] and not st['pk']: break
            if st['vid'] == 'win_consent' and st['ph'] == 'consent':
                if 'consent' not in shots: shots.add('consent'); shot(pg, '%s-consent-sage' % tk)
                pg.evaluate("()=>{[].slice.call(document.querySelectorAll('#panel .btn')).filter(function(b){return /^(送らない|声を使って遊ぶ)$/.test(b.textContent)}).forEach(function(b){b.click()})}"); continue
            if st['vid'] == 'sage_decl' and 'oath' not in shots and st['ph'] in ('cue', 'cuing', 'listen'):
                pg.wait_for_timeout(400); g = pg.evaluate(GEOM); shots.add('oath'); shot(pg, '%s-oath-scroll' % tk)
                chk('(3)[%s] 誓いも賢者の広間で、全画面(pt1221)・◀なし' % tk, pg.evaluate(SNAP)['pt'] and not (g['exit'] and g['exit']['vis']), g['exit'])
                chk('(1)[%s] 誓いの文は巻物の別枠(「旅立ちの誓い」)・マイクはいつもの右下' % tk, '旅立ちの誓い' in g['scroll'] and g['mics'] == 1 and (not (g['mic'] and g['mic']['vis']) or g['mic']['x'] > g['vw'] / 2), (g['scroll'], g['mic'], g['mics']))   # マイクは今までの #micFab 1つだけ(この試験の環境は音声認識なしのため隠れることがある)
            if st['ph'] == 'pick' and st['tkc'] == 2:
                chk('(1)[%s] チケットセンターで「どっちにしますか？」と券2枚' % tk, st['vid'] == 'win_explain' and st['msg'] == 'どっちにしますか？', st)
                shot(pg, '%s-pick-desk' % tk); pg.click('.tkc-' + tk); pg.wait_for_timeout(1300); continue
            if st['vid'] == 'win_explain' and 'explain' not in shots and st['ph'] == 'npc':
                shots.add('explain'); pg.wait_for_timeout(600); shot(pg, '%s-explain' % tk)
            if st['pk']:
                if 'fly0' not in shots: shots.add('fly0'); pg.wait_for_timeout(2500); shot(pg, '%s-flight-mid' % tk)
                if pg.evaluate("()=>{var b=document.querySelector('#pkmOv .pkmbs .main');return !!b&&!b.hidden}"):
                    shot(pg, '%s-flight-end' % tk)
                    pl = pg.evaluate("()=>{var p=document.querySelector('#pkmOv .pkm-plane');return p?[+p.getAttribute('x'),+p.getAttribute('y')]:null}")
                    chk('(1)[%s] 飛行機は最後に羽田に戻る' % tk, pl and abs(pl[0] - 139.8) < 1.5 and abs(pl[1] + 35.5) < 1.5, pl)
                    pg.click('#pkmOv .pkmbs .main'); pg.wait_for_timeout(600)
                else: pg.wait_for_timeout(500)
                continue
            if st['ov']:
                if WD.MAP1221 in st['ov'] and 'map' not in shots: shots.add('map'); shot(pg, '%s-map-hand' % tk)
                if 'DAY 1' in st['ov'] and 'day1' not in shots: shots.add('day1'); shot(pg, '%s-day1' % tk); seq.append('DAY1')
                if WD.MAP1221 in st['ov']: seq.append('MAP')
                pg.mouse.click(W // 2, 420); pg.wait_for_timeout(450); continue
            if st['ph'] in ('cue', 'cuing', 'listen', 'rep', 'npc'):
                idle += 1
                if idle > 2: pg.evaluate("()=>__T.onPass()"); idle = 0
            elif st['ph'] == 'opts' and st['dq']:
                pg.evaluate("()=>{var b=document.querySelectorAll('#panel .dq');b[0].click()}")
            elif pg.query_selector('.btn.go'): pg.click('.btn.go')
            else: pg.mouse.click(W // 2, 420)
        dd = []
        for x in seq:
            if not dd or dd[-1] != x: dd.append(x)
        print('   [%s] 流れ: %s' % (tk, ' > '.join(dd)))
        want = ['sage_rev', 'sage_decl', 'win_explain', 'win_route' if tk == 'star' else 'win_route_ow', 'win_rb_star' if tk == 'star' else 'win_rb_ow5', 'win_name', 'ticket_star' if tk == 'star' else 'ticket_ow']
        core = [x for x in dd if x in want]
        chk('(1)[%s] 流れ: %s (値段だけの往復・win_decl・win_pick は通らない)' % (tk, ' > '.join(want)), core == want and not any(x in dd for x in ('win_decl', 'win_pick', 'win_price_star', 'win_price_ow5')), dd)
        chk('(1)(2)[%s] 発券のあと 世界マップを渡す → 飛行機 → DAY 1 の順' % tk, 'MAP' in dd and 'DAY1' in dd and dd.index('MAP') < dd.index('DAY1') and 'fly0' in shots, dd)
        fin = pg.evaluate("""()=>{var t={};try{t=JSON.parse(localStorage.getItem('kanpe-trip-v1')||'{}')}catch(e){}
          var led=[];function walk(o){if(!o||typeof o!=='object')return;if(Array.isArray(o)){if(o.length===3&&o[0]==='ticket')led.push(o.slice());else o.forEach(walk)}else Object.keys(o).forEach(function(k){walk(o[k])})}walk(t);
          return {tk:__T.save.ticket||null,ttk:t.tk||null,dd:(__T.save.win||{}).dd||0,led:led,mode:__T.getMode(),err:window.__errs,day:t.day,d1221:t.d1221||0,
            hck:(function(){var p=__T.PBY.hcheckin;return (p.tkv&&p.tkv[__T.save.ticket])||p.v})(),said:window.__said}}""")
        chk('(5)[%s] 選んだ券が save.ticket・旅の表・羽田のチェックインになる・羽田(hdep)へ・エラーなし' % tk,
            fin['tk'] == tk and fin['ttk'] == tk and fin['hck'] == ['hnd_checkin_' + tk] and fin['mode'] == 'hdep' and not fin['err'], {k: fin[k] for k in ('tk', 'ttk', 'hck', 'mode', 'err')})
        chk('(5)[%s] 券の費用は1回だけ' % tk, len(fin['led']) == 1, fin['led'])
        chk('(4)[%s] 誓いの印(dd)が残り、DAY 1 は1日目として1回だけ(印 d1221 は消える)' % tk, fin['dd'] == 1 and fin['day'] == 1 and not fin['d1221'], (fin['dd'], fin['day'], fin['d1221']))
        old = ['Say it out loud, and this hall will remember your voice', '旅立ちの誓いだよ。読んだ声は水晶に残るよ']
        txt = pg.evaluate("()=>document.body.innerText") + ' '.join(fin['said'])
        chk('(4)[%s] 旧案の賢者・ルルの言葉は出ない' % tk, not any(o in txt for o in old))
        pg.wait_for_timeout(500); shot(pg, '%s-haneda-map' % tk)
        ctx.close()
    br.close()
print('\n%d 項目 NG' % len(bad) if bad else '\n全項目 OK')
sys.exit(1 if bad else 0)

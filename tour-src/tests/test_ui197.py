# -*- coding: utf-8 -*-
"""タスク197(クリエイターレビュー177のUI指摘の残り)の動作確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_ui197.py
 C. 色: 赤→緑が残らない(強調語は赤でない・言えた語は緑でない)
 O. おてほんボタンが全場面で出ない(耳学モードの🔊は別)
 A. 短い出来事: ▶は選択肢だけ、聞き返しは専用の小さいボタン(3行目に固定しない)
 W. 窓口の係員の吹き出しは1文まで(決定089): win_name・win_price_star・win_rb_star
 B. 設定・✕ボタンは舞台の外(札の行)にあり、舞台・本文と重ならない
 F. 友達チャットは二重枠の暗い見た目。場面の開始と同時には開かない
 I. 機内の画面に日本語訳と「着くと」の案内が無い
 M. 地図: 札は大きく(14px以上)、鍵の札も濃く、進み具合に「n / m」がある
マイク・実機の見え方は確認できない(音声認識は偽物)。"""
import os, sys, re, colorsys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, ROOT, INIT
from playwright.sync_api import sync_playwright
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
PAGES = ['tour/index.html'] + ['tour/%s/index.html' % x for x in 'doha rovaniemi athens rome zurich frankfurt london lisbon newyork honolulu sydney singapore bangkok'.split()]
def hsv(h):
    h = h.lstrip('#'); r, g, b = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return colorsys.rgb_to_hsv(r, g, b)
def red(h): a, s, v = hsv(h); return s > .45 and (a < .05 or a > .95)
def green(h): a, s, v = hsv(h); return s > .35 and .25 < a < .45
for pg in ['dubai/index.html'] + PAGES:
    s = rd(pg)
    m = re.search(r'--strong:(#[0-9a-fA-F]{6})', s)
    chk('C1 %s: 強調色が赤でない' % pg, bool(m) and not red(m.group(1)), m.group(1) if m else '')
    m = re.search(r'\.cue\.ev \.w,\.cue\.ev \.w\.s\{color:(#[0-9a-fA-F]{6})', s)
    chk('C2 %s: 言えた語が緑でも赤でもない' % pg, bool(m) and not green(m.group(1)) and not red(m.group(1)), m.group(1) if m else '')
for pg in PAGES:
    s = rd(pg)
    chk('O1 %s: おてほんは耳学モードだけ' % pg, 'if(blind)row.appendChild(demo)' in s and 'if(!f2()||blind)row.appendChild(demo)' not in s)
    chk('M1 %s: 札を大きくするCSSが入っている' % pg, '.node .nm{font-size:14.3px' in s)
s = rd('world/index.html')
chk('I1 world: 機内の画面に日本語訳・「着くと」が無い', 'ひこうちゅう' in s and 'まもなく とうちゃく' not in s and '着くと、到着場面から' not in s)
c = rd('tour-src/chat.js')
chk('F1 chat.js: 友達チャットの枠が二重枠', 'border:5px double' in c)
chk('F2 chat.js: 自動オープンは場面が変わっていないときだけ', 'sid0' in c and 'G.sid===sid0' in c)
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); body = r.text()
    route.fulfill(response=r, body=body.replace(HOOK, "window.__T={G:G,save:save,startVid:startVid,PBY:PBY,DLG:DLG,turnsOf:turnsOf};" + HOOK, 1))
LIST = "()=>Object.keys(__T.DLG).filter(function(id){try{return (__T.turnsOf(id)||[]).length>0}catch(e){return false}})"
START = """(v)=>{var pl=null;Object.keys(__T.PBY).forEach(function(k){var P=__T.PBY[k];if(!pl&&(P.v||[]).indexOf(v)>=0)pl=P});if(!pl)pl=__T.PBY[Object.keys(__T.PBY)[0]];try{__T.startVid(pl,v,null)}catch(e){return 'ERR '+e}return 'ok'}"""
GO = "()=>{var b=document.querySelector('#panel .btn.go');if(b){b.click();return 1}return 0}"
BTN = """()=>{var P=document.getElementById('panel');return {demo:[].filter.call(P.querySelectorAll('button'),function(b){return /おてほん/.test(b.textContent||'')&&b.offsetParent!==null}).length,blind:[].filter.call(P.querySelectorAll('button'),function(b){return b.getAttribute('aria-label')==='おてほん'&&b.offsetParent!==null}).length,
 dq:P.querySelectorAll('.dq').length,again:P.querySelectorAll('.dqagain').length,ph:__T.G.phase,third:(P.querySelectorAll('.dq')[2]||{}).textContent||''}}"""
POS = """()=>{function R(e){if(!e)return null;var r=e.getBoundingClientRect();return r.width?[r.left,r.top,r.right,r.bottom]:null}
 function ov(a,b){return a&&b&&a[0]<b[2]-.5&&a[2]>b[0]+.5&&a[1]<b[3]-.5&&a[3]>b[1]+.5}
 var S=R(document.querySelector('#sceneView .stage')),T=R(document.getElementById('msgText')),n=0,b=[];
 [].forEach.call(document.querySelectorAll('#sceneView .setbtn'),function(e){var r=R(e);if(!r)return;n++;if(ov(r,S)||ov(r,T)||r[0]<0||r[2]>innerWidth)b.push(e.id||e.className)});return {n:n,b:b}}"""
MSG = "()=>(document.getElementById('msgText')||{}).textContent||''"
FRSEED = "try{localStorage.setItem('kanpe-friends-v1',JSON.stringify({met:{doh:1},read:{},rep:{},fu:[]}))}catch(e){}"
FRVIS = "()=>{var e=document.querySelector('.frp');return !!e&&!e.hidden&&e.offsetParent!==null}"
def nsent(t): return len(re.findall(r'[.!?](?:\s|$)', t.strip()))
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
ERR = []; CUR = ['']
def newpage(br, pg, extra='', route=True):
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
    if extra: ctx.add_init_script(extra)
    if route: ctx.route(re.compile(r'.*/index\.html.*'), hooked)
    p = ctx.new_page(); p.on('pageerror', lambda e: ERR.append(('%s ' % CUR[0]) + str(e)[:160]))
    return ctx, p
tot = 0; blind = []; demo = []; again = []; third = []; pos = []; allseen = set()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    for pg in PAGES:
        ctx, p = newpage(br, pg); p.goto(base + '/' + pg + '?check=1&fr=off&mr=0'); p.wait_for_timeout(1000)
        for vid in p.evaluate(LIST):
            if vid in allseen: continue
            allseen.add(vid); CUR[0] = vid
            if p.evaluate(START, vid) != 'ok': continue
            went = False   # 前の場面の phase が残っているので、GO! を押してから先の画面だけを見る
            for k in range(80):
                p.wait_for_timeout(110)
                if p.evaluate(GO): went = True; continue
                if went and p.evaluate(BTN)['ph'] in ('cue', 'opts', 'rep'): break
            o = p.evaluate(BTN); tot += 1
            if o['demo']: demo.append(vid)
            if o['blind']: blind.append(vid)
            if o['again']:
                again.append(vid)
                if o['dq'] > 2 or o['again'] != 1: third.append((vid, o['dq'], o['again']))
            elif o['dq'] == 3 and re.search(r'say that again|Sorry', o['third']): third.append((vid, 'again-in-3rd'))
            q = p.evaluate(POS)
            if q['n'] and q['b']: pos.append((vid, q['b']))
        ctx.close()
    chk('O2 おてほんボタンが出ない場面 %d/%d' % (tot - len(demo), tot), tot > 300 and not demo, demo[:6])
    print('INFO 耳学モードの🔊(aria-label おてほん)が出る場面 %d: %s' % (len(blind), blind[:12]))
    chk('A1 聞き返しは専用ボタン1つ・▶は2行以下(聞き返しのある場面 %d)' % len(again), len(again) >= 15 and not third, third[:6])
    chk('B1 設定が舞台・本文・画面外に重ならない(全%d場面。✕ はタスク239で舞台の左上の「マップにもどる」にした。test_task239.py が見る)' % tot, not pos, pos[:6])
    for vid in ['win_name', 'win_price_star', 'win_rb_star']:
        found = False
        for pg in PAGES:
            ctx, p = newpage(br, pg); p.goto(base + '/' + pg + '?check=1&fr=off&mr=0'); p.wait_for_timeout(900)
            if vid not in p.evaluate(LIST): ctx.close(); continue
            found = True; CUR[0] = vid; p.evaluate(START, vid); seen = []
            for k in range(70):
                p.wait_for_timeout(100)
                if p.evaluate(GO): continue
                t = p.evaluate(MSG)
                if t and p.evaluate("()=>__T.G.phase") != 'idle' and (not seen or seen[-1] != t): seen.append(t)
            chk('W %s: 吹き出しは常に1文以下(見えた %d回)' % (vid, len(seen)), bool(seen) and all(nsent(t) <= 1 for t in seen), [t for t in seen if nsent(t) > 1][:2])
            ctx.close(); break
        chk('W %s: 場面が見つかる' % vid, found)
    ctx, p = newpage(br, '', FRSEED); p.goto(base + '/tour/rovaniemi/index.html?mr=0'); p.wait_for_timeout(500)
    p.evaluate(START, p.evaluate(LIST)[0]); p.wait_for_timeout(1600)
    chk('F3 場面を開始した直後はチャットが上に重ならない', not p.evaluate(FRVIS)); ctx.close()
    ctx, p = newpage(br, '', FRSEED); p.goto(base + '/tour/rovaniemi/index.html?mr=0')
    try:
        p.wait_for_function("()=>document.querySelector('.frr')&&!document.querySelector('.frr').hidden", timeout=15000)
        cs = p.evaluate("()=>{var c=getComputedStyle(document.querySelector('.frph'));return [c.borderTopStyle,parseFloat(c.borderTopLeftRadius),!!document.querySelector('.frph .frst .frck').textContent]}")
        chk('F4 チャットはスマホの形(角の丸い枠・上に時計)。2026-12-26 キング「瞬間的にスマホのチャットだと分かる形」(前は黒い窓＋二重枠)', cs[0] == 'solid' and cs[1] >= 24 and cs[2], cs)
        p.evaluate(START, p.evaluate(LIST)[0]); p.wait_for_timeout(500)
        chk('F5 開いたあとに場面を始めるとチャットは閉じる', not p.evaluate(FRVIS))
    except Exception as e:
        chk('F4 チャットが開く', False, str(e)[:80])
    ctx.close()
    for pg in PAGES:
        ctx, p = newpage(br, pg, route=False); p.goto(base + '/' + pg + '?check=1&fr=off'); p.wait_for_timeout(1000)
        r = p.evaluate("""()=>{var ns=[].filter.call(document.querySelectorAll('#map .node'),function(n){return n.offsetParent!==null});
          var fs=ns.map(function(n){return parseFloat(getComputedStyle(n.querySelector('.nm')).fontSize)});ns.forEach(function(n){n.classList.add('lock')});
          var op=ns.map(function(n){return parseFloat(getComputedStyle(n.querySelector('.nm')).opacity)*parseFloat(getComputedStyle(n).opacity)});
          var pn=document.querySelector('#pips .pn'),pi=document.querySelectorAll('#pips i').length;return {n:ns.length,fs:Math.min.apply(null,fs),op:Math.min.apply(null,op),pn:pn?pn.textContent:'',pi:pi}}""")
        chk('M2 %s: 札%d個・最小%.1fpx・鍵でも濃さ%.2f・進み「%s」' % (pg, r['n'], r['fs'], r['op'], r['pn']), r['n'] > 0 and r['fs'] >= 13.9 and r['op'] >= .99 and re.fullmatch(r'\d+ / %d' % r['pi'], r['pn'] or '') is not None, r)
        ctx.close()
    br.close()
ERR = [e for e in ERR if "reading 'step'" not in e]   # 窓口の場面を startVid で直接始めると窓口の保存状態が無く、終わりで出る(開始時のmainでも同じことを確認済み)
chk('E: ページのエラーなし', not ERR, ERR[:3])
print('\n失敗:', bad if bad else 'なし')
sys.exit(1 if bad else 0)

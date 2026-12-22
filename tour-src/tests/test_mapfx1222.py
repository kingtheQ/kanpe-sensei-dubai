# -*- coding: utf-8 -*-
"""2026-12-22 マップ演出の試作(mapfx1222.js・ロヴァニエミのページだけ)の恒常テスト。使い方: python3 -I -B tour-src/tests/test_mapfx1222.py [shots]
キングの言葉(2026-12-22): 「解放されたときに黄色になるのが『いつの間にか黄色』になっていて、解放された感じがしない」「ピカーンと光る、光り方、細かいディテールや音が足りない」
  「スポット解放の瞬間: その場で見える演出。光が広がる/ピカーンと光る、音が鳴る、ルルが英語で一言」「スタンプが押される瞬間: 押す動きと音、少し大きめの演出」
  「出発ゲートが開く瞬間: 特別な光と音、ルルの一言。都市クリアのご褒美」「キングとルルが道を移動する感じ(今いる場所が分かる、歩いて移る)」
  「演出は短く、必須進行を延ばさない。タップで飛ばせる。音は環境音・マップ音楽とぶつからない音量」「まず1都市で試作し、スクリーンショット(前/最中/後、390px幅)と音の説明で報告」
確かめること:
  A (ブラウザ不要) 部品はロヴァニエミのページだけ。ほかの都市は今までどおり(スタンプの小さな動き)。通信しない・保存に書かない・高い音(3.5kHz超)を使わない。
    ルルの台詞は英語だけ。「復習」「テスト」「測定」を出さない。
  B (ブラウザ不要・tests/mapfx1222_harness.js) 到着の1つめを終える → スタンプ(rimmig)と解放(rbag)。到着を全部終える → 街が開く。街の必須を終える → 出発ゲート(rchk)。
    演出が終わるまで、新しく光る場所は前の見た目のまま(前の見た目を残す印)。
  C (ブラウザ・390×844) 前・最中・後の画像。演出の長さ(スタンプ0.7秒・解放は光の玉0.45秒＋ピカーン0.9秒・ゲート1.9秒)。タップで飛ばすとすぐ今の見た目になる。
    JSのエラーなし。吹き出しは英語。歩くと足あと、立つと▼。
  shots を付ける(または GitHub Actions の中)と、画像を残す(ci-results/shots-mapfx1222/ か docs/pm/deliverables/mapfx1222-shots/)。
実機の音の大きさ・指の感触は見ない(実機で確認)。"""
import os, re, sys, json, subprocess, threading, http.server, socketserver
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.dirname(os.path.abspath(__file__))
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)
rd = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read()

# ---------------- A ソース ----------------
src = rd('tour-src/mapfx1222.js')
code = re.sub(r'/\*.*?\*/', '', src, flags=re.S)
chk('A 通信しない', not re.search(r'\bfetch\s*\(|XMLHttpRequest|sendBeacon|WebSocket', code))
chk('A 保存に書かない', 'localStorage' not in code and 'storeSave' not in code and 'save.seen' not in code)
chk('A 録音・外部の音源を使わない(音はコード)', not re.search(r'\.mp3|\.wav|\.ogg|new Audio|<audio', code))
hz = [float(x) for x in re.findall(r"'(?:square|sine|triangle|sawtooth)',([0-9.]+)", code)]
hz += [float(x) for x in re.findall(r"\[[0-9.]+,([0-9.]+)\]", code) if float(x) > 100]
chk('A 高い音(3.5kHz超)を使わない', hz and max(hz) <= 3500, max(hz) if hz else None)
m = re.search(r"var LINES=\{(.*?)\};", code, re.S)
lines = re.findall(r"'((?:[^'\\]|\\.)*)'", m.group(1)) if m else []
chk('A ルルの台詞は英語だけ(日本語の文字なし)', lines and all(not re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', x) for x in lines), lines)
chk('A 画面に「復習」「テスト」「測定」を出さない', not re.search(r'復習|テスト|測定', code))
for p in ['tour/rovaniemi/index.html']:
    t = rd(p)
    chk('A %s に演出の部品が入っている(1つ)' % p, t.count('var MAPFX1222=(function(){') == 1 and 'function fxp1222(' in t)
for c in ['', 'doha', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']:
    p = 'tour/' + (c + '/' if c else '') + 'index.html'
    chk('A %s には入れない(キングの判定まで)' % p, 'var MAPFX1222=(function(){' not in rd(p))

# ---------------- B 何が起きたかを渡す(ブラウザ不要) ----------------
r = subprocess.run(['node', os.path.join(HERE, 'mapfx1222_harness.js'), ROOT, 'RVN'], capture_output=True, text=True, timeout=900)
if r.returncode:
    chk('B ページを node で動かせた', False, r.stderr[-600:])
else:
    d = json.loads(r.stdout.strip().splitlines()[-1])
    for k in ('trip', 'chk'):
        S = dict((s['label'], s) for s in d[k]['steps'])
        chk('B %s ページの script がエラーなしで動く・部品がある' % k, not d[k]['errs'] and d[k]['has'], d[k]['errs'])
        chk('B %s 開いた直後は何も起きない' % k, S['start']['queue'] == [] and S['start']['hold'] == {'g': {}, 's': {}})
        q1 = S['arr1']['queue']
        chk('B %s 到着の1つめを終える → スタンプ rimmig・解放 rbag' % k, q1 == [{'st': ['rimmig'], 'un': ['rbag'], 'gate': None}], q1)
        chk('B %s 演出が終わるまで rbag は前の見た目(光らない)・rimmig のスタンプも残す' % k, S['arr1']['hold'] == {'g': {'rbag': 1}, 's': {'rimmig': 1}}, S['arr1']['hold'])
    S = dict((s['label'], s) for s in d['chk']['steps'])
    q2 = S['arrRest']['queue'][-1]
    chk('B 到着を全部終える → 4つのスタンプと街(必須5か所・スクール・空港)が開く', q2['st'] == ['rbag', 'rlobby', 'rwifi', 'rbus'] and {'rvil', 'rpost', 'rsanta', 'rrein', 'rhotel'} <= set(q2['un']) and not q2['gate'], q2)
    q3 = S['town']['queue'][-1]
    chk('B 街の必須を終える → 出発ゲート(rchk)が開く', q3['gate'] == 'rchk' and q3['un'] == ['rchk'], q3)

# ---------------- C ブラウザ ----------------
try:
    from playwright.sync_api import sync_playwright
except Exception:
    print('ブラウザ(playwright)が無いので、ブラウザの確認は飛ばした')
    print('NG件数', len(bad)); sys.exit(1 if bad else 0)

class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = 'http://127.0.0.1:%d/' % srv.server_address[1]
SHOTS = None
if 'shots' in sys.argv[1:]: SHOTS = os.path.join(ROOT, 'docs', 'pm', 'deliverables', 'mapfx1222-shots')
elif os.environ.get('GITHUB_ACTIONS'): SHOTS = os.path.join(ROOT, 'ci-results', 'shots-mapfx1222')
if SHOTS: os.makedirs(SHOTS, exist_ok=True)

def init_js(seen):
    return ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
            "try{speechSynthesis.speak=function(u){setTimeout(function(){try{if(u.onend)u.onend({})}catch(e){}},5)};speechSynthesis.cancel=function(){}}catch(e){}"
            "window.SpeechRecognition=undefined;window.webkitSpeechRecognition=undefined;"
            "if(!sessionStorage.getItem('fx-seed')){sessionStorage.setItem('fx-seed','1');"
            "['','chk1:'].forEach(function(P){localStorage.setItem(P+'kanpe-tour-save-v1',%s);localStorage.setItem(P+'kanpe-chk235-normal','1');"
            "localStorage.setItem(P+'kd_snd','on');localStorage.setItem(P+'kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))})}"
            % json.dumps(json.dumps({'ticket': 'star', 'seen': dict((v, 1) for v in seen)})))
ERR = []
SH = []
def shot(pg, name, note):
    if not SHOTS: return
    f = os.path.join(SHOTS, name + '.png'); pg.screenshot(path=f); SH.append((name, note))
PW = sync_playwright().start()
try:
    _br0 = PW.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
except Exception as e:
    PW.stop()
    if os.environ.get('GITHUB_ACTIONS'): chk('C ブラウザを起動できた', False, str(e)[:200])
    else: print('ブラウザが入っていないので、ブラウザの確認は飛ばした(GitHub Actions で回る)')
    print('NG件数', len(bad)); sys.exit(1 if bad else 0)
if True:
    pw = PW; br = _br0
    def openp(seen):
        ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        ctx.add_init_script(init_js(seen)); pg = ctx.new_page()
        pg.on('pageerror', lambda e: ERR.append(str(e)[:200]))
        pg.route(re.compile(r'^https?://(?!127\.0\.0\.1).*'), lambda route: route.abort())   # 外(中継・天気)へは出ない
        pg.goto(BASE + 'tour/rovaniemi/?check=1'); pg.wait_for_timeout(1500)
        pg.evaluate("()=>{try{if(OM198.view()!=='map')OM198.showMap()}catch(e){}}"); pg.wait_for_timeout(900)
        return ctx, pg
    VIDS = None
    ctx, pg = openp([])
    VIDS = pg.evaluate("()=>{var g=TRIP.ARRGRP.RVN,R=TRIP.REQ210.RVN;function v(x){return TRIP.GROUPS[x].map(function(r){return r[0]})}"
                       "var t=[];R.filter(function(x){return x!==g}).forEach(function(x){t=t.concat(v(x))});return {arr:v(g),town:t,p:OM198.place('rimmig').v}}")
    ok0 = pg.evaluate("()=>!!window.MAPFX1222&&OM198.on()&&MAPFX1222.dbg.running()===false")
    chk('C ロヴァニエミの地図が開き、演出の部品がある', ok0)
    # ---- 1 スタンプ＋解放(到着の1つめを終えて地図に戻った) ----
    pg.evaluate("()=>MAPFX1222.dbg.pause(true)")
    shot(pg, '0-start', '開いた直後(到着の1つめだけ光る)。頭の上の▼がいまの場所')
    pg.evaluate("(vs)=>{vs.forEach(function(v){OM198.seen(v,1)});OM198.render(false)}", VIDS['arr'][:1])
    pg.wait_for_timeout(700)
    inf = pg.evaluate("()=>MAPFX1222.dbg.info()")
    chk('C 場面を終えて地図に戻ると演出が始まる(スタンプ→光の玉→ピカーン→ルル)', inf and [x['kind'] for x in inf['items']] == ['stamp', 'road', 'open', 'line'], inf)
    if inf:
        T = dict((x['kind'], x) for x in inf['items'])
        chk('C スタンプは0.7秒・光の玉は0.45秒・ピカーンは0.9秒', T['stamp']['dur'] == 700 and T['road']['dur'] == 600 and T['open']['dur'] == 900, T)
        eff = max(x['t0'] + x['dur'] for x in inf['items'] if x['kind'] != 'line')
        chk('C 光と音の演出は全部で2秒以内(ルルの吹き出しは押す邪魔をしない)', eff <= 2000, eff)
        chk('C ルルの吹き出しは英語', re.fullmatch(r"[A-Za-z ,!.'\u2019]+", T['line']['text'] or '') is not None, T['line']['text'])
        b = pg.evaluate("()=>{var s=document.querySelector('#omap .om-spot[data-id=rbag]'),l=document.querySelector('#omap .om-lbl[data-for=rbag]');return {cur:s.classList.contains('cur'),lcur:l.classList.contains('cur')}}")
        chk('C 演出の前は、rbag はまだ光らない(いつの間にか黄色、にならない)', not b['cur'] and not b['lcur'], b)
        shot(pg, '1a-stamp-before', 'スタンプの前: 終えた到着の1つめ(入国)にまだスタンプがない')
        for ms, nm, note in [(140, '1b-stamp-during', 'スタンプの最中: 大きな赤いスタンプが上から落ちてくる'),
                             (300, '1c-stamp-hit', 'スタンプの最中: 「ドン」と押した瞬間。インクの輪とほこり、地図が少しゆれる'),
                             (T['road']['t0'] + 260, '2a-open-road', '解放の最中: スタンプから次の場所(荷物)へ、道の上を光の玉が走る'),
                             (T['open']['t0'] + 120, '2b-open-flash', '解放の最中: 着いた所が「ピカーン」。白く光り、光の輪と光の線が広がる'),
                             (T['line']['t0'] + 350, '2c-open-lulu', '解放の最中: 札が黄色に変わり、ルルが英語でひとこと')]:
            pg.evaluate("(t)=>MAPFX1222.dbg.seek(t)", ms); pg.wait_for_timeout(80); shot(pg, nm, note)
        st = pg.evaluate("()=>{var s=document.querySelector('#omap .om-spot[data-id=rbag]');return {cur:s.classList.contains('cur'),line:(document.getElementById('fxLine')||{}).textContent||''}}")
        chk('C ピカーンのあとは rbag が光っている・吹き出しが出ている', st['cur'] and st['line'].startswith('Lulu'), st)
        pg.evaluate("()=>MAPFX1222.dbg.end()"); pg.wait_for_timeout(120)
        st = pg.evaluate("()=>({run:MAPFX1222.dbg.running(),hold:MAPFX1222.dbg.hold(),stamp:document.querySelector('#omap .om-spot[data-id=rimmig] .om-stamp').getAttribute('opacity'),fx:document.querySelectorAll('#omap .fx-layer *').length,line:!!document.getElementById('fxLine')})")
        chk('C 終わると今の見た目(スタンプ・光)だけが残り、演出の絵と吹き出しは消える', not st['run'] and st['hold'] == {'g': {}, 's': {}} and st['stamp'] == '1' and st['fx'] == 0 and not st['line'], st)
        shot(pg, '2d-open-after', '後: 入国に赤いスタンプ、荷物が光る(次の場所)')
    # ---- 2 タップで飛ばす(本物の時間で流す) ----
    pg.evaluate("()=>MAPFX1222.dbg.pause(false)")
    pg.evaluate("(vs)=>{vs.forEach(function(v){OM198.seen(v,1)});OM198.render(false)}", [v for v in pg.evaluate("()=>OM198.place('rbag').v")])
    pg.wait_for_timeout(700)
    run1 = pg.evaluate("()=>MAPFX1222.dbg.running()")
    pg.evaluate("()=>document.getElementById('map').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))"); pg.wait_for_timeout(120)   # 地図のどこかをタップ
    st = pg.evaluate("()=>({run:MAPFX1222.dbg.running(),hold:MAPFX1222.dbg.hold(),fx:document.querySelectorAll('#omap .fx-layer *').length})")
    chk('C 画面をタップすると演出はすぐ終わり、今の見た目になる(飛ばせる)', run1 and not st['run'] and st['hold'] == {'g': {}, 's': {}} and st['fx'] == 0, (run1, st))
    # 最後まで流す(到着の3つめ): 音が順に鳴る
    n0 = len(pg.evaluate("()=>MAPFX1222.dbg.log()"))
    pg.evaluate("(vs)=>{vs.forEach(function(v){OM198.seen(v,1)});OM198.render(false)}", [v for v in pg.evaluate("()=>OM198.place('rlobby').v")])
    pg.wait_for_timeout(1000); shot(pg, '2e-realtime', '本物の時間で流したときの途中(1秒)')
    pg.wait_for_timeout(3600)
    lg = pg.evaluate("()=>MAPFX1222.dbg.log()")[n0:]
    names = [x['name'] for x in lg]
    chk('C 音: スタンプ「ドン」0.35秒・光の玉「シュッ」0.45秒・解放「ピロリロリーン」0.75秒(録音なし・コードで作る)', names == ['stamp', 'road', 'open'] and [x['len'] for x in lg] == [.35, .45, .75], lg)
    chk('C 最後まで流れると、ひとりでに終わる', not pg.evaluate("()=>MAPFX1222.dbg.running()"))
    # 歩く: 空港の中を歩いて次の場所へ(乗り物なし)
    here = pg.evaluate("()=>{var h=document.querySelector('#omap .om-act .fx-here');return !!h&&getComputedStyle(h).display!=='none'}")
    chk('C 立っているときはキングの頭の上に▼(いまの場所)', here)
    pg.evaluate("()=>OM198.tap('rwifi')"); pg.wait_for_timeout(650)
    w = pg.evaluate("()=>({feet:document.querySelectorAll('#omap .fx-feet .fx-foot').length,walk:OM198.walking(),here:(function(){var h=document.querySelector('#omap .om-act .fx-here');return h?getComputedStyle(h).display:''})()})")
    shot(pg, '4a-walk', '歩く: 2人が空港の中を次の場所(Wi-Fi)へ歩く。道に足あとが残って消えていく(▼は歩くあいだ消える)')
    chk('C 歩くと足あとが残り、▼は消える', w['feet'] > 0 and w['here'] == 'none', w)
    ne = pg.evaluate("()=>window.__errs") + ERR
    chk('C 1つめのページ: JSのエラーなし', not ne, ne[:3])
    ctx.close()
    # ---- 3 出発ゲートが開く(街の必須を終えて地図に戻った) ----
    allv = VIDS['arr'] + VIDS['town']
    ctx, pg = openp(allv[:-1])
    pg.evaluate("()=>MAPFX1222.dbg.pause(true)")
    pg.evaluate("(v)=>{OM198.seen(v,1);OM198.render(false)}", allv[-1]); pg.wait_for_timeout(700)
    inf = pg.evaluate("()=>MAPFX1222.dbg.info()")
    kinds = [x['kind'] for x in inf['items']] if inf else []
    chk('C 街の必須を終えると、出発ゲートの特別な演出(スタンプ→光の玉→ゲート→ルル)', kinds[:1] == ['stamp'] and 'gate' in kinds and kinds[-1] == 'line' and 'open' not in kinds, kinds)
    if inf and 'gate' in kinds:
        T = dict((x['kind'], x) for x in inf['items'])
        chk('C ゲートの演出は1.9秒・ルルの台詞は英語', T['gate']['dur'] == 1900 and re.fullmatch(r"[A-Za-z ,!.'\u2019]+", T['line']['text']) is not None, (T['gate'], T['line']['text']))
        eff = max(x['t0'] + x['dur'] for x in inf['items'] if x['kind'] != 'line')
        chk('C ゲートまで入れても光と音の演出は3.5秒以内', eff <= 3500, eff)
        shot(pg, '3a-gate-before', 'ゲートの前: 街の最後の場所を終えて戻ったところ。出発(チェックイン)はまだ光らない')
        for ms, nm, note in [(T['gate']['t0'] + 250, '3b-gate-pillar', 'ゲートの最中: 光の柱が立ち、光の輪が広がる。ファンファーレ'),
                             (T['gate']['t0'] + 800, '3c-gate-rays', 'ゲートの最中: 回る光の線と紙ふぶき。キングとルルがはねる'),
                             (T['line']['t0'] + 500, '3d-gate-lulu', 'ゲートの最中: ルルが英語でひとこと(We did it, King! The gate is open!)')]:
            pg.evaluate("(t)=>MAPFX1222.dbg.seek(t)", ms); pg.wait_for_timeout(80); shot(pg, nm, note)
        pg.evaluate("()=>MAPFX1222.dbg.end()"); pg.wait_for_timeout(150)
        g = pg.evaluate("()=>document.querySelector('#omap .om-spot[data-id=rchk]').classList.contains('cur')")
        chk('C ゲートのあとは出発(チェックイン)が光る', g)
        shot(pg, '3e-gate-after', '後: 出発(チェックイン)が光る。ここから空港へ')
    ne = pg.evaluate("()=>window.__errs") + ERR
    chk('C 2つめのページ: JSのエラーなし', not ne, ne[:3])
    txt = pg.evaluate("()=>document.getElementById('map').innerText")
    chk('C 地図に「復習」「テスト」「測定」が出ない', not re.search(r'復習|テスト|測定', txt))
    ctx.close()
    br.close(); PW.stop()

# ---- 前・最中・後を1枚に並べる(報告用) ----
if SHOTS and SH:
    try:
        from PIL import Image, ImageDraw, ImageFont
        fp = None
        for c in ['/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc']:
            if os.path.exists(c): fp = c; break
        groups = [('sheet-1-stamp-open', ['1a-stamp-before', '1b-stamp-during', '1c-stamp-hit', '2a-open-road', '2b-open-flash', '2c-open-lulu', '2d-open-after']),
                  ('sheet-2-gate-walk', ['3a-gate-before', '3b-gate-pillar', '3c-gate-rays', '3d-gate-lulu', '3e-gate-after', '0-start', '4a-walk', '2e-realtime'])]
        for gname, names in groups:
            ims = [(n, Image.open(os.path.join(SHOTS, n + '.png')).convert('RGB')) for n in names if os.path.exists(os.path.join(SHOTS, n + '.png'))]
            if not ims: continue
            w = 390; h = int(ims[0][1].height * w / ims[0][1].width); pad = 44
            sheet = Image.new('RGB', (len(ims) * (w + 10) + 10, h + pad + 10), (255, 255, 255)); dr = ImageDraw.Draw(sheet)
            f = ImageFont.truetype(fp, 17) if fp else None
            for i, (n, im) in enumerate(ims):
                sheet.paste(im.resize((w, h)), (10 + i * (w + 10), pad))
                dr.text((10 + i * (w + 10), 10), n, fill=(30, 30, 30), font=f)
            sheet.save(os.path.join(SHOTS, gname + '.jpg'), quality=88)
        with open(os.path.join(SHOTS, 'notes.json'), 'w', encoding='utf-8') as fo: json.dump(SH, fo, ensure_ascii=False, indent=1)
    except Exception as e:
        print('INFO 並べた画像は作れなかった', e)
print('NG件数', len(bad))
sys.exit(1 if bad else 0)

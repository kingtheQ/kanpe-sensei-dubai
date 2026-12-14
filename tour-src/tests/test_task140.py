# -*- coding: utf-8 -*-
"""タスク140 の動作確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_task140.py [スクリーンショットの置き場]
(a) ルルの台詞の再生中だけ、ルルの絵のまわりに光(絵そのものは不変・明滅する・終わると消える・ほかの話者は光らない)
(b) ホテルの部屋(nbo_room・art nroom)で、ふたりが部屋の左側の床に立つ(配置数値)
(c) キング話者の台詞で読み上げが0件(一覧つき。全場面を実際に流して、呼ばれた読み上げを数える)
読み上げはブラウザの speechSynthesis を差しかえて記録する(Azure は ?azv=off)。実機の音・見え方は確認できない。"""
import os, sys, re, json, base64, io, threading, http.server, socketserver
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SHOT = sys.argv[1] if len(sys.argv) > 1 else '/tmp'
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
NAMES = ['G', 'save', 'ART', 'DLG', 'PBY', 'SPK', 'ARTLIT', 'say', 'stopSay', 'showMap', 'setMode', 'artIdFor', 'roomRest', 'hearScene', 'songListen', 'ROOMSC', 'POOLSC', 'BARSC', 'BARQSC', 'SONGSC', 'endingStart', 'e3', 'clearTimers', 'clearPanel', 'startVid', 'npcTurn']
EXPORT = "window.__T={};" + "".join("try{__T.%s=%s}catch(e){}" % (n, n) for n in NAMES)
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, EXPORT + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "window.__say=[];window.__dur=1500;try{speechSynthesis.speak=function(u){window.__say.push(u.text);setTimeout(function(){if(u.onend)u.onend({})},window.__dur)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
def canvas(p, cid='sceneA'): return np.array(Image.open(io.BytesIO(base64.b64decode(p.evaluate("document.getElementById('%s').toDataURL('image/png')" % cid).split(',')[1]))).convert('RGB')).astype(int)
def amber(a, box):   # 光の色(橙〜うす黄)に近い画素の数
    x0, y0, x1, y1 = box; c = a[y0:y1, x0:x1]; r, g, b = c[..., 0], c[..., 1], c[..., 2]
    return int(((r > 235) & (g > 150) & (b < 175) & (r - b > 80)).sum())
def lit(pg): return pg.evaluate("[__T.SPK.lit('lulu'),__T.SPK.lit('king'),document.body.classList.contains('spk-lulu'),__T.ARTLIT?__T.ARTLIT.n:-1]")
def newpage(br, path='/tour/index.html?azv=off'):
    ctx = br.new_context(viewport={'width': 430, 'height': 900}, device_scale_factor=1); pg = ctx.new_page(); pg.add_init_script(INIT)
    pg.route(re.compile(r'/index\.html'), hooked); pg.goto(base + path); pg.wait_for_timeout(1200); pg.mouse.click(4, 450); pg.wait_for_timeout(700); return pg
def go(pg, js):
    pg.evaluate("(function(){var T=__T;T.save.ticket='ow';T.save.go={};T.setMode&&T.setMode('arr');T.showMap();%s})()" % js); pg.wait_for_timeout(500)
def press(pg, text):
    pg.locator('#panel button', has_text=text).first.click()
KING = []   # (場面, 台詞)
SPOKEN_KING = []
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    pg = newpage(br)
    cfg = pg.evaluate("JSON.parse(JSON.stringify(__T.ART.nroom.hall))")
    # ---- (b) ホテルの部屋の配置 ----
    L, K = cfg['lulu'], cfg['king']
    chk('(b) nroom の配置: ルル x=170・キング x=340・足もと y=884・大きさは不変(129×200 / 148×248)', (L['x'], L['by'], K['x'], K['by'], L['w'], L['h'], K['w'], K['h']) == (170, 884, 340, 884, 129, 200, 148, 248), cfg)
    bed = 497   # 背景 nairobi-hotel-room-v2.png のベッドの左端(y=884 で x≈497。上へ行くほど右)
    chk('(b) ふたりの右端がベッドの左端(x≈497)より左・左端が画面内・重ならない', K['x'] + 74 < bed and L['x'] - 64.5 >= 0 and L['x'] + 64.5 < K['x'] - 74, (L['x'] - 64.5, L['x'] + 64.5, K['x'] - 74, K['x'] + 74))
    bg = np.array(Image.open(os.path.join(ROOT, 'tour/assets/art/nairobi-hotel-room-v2.png')).convert('RGB')).astype(int)
    floor = bg[884, 100:420]; chk('(b) 足もとの線(y=884, x100-420)は左側の床の色', float((np.abs(floor - bg[884, 100]).sum(1) < 40).mean()) > .97, bg[884, 100].tolist())
    go(pg, "T.roomRest(T.PBY.hroom)")
    chk('(b) nbo_room の art id は nroom', pg.evaluate("[__T.G.scene.d.id,__T.artIdFor(__T.G.scene)]") == ['nbo_room', 'nroom'])
    # ---- (a) 部屋の場面: ルル(1行目)→キング(2行目) ----
    # タスク218: 部屋の場面は全員音なしになったので、光の描き方はルルの声をここで直接鳴らして確かめる
    pg.evaluate("window.__dur=4000"); press(pg, 'GO'); pg.evaluate("__T.say('We made it. This is our room at the Villa Rosa Kempinski.',.9,1.35,null,'lulu')"); pg.wait_for_timeout(700)
    s = lit(pg); chk('(a) ルルの台詞の再生中: 光る(lit=True・body.spk-lulu)', s[0] and s[2] and not s[1], s)
    box = (60, 640, 280, 884)
    frames = []
    for i in range(6): frames.append(amber(canvas(pg), box)); pg.wait_for_timeout(270)
    on = canvas(pg); pg.screenshot(path=SHOT + '/t140_room_lulu.png')
    chk('(a) ルルのまわりに光の色の画素がある・ゆっくり明滅して変わる', min(frames) > 300 and max(frames) - min(frames) > 100, frames)
    pg.wait_for_timeout(2600)
    s = lit(pg); off = canvas(pg)
    chk('(a) 読み終わると消える', not s[0] and not s[2], s)
    base_amber = amber(off, box); chk('(a) 消えたあとは光の色の画素が大きく減る', base_amber < min(frames) * .6, (base_amber, min(frames)))
    # 絵そのものは変わらない: ルルの胴の中ほどは、点灯中と消灯後で同じ画素(揺れの分は同じ位置で比べるため、素材の色の割合で見る)
    sp = np.array(Image.open(os.path.join(ROOT, 'tour/assets/art/npc/hall-lulu-back.png')).convert('RGBA').resize((129, 200), Image.NEAREST)).astype(int)
    def match(a): y0 = 884 - 200; x0 = int(170 - 64.5 + .5); c = a[y0 + 125:y0 + 190, x0:x0 + 129]; s2 = sp[125:190]; m = s2[..., 3] == 255; return float((np.abs(c - s2[..., :3]).sum(2)[m] <= 40).mean())
    chk('(a) ルルの絵そのものは点灯中もぼけない・色が変わらない(腰から下が素材と95%以上一致)', match(on) >= .95 and match(off) >= .95, (round(match(on), 3), round(match(off), 3)))
    # ---- (c)+(a) 聞くだけの場面を全部流して、キングの台詞で読み上げが呼ばれないことを数える ----
    def run_listen(name, start_js, btn, lines, presses_before=()):
        go(pg, start_js); pg.evaluate("window.__dur=250;window.__say=[]")
        for b in presses_before: press(pg, b); pg.wait_for_timeout(300)
        if btn: press(pg, btn)
        seen = {}
        for _ in range(900):
            t, w, l = pg.evaluate("[document.querySelector('#msg').innerText,__T.G.view,__T.SPK.lit('lulu')]")
            for ln in lines:
                if ln['en'] in t:
                    seen.setdefault(ln['en'], []).append(l)
            if w != 'scene' or (lines and lines[-1]['en'] in seen and len(seen) == len(lines) and len(seen[lines[-1]['en']]) > 40): break
            pg.wait_for_timeout(50)
        said = pg.evaluate("window.__say")
        for ln in lines:
            if ln['w'] == 'king':
                KING.append((name, ln['en']))
                if ln['en'] in said: SPOKEN_KING.append((name, ln['en']))
        nt = pg.evaluate("window.__quiet218.scene(%s)" % json.dumps(name))   # タスク218: ナイロビのホテルまわり5場面は全員音なし(光らない)
        voiced = lambda w: w != 'king' and not nt
        others = [ln for ln in lines if voiced(ln['w'])]
        quiet = [ln for ln in lines if not voiced(ln['w']) and ln['w'] != 'king']
        chk('(c) %s: 全部の行が表示され、自動で最後まで進む' % name, len(seen) == len(lines), (len(seen), len(lines)))
        chk('(c) %s: 読み上げる行(キング以外・218の5場面は0行)は読み上げ、ほかは読み上げない' % name, all(ln['en'] in said for ln in others) and not any(ln['en'] in said for ln in quiet), [ln['en'] for ln in others if ln['en'] not in said])
        chk('(a) %s: 光は読み上げるルルの行だけ' % name, all((any(seen.get(ln['en'], [])) == (ln['w'] == 'lulu' and voiced('lulu'))) for ln in lines), [(ln['w'], any(seen.get(ln['en'], []))) for ln in lines])
    sc = lambda v: pg.evaluate("JSON.parse(JSON.stringify(__T.%s))" % v)
    run_listen('nbo_room', "T.roomRest(T.PBY.hroom)", 'GO', sc('ROOMSC')['lines'])
    pg.evaluate("__T.setMode('arr')")
    for v, nm in (('POOLSC', 'nbo_pool1'), ('BARQSC', 'nbo_bar_q'), ('BARSC', 'nbo_bar1')):
        d = pg.evaluate("(function(){var d=__T.%s;return d?JSON.parse(JSON.stringify(d)):null})()" % v)
        # 時間帯の言い替え(tod)がある行は、画面に出た方の文で数える
        go(pg, "T.hearScene(T.PBY.hsong,T.%s)" % v)
        lines = pg.evaluate("(function(){var d=__T.G.scene.d;return d.lines.map(function(x){return {w:x.w,en:x.en,tod:x.tod||null}})})()")
        pg.evaluate("window.__say=[]"); press(pg, 'GO'); got = []
        for _ in range(900):
            t, w, l = pg.evaluate("[document.querySelector('#msg').innerText,__T.G.view,__T.SPK.lit('lulu')]")
            if w != 'scene': break
            txt = t.split('\n')[-1].strip()
            if txt and any(txt in [x['en']] + [y.get('en') for y in (x['tod'] or {}).values()] for x in lines):
                if not got or got[-1][0] != txt: got.append([txt, False])
                got[-1][1] = got[-1][1] or l
            pg.wait_for_timeout(50)
        said = pg.evaluate("window.__say")
        who = [next(x['w'] for x in lines if g[0] in [x['en']] + [y.get('en') for y in (x['tod'] or {}).values()]) for g in got]
        for g, w in zip(got, who):
            if w == 'king':
                KING.append((nm, g[0]))
                if g[0] in said: SPOKEN_KING.append((nm, g[0]))
        nt = pg.evaluate("window.__quiet218.scene(%s)" % json.dumps(nm))   # タスク218: ナイロビのホテルまわり5場面は全員音なし(光らない)
        voiced = lambda w: w != 'king' and not nt
        chk('(c) %s: 全部の行が表示され、自動で最後まで進む' % nm, len(got) == len(lines), (len(got), len(lines)))
        chk('(c) %s: 読み上げる行(キング以外・218の5場面は0行)は読み上げ、ほかは読み上げない' % nm, all((g[0] in said) == voiced(w) for g, w in zip(got, who)), [(w, g[0] in said) for g, w in zip(got, who)])
        chk('(a) %s: 光は読み上げるルルの行だけ' % nm, [g[1] for g in got] == [w == 'lulu' and voiced(w) for w in who], [(w, g[1]) for g, w in zip(got, who)])
    # 歌のあとのやりとり
    after = sc('SONGSC')['after']
    go(pg, "T.songListen(T.PBY.hsong)"); pg.evaluate("window.__dur=250;window.__say=[]"); press(pg, 'つぎへ'); pg.wait_for_timeout(300); press(pg, 'GO'); got = {}
    for _ in range(1500):
        if pg.locator('#panel button.songnext').count(): pg.locator('#panel button.songnext').click()
        t, w, l = pg.evaluate("[document.querySelector('#msg').innerText,__T.G.view,__T.SPK.lit('lulu')]")
        for ln in after:
            if ln['en'] in t: got[ln['en']] = got.get(ln['en'], False) or l
        if w != 'scene': break
        pg.wait_for_timeout(50)
    said = pg.evaluate("window.__say")
    for ln in after:
        if ln['w'] == 'king':
            KING.append(('nbo_song(歌のあと)', ln['en']))
            if ln['en'] in said: SPOKEN_KING.append(('nbo_song', ln['en']))
    chk('(c) nbo_song のあと: 全部の行が表示され、最後まで進む・だれの行も読み上げない(タスク218)', len(got) == len(after) and not any(ln['en'] in said for ln in after), (len(got), len(after)))
    chk('(a) nbo_song のあと: ルルも音なしなので光らない(タスク218)', not any(got.get(ln['en']) for ln in after), [(ln['w'], got.get(ln['en'])) for ln in after])
    # (a) 途中でやめる/次の話者が割りこむと消える
    pg.evaluate("window.__dur=5000;__T.say('Hello, I am Lulu.',.9,1.35)"); a1 = lit(pg)
    pg.evaluate("__T.stopSay()"); a2 = lit(pg)
    pg.evaluate("__T.say('Hello, I am Lulu.',.9,1.35);__T.say('Good morning.',.9,1)"); a3 = lit(pg)
    chk('(a) stopSay・次の話者の発話で消える', a1[0] and not a2[0] and not a3[0] and not a3[2], (a1[0], a2[0], a3[0]))
    # (a) ほかの描き方: 歩く場面(ナイロビの入国)・座席・機内食・絵のないドット場面・合宿(DOM)
    modes = pg.evaluate("(function(){var A=__T.ART,o={};for(var k in A){var c=A[k];var m=c.seat?'seat':c.meal?'meal':c.stage?'stage':c.tk?'ticket':c.belt?'belt':c.hall?'hall':c.dep?'dep':'walk';(o[m]=o[m]||[]).push(k)}return o})()")
    bgs = pg.evaluate("(function(){var o={},D=__T.DLG;for(var v in D){var S={vid:v,d:D[v],ctx:{bg:D[v].bg,sp:D[v].sp}},id=null;try{id=__T.artIdFor(S)}catch(e){}if(id&&!o[id])o[id]=v}return o})()")
    for m, ids in sorted(modes.items()):
        cand = [i for i in ids if i in bgs]
        if not cand: continue
        vid = bgs[cand[0]]
        go(pg, "var d=T.DLG['%s'];T.startVid({id:'x',snd:'home',tip:['x'],v:['%s']},'%s','ev')" % (vid, vid, vid))
        pg.wait_for_timeout(3500); pg.evaluate("window.__dur=100000"); n0 = pg.evaluate("__T.ARTLIT.n")
        pg.evaluate("__T.say('Hello, I am Lulu.',.9,1.35)"); pg.wait_for_timeout(700); n1 = pg.evaluate("__T.ARTLIT.n")
        shown = pg.evaluate("!document.getElementById('sceneA').hidden")
        pg.screenshot(path=SHOT + '/t140_mode_%s.png' % m)
        pg.evaluate("__T.stopSay()"); pg.wait_for_timeout(200); n2 = pg.evaluate("__T.ARTLIT.n"); pg.wait_for_timeout(400); n3 = pg.evaluate("__T.ARTLIT.n")
        chk('(a) 描き方 %s(art %s・場面 %s): 点灯中は光を描き、消すと描かない' % (m, cand[0], vid), shown and n1 > n0 and n3 == n2, (shown, n0, n1, n2, n3))
    # stage(歌のステージ)は歌の入り(ルルの一言)で開く
    go(pg, "T.songListen(T.PBY.hsong)"); pg.evaluate("window.__dur=100000"); n0 = pg.evaluate("__T.ARTLIT.n"); press(pg, 'つぎへ'); pg.wait_for_timeout(2500); n1 = pg.evaluate("__T.ARTLIT.n")
    pg.screenshot(path=SHOT + '/t140_mode_stage.png')
    chk('(a) 描き方 stage(歌のステージ・ルルの一言): 点灯中は光を描く', lit(pg)[0] and n1 > n0, (n0, n1, pg.evaluate("__T.artIdFor(__T.G.scene)")))
    pg.evaluate("__T.stopSay();__T.showMap()")
    # 合宿(DOM の絵): CSS の drop-shadow が、声が出ている間だけ付く
    camp = pg.evaluate("Object.keys(__T.DLG).filter(function(v){return __T.DLG[v].camp78})[0]||null")
    go(pg, "T.startVid({id:'x',snd:'home',tip:['x'],v:['%s']},'%s','ev')" % (camp, camp)); pg.evaluate("window.__dur=100000"); press(pg, 'GO'); pg.wait_for_timeout(2500)
    flt = "(function(){var e=document.querySelector('#gsLulu .fr.on');return e?getComputedStyle(e).filter:null})()"
    pg.evaluate("__T.say('Hello, I am Lulu.',.9,1.35)"); pg.wait_for_timeout(300); f1 = pg.evaluate(flt); pg.screenshot(path=SHOT + '/t140_camp.png')
    pg.evaluate("__T.stopSay()"); pg.wait_for_timeout(300); f2 = pg.evaluate(flt)
    chk('(a) 合宿のルル(DOM の絵・場面 %s): 点灯中は drop-shadow・消すと none' % camp, bool(f1) and 'drop-shadow' in f1 and f2 == 'none', ((f1 or '')[:40], f2))
    chk('エラーなし', pg.evaluate('window.__errs') == [], pg.evaluate('window.__errs')); pg.context.close()
    # ---- (c) エンディングの "We went!" ----
    pg = newpage(br, '/tour/ending/index.html?azv=off')
    pg.evaluate("__T.endingStart()"); pg.wait_for_timeout(300)
    pg.evaluate("__T.G.sid++;__T.clearTimers();__T.stopSay();__T.e3()"); pg.evaluate("window.__dur=100000"); pg.wait_for_timeout(100)
    pg.screenshot(path=SHOT + '/t140_end_lulu.png'); elit = lit(pg)
    chk('(a) エンディング(ドット絵の場面): ルルの台詞中に光る', elit[0], elit)
    pg.evaluate("window.__dur=100")
    pg.evaluate("__T.G.sid++;__T.clearTimers();__T.stopSay();__T.e3()")
    pg.wait_for_selector('#panel button:has-text("We went!")', timeout=90000); pg.evaluate("window.__say=[]"); press(pg, 'We went!'); pg.wait_for_timeout(600)
    KING.append(('ending', 'We went!'))
    if 'We went!' in pg.evaluate('window.__say'): SPOKEN_KING.append(('ending', 'We went!'))
    pg.wait_for_timeout(2600)
    chk('(c) ending: "We went!" は読み上げず、そのまま次へ進む(ボタンが消える)', pg.locator('#panel button:has-text("We went!")').count() == 0)
    chk('エラーなし(ending)', pg.evaluate('window.__errs') == [], pg.evaluate('window.__errs')); pg.context.close()
    # ---- (c) 会話データ側: 全ページの DLG に、話者がキングの相手の台詞がないこと ----
    pages = ['tour/index.html', 'tour/ending/index.html', 'dubai/index.html'] + ['tour/%s/index.html' % d for d in sorted(os.listdir(os.path.join(ROOT, 'tour'))) if d not in ('assets', 'ending', 'index.html') and os.path.isfile(os.path.join(ROOT, 'tour', d, 'index.html'))]
    total = 0; hits = []
    for p in pages:
        pg = newpage(br, '/' + p + '?azv=off')
        n, h = pg.evaluate("""(function(){var D=__T.DLG,n=0,h=[],re=/^(king|キング)$/i;for(var v in D){var d=D[v];n++;
          if(re.test(d.sp||'')||re.test(d.who||''))h.push(v);
          (d.inter||[]).forEach(function(x){var s=x.set||{};if(re.test(s.sp||'')||re.test(s.who||''))h.push(v)});
          (d.lines||[]).forEach(function(l){if(l.rep&&re.test(l.rep.who||''))h.push(v)})}return [n,h]})()""")
        total += n; hits += [(p, x) for x in h]; pg.context.close()
    chk('(c) 全 %d ページの会話データ(のべ %d 場面)に、話者がキングの読み上げ行はない' % (len(pages), total), not hits, hits)
    br.close()
print('\nキング話者の台詞の一覧(%d件):' % len(KING))
for n, t in KING: print('  -', n, ':', t)
chk('(c) キング話者の台詞に音声が付いた場面は 0 件', not SPOKEN_KING, SPOKEN_KING)
print('\n不合格:', bad if bad else 'なし')
sys.exit(1 if bad else 0)

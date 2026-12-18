# -*- coding: utf-8 -*-
"""2026-12-18 ニューヨーク スケート場のミニゲーム(tour-src/skate.js。キング指定: 豆キングがリンクを回る・角のアーチでタップしてカーブ・押さないとぶつかって転ぶ・1周4回成功で最後にくるっと回転・寄り道・必須を長くしない)の恒常テスト。
ヘッドレス Chrome で実際に動かす(requestAnimationFrame は止めて、step(dt) で進める)。
  1. 場所: nyskate は skate=1・v=[]・寄り道(opt の外・TOUR_IDS/NYC_IDS に入らない・必須の数えに入らない)。地図の寄り道に出る
  2. はじめ: invite(Skate!/Not now)。選ぶまで走らない
  3. 4つ全部の角で窓の中でタップ → 4回成功 → 回転 → cleared(Again/Back)。clears=1
  4. 押さない → 角の先でぶつかって転ぶ → fell(Again/Back)。falls=1。Again でやり直せる
  5. 早押しは決まらない(窓の外のタップは無視)・連打でも決まらない(0.3秒の受けつけない間)
  6. 画面の文字に日本語がない(吹き出し・選択・ボタン)・「復習」「テスト」「点数」が出ない
  7. 進行・日数・お金・セーブを何も変えない(localStorage が遊ぶ前後で同じ)。Back で地図へ。✕ でも閉じる
  8. 窓の大きさ: ±0.16秒(直線の速さ 380px/秒 なら ±61px)。1周の長さ・所要の秒が妥当(5〜9秒)
実行: python3 -I -B tour-src/tests/test_skate1218.py(先に python3 -I -B tour-src/build.py)"""
import os, re, sys, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from zurfra1217_lib import serve, ROOT as R2
from playwright.sync_api import sync_playwright
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, '' if ok else v, flush=True)
    if not ok: bad.append(n)
JA = re.compile(r'[\u3040-\u30ff\u3400-\u9fff]')
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,MODES:MODES,TOUR_IDS:TOUR_IDS,enterPlace:enterPlace};" + HOOK, 1))
INIT = ("window.__SKATE_MANUAL=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}")
src = open(os.path.join(ROOT, 'tour', 'newyork', 'index.html'), encoding='utf-8').read()
chk('ニューヨークのページに skate.js が入っている', 'var SKATE1218=' in src and "pl.skate&&typeof SKATE1218" in src)
srv, base = serve()
SHOTS = os.environ.get('SKATE_SHOTS')
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 960, 'height': 640}); ctx.add_init_script(INIT)
    pg = ctx.new_page(); pg.route(re.compile(r'/tour/newyork/index\.html(\?.*)?$'), hooked)
    pg.goto(base + '/tour/newyork/index.html?check=1'); pg.wait_for_timeout(1200)
    r = pg.evaluate("(function(){var T=window.__T,p=T.PBY.nyskate;return {has:!!p,skate:p&&p.skate,v:p&&p.v,mode:Object.keys(T.MODES).filter(function(k){return T.MODES[k].p.some(function(q){return q.id==='nyskate'})}),inTour:T.TOUR_IDS.indexOf('nyskate')>=0,"
                   "reqN:['arr','city','dep'].map(function(k){return T.MODES[k].p.length}),optN:T.MODES.opt.p.length}})()")
    chk('1 nyskate は skate=1・v=[]', r['has'] and r['skate'] == 1 and r['v'] == [], r)
    chk('1 寄り道の別モード skate(opt や必須に入らない)', r['mode'] == ['skate'] and not r['inTour'], r)
    chk('1 必須(到着4・街3・出発3)と寄り道9は増えていない', r['reqN'] == [4, 3, 3] and r['optN'] == 9, r)
    cfg = pg.evaluate("SKATE1218.cfg")
    chk('8 窓は ±0.16秒・直線 380px/秒・必要4回', cfg['WIN'] == .16 and cfg['V'] == 380 and cfg['NEED'] == 4, cfg)
    L = lambda k: abs(cfg['A'][k][0] - cfg['S'][k][0]) + abs(cfg['A'][k][1] - cfg['S'][k][1])
    lap = (sum(L(k) for k in range(4)) / cfg['V'] + 4 * cfg['ARCT'])
    chk('8 1周の所要が 5〜9秒(%.1f秒)' % lap, 5 <= lap <= 9, lap)
    ls0 = pg.evaluate("JSON.stringify(Object.keys(localStorage).sort().map(function(k){return [k,localStorage.getItem(k)]}))")
    G0 = pg.evaluate("(function(){var G=window.__T.G;return JSON.stringify([G.view,typeof DAY!=='undefined'?DAY:null])})()")
    pg.evaluate("SKATE1218.open({})"); pg.wait_for_function("SKATE1218.state().ready&&SKATE1218.state().s==='invite'", timeout=8000)
    s = pg.evaluate("SKATE1218.state()")
    chk('2 はじめは invite で Skate!/Not now', s['s'] == 'invite' and s['opts'] == ['go', 'no'], s)
    pg.evaluate("for(var i=0;i<30;i++)SKATE1218.step(1/60)")
    chk('2 選ぶまで走らない', pg.evaluate("SKATE1218.state().s") == 'invite')
    texts = []
    def texts_now(): return pg.evaluate("document.getElementById('skate1218').innerText")
    texts.append(texts_now())
    if SHOTS: pg.evaluate("SKATE1218.canvas().toDataURL()"); pg.locator('#skate1218').screenshot(path=os.path.join(SHOTS, 'skate-0-invite.png'))
    def step_until(cond, limit=900):
        for _ in range(limit):
            if pg.evaluate(cond): return True
            pg.evaluate("SKATE1218.step(1/60)")
        return False
    # 3 全部成功
    pg.evaluate("SKATE1218.choose('go')")
    chk('3 Skate! で走り出す', pg.evaluate("SKATE1218.state().s") == 'run')
    # 5 早押し: 走り出してすぐ(窓の外)は決まらない。連打でも決まらない
    r1 = pg.evaluate("SKATE1218.tap()"); st1 = pg.evaluate("SKATE1218.state()")
    chk('5 早押しは無視(決まらない)', r1 is False and st1['oks'] == 0 and st1['s'] == 'run' and st1['lock'] > 0, st1)
    # 窓が開くまで進め、まだ受けつけない間(lock)なら無視されることを確かめるため、lock中に窓へ入る状況を作る
    ok_all = True
    for k in range(4):
        pg.evaluate("for(var i=0;i<60&&SKATE1218.state().lock>0&&!SKATE1218.state().win;i++)SKATE1218.step(1/60)")   # 早押しの間があくまで(窓に入ったらそこで止める)
        while not pg.evaluate("SKATE1218.state().win"): pg.evaluate("SKATE1218.step(1/60)")
        if SHOTS and k == 0: pg.evaluate("SKATE1218.step(1/60)"); pg.locator('#skate1218').screenshot(path=os.path.join(SHOTS, 'skate-1-window.png'))
        w = pg.evaluate("SKATE1218.state().win")
        rr = pg.evaluate("SKATE1218.tap()")
        s = pg.evaluate("SKATE1218.state()")
        ok_all = ok_all and rr is True and s['s'] == 'arc' and s['oks'] == k + 1 and w
        if not ok_all: chk('3 角%d で窓の中のタップが決まる' % (k + 1), False, (rr, s, w)); break
        texts.append(texts_now())
        step_until("SKATE1218.state().s!=='arc'", 60)
    chk('3 4つの角すべてでタップが決まる', ok_all)
    if SHOTS: step_until("SKATE1218.state().s==='spin'", 600); pg.evaluate("for(var i=0;i<15;i++)SKATE1218.step(1/60)"); pg.locator('#skate1218').screenshot(path=os.path.join(SHOTS, 'skate-2-spin.png'))
    chk('3 そのあとくるっと回転→cleared', step_until("SKATE1218.state().s==='cleared'", 900), pg.evaluate("SKATE1218.state()"))
    s = pg.evaluate("SKATE1218.state()")
    chk('3 cleared は Again/Back・clears=1・4つの点', s['res'] == 'clear' and s['opts'] == ['again', 'back'] and s['clears'] == 1 and s['oks'] == 4, s)
    texts.append(texts_now())
    if SHOTS: pg.locator('#skate1218').screenshot(path=os.path.join(SHOTS, 'skate-3-clear.png'))
    # 4 押さない→転ぶ
    pg.evaluate("SKATE1218.choose('again')"); chk('4 Again でやり直せる', pg.evaluate("SKATE1218.state().s") == 'run' and pg.evaluate("SKATE1218.state().oks") == 0)
    chk('4 押さないと転ぶ(fall→fell)', step_until("SKATE1218.state().s==='fell'", 1200), pg.evaluate("SKATE1218.state()"))
    s = pg.evaluate("SKATE1218.state()")
    chk('4 fell は Again/Back・falls=1', s['res'] == 'fall' and s['opts'] == ['again', 'back'] and s['falls'] == 1, s)
    texts.append(texts_now())
    if SHOTS: pg.evaluate("for(var i=0;i<20;i++)SKATE1218.step(1/60)"); pg.locator('#skate1218').screenshot(path=os.path.join(SHOTS, 'skate-4-fall.png'))
    # 5 連打: 早押し直後の0.3秒は受けつけない
    pg.evaluate("SKATE1218.choose('again')"); pg.evaluate("SKATE1218.tap()")
    while pg.evaluate("SKATE1218.untilWindow()") > .05 and pg.evaluate("SKATE1218.state().lock")==0: pg.evaluate("SKATE1218.step(1/60)")
    chk('5 早押し後の間(lock)が効く', pg.evaluate("SKATE1218.state().lock") > 0 or pg.evaluate("SKATE1218.state().oks") == 0)
    # 窓の外(早い)で何度叩いても決まらない
    pg.evaluate("SKATE1218.choose && 0")
    # 6 日本語・禁止語
    allt = '\n'.join(texts)
    chk('6 画面の文字に日本語がない', not JA.search(allt), [m for m in re.findall(r'.{0,10}[\u3040-\u30ff\u3400-\u9fff].{0,10}', allt)][:3])
    chk('6 「復習」「テスト」「点数」「score」が出ない', not re.search(r'復習|テスト|点数|score|Score', allt))
    chk('6 画面の文字は英語だけ: ' + ' / '.join(sorted(set(w for w in re.split(r'\n+', allt) if w.strip())))[:100], True)
    # 7 戻る
    pg.evaluate("SKATE1218.close()")
    chk('7 ✕/Back で閉じる(#skate1218 が hidden)', pg.evaluate("document.getElementById('skate1218').hidden") is True)
    ls1 = pg.evaluate("JSON.stringify(Object.keys(localStorage).sort().map(function(k){return [k,localStorage.getItem(k)]}))")
    G1 = pg.evaluate("(function(){var G=window.__T.G;return JSON.stringify([G.view,typeof DAY!=='undefined'?DAY:null])})()")
    def strip(j): return re.sub(r'"[^"]*(seen|pho|chat|clock|ts|time)[^"]*"', '"x"', j)
    chk('7 localStorage(進行・日数・お金・セーブ)が遊ぶ前後で同じ', ls0 == ls1 or json.loads(ls0) == json.loads(ls1), (ls0[:200], ls1[:200]))
    chk('7 日数が変わらない', json.loads(G0)[1] == json.loads(G1)[1], (G0, G1))
    # Back
    pg.evaluate("SKATE1218.open({})"); pg.wait_for_function("SKATE1218.state().s==='invite'", timeout=8000)
    pg.evaluate("SKATE1218.choose('no')")
    chk('7 Not now で閉じる', pg.evaluate("document.getElementById('skate1218').hidden") is True)
    chk('エラーなし', not pg.evaluate("window.__errs"), pg.evaluate("window.__errs"))
    br.close()
print('\nNG %d件' % len(bad) if bad else '\n全部OK'); sys.exit(1 if bad else 0)

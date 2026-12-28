# -*- coding: utf-8 -*-
"""2026-12-24・2026-12-28 owroute1228(恒常テスト・実ブラウザ 幅390px): oneworld を1周できる(キング「ワンワールドを、既存の遊べる町へつなぎ直して、短い旅の先まで遊べる形にしてください。」)。
  ロヴァニエミから、ヘルシンキで乗り継いでロンドンへ。シンガポールから、クアラルンプールで乗り継いでバンコクへ。バンコクから羽田へ帰る。通しの計算は test_owstay1224.py・道順と文は test_owroute1228.py。
  V1 ロヴァニエミの出発の朝: 行き先はロンドン / V2 搭乗ゲート: 行き先はロンドンだけ・「もうすぐ」は出ない / V3 券2枚をつづけてちぎる
  V4 地図の演出: ロンドンへ・自動でロンドンのページへ / V5 着いた日から始まる・ポケットの一覧 / V5b ほかの新しい区間(ロンドン→ニューヨーク など)の搭乗ゲート
  V6 バンコクから羽田へ帰り、帰国の日が始まる / V7 アニメーションが止まっても時間で着く / V8 タップで早送り / V9 スター券は今までの演出のまま
  V10 つなぎ直す前の道順の記録(途中の空港にいる): 都市を順にたどる演出(viaFly)でホノルルへ着き、ホノルルから羽田へ帰れる
使い方: python3 -I -B tour-src/tests/test_owlap1224_ui.py(先に python3 -B tour-src/build.py)。MAPKEY1224_SHOTS=<フォルダ> で画像を残す"""
import os, re, sys, json, time
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zurfra1217_lib import serve
from playwright.sync_api import sync_playwright
SHOTS = os.environ.get('MAPKEY1224_SHOTS', ''); bad = []; errs = []
if SHOTS: os.makedirs(SHOTS, exist_ok=True)
def chk(n, ok, v=''):
    print(('OK   ' if ok else 'NG   ') + n, (str(v)[:700] if v != '' and not ok else ''), flush=True)
    if not ok: bad.append(n)
def shot(pg, n):
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, n + '.jpg'), type='jpeg', quality=82)
L = {'ow': 'HND DOH NBO DOH HEL RVN HEL LON JFK HNL SYD SIN KUL BKK HND'.split(), 'old': 'HND DOH NBO DOH HEL RVN MAD LIM CUZ LIM MIA DFW HNL HND'.split(), 'star': 'HND NBO DOH RVN ATH FCO ZRH FRA LON LIS JFK HNL AKL SYD SIN BKK HND'.split()}
WID = {'RVN': 'rovaniemi', 'HNL': 'honolulu', 'LON': 'london', 'JFK': 'newyork', 'SYD': 'sydney', 'SIN': 'singapore', 'BKK': 'bangkok'}
def rec(tk, code, nl, seen, n=2, day=8, td=8, hours=60, **c):
    now = int(time.time() * 1000); leg = L[tk]; old = tk == 'old'; tk = 'ow' if old else tk
    t = dict(v=1, trip=1, rev=187, tk=tk, ow2=1, ow3=1, day=day, td=td, ph=c.pop('ph', 'day'), bun=1, r210=1, days=[], cur=dict(led=[], pick=[]), l212=dict((k, 1) for k in ('NBO', 'DOH', 'RVN', 'LON', 'JFK', 'HNL', 'SYD', 'SIN', 'BKK')),
             legs=[dict(i=i, fr=a, to=b, d=None, f=1 if i < nl else 0, l=1 if i < nl else 0) for i, (a, b) in enumerate(zip(leg, leg[1:]))],
             c=dict(dict(code=code, t0=now - int(hours * 36e5), n=n, ld='', lp=now - 36e5), **c))
    if tk == 'star': t.pop('ow2')
    if tk == 'star' or old: t.pop('ow3')   # old=つなぎ直す前の版で遊んだ記録
    return {'kd_prefs_v1': '{"silent":1}', 'kd_snd': 'off', 'kanpe-tour-save-v1': json.dumps(dict(seen=dict((v, 1) for v in ['ticket_' + tk] + seen), ticket=tk, keep={'hnd1': 1})), 'kanpe-trip-v1': json.dumps(t),
            'kanpe-world-v1': json.dumps({'v': 1, 'at': WID.get(code, 'rovaniemi'), 'seen': {WID.get(code, 'rovaniemi'): 1}, 'cleared': {}})}
def open_(br, path, ls, w=390, h=844, extra=''):
    ctx = br.new_context(viewport={'width': w, 'height': h}, is_mobile=True, has_touch=True, device_scale_factor=2 if SHOTS else 1)
    ctx.add_init_script("try{if(!sessionStorage.getItem('__s')){var L=%s;for(var k in L)localStorage.setItem(k,L[k]);sessionStorage.setItem('__s','1')}}catch(e){}" % json.dumps(ls) + extra)
    pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.route(re.compile(r'workers\.dev'), lambda r: r.abort())
    pg.goto(base + path); pg.wait_for_timeout(1300); return ctx, pg
OPTS = "()=>[].map.call(document.querySelectorAll('#opts .opt'),function(b){return b.innerText.replace(/\\s+/g,' ').trim()})"
WIDE = "()=>document.documentElement.scrollWidth<=innerWidth+1"
OV = "()=>{var o=document.querySelector('.trip-ov');return o?o.innerText.replace(/\\s+/g,' '):''}"
def arrive(pg, dest, sec=22):
    try: pg.wait_for_url(re.compile(re.escape(base + dest) + r'(index\.html)?(\?.*)?(#.*)?$'), timeout=sec * 1000); return True
    except Exception: return False
def press(pg, name): pg.evaluate("(n)=>{[].forEach.call(document.querySelectorAll('#opts .opt'),function(b){if(b.innerText.indexOf(n)>=0)b.click()})}", name)
srv, base = serve()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg = open_(br, '/world/index.html', {'kd_prefs_v1': '{"silent":1}'})
    G = pg.evaluate("TRIP.GROUPS"); R = pg.evaluate("TRIP.REQ210"); pg0dep = pg.evaluate("TRIP.DEP210"); ctx.close()
    vid = lambda gs: [y[0] for g in gs for y in G[g]]
    NB = vid(R['NBO'] + ['nbo_dep'] + R['DOH'] + ['doh_dep']); RV = vid(R['RVN']); HN = vid(R['HNL'])
    # ---- V1 出発の朝 ----
    for w, h in ((390, 844), (320, 568)):
        ctx, pg = open_(br, '/tour/rovaniemi/index.html', rec('ow', 'RVN', 5, NB + RV, n=2, day=7, td=8, ph='morning', ans='stay'), w, h)
        for _ in range(30):
            t = pg.evaluate(OV)
            if 'Today we fly' in t: break
            pg.wait_for_timeout(200)
        box = pg.evaluate("()=>{var o=document.querySelector('.trip-ov');if(!o)return null;var k=[].map.call(o.children,function(e){return e.getBoundingClientRect()});return [k.every(function(r){return r.left>=0&&r.right<=innerWidth}),k.every(function(r){return r.top>=0&&r.bottom<=innerHeight})]}")
        chk('V1 %dpx ロヴァニエミの出発の朝: 行き先はロンドン' % w, 'Rovaniemi. Today we fly to London.' in t and 'Honolulu' not in t, t)
        chk('V1 %dpx 朝の1枚が画面からはみ出さない' % w, box == [True, True], box); shot(pg, '1-rvn-morning-%d' % w); ctx.close()
    # ---- V2〜V5 ----
    ls = rec('ow', 'RVN', 5, NB + RV + vid(['rvn_dep']), f=1)
    for w, h in ((320, 568), (390, 844)):
        ctx, pg = open_(br, '/world/index.html?map=1', ls, w, h); o = pg.evaluate(OPTS)
        chk('V2 %dpx 搭乗ゲート: 行き先はロンドンだけ・「もうすぐ」なし' % w, len(o) == 2 and 'ロンドン' in o[0] and 'もうすぐ' not in o[0] and 'やめる' in o[1] and pg.evaluate(WIDE), o); shot(pg, '2-gate-%d' % w)
        if w == 320: ctx.close()
    press(pg, 'ロンドン'); pg.wait_for_timeout(500); t1 = pg.evaluate(OV); shot(pg, '3-tickets'); t0 = time.time(); seen = [t1]
    while time.time() - t0 < 12 and pg.evaluate("()=>!document.getElementById('pkmOv')"):
        t = pg.evaluate(OV)
        if t and t != seen[-1]: seen.append(t)
        pg.wait_for_timeout(120)
    chk('V3 券2枚(ヘルシンキ・ロンドン)をつづけてちぎる(%.1f秒)' % (time.time() - t0), any('HEL' in x for x in seen) and any('LON' in x for x in seen) and time.time() - t0 < 9, [x[:60] for x in seen])
    VIA = "()=>{var o=document.getElementById('pkmOv');if(!o)return null;var p=o.querySelector('.pkm-legplane'),sc=o.querySelector('.pkmscr').getBoundingClientRect(),r=p&&p.getBoundingClientRect(),c=o.querySelector('.lu');return {f:+o.getAttribute('data-f'),via:o.getAttribute('data-via'),h:o.querySelector('h2').textContent,cap:c.textContent,names:[].map.call(o.querySelectorAll('text[data-via]'),function(t){return t.textContent}),inx:!!r&&r.left+r.width/2>=sc.left-2&&r.left+r.width/2<=sc.right+2,pw:r?r.width:0}}"
    v = pg.evaluate("()=>{var o=document.getElementById('pkmOv');return o&&[o.getAttribute('data-how'),o.getAttribute('data-via'),o.querySelector('h2').textContent]}"); shot(pg, '4-fly-london')
    chk('V4 地図の演出: 飛行機でロヴァニエミ→ロンドン', v and v[0] == 'plane' and 'ロンドン' in v[2], v); t0 = time.time()
    chk('V4 自動でロンドンのページへ(%.1f秒)' % (time.time() - t0), arrive(pg, '/tour/london/') and time.time() - t0 < 14, pg.url)
    pg.wait_for_timeout(2500); s = pg.evaluate("()=>{var s=TRIP.state();return [s.td,s.ph,s.day,s.c.code,s.c.n,TRIP.landed(),TRIP.lockedPlace('uarr'),TRIP.lockedPlace('ucafe'),s.cur.led]}")
    chk('V5 ロンドンに着いた日から始まる(到着だけ開く・街は鍵・別切符の費用なし)', s == [8, 'day', 8, 'LON', 0, 7, False, True, []], s); shot(pg, '5-london')
    pg.evaluate("()=>PKMAP.open()"); pg.wait_for_timeout(500); li = pg.evaluate("()=>[].map.call(document.querySelectorAll('.pkmlist li'),function(x){return x.textContent})")
    chk('V5 ポケットの世界マップ: 乗り継ぎは4つ・いまはロンドン・最後は羽田', [x for x in li if '乗り継ぎ' in x] == ['(乗り継ぎ %s)' % x for x in ('ドーハ', 'ヘルシンキ', 'ヘルシンキ', 'クアラルンプール')] and any('ロンドン ← いま' in x for x in li) and '羽田(ゴール)' in li[-1], li); shot(pg, '6-pocket'); ctx.close()
    # ---- V5b ほかの新しい区間 ----
    JN = {'LON': 'ロンドン', 'JFK': 'ニューヨーク', 'HNL': 'ホノルル', 'SYD': 'シドニー', 'SIN': 'シンガポール', 'BKK': 'バンコク', 'HND': '羽田'}
    for code, nl, td, to in (('LON', 7, 10, 'JFK'), ('JFK', 8, 12, 'HNL'), ('HNL', 9, 14, 'SYD'), ('SYD', 10, 16, 'SIN'), ('SIN', 11, 17, 'BKK'), ('BKK', 13, 18, 'HND')):
        DG = pg0dep[code]; ctx, pg = open_(br, '/world/index.html?map=1', rec('ow', code, nl, vid(R[code]) + vid([DG]), day=9, td=td, f=1, )); o = pg.evaluate(OPTS)
        chk('V5b %sの搭乗ゲート: 行き先は%sだけ' % (JN[code], JN[to]), len(o) == 2 and JN[to] in o[0] and 'もうすぐ' not in o[0], o); shot(pg, 'g-%s' % code); ctx.close()
    # ---- V6 帰国 ----
    ctx, pg = open_(br, '/world/index.html?map=1', rec('ow', 'BKK', 13, vid(R['BKK'] + ['bkk_dep']), day=19, td=18, f=1)); o = pg.evaluate(OPTS)
    chk('V6 バンコクの搭乗ゲート: 行き先は羽田だけ', len(o) == 2 and '羽田' in o[0], o); shot(pg, '9-gate-home'); press(pg, '羽田')
    chk('V6 羽田のページへ帰る', arrive(pg, '/tour/', 15), pg.url)
    cards = []; pg.wait_for_timeout(300); pg.evaluate("()=>{TRIP.hooks.dream=function(k){k()}}")   # 夜と朝のあいだの夢の場面は、ここでは飛ばす(夢は test_crystal など)
    for _ in range(40):
        t = pg.evaluate(OV)
        if t and (not cards or cards[-1] != t): cards.append(t); shot(pg, 'a-home-%d' % len(cards))
        if 'Welcome back' in t: break
        pg.evaluate("()=>{var o=document.querySelector('.trip-ov');if(o)o.click()}"); pg.wait_for_timeout(450)
    chk('V6 帰国の朝「Tokyo. Welcome back.」が出る・区間は14枚とも済み', any('Tokyo. Welcome back.' in x for x in cards) and pg.evaluate("()=>TRIP.landed()") == 14, cards); ctx.close()
    # ---- V7 V8 V9 ----
    done = json.loads(ls['kanpe-trip-v1'])
    for l in done['legs'][:7]: l['f'] = l['l'] = 1
    ls2 = dict(ls, **{'kanpe-trip-v1': json.dumps(done)})
    ctx, pg = open_(br, '/world/index.html', ls2); pg.evaluate("()=>{window.requestAnimationFrame=function(){return 0};__fly2('london')}")
    chk('V7 アニメーションが止まっても、時間でロンドンへ', arrive(pg, '/tour/london/'), pg.url); ctx.close()
    ctx, pg = open_(br, '/world/index.html', ls2); t0 = time.time(); pg.evaluate("()=>__fly2('london')"); pg.wait_for_timeout(700); pg.evaluate("()=>{var o=document.getElementById('pkmOv');o.click();o.click()}")
    chk('V8 タップで早送り', arrive(pg, '/tour/london/') and time.time() - t0 < 6, time.time() - t0); ctx.close()
    ctx, pg = open_(br, '/world/index.html', rec('star', 'RVN', 4, [], f=1)); pg.evaluate("()=>__fly2('athens')"); pg.wait_for_timeout(400)
    v = pg.evaluate("()=>{var o=document.getElementById('pkmOv');return o&&[o.getAttribute('data-via'),o.querySelector('h2').textContent]}")
    chk('V9 スター券は今までの演出のまま', v and v[0] is None and 'アテネ' in v[1], v); ctx.close()
    # ---- V10 つなぎ直す前の道順の記録 ----
    ctx, pg = open_(br, '/world/index.html?map=1', rec('old', 'MAD', 6, NB + RV + vid(['rvn_dep']), f=1)); o = pg.evaluate(OPTS)
    pg.evaluate("()=>{TRIP.fly('honolulu');__fly2('honolulu')}"); pg.wait_for_timeout(200)
    caps = []; out = []; shots = {'クスコ': 'o-cusco'}; last = None; t0 = time.time()
    while time.time() - t0 < 20:
        try: v = pg.evaluate(VIA)
        except Exception: break
        if not v: break
        last = v
        if not v['inx'] or v['pw'] < 80: out.append((v['f'], v['pw']))
        if v['cap'] and (not caps or caps[-1] != v['cap']):
            caps.append(v['cap'])
            for k in list(shots):
                if k in v['cap']: shot(pg, shots.pop(k))
        pg.wait_for_timeout(60)
    chk('V10 前の道順の記録: 都市を順にたどってホノルルへ・通った都市の名前が残る・飛行機はいつも見えている', [x for x in caps if 'のりつぎ' in x][-4:] == ['のりつぎ: ' + x for x in ('クスコ', 'リマ', 'マイアミ', 'ダラス')] and last and last['names'][-2:] == ['マイアミ', 'ダラス'] and not out and arrive(pg, '/tour/honolulu/'), (caps, last, out[:4], pg.url)); ctx.close()
    ctx, pg = open_(br, '/world/index.html?map=1', rec('old', 'HNL', 12, NB + RV + vid(['rvn_dep']) + HN + vid(['hnl_dep']), day=10, td=16, f=1)); o = pg.evaluate(OPTS)
    chk('V10 前の道順でホノルルにいる記録: 行き先は羽田だけ(詰まらない)', len(o) == 2 and '羽田' in o[0], o); shot(pg, 'o-gate-home'); press(pg, '羽田')
    chk('V10 羽田のページへ帰る・前の道順の13枚とも済み', arrive(pg, '/tour/', 15) and pg.evaluate("()=>TRIP.landed()") == 13, pg.url); ctx.close(); br.close()
srv.shutdown()
chk('ページのエラーなし', not errs, errs[:4])
print('\nNG %d' % len(bad) + (': ' + ' | '.join(bad) if bad else '\nALL OK')); sys.exit(1 if bad else 0)

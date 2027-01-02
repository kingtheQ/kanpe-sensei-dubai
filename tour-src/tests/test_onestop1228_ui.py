# -*- coding: utf-8 -*-
"""2026-12-28(恒常テスト・実ブラウザ 幅390px): 1か所は1回で終わる・光る所は入れる所だけ。画面で見えるものと、本物のボタンを押したときの動き(全都市の計算は test_onestop1228.py)。
使い方: python3 -I -B tour-src/tests/test_onestop1228_ui.py(先に python3 -B tour-src/build.py)。ONESTOP1228_SHOTS=<フォルダ> を付けると画像を残す。
  V1 ロヴァニエミ(スター券・oneworld券): ギフトショップの会話を言い終えて「Clear!」の間に ◀ → 済みになって光が消え、Ahkio が光る。Ahkio も同じ → ゲートが光る(キングの実機の形)
  V2 会話の途中の ◀ は、今までどおり記録しない(光ったまま)
  V3 ゲートの▶で「Ask about the delay」を先に選ぶ → 終わると同じ▶に ✓ が付いてもどり、「Go to the gate」が選ばれている → 地図へもどると、ゲートは光らず 🌏 が光り、ルルが一言
  V4 🌏 → 搭乗ゲートへ進める。「Go to the gate」を終えると、そのまま搭乗ゲートの画面へ
  V5 地図の丸で、光の輪が出ているのは入れる所だけ(全14都市・街の必須を終えて24時間たつ前): 出発は時計で、光の輪がない
実機(Android)の見え方・音・声は未確認。"""
import os, re, sys, json, time, datetime, zoneinfo, threading, http.server, socketserver
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SHOTS = os.environ.get('ONESTOP1228_SHOTS') or os.environ.get('MAPKEY1224_SHOTS')
if SHOTS: os.makedirs(SHOTS, exist_ok=True)
bad = []; errs = []
def chk(n, ok, v=''):
    print(('OK   ' if ok else 'NG   ') + n, (str(v)[:700] if v != '' and not ok else ''), flush=True)
    if not ok: bad.append(n)
src = open(os.path.join(ROOT, 'tour-src', 'tests', 'test_stuck1222.py'), encoding='utf-8').read()
exec(src[src.index('from playwright.sync_api'):src.index('with sync_playwright() as pw:')])   # サーバー・hook は test_stuck1222.py と同じ
PG = dict((c, p) for p, c, _, _ in CITY)
def record(T, tk, code, seen, hours):
    legs0 = T['legs'][tk]; nl = max(i for i, l in enumerate(legs0) if l[1] == code) + 1; A = T['arr'][code]; row = next(r for r in T['rows'][tk] if A in r[5]); now = int(time.time() * 1000)
    ymd = datetime.datetime.now(zoneinfo.ZoneInfo(T['tz'][code])).strftime('%Y-%m-%d')
    t = dict(v=1, trip=1, rev=187, tk=tk, day=row[0] + 1, td=row[0], ph='day', bun=1, r210=1, mp1221=1, d1221=1, legs=[dict(i=i, fr=l[0], to=l[1], d=None, f=int(i < nl), l=int(i < nl)) for i, l in enumerate(legs0)], days=[], cur=dict(led=[], pick=[]),
             c=dict(code=code, t0=now - int(hours * 36e5), n=1 if hours >= 24 else 0, ld=ymd, lp=now), dd=ymd)
    if tk == 'ow': t['ow2'] = 1
    al = lambda g: [r[0] for r in T['groups'][g]]
    # 2027-01-02: keep の it_vcomp = 動詞のコンパスをもう持っている人(オフ)。はじめての人には、地図でルルが誘う1枚が先に出る(その流れは test_verbcompass0102_ui.py が見る)
    return {'kd_prefs_v1': '{"silent":1}', 'kanpe-tour-save-v1': json.dumps(dict(seen=dict((v, 1) for v in ['ticket_' + tk] + al('hnd_dep') + seen), ticket=tk, keep=dict(it_vcomp=1, vc_off=1))), 'kanpe-trip-v1': json.dumps(t)}
def opened(br, code, ls):
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, device_scale_factor=2)
    ctx.add_init_script(INIT + "window.__STALK_OFF=1;try{var L=%s;if(!sessionStorage.getItem('__seeded')){for(var k in L)localStorage.setItem(k,L[k]);sessionStorage.setItem('__seeded','1')}}catch(e){}" % json.dumps(ls))
    pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append('%s: %s' % (code, str(e)[:200]))); path = '/tour/%sindex.html' % (PG[code] + '/' if PG[code] else '')
    pg.route(re.compile(re.escape(path) + r'(\?.*)?$'), hooked); pg.goto(base + path + '?ev=off'); pg.wait_for_timeout(900); ovs(pg)
    for _ in range(10):   # 出発の日は、朝の1枚のあとに次の場所へ歩いて入る → 着くのを待ってから地図へもどす
        if ev(pg, "G.view") == 'scene': break
        pg.wait_for_timeout(250)
    pg.wait_for_timeout(300); ovs(pg); ctx.at1228 = ev(pg, "G.view==='scene'?String(G.at):''"); ev(pg, "showMap()"); pg.wait_for_timeout(700); return ctx, pg
MAP = """()=>{var o={};document.querySelectorAll('#omap .om-spot').forEach(function(n){o[n.getAttribute('data-id')]={ring:!!n.querySelector('.om-g1'),k:n.getAttribute('data-k3'),done:n.classList.contains('done'),wait:n.classList.contains('wait1225')}});return o}"""
def rings(pg): m = pg.evaluate(MAP); return [k for k in m if m[k]['ring']]
def shot(pg, n):
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, n + '.jpg'), type='jpeg', quality=84)
def enter(pg, i):
    ev(pg, "OM198.tap('%s')" % i)
    for _ in range(60):
        pg.wait_for_timeout(150)
        if ev(pg, "G.view") == 'scene': return True
    return False
def last_turn(pg):
    """最後の番まで飛ばして、本物の advance() で会話を終える → 「Clear!」が出る(1.3秒ほどで地図へ)"""
    ev(pg, "(function(){stopSay();clearTimers();var S=G.scene;S.turns.forEach(function(t){t.repd=1;t.payd=1});G.ti=S.turns.length-1;advance()})()")
    for _ in range(40):
        if ev(pg, "G.phase") == 'clear': return True
        pg.wait_for_timeout(50)
    return False
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox']); ctx = br.new_context(); ctx.add_init_script(INIT); pg = ctx.new_page(); pg.goto(base + '/tour/doha/index.html?check=1'); pg.wait_for_timeout(900)
    T = pg.evaluate("({groups:TRIP.GROUPS,req:TRIP.REQ210,arr:TRIP.ARRGRP,rows:TRIP.ROWS,legs:TRIP.LEGS,tz:TRIP.TZ210,dep:TRIP.DEP210})"); ctx.close()
    al = lambda g: [r[0] for r in T['groups'][g]]; req = lambda c: sum([al(g) for g in T['req'][c]], [])
    for tk in ('star', 'ow'):
        t = 'RVN(%s) ' % tk; ctx, pg = opened(br, 'RVN', record(T, tk, 'RVN', req('RVN') + ['rvn_checkin1', 'rvn_sec1'], 30))
        chk(t + 'V1z 出発の日に開き直すと、済んだチェックインではなく、まだのギフトショップに入る', ctx.at1228 in ('', 'rshop'), ctx.at1228)
        chk(t + 'V1a 光っているのはギフトショップだけ', rings(pg) == ['rshop'], rings(pg)); shot(pg, 'v1-%s-1-shop' % tk)
        chk(t + 'V2a ギフトショップに入れる', enter(pg, 'rshop'), ev(pg, "G.view")); pg.wait_for_timeout(700); pg.tap('#exitBtn'); pg.wait_for_timeout(600)
        chk(t + 'V2b 会話の途中の ◀ は記録しない(光ったまま)', ev(pg, "G.view") == 'map' and rings(pg) == ['rshop'] and not ev(pg, "(save.seen.rvn_shop1||0)+(save.seen.rvn_shop2||0)"), (ev(pg, "G.view"), rings(pg)))
        for i, nx, vs in (('rshop', 'rahk', 'rvn_shop'), ('rahk', 'rgate', 'rvn_ahkio')):
            a = enter(pg, i); pg.wait_for_timeout(700); c = last_turn(pg)
            if i == 'rshop': shot(pg, 'v1-%s-2-clear' % tk)
            pg.tap('#exitBtn'); pg.wait_for_timeout(900); ovs(pg); m = pg.evaluate(MAP); n = ev(pg, "(save.seen.%s1||0)+(save.seen.%s2||0)" % (vs, vs))
            chk(t + 'V1b %s: 言い終えて「Clear!」の間に ◀ → 1回だけ記録して地図へ・光が消えて %s が光る' % (i, nx), a and c and ev(pg, "G.view") == 'map' and n == 1 and m[i]['done'] and rings(pg) == [nx], (a, c, ev(pg, "G.view"), n, m.get(i), rings(pg)))
            shot(pg, 'v1-%s-3-%s' % (tk, nx))
        # V3
        chk(t + 'V3a ゲートに入ると▶', enter(pg, 'rgate') and ev(pg, "G.phase") == 'hub', ev(pg, "[G.view,G.phase]")); pg.wait_for_timeout(500)
        pg.locator('.dqbox .dq', has_text='Ask about the delay').tap(); pg.wait_for_timeout(900); last_turn(pg); pg.wait_for_timeout(3200); ovs(pg)
        r = pg.evaluate("[].map.call(document.querySelectorAll('.dqbox .dq'),function(b){return [b.innerText.replace(/\\s+/g,' ').trim(),!!b.querySelector('.ok'),b.classList.contains('sel')]})")
        chk(t + 'V3b 終わると同じ▶にもどる(遅れの行に ✓・「Go to the gate」が選ばれている)', len(r) >= 3 and 'Go to the gate' in r[0][0] and not r[0][1] and r[0][2] and r[1][1], (r, ev(pg, "[G.view,G.phase]"))); shot(pg, 'v3-%s-1-menu' % tk)
        pg.locator('.dqbox .dq.map244').tap(); pg.wait_for_timeout(1500); m = pg.evaluate(MAP); g = pg.evaluate("(function(){var b=document.getElementById('worldBtn'),r=b.getBoundingClientRect(),s=document.getElementById('omsay');return {on:b.classList.contains('go1228'),inn:r.left>=0&&r.right<=innerWidth,say:s&&s.classList.contains('on')?s.textContent:'',sb:s?[s.getBoundingClientRect().left,s.getBoundingClientRect().right]:null,pips:document.querySelector('#pips .pn').textContent}})()")
        chk(t + 'V3c 地図へもどると、出発は全部済み・ゲートは光らない・🌏 が光る・ルルの一言が画面の中・進み具合 5 / 5', all(m[k]['done'] and not m[k]['ring'] for k in ('rchk', 'rsec', 'rshop', 'rahk', 'rgate')) and g['on'] and g['inn'] and 'globe' in g['say'] and g['sb'][0] >= 0 and g['sb'][1] <= 390 and g['pips'] == '5 / 5' and rings(pg) == [], (g, rings(pg))); shot(pg, 'v3-%s-2-globe' % tk)
        pg.tap('#worldBtn'); pg.wait_for_timeout(1500); chk(t + 'V4a 🌏 を押すと「搭乗ゲートにいく」がある', pg.evaluate("!!document.getElementById('pkmGate')")); shot(pg, 'v4-%s-1-world' % tk); pg.evaluate("document.getElementById('pkmGate').click()"); pg.wait_for_timeout(2500)
        chk(t + 'V4b 搭乗ゲートの画面へ', '/world/' in pg.url and pg.evaluate("(function(){var g=document.getElementById('sGate');return !!g&&!g.hidden})()"), pg.url); shot(pg, 'v4-%s-2-gate' % tk); ctx.close()
        ctx, pg = opened(br, 'RVN', record(T, tk, 'RVN', req('RVN') + al('rvn_dep')[:-1], 30)); a = enter(pg, 'rgate'); pg.wait_for_timeout(700)
        r = pg.evaluate("[document.body.innerText.slice(0,200),[].map.call(document.body.children,function(e){return e.className+'#'+e.id}).join(' ')]"); b = pg.locator('.dqbox .dq', has_text='Go to the gate').count(); chk(t + 'V4c0 ゲートの▶', a and b == 1, (a, b, ev(pg, '[G.view,G.phase,OM198.st.pos,OM198.kind3("rgate")]'), r)); shot(pg, 'v4-%s-c0' % tk)
        if b != 1: ctx.close(); continue
        pg.locator('.dqbox .dq', has_text='Go to the gate').tap(); pg.wait_for_timeout(900); last_turn(pg)
        for _ in range(40):
            pg.wait_for_timeout(250)
            if '/world/' in pg.url: break
            if ev(pg, "G.view") == 'scene' and pg.evaluate("!!document.querySelector('.trip-ov,.sr-ov')"): ovs(pg)
        chk(t + 'V4c 「Go to the gate」を終えると、そのまま搭乗ゲートへ', '/world/' in pg.url, pg.url); pg.wait_for_timeout(1200); shot(pg, 'v4-%s-3-direct' % tk); ctx.close()
    # V5
    for code in [c for _, c, _, _ in CITY]:
        ctx, pg = opened(br, code, record(T, 'star', code, req(code), 3)); m = pg.evaluate(MAP); w = [k for k in m if m[k]['wait']]; rg = rings(pg)
        chk('%s V5 街を終えて24時間たつ前: 出発は時計が1つ・光の輪があるのは入れる所だけ(%d か所)' % (code, len(rg)), len(w) == 1 and not m[w[0]]['ring'] and all(m[k]['k'] == 'open' and not m[k]['done'] for k in rg), (w, [(k, m[k]) for k in rg if m[k]['k'] != 'open' or m[k]['done']]))
        if code in ('RVN', 'DOH'): shot(pg, 'v5-%s-wait' % code)
        ctx.close()
    br.close()
chk('E ページのエラーなし', not errs, errs[:4])
print('\n%s' % ('ALL OK' if not bad else 'NG %d: %s' % (len(bad), bad))); sys.exit(1 if bad else 0)
